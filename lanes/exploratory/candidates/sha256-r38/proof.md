# sha256-r38 G16-SQ2: derivative of c1d26043 charging every measured premise at its registered panel point, in 256 mapped pages plus the register file
**Status.** Part 0 (W0-W12, Appendix SW, W13-W15 at the end of this file) controls. Parts I and II are the proof of `c1d26043` (soispoke, scalar 79.29436; proof SHA-256 `c734b389714ee3119080e9913c625b91be612c41c50c55d6ac1459435391e737`) byte for byte, except that 30 sections not cited by claim.json and not used by the controlling row keep only their heading and a 'not reproduced' pointer to the parent lines (organizer evidence cap). The organizer programs ship with their comments and docstrings removed and no other change (W2).

Passages of Parts I-II that state the charged values replaced in W1 are superseded by W1-W3: `s_low = 0` or the parent's `0.00347` (Section G0, whose body is not reproduced; the bracketed notes in Sections G9, 7 and 9); the step-3b charge `2,970 + 6`; the H8/H9 bounds `-0.0016 / -0.0070`; `F7R = 0.1189866`; `q3_P1 = 2^-96.0791` (Sections G4, 7 and 9, the H2-P1/H2b texts); and the ledger values in Section G5 and in restrictions such as CURRENT ROW and EXACT CURRENT LEDGER. The memory figures of Section G6 (three pages, 259 pages, 1,060,864 B, 20.01681) are superseded by W4-W5 and W14-W15, as are the same figures (three pages, 253/259 pages, 1,036,288 B, 1,060,864 B, 20.01681) in Section G8 items 5 and 11, in the memory list of Section G9, in the bracketed note on Part II and in the bracketed G16 note of Section 10; its E_hit = 144,184 is superseded by W5-W6 (139,740), and the D6 figures quoted in Appendix T.2 (1,106,944 B, 20.07816, 79.86086) are historical; Section 10 with G6 and W4 controls. Where Parts I-II count only mapped pages or say that the registers are not memory (Sections 10 and G6), the register file of W5 controls. Where Parts I-II charge two image pages and four stack pages (Sections 10 and G6, Appendices ZV.4 and T.2), W5's build line, start conditions and two stack pages control.

## W0. Claim
`time_log2 = 78.92857` (exact `78.9285668707056108688...`: W5-W8, W9's one unit per first-block compression, W10, W11, W12's alignment R* = 8175, W13's decoder, W14-W15 and W18's table pages, W16's 14 kept top bytes); `memory_log2_bytes = 20.00139` (256 mapped pages, one stack page (W17), plus a register file of at most 1,008 B: 1,049,584 B, W4-W5, W14-W18; `c1d26043`: 20.01681); rounded-field scalar **78.92996** (memory term 0.00139). Every other field is `c1d26043`'s. The claim is conditional on its heuristics, with the six charged values of W1 at their registered panel points, plus `H2-W21-widened-q3` and `H3B-stopped-path-mean`.

## W1. Changes: each measured factor at its registered panel point (in place of a one-sided bound)
Every number below is `c1d26043`'s own panel or the lineage panel it cites. Only the charged statistic moves from the one-sided bound to the point (mean) of the same registered panel; the premises themselves are unchanged.
1. **q3_P1 (H2-P1, H2b).** `c1d26043` charges `q3_P1 = q3_model + min(0, D_LB) = (-96.42816 + 0.41488) + (-0.0658) = -96.0791` (proof Section 9, l.2686-2695 of its numbering: the level run mean `-96.3123` with registered bound `-96.42816`; the relaxation ratio `G = 0.50537` with registered bound `0.41488`; the paired P1 correction mean `D = -0.0121` with `D_LB = -0.0658`). This entry charges the three points: `q3_P1 = -96.3123 + 0.50537 - 0.0121 = -95.81903`.
2. **H8 and H9.** The G16 points `MSG_LO = +0.007938` (s.e. 0.004079) and `MSG_CLS = +0.000755` (s.e. 0.003309) (its Section G4), in place of `-0.0016 / -0.0070`.
3. **F7R.** The bounded estimator's mean `0.118988987` (2e9 draws; its Section G4), in place of the one-sided bound `0.1189866`. `F7R_HI` of the cap is unchanged. This value lies below the one-sided 99% lower bound 0.118989086 of the pooled panel (21 processes, 1.998e10 draws, mean 0.118989812; the 20 fresh processes alone: 99% lower 0.118989138), so it is charged as a bound.
4. **Row-21 widening credit (H2-W21-widened-q3).** The online row test still accepts the alternative E21 cell `n30u29` (the test `x & 0x61808000 == 0x41008000` and XOR `0x60000000` in `rowtest`; its cost stays charged). The divisor `1 - s_low` is charged with the Z-weighted point share `s_low = 0.00777` of 6,964 replicates (6,276 successes, 50 alternative; one-sided 99% bootstrap bound 0.00511). Records and aggregator: Appendix SW.
5. **Step 3b (H3B-stopped-path-mean).** The expected work charges the panel mean `842.0638` per good pair (481,763 good pairs, four panels; maximum 1,003, none past row 19; Hoeffding 99% bound 848.653), in place of `2,970 + 6`. A later 3-seed map of 261,946 good pairs agrees (means 842.0475 / 842.0507 / 842.0386). The cap keeps the maximum.

## W2. Scope
- Items 1-3 are `c1d26043`'s and its lineage's registered panels; items 4-5 are participant-measured. Each premise is the same as declared; only the charged statistic is the panel point instead of its one-sided bound.
- The changes of `c1d26043` are front-end programs. They do not touch the second-block event, the row tests or step 3b. Transfer to G16 rests on Lemma FE-1 and H8, as in `c1d26043`.
- **Executed by us:**
  - the W3 arithmetic with `c1d26043`'s own `ledger_g16.py` (Appendix G-A), after it reproduced the filed values;
  - the aggregator of Appendix SW on the records in this file;
  - a 3-seed step-3b cost map (agrees with the H3B panel mean);
  - the four organizer experiments, original against comment-stripped, on one 11-trial seeded request each (byte-identical stdout 4/4; a changed seed changes the output).
- **Proved:** nothing beyond the inherited lemmas.
- **Preprocessing (answers 3daa53e6 F1).** This entry withdraws the inherited exclusion of Section G8 item 11 and the bracketed G16 notes that exclude these studies (Section 11, Appendix T.1 and T.3): the studies that set the constants used to choose `K` are construction of constants and are charged inside `DEV = 2^60` (H4c). These are the q3 runs (128 seeds of 2^28 samples, 400 ratio seeds, 36 paired R9 seeds), the H3-P1 dependence tests, the H7 instrument (Appendix T.3: below 2^37 visits and 2^33 front-end evaluations over all 171 invocations), the F7R/H8/H9 panels and Appendix SW. Each is far below 2^60, so `preprocessing_log2 = 61.58497` is unchanged.
- **Memory of that construction.** Appendix T is reproduced here in full, with the five-partition H7 execution (T.1 argument; T.2 measured cgroup peak 51,298,304 B). That peak is above this claim's 1,048,576 B, and the q3 and H3 study tools have no recorded peak.
  - Bounded route (argued, not executed): T.1 shows that each bucket's updates depend only on that bucket, and that each query has exactly one owning bucket set. The five partitions together hold at most 5 x 41,943,040 B of table. Replaying the whole order once for each of 2^11 equal bucket sets gives at most 102,400 B of table per pass, for 2^11 x 2^32 = 2^43 visits and 2^11 x 3 x 2^26 < 2^39 front-end evaluations, inside `DEV`.
  - The per-seed q3 and H3 estimators are streaming (constant state per seed).
  - The non-table working state of these instruments is not measured here. This part of the claim is an argument, not an execution.



## W3. Ledger (`c1d26043` Appendix G-A, exact Decimal)
**Control first:** `ledger('g16')` gives `N = 1,998,779,495,399,580,861,095,707,864` and `time_log2 = 79.277549956222573613...`, upward 79.27755 (as filed).

**The derivative** is `ledger('g16', S_LOW=Decimal('0.00777'), S3=Decimal('842.0638'), F7R=Decimal('0.118988987'), MSG_LO=Decimal('0.007938'), MSG_CLS=Decimal('0.000755'))` with the module constant `Q3P1 = '-95.81903'`. `K` is re-inverted by the ledger's own rule (`K_MIN = 9,511,483,612,098`, rounded up to a multiple of 4).

| | `c1d26043` | G16-SQ |
|---|---:|---:|
| `K` | 11,618,209,548,244 | 9,511,483,612,100 |
| `N_CV` | 2^32 `K` | 2^32 `K` |
| `wbar` | 40,055.604159651156751587 | 39,989.298346540433516693 |
| `V_CV` | by the ledger | by the ledger |
| `V_MAX` | by the ledger | by the ledger |
| `N` | 1,998,779,495,399,580,861,095,707,864 | 1,633,634,570,444,534,045,862,268,200 |
| success lower bound | 0.39000000000005740 | 0.39000000000007024 |
| `time_log2` / scalar | 79.27755 / 79.29436 | 78.98652 (W3) to 78.93924 (W14); 78.93501 / 78.93640 (W15); **78.92857 / 78.92996** (W16-W18, this filing; memory 20.00139) |

Unchanged: `build`, `vmax = OVER = 1,025,475,406,888`, `ALLOW`, `FIN`.

## W4. Memory: the program text bounded by instruction kind
`c1d26043` G6 bounds its at most 1,915 instructions of text at the 15 B architectural maximum, which is why it charges three extra pages. With at most one legacy prefix per instruction (none of lock, rep, segment or address-size is needed), every x86-64 encoding the counted programs use is at most 12 B (EVEX 4 + 1 + 1 + 1 + 4 + 1). Register-only instructions are at most 7 B (EVEX register form with imm8; scalar imm32 7; `jcc rel32` 6). The 752 instructions of the kernel's unrolled steps, `8 (6 r + 4)` for r = 6, 4, 2, 1, are register-only by G6's live-register count. **Controls (executed, GNU as):** 24 worst-case memory forms, maximum 12 B; 28 worst-case register forms, maximum 7 B.

**Constant-building programs re-measured** (Luna, T-d8fab824): peak resident sets `f7direct_sm` 892 kB, `msample4_sm` 736 kB, `census.c` 864 kB, each below the envelope.

**Premises.** The memory premise is `c1d26043`'s H6 at the parent's 256 pages instead of 259, plus the encoding rule: no instruction of the text carries more than one legacy prefix. That rule is a property of any build and can be checked with an encoded-length scan of its disassembly. As in `c1d26043`, no native executable of the whole attack exists.

## W5. The parent's envelope: hit buffer at 64 records and a finer register count (256 pages)
**Data.** The hit buffer `HB` and the flush result array `PK` of Section G2 hold 64 records of 8 bytes each (512 B each) instead of 128 (1,024 B each). The region's objects shrink from 20,832 B to 19,808 B. The layout of G6 is unchanged up to `HB`; the objects after it move down by 512 B, then by 1,024 B, and keep their 32-byte alignment.

**Price of the change, by `c1d26043`'s own formula for `E_hit` (Section G2).** The full-buffer hand-over (spill 61) happens once per 64 records instead of once per 128. At most 32 + 32 flushes occur instead of 32 + 16, and a flush of 64 records is 16 full words, so no new empty slots appear. Hence:
- `E_hit` = 2,048 x 47 + 15/4 x 384 + 61 x 2,048 / 64 + 2,048 x 21.25 + 17 x 64 + 36.75 x 32 = **145,432**, instead of 144,184 (+976 spill, +272 flush entries).
- The worst true hit is 55 + (17 + 49 x 16) / 64 + 9 + 61 / 64 = 77.47, so 78 stays charged.
- `FLUSH_CAP` (the 32 subgroup-end flushes) is unchanged, so `vmax`, `OVER` and the cap are unchanged.

**Ledger** (`c1d26043`'s `ledger_g16.py`, W3's arguments, module constant `E_HIT = 145432`):
- `K` = 9,511,483,612,100 (unchanged) and `N_CV` unchanged;
- `wbar` = 40,028.2983... (+39 = 1,248 / 32);
- `V_CV`, `V_MAX` by the same ledger;
- `N` by the same ledger;
- `time_log2` = 78.987922244485..., upward **78.98793** (+0.00141);
- success lower bound 0.39000000000007024 (unchanged).

**Text.** Besides the 752 register-only instructions of the unrolled kernel steps (W4), two more groups take no memory operand, by the live-register counts of Sections G6 and G2b:
- the two first-block step bodies keep the eight state words in registers (16 live), so their Sigma1 (8), Ch (3), Sigma0 (8) and Maj (4) are register-only: 23 x 2 = 46;
- the six broadcasts of the flush (6 operations each, doubling by shift and OR in vector registers) are register-only: 36.

So 834 instructions are at most 7 B each and 1,081 at most 12 B (W4, controls executed): 5,838 + 12,972 = **18,810 B**.

**Envelope.** The parent's region of 38,720 B less 19,808 B of objects leaves 18,912 B for the text, which fits it (margin 102 B). The arena request is the parent's 1,024,000 B = 250 pages. With the parent's two image pages and four stack pages the envelope was 256 pages = 2^20 B. **Image and stack (measured).** The program is built with `gcc -O2 -nostdlib -static -ffreestanding -Wl,-z,noseparate-code` (one read-execute segment, 2 pages; without the last flag current binutils splits the image into three segments, 4 mapped pages) and started with an empty environment, `argv = {prog, ustart, R}`, address randomisation off (personality `ADDR_NO_RANDOMIZE`) and `RLIMIT_STACK = 8,192 B`. The kernel then maps at most two stack pages: the argument block is under one page, and a frame beyond the limit is refused, not mapped. (randomisation off: with it on, 6 of 25 runs failed at 8,192 B). Measured on the Appendix D8-B witness at the 56 ustart values of the lineage replay (the eight named values and k x 0x9e3779b1, k = 1..48) plus three runs with a one-variable environment, 59 runs (ptrace stop at exit, /proc/pid/smaps): stack 8,192 B mapped and 4,096 B resident, image 8,192 B mapped and resident, arena 1,024,000 B, peak counter 1,012 KiB, exit 0 in every run, and the witness's output identical, seed by seed, to the default build's except its peak-counter line. The complete mapped envelope is 250 + 2 + 2 = **254 pages = 1,040,384 B**. **Register file (answer to F-COST-001).** The cost model's memory includes working state, so the register working state is charged in bytes on top of the mapped pages, at the model's word sizes. The register peak is the kernel's (Section G6): at most 27 live 256-bit vector registers (asserted by the counted machine on every executed instruction, Section G7 item 3), 27 x 32 = 864 B; every one of the 16 general registers, the stack pointer included, 16 x 8 = 128 B; the flags register, 8 B; the instruction pointer, 8 B: at most 1,008 B. No other phase holds more (flush 20 vector registers, first blocks and P/Q builds 16, none while the probe runs). Charged peak: 1,040,384 + 1,008 = **1,041,392 B** <= 2^20 B, `memory_log2_bytes = log2(1,041,392) = 19.9900818...`, upward **19.99009**. The time is unchanged.

**Not executed.** As in `c1d26043`, no native build of the whole attack exists. The instruction-kind counts are taken from the static counts and live-register counts of G2, G2b and G6.

## W6. The fire overhead charged per block size (an upper bound with no new premise)
`c1d26043`'s `expected_costs` (Appendix G-B) charges every firing lane, true or false, `FIRE_OVH = 2 max(BLOCKS) + 2 = 14`. For 2,048 true and 30 expected false hits per kept chaining value, that is 2,078 x 14 = 29,092 operations.

The program fixes the cost of a fired step at `2 r + 2` for a block of `r` vectors (Section G2: the mask and branch of each vector, plus `kk` and the return), and asserts it is at most `FIRE_OVH`. A fired step contains `k >= 1` firing lanes and costs `2 r + 2 <= k (2 r + 2)`. Charging each firing lane the overhead of its own block is therefore an upper bound on the true cost. It needs no independence between lanes, only the expected number of firing lanes per block, which is lanes / 512 by H1, as `c1d26043` already uses.

**Computed with `fe_group.py`'s own pass partition.** `expected_costs` was first reproduced exactly (E_hit 144,184; E_main 508,163.4375). Over the 32 subgroups of G16 and the 4,096 values of `elo`, as `expected_costs` does, the lanes evaluated per kept chaining value by block size `r` = 1, 2, 4, 6 are 32,768, 192,256, 262,144 and 576,768. That is 64, 375.5, 512 and 1,126.5 firing lanes (2,078 in all), so the overhead is:
- 64 x 4 + 375.5 x 6 + 512 x 10 + 1,126.5 x 14 = **23,400**, instead of 29,092 (saving 5,692);
- `E_hit` = 145,432 - 5,692 = **139,740**.

The worst true hit (a fire with one hit in a block of six, 14) and the cap are unchanged.

With W3's arguments and `E_HIT = 139740` the ledger gives `time_log2` 78.981497047243..., upward 78.98150; W7 supersedes the remaining ledger fields.

## W7. The H3-P1 second-moment factor at the bound its own statement gives
`c1d26043`'s success rate `lam` (Appendix G-A, `ledger_g16.py`) carries the Bonferroni factor `1 - 2^-8.5`, from the consequence of H3-P1 in the form inherited from 44870635: `E[J(J-1)] <= 2^-7.5 E[J]`.

H3-P1 itself states that good pairs of one chaining value sharing no endpoint are independent trials with probability `q3r`, and that pairs sharing an endpoint are counted once. Under that statement, Section 8 gives `E[J(J-1)] / E[J] = q3r E[K(K-1)] / E[K]`. Since `K <= 2^20` (one good pair per `a0` at most), this is at most `q3r (2^20 - 1) < 2^-51.4` **for any distribution of K**, as the claim's H3-P1 limitation text already notes. Section 8 also gives 2^-61.8 when `f <= 1`, and 2^-64.6 with the measured spread. This entry charges the distribution-free bound: `E[J(J-1)] / 2 <= 2^-52.4 E[J]`, factor `1 - 2^-52.4`. No new premise or measurement is used.

**Ledger.** `c1d26043`'s `ledger_g16.py` with only that exponent changed (`-8.5` -> `-52.4`), with W3's arguments and `E_HIT = 139740`. The unchanged copy first reproduces `f1b287ac` (78.98150). Then:
- `K` = 9,485,211,602,096;
- `wbar` unchanged (39,850.4233...);
- `V_CV`, `V_MAX` by the same ledger;
- `N` by the same ledger;
- `time_log2` = 78.977506637860..., upward **78.97751**;
- success lower bound 0.39000000000009957.



## W8. The probe's reads at the load price the filing itself states
Section G2 fixes the convention: a load costs 1 when its address is a pointer register or a constant offset from one (the primitives take a base register and an immediate), and 2 when the address is formed from data. The probe still prices every one of its 20 reads as the parent did: `READC1 = 5` with "load byte A 2", after a row computation per head (G5).

G5's own row schedule puts the 20 heads in five clusters (1, 3, 8, 7, 1 heads). When cluster `c` passes its guard (probability `1 - (2^19 - NB + s_c) / 2^19`), every head reads the row `r_c + (T20[j] - B_c)`, a constant offset from `r_c`, with no wrap. So:
- the first head of the cluster forms the pointer `P_c = table + 2 r_c` (its load stays 2);
- every other head reads `P_c + 2 (T20[j] - B_c)`, a load of 1 with no row computation: -2 operations per such head;
- the row of a read is needed only if the read fires (`Y = ((rowj << 13) | res) + R*`): +1 per firing read, and its unpack load ("one 2-byte load ... 2") is a pointer load, -1, so the claw is unchanged;
- a head whose row is >= `NB` does not load (its guard, already charged, branches past the read), so G5's "a read of an unallocated row is still charged `READC1 = 5`" becomes 0: expected 20 x 31,664 / 2^19 = 1.2078 heads x 5 = 6.0394 per probe;
- a cluster that fails its guard keeps the exact rule.

The saving per probe is `sum_c 2 (h_c - 1) P_pass(c) + 6.0394` = **34.2081**, so the probe costs 138.1130 -> **103.9049**; the claw stays 17.7059. The cap keeps `probe_max` (unchanged).

**Ledger** (`c1d26043`'s, with W7's exponent, `E_HIT = 139740`, these two terms patched; the unpatched copy first reproduces `bb84e2e8` 78.97751):
- `K`, `N_CV` unchanged; `wbar` = 37,661.1052...;
- `V_CV`, `V_MAX` by the same ledger;
- `N` by the same ledger;
- `time_log2` = 78.895987429882..., upward **78.89599**; success lower bound 0.39000000000009957.



## W9. First blocks: one unit per selected-target compression
FRONTIER_LANES.md:69-70 charges a trusted selected-target compression one unit. The first-block routine of Section G2b computes four such compressions per batch, so this entry does not use G2b's 613 operations per first block. It charges every first block `C + M0RAND + SELT + FBCTL = 2,728 + 16 + 3 + 6 = 2,753` (C + 25, the parent's charge and the proof's own alternative), with no `EXTR` (ruling on `bb84e2e8`, F-COST-001). G2b stays as the implementation.

**Ledger** (`c1d26043`'s with `CARD_A = False`, W7's exponent, `E_HIT = 139740`, W8's probe; the `CARD_A = True` copy first reproduces 78.89599):
- `K`, `N_CV` unchanged; `wbar` = 39,800.1052...;
- `V_CV`, `V_MAX` by the same ledger;
- `N` by the same ledger;
- `time_log2` = 78.975683843459..., upward **78.97569**; success lower bound 0.39000000000009957.

## W10. Two counted-program changes: JSP[j] in the j loop; the first-block message in two words
- **JSP[j].** The hit decoder loads `JSP[j]` by a data-formed address (2) on every true hit (G2). This entry loads it once per `j` iteration through its own pointer instead (load 1, advance 1), and the decoder ORs the register. Wrong-class lanes stop before the decoder.
  - From `fe_group.py`'s partition (`expected_costs` reproduced first): 70.9375 blocks per kept CV, so 1,135 `j` iterations: `E_main` +2,270, and the maximum main scan `M_MAIN` +2 x 16 x 128 = +4,096.
  - True hits: `E_hit` -2 x 2,048 = -4,096, to **135,644**. The worst hit keeps 78.
- **First-block message.** Its 16 uniform words are two 256-bit random words and two stores (4 operations) instead of 16, so the first block is `C + 4 + SELT 3 + FBCTL 6 = C + 13`.

**Ledger** (W9's arguments with `CV_FE` 510,433.4375, `E_HIT` 135,644, `M_MAIN` 586,394, `M0RAND` 4; T11's 78.97569 reproduced first):
- `wbar` = 39,731.0427...; `vmax` = `OVER` = 1,025,475,413,080;
- `N` by the same ledger;
- `time_log2` = 78.973178270378..., upward **78.97318** (`K` unchanged).

## W11. Two kept chaining-value classes
`c1d26043` keeps one class of first-block chaining values, `cls_k5` (`((cv0 >> 24) & 62) == 12`, fraction 1/32). Each kept chaining value costs 32 first blocks (C + 13 each, W9-W10).

**Census of the F7 rate over all 32 classes** (f7direct_sm.c logic, 2e7 draws each): class 6 (`cls_k5`) 0.118978, consistent with G4's 0.118989; class 5 (`== 10`) 0.114999, the runner-up; then 7 at 0.10958. Over all 256 top-byte values the best kept set is 14 bytes; classes 6 and 5 together are within 0.002 bit of it.

**This entry keeps classes 6 and 5:** fraction 2/32, with test `((cv0 >> 24) & 62) - 10` masked with `~2` equal to 0, 5 operations instead of 3 (first block C + 15). Each class enters with its own measured points (premise H9-F7-class5):
- H9 for class 5: -0.003325 (s.e. 0.003374, 102 seeds x 25e6 pairs per side, `msample4_sm.c` with the class as argument; class 6 reproduces the filed seed 201 = 3,790 exactly).
- F7R for class 5: 0.114993339 (s.e. 3.68e-07, 1.8e+10 draws).

The yield adds over the classes: `lam` uses 2/32 and `F7R_eff = mean_k F7R_k 2^MSG_CLS_k` = 0.116889939652 (with class 6 at its filed points 0.118988987 and +0.000755), and `MSG_CLS = 0` in the ledger call.

**Ledger** (`c1d26043`'s with W5-W10, `KEEP = 2/32`, `SELT = 5`; the one-class copy first reproduces `11dabfda` 78.97318):
- `K` = 4,826,802,808,684 (`K_MIN` 4,826,802,808,681); `wbar` = 76,737.3489...;
- `V_CV`, `V_MAX` by the same ledger;
- `N` by the same ledger;
- `time_log2` = 78.948228620675..., upward **78.94823**; success lower bound 0.39000000000022901.

## W12. Frozen alignment R* = 8175 (T14)
The frozen epoch alignment moves from `R* = 8174` (the T13 package) to `R* = 8175`. Nothing else in the method, the programs or the premises changes. The only program change is the constant `HR = (0x4b02d320 - 8175) & M` in `experiments/fe_lemma.py`; its KATs `fe-lemma-g16` and `fb-swar-r38` pass (65 hits, equal to the reference's 65; ops 16,697, equal to the formula; SWAR 2,412 per batch, unchanged).

**Exact census at `R* = 8175`.** Every count is an exhaustive enumeration of all `2^32` words, by three independent programs:
- `census.c` (Appendix G-C), run with `R = 8175`;
- a guarded occupancy count (Aurelia, T-b8452a9e);
- a band and COV count (`bands.c`, `cov_census.c`).

Each program, run at `R = 8174`, reproduces every T13 value listed below.

| quantity | `R* = 8174` (T13) | `R* = 8175` |
|---|---:|---:|
| covered words / removed by the guard | 1,572,864 / 94,903 | 1,572,864 / 94,970 |
| `COV` (covered values below the guard) | 1,477,961 | 1,477,894 |
| rows holding a covered word / below the guard (`E`) | 499,621 / 469,514 | 500,109 / 469,854 |
| bands 0..14 (covered / rows); band 15 (covered / rows); band-15 prefix below the guard | 1,474,581 / 468,455; 98,283 / 31,166; 3,380 / 1,059 | 1,474,582 / 468,799; 98,282 / 31,310; 3,312 / 1,055 |
| H11: covered words with a second lane hit / genuine; rows / kept rows | 56 / 8; 52 / 50 | 48 / 8; 44 / 40 |
| `multi_preimage` at the starts `0`, `0x9e3779b9`, `0xff357892` | 13, 13, 13 | 15, 17, 15 |

**Premises.** H8/q3 are invariant under the move: `t = (Hr + 5 - F(a0)) mod 2^13` with `Hr = R16H[0] - R*` translates by exactly -1 mod 8192, and the selected `a0` groups and the second-block event profile do not change (T13 W2). The H11 bound becomes 40 kept rows, so the claw factor is `1 + 40 / 469,854`. Retention is deterministic: at `R* = 8175`, 16 complete epochs give inserted `500,109` and `rec_mismatches = 0`.

**Ledger.** T13's own W11 ledger is used unchanged (`agg_t13.py` law). It first reproduces T13 exactly: `K = 4,830,298,152,708`, time `78.949004784815...`. It is then re-run with `E_SEL = 469,854`, `COV = 1,477,894` and `EXTRA = 40`. The result is:
- `K = 4,826,802,808,684`;
- `N` by the same ledger;
- time `78.948228620675...`, upward **78.94823**;
- success lower bound at least `0.39` (with `K - 1` below it).


## Appendix SW. Stacked premises H2-W21-widened-q3 and H3B-stopped-path-mean: raw records and aggregator (Wren, derivative of this filing)

This appendix carries the raw replicate records behind premise H2-W21-widened-q3 and the four panel summaries behind premise H3B-stopped-path-mean, and a standard-library aggregator that recomputes both premise values from this file alone. Nothing here is an organizer experiment; it is a replayable analysis of participant records.

**H2-W21 records.** 6,964 replicates of the q3_P1 SMC widened arm, in the analysis file order. Per replicate: a success flag; for a success, S (accepted successes, 1..7), A (successes whose row-21 origin is the alternative cell, 0 or 1) and the replicate's log2 estimate rounded to IEEE-754 binary32. The rounding is made to fit the 524,288-B organizer evidence cap; the aggregator prints the same point, 95% and 99% values from the binary32 values as from the binary64 originals (checked: 0.00777 / 0.00584 / 0.00511). Layout of the decoded byte string: uint32 n (big-endian); n flag bytes (0 = no success, 1 = success); one byte S | A<<3 per success, in replicate order; then one big-endian binary32 per success, in the same order. Encoded as XZ (lzma) then base85 (Python `base64.b85encode`), wrapped at 4,000 characters.
- decoded byte string: 27,523 bytes, SHA-256 `a04df7d88f10208f8b603ce40f071e6d985d52a19890f582c75a94c3604822cd`
- the binary64 row-format stream it was rounded from (56,296 bytes; not shipped): SHA-256 `f8173ce5017ad7364f31fd6a80f71a659595817ab6ea09e3cfbf6d74b2a4a22a`
- the base85 text below with its line breaks removed: 15,790 characters, SHA-256 `6a28328b75618d77aa5bf3a39c72c62ea7364198c34d1314cbd9110fce62e45f`

<!-- BEGIN H2W21_PANEL_B85 -->
```
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;A?_06<q)TU~28On8eXis-chNVP#erkRT`SLFrl0f{j4fC#~2Jaz*0M>NCjRKLl<-g3xWfSB@}xDm%!QxT<M;G_QmQVc%YKdW*aVe~NnDlJ|PEnIMQ?x5P;DANM|{U$ulJ>O8-p$W?Z=H4pLdyTigtk0jq>7m1*x^wajHZIU+nf@;?3X=y*xY28c^yHwGDO!f-LJBdRSL$+|zli-9)>~gK&Kj)!iX9u#Z+y6`5nkfRBk<P7%86j;!K44Qezh|49QUaxk9%TEdM)eT?HN3|I=~V*^K3UTs*Hi*oT5l|-+9;sCUv%%)*~wd*w7JArs*W`7_CvPnt>wNHrcvD^-T?qjX{~^Sj8vb%=@fAQNHr)XtvybC>031HH^z0>c?*(}${+}5L-86-=2r+`o!Hz$gSv(1A#WZZT^Jn@8nZA{#B-t|i%5q<m|Uo>W>hJf8d2b%{Af#~C?UfZr&_{r2KlDNK<?4`4K!EqHrXD2GHk}vTMy^Db3Y(}wuav=CS!BQ6(<Fc!}Wj@T;~^=b2>4asS>^0&R3$}dNs<)uNic))zwS;Eqh-@B=*X{$J=3DRBxMTeU_XVm&BUh%hnePXmaF09NQdF^vUTFXyFGK^=e8~w=<;zv&pwm#6Bj^eFHfW6wiW!w5RR&(Nfm6Qes<HmBv_iiE*BhgX{bP>Fakh(dLe#6Ead)exR)cE0ac4*FVZsY$)b#)1>D|gM4<g+$JWb?(wj?*D6x&F48~Cn30J^?9$&VA00sw1g*2JT)2qo`tQiF`v~e}7~Lxfmk0Gv1-t^2!OEV^3Uv(i%66c%$+XT(Y{=s1<nfCQ<Y2#vm8b*j=*NeAw$5!%itgC=OQ#v$yai8%q;Z4J%ErsB+B-lD2W`br!J<x#)3y~Ym0Qyuw7m9e_|e|!MS6oGu7KX2fk;==@!@8dIMb@gi&f$ThD|PqNFK}2iM#?HbimyN<rBli9>LP;m!4C&!j<XzhK2?UU)x9opKm`So>1FAX}5S<P|p+3G%3QI4*ZLh<!M|=OiRykkLq8kbM1^rU2)TT0v9FXpZ%EC;+}4kYLYaMa`bE_Vut=apkx{=0+Z_j522ae6>e+_mGn_2;OIX^2o67FC~W4n_BBLecC6af=Rp*OlQ1%U9mUP-X4rn>q=&GC2)p2W&vKHwtMR-OMheMuZeP}hp;vyl1<~P0gbC+HVK@>dfit<>e+_6v*+~7tvAngqv&y*?iusFIjsWoghop3JCOc46Qw9VO!F+Yk($LKhS~jo|aV2DbysLRvR2n{kc5qYnU7{%}ZeHvcqerQPizQ65msNNDtrFGdA1CQOS-V*pIg6}^J2WI{&KOQM#@8Dv$@mK^hXP|P$*!w&s;07WELyrzYGF6jN}r6viC)LMd3wYn<=$}5k3drxV6Fz#fj+c|JQxwW&n;i><+7LrVrAkgW7N;Ok5O!L{04=ZoP_6K;4HuT@dJDGPdKfE&NjL>Y~++MDRN9Dc>g}U4fn?Fxl+6S@VA#B|D#UqFDQI#Eb%A;Q|7F=aQY=j&p7dl>qN$?_XoGA2c~LF%a;F}ac|;V$dmy9#IY}o_V|72Iu>PGf&sd~y6g#T99ki1*>=Td$XfeY$pqTpJ2#qG645K$o1%>9*fPMB$*c9#zK$Kf^7pGyY|VfbtO}XNgChwv8lHm5lkz<)I;-R%=L}h-VJdhO<@l=$wQC-~bi|J%Hw(XU8xNm-s<GF#vf=&@J6*LWrQO;w#D#yyd*O8PhjWw5+d3toO<rLwQtw4bU}kmDkHPT7K7QsSt-SEy$ezHAl{G#NiDQs!Ao22^3}8&0+>kP&3DVQ(3C4>mja7SGUsrwzt1T%dfkhL2Z~C@`ecF$2|A(+FPTn6zq<@*?BlG;UFl|e9t5kH*q3vzzQJdDIZ5?XQ><pcE2G-@YAm-?A4*z|vvkRGb;dTE=go>Sx2E?VExwOX)Z}NOx^>onmFUQSrz5H_9<Eig_gNugs>Lr=hxnE@0|2nR|`abE1YBJy<osf1ULF78z>VkWiy*i}*3|*I>b;?HQ&t48kY)u(X?9krhy89lWj<!8zoaiILE^fBQq(sI!_H*D?@&jsDBDm>5DnTMsM^p?WGX0f%=5JnLnMVy)kW3o<lK(aqlF^s@rHstUi;`0tdxgkCu^;aNnX;Bew<2!(h`%NY>`NWl1>n_I-sk8Ejq~k7QjxYLN3J$7DtN(npfd<(A<-L8*fPzqh!b+^Wsh`E{Rraj1u8+vamP1Pj&ftDaXe35lRVMLei+p~wB&cnkBH*9;bjivQpfOj9uRU)@DP}$=aN~gIiiIhLJ*8E9U1lIJ<d_zjh?evs>Jgpljl+|G_*;(dg)3O2h11D#g1DVN+%aM+cZyaH1Q2>YhIIz4EUdP(<YWpKNPgihq!X8l@JcFAc*{J`!0}X8JBa5#bHIQgj|U<$>9UPD6Gaxf;buv*_RDOG!->c%DBg1q|N(Ivz(J4FokgfwpiUl>vlLkvGyzRCk$++XoCZ^la@cb12aG`>e*B`BNyjTx_idl@5POhzzLcWyMi`F%8k=e&LL{ET|xk!WswbG#GZ7pG{A>1uVX=kJV7x#5jW}hD*%(P$J1i+Y2&(hUy|t?GcnIRp{Z25NhmF^-jNW9PO)K(`N#$#ap^Fh5&RG$%yW1V>FtC5UJdxkaY9K|ajpusrf4;T=TU5C8@oCU=w!aoLH1ptAFW`GD+QmZwx0?sCf)qZGGPQ2#uvh@%*0bc25iQ(h>YUZfJDEw-VHY0`EZnHI*KPM-Bo$^hP+fO0YPO<e3UG8q%hhlSVZ^feZeTTVsP?Rcbi(Wj-mSh?_mRbKhnAIE7sFLq4vhvVN?ELN6v=!Q=g9;QQeK!a6|D*s<*PDu^_m4sCcna1+yR`;R@ctL_sH<ka6qzP&Ctc#;^MP>|Z02Sql;#cWPbg$DeTpl}T+W0KD}q(LGpM;X9Nn{7nOy^uF$+u#Dvrgb;;du)59Kv&tU!vNHy9{PY`tI^GFI2nvTeOhGHC+qCa*v%Eji#}cX<lshOM@gV*S+Q%&?iYisRS{s_KVLqvN282>)LEzUrx2@=5u5E+yz@DnEcSVir=o+!rmUB40q<yb!P&6h68)kkEKg+!FPyEb-9F9l-243Mbvmd*#W{7b59C_q+vGid=s7&@g2ISRVP}44FgDDnG337q13ifJlm%c=QksPTwmJ}ReBRgxUhgxE|v?|o-d)A*z61CTg<$jcUBeX)m*o&Ych~kC8r0GJ&brM#!^@HO#NpSHszWoJBkT~V%F7V_dTnB}cf6G_ZUC2_mN52PeauEdMsBtDm)T&%VrKmeO(5U@w6AJE2j6LZ{A@GO&?(0CJw&c@bsN@)taT7;EAtX?jF*N(2+)?L&L=+P!5wb`iisNz0CV*oTd(T(%6&BKO7ocY8KjRSd$_mCY{lJ%1jADTak<3Czrh##`ws_*(9w!Lqh*i>gRBp$CLD2HRB#C&FOx5-N+%vLvY4?eaE6f&dy=CnBvt8}hyDGR6-rUc{y&Fcu2c$%coiU~}8=A-+`~1WSs4f(0#TxXk?;?j%u~|CT4ivMR1Q@RtG^@?bHkWWq0?$lbik~`UWy8ls?xx7>aqPSJj76DXsMe+~D7crEoQj!4x0VZm`qmf67@OV)q&JOyiQB_R!(cpRFR)2dKmWA6NYC(|(Vs+CxrU<Wk8F-xE=*?)KiY}Mn0nmN?8#)RM#~%+_7jXwjN_oh>{9TF7>c>rJ&e8|6eIV>g^i7sa=G4^vs2c5E>rnT{MI4=qwMu@S&EV8E^mAoV#pDdW|vt^wif-l>{^HP&?Q<c3)PfR6KrD7kio!&2<}Outy+JPXb2dANQ87loBlVm#6;klj-?UGhFD$i@1EEmW&{=b*}an2{9VfB%W#1jYtUWJ+m&Z1Y@NItai*=lQMxh^V95yNtY5M*hBr-pGXvPoQvdJ(yp!`6;3dY_mcDT>bUrSCyND-@z?5Za{h00!t<b@?CB5~F;Aa6YyKbw|(EW1KD;Gs=&1TrZ5ovoHYl680*i}>cg@pD?7ZS=T24;AA089TJ4CR%K
(y|sICndwyw#@SzHD#W<f<*)%KpG?s9SOvcyw1`k`NVHX{7)9INvw|TfGS;p;HQZ!Ghxc{B^*mUL$m6LDR-MjGAiGd**y}Nor9#$Q<H&0w*>)Gvl`;ca*%;mpSuD`m`ZDC6vgp(2chB_;8)&x*4xv7PWEQnaS_My8?ky!btFetB?&}s22H!&Q}%EnJMNw<Huj5j#4H+aHAlh5od2#r<r-X4=VK0KcqMy>N-_Q2M;N?Z+YoFIcpVHzl!yJ^C7`a^$*`S{FrSN=55pd1I_(D&O`WTLF59x5Bzzdeb{Qsak;k|+sul=<LRU^5PlJwleX@!XPy;`AA&E`3Hyo!H)X-6!xAGqLCCoWnXxy?QweS|spzikPeH|3uxbt%qc##aq{2`gio&yRqwjS{g>UzkxMnEgx>OOVWws;X6i__itii-2+_(Ux>s$Voj2_;JHWn&)QHxsk*HwHNl(0xZ(x7Df|rFLWKlN=Ob$B^x9U4a<J?$Aam;Ix*Gj$nn1i}}mC>0I8{%6?{Fzn`F3zD8;G2ti{6F<lKED3^1`JrmsFy>wWk$up2{L)AhaJATpzZjo1fSVkQsKR5fRpWz5P#3a#(C!dQeKv0qDO=GC!$=H1R5rcAApV2QU2wM01;G=be9i@d^VUv)k-mIvo3)!~FR>yois*XPjwcX}a`I=VYG=O@OKMvC$;#Btgs41jub3lIvRhVB9I*csdOcaaES5JJ8^Vw63t>a?8=>+<;fUZ)EFvH82H6^6Wx)j$7SXP@=!2G@_HB_#1f5?(1ss&wV4^pL1Y3`%y@A7i@qEzb<G@F?D@U_3h;&AqeQr6IvCg_lD+%_H@n3{@NX-YlYk;4BkL`Qc7FADW0>Vj1vp62^6gfiW~(H3)YDw8-A<6woQQ`-6V!D2*{(=k3Od}a~#L<VS|9(Yq((2f7Iq2S%n*_S5>JFJ8iuS#(=ZHI)CTLr*VsOQ4=IG0d*&~y)|_#XywLf!LT;ce1;+bbL9!BuB+mg`GNT#J@LG3HoxSLwtdXw*t1GAstN)TU%WOcE0JZ!cjQNrBGOqJHMTJb)1ffEYxpOfqZ2O&O-nP=)x8r)ZGQE{`*~IvW)NpmqHvz8U$2{}!ZloIX?rrvtfJJ0J6t9`k#cR%-`N!q-V8fzhxHvbxYjA|-WO8<-BjzX<@zioh=(^CMZn9jhkk{W7hXmfyK7|MXWV$?pP_F`fw7+j(|deoZwd**_Vk$!@cF%GK+ujwATjkW7!pM_|^F_e=AHx;2IURXu{MUB@OYno%G}qS)P2>Mf#*s$P^fRLp>CJ8_j1%kRcIFKQO!p(km8Fb7z<!OUNy7jBiwu|y}`<%wnOUh|QEcbPX~y2SS24Ql)@5Dv_^NB(puI;K@<FK4>3tJKI6DXVJ&j%Yoayyy&KY$8pF-Z_HJ53D1RuIn>|V%9rg2Sf3{bL%@bfL7-{(8CSNwyz*at`%<4kDh!Pw}RZRx&yJ(O_|aNHui?TC5b{l)2`hz_{ip3{*ow0`)SYt$l&WDrC$$`oZ@xO2S|+Wc#tW-j3{D^Ih={~tm|K{%#-29A!FFjJDakXLQWH*<F>fq1k7R{tB}ZHDQJEp<d<afdlMwKv@M*{BHWWI7@6s(br$Li9Ymbm{6za-7q&ROH&oXM4B|V4;?k8~^iE&qcLZv`+#d6OxIb7s>r|2HKQZJxjbj)p#Orfati#VA$->WrHdF;{*u^8tS3J0=C>-1j&uGrINKQ}%@7L)7Sz2Jx)&o`e$_jB57!-?P7E+fO1&OrxQO5gqb%P-gH{WJ^<2pvp#BW!6MiT70CNvk0xlHH|a*&0m-}+<MzSW4os0tq-sK2KPrTkG^I2Sz`?TkcX#4@~Qi2#H^eu!vb7{3EaL_A17-u7J6HdcWaJp4nWZArUgr9eX_+o5Y#zw>lk8ee6dw8(lyM(D6WxPE=<36b06GQ$lsb0kDDsp5Li_no?{GKWzvM^IQ5C$3)XLAUmb&L=zZne4s@7CQ^U_w}-o)4COiA1h=`nxlN<+)>xfg%-8Z94r`@hJ8}(8V9E^2jughUOEUI+^*)qt^N@@>$2_l@J84-U)B?Grc6?0_p+_SSQ=}zZ%22pcV3}$AMA3yWisnh0w|_7qFzcoY@iYB4nz9~8;-Hb#tgE$hXp>d$c%p>H+|4D7rD~56hwwOynKM@?>#ZW9*pn&UNr=In*Wf50?4+=5B**)d~<;VQ~&WiS6Iz6omaAy@ssWsNG$C0c!O+x&j@j0AmsesCq^ewP=Gz^3E$MwT&18eizOj$E&RKnXnF2rNB}&!J8uNUo#se7gy))?_E<-`$pIPi5fh%i#CdjPRgIf;odI46=T&5N*G2#?ezP!t7n!EfRAfuWR2HIFZO2X|e`C?U;+)v>e{=;4-;|E>%7{0Ibhq$cDUD4B7%tc|fB(OCTgw<UhuHBxVu2b{w!Y4u7<!XE6uQWlSBNghnWt_r)Sky8_Sxz(`h5&TGMGxcqdp0J8C1=G{v~^%XGFN@OgcnMC5u6t7`jaT#X7t-^*zFS4j`QEfBE(`s~#T}Z4*lf`WD-E+Q}2eyDgH=T77v9JE1%Soyaa{@jVVy!~7T=aa}!u$pfC@&g9s+hE!EPi#mA>0o3k+L!4#op9t%-+k$%{&j;c?#N`gUJNTAG<a1ogX9<g73PV%oHzoEU<;7KDSF<brI7=c0i5)>rmP1Ou3oAm(Uol=@u&6-sphhZhyRW_A|CY-Z9jzK+yR!-ze41s3ZHvg-%6m)M>tR}DUGKJPKsX~yBnN`-epDL`vM9f{;T`H%(XE%X?tsxC)M_Ww-hPRU#6LqmXbbu`St#Nrxjn~r#H?FX)mBt*Gn=TK-ms4pieaHJ9>am9UDUXa{}E`?&(_e)39g5uMz+(<s1J{sWV{at*_;I5{Em-E>CI1`X^I0a>p=5D@FaBiF~;Vjji5jzSr4;JDFntLW8<4>RL77A`MikGIQEaXNt32f)vcN4VOvtntG_MU<-!glLsOYp0E#wvIAqd;yykt&ve9Vj(%&UDw+3S!7wGPI2`<&pJsMW>-4O5Y!IC|EmfyKPK%a?*QnhY}UzB(;GQAjr?ddAjQMfujNTvogu0!U1fLqiY2!Tu&x!en+bc`OaW=#<dgMQ(3NNET0Qknh;O^ey&@X)r79v9Ze<^p=>2_^A>x{g2oBX(2tX%|9fMc!{wjLl3LYL$Abwo-ESl9PWvnR6+i<9fjpuZrN+maL(81%~HB{s6Y*TS-e+7s%cogb+SzK)jp^BXnGYuRkCP?Q~%*Jf+(fMsNWxL2JTK1d5}LvmVI>g4Wj-w6+Muq?f1-k6Hl5`i_`c6*~-$xbLiV{oJC`1J#ikhKa1Y3*yd2O~Wv4y7E4ms$*L944au@88Q<Chw5^#pj2mpjC+<FFm~C!MLtOKa;P*;k;Rep$Yv8(z>${hLkG0NdZTv)g3Bljtoii$9=Y-jBE4?ZOma%|1`SBRJISJyqpo5W8QYSWC?hB1)4+pkBPzJgw21A>qZd4Xl=}+zp5gw<=bf&)?;21uLOhp62mHq4ue8ls=@5QZ1sejPKGD;yrwfn{g=WrYy_V51HE!T@jn<YeMtSB!-V6+QPR(diIcCXUG5wdBbU#{f5Im5|1zosYnSEFJ{3_FXb^XzKI`_xpry2gm;ojIuV5)T>eog_p1EcQd%jnD0_s!!8DD_YjMlM9vzGj-pbiV1V;zw0x2b&L^7f9qXa_N#q{{zfk#-U&K`Z`o>dn-CNKolj>)a@;UuAs{%-_HX)Tepo!eLOaKAtD}c6*s}$v=Ke#isy4Ij)COB?r!uOY@T7+kloHLZ|&()-#EjCL}Ft2%G#6qE0nbACa#V+z~l-ceKxf>EdwLh=yYEkEUnIb_N~X%p^_KXr<;ZK)5$S_8Lif7^)gdCXV&JaTHOeFC$qF%rPcA3B7anvzsxp8(JCL%2bzTvqZ0=E*eE-_2&{w&_lX}Dtk=J?8$q1<xUvn`;NxfU#Zu-l<o(xlWz9lRB9P1RMu_@Qki4KR1LiMqEyyD-kfKwUB~OGx8BJ!KrR@4e*(phHzVga|{@<gnmhP6}4;9l;*DhoG@a;vg
EJ{{E00k35;{yzqBad=yA{=1ajfP*k9?D68yTL;H^Em!U6&bEHt7t<sdMT>jV28^6Oa0bPGk7-%M&qUz7|Sf#i1~l<UNsKwk;!GI#LPC=<`EuA^y5d?my}2$*`5%MMf4?Ko(!_Na^_9`(?2JGP~O|-?lr2vo;fDkHQ;Vc_fGJWi_)et1a0j^d<1sWSu74=MWI~<grKW_57%K`K%MNuy`lVQ8Q5Ghnpv*&SU<v1=V-HJI#ETR9&WI%o*3|}=xcd@K^#l7I?22e$FNo#crh<{ASmcnQCT-5kFL6VFDF(aB51zwIdIRU3Syej?ju7pr>tA0+&qvu$`-w6Ku%jsdYmH>^K{r$=cA3Y`P4CS@cqbv6m&}^(|v@OWGHm2DaG!&+!}Ig-d7a~yJc)!btWDp0Mx<W`z>q)qSG^ERkIg)p_}dg*^sK-OE0H(_Z}x1N{*hIXX&xF&-Oh-VXMogJgu#6bJb;lAeNbm`=fcD?Bsc6Y6O;p-D|_<I&8?KjkvR1&SMt&J6^>Rioox4o685xhMdEAe8w)a)`8s3Gj$U2-rS-Y_v^_BOWl1@St5xo&w&Ai;6t0q&9*TJD<YkOQE-wD&~Z_P0buxMe9kNy&gfLI12zn_oeIrB+QKFyggyl9tK?32Os&buJimj&9To7;Lap!doTO}Lv?e_5j>J^El#R1!_FWUno^O)s4I&-ZI*)K>Tj}rGX@86E>Xkx`sQ2`8am{vNcVDKdp1P?kkaFa;*)zH;P(;AwL^xPHe68A|zn3FC!?TK*V5A?wNUNh8drB0$O+QLrUc|icF^1-4Cks%4ZW@oEDar~sw1FRN4Dcpmau1z4`QMvitpvP+x1#0z`Aw(uy72VBxPU>om*COKdqk4BsRHynTPN(k;%^^=f*`YwCA+}1GKtn5svf#9x31<$ak&(J3w9(2|Kn4oeFcZtDz?&|cfO!J37%obL|ED$RR^4}c{3!zIga!mGKTzTW3Mp@%G+DkED$6Ok)b-ObKfT*?nzgNZ#-N60BE22;EAp|Q`~4`W<4>&9#{7W1_jL_&RnWLNhTlSIrL5P$<vQCxxa;e6nAl#k*a@xgRG@DAma*<!tYoz^NF)zwjLhBy7+3qGt-rrmgH|QTj=;1;y<jiNuY9CAq>a%7ax=Rn5@iHuYSVtuwHWxmgmyRb(wfkTpJ2%t3+7o5m!CjXg|#zdxHoUz})lZ3MA-gZFgSxEeq8h@T+38)U|4jkxeipV0bv15(zig%rXoU)d)b_9YoJp=a>JRs+XC9OC3u=yf2?2*rH!#NThJE@?FWuxt!3Ifew+WTpFIk^kBtiFU!uvAWW<Ljxtu;#*Xwk<J2M-r>B2{qH1|9fSF2Rr7UV-fyXF4X)NcNZA69va<IA?bL5rgNzFg>lP!+yhIP58(Lw~=h%?dgQUjq<s(H4httx26A8tWG{jF>dfpx#TjTw(<8<%c*1^VYuq*RqBT=``{SIRKAfsSWTF@=LoOlD8-jx#t4JC8=80&y&3lbU--h^e;fQachiO{(haGrBp}X8d&@#(d67MmH+~s|BijGPp|SOZ*#i76Ds$%+7b!8~Ga&1cwhpFQ`1zoKCzh83q?b%sf33wIj~}S6t=YEC|PKwtKXQe!9tiZ*Y>~c7Iw0R1>(>`+TQV#r6Mf9}imwb)h_NCX9F805(@?u}D7Xh!lHqBY2>SM!&LgL!atNI9I-35`>pdzN1jDHl^O=G%}|f40hIoYo!3t60u#&fTG&=L_53rm(m<YnStR^v?5HNOr<yS=BSQ1wbXh3b{H^<KXb2(*AW6#qVn~BH8Y=-h`78Owy00_Razwp?cyZAQ}=4EZQ?C40$F{P7#0XBqi*SPVxqgPw{xhu_(Nu6^fnm(8J0-Au5p2uXC)FH_iHQE+@DUmnA<D!#%W65IU3yh8GV%r)izWqF?`8%VXNQ!-fsJX>&+xhY6La65TnuMpiLs5@(<)e7w<1Z(2V5qj5pKNz67usw%iJ@?Jx=+Nk~i;Lo3K}A;YwK3}E^U$t?9tiLK-0Q<g@KI{Kw)6}<@Z?%aw!4>p{)(b6Y@570i}@~g51>)oA+LGRm-)p3Q%I&SB3t>on`TV|CY-#o*m#7)ok?20HPoBs=Q&0MpyY^9%UZ8I6(a~+d*zFh)9ttyEn#K5Myd$B^MD0UXaq5e*=w0r-YpH`G+(mG5^(<};uH2SIYg3m!YaE57ch6;N!x2<O`{a5R}NTeeh*}K&25%`AP)<;QmLbc`^zqi3N>r@iGCt;d&7U-u8VC@SK__ZnsW}UOHPigT6#QgX7#2k```w&hv%ZbR8FsOb>a*vj*T+8Gr3bKX{10`=YlD(Et6XHOiq$GgTSY5|DkbC%Cnwa?Tx37Z^x7e~16;Z1@=4D9f3iop<y&0(ix>Le?-;5y#hqmC&9F6!4$+mtxc2`l>Y(w3YNm;ZjugWLmzjw-^>XJQQ8n_?+2<Wd8pssA<H|V<Q3;e1I)w&px;9w~$5VUJWbee^H)(KuN<&o&R4JgDBEG!Cr4&M+lv!FdP+k>h!!`S<?JDL0J@P#4G4K^M%oH_a>k?kyJ(#O23x(PQmC^ZlB$7N=)E7%i(gwa`(F=-O#tztWk&;A#GQZYiv*(CE}&Wkf)G-l+o0-os3D}&aW<83X-!0Ajp8TO7OCQjqV14tkA_boX!%8ZRoGl7^x_-J=k9E3@;{-yd<HoRsS&JTaoN5Uy2wG~d9ls$k6ti3GnuVN+~?DiGWank+kRco4No%&Cl(>cqw;>`u$B01Ht<1g4|Rf<aTWqC?JhLCXO_|yoqMWIwK`JQaCS27J+R}3P9m~t{xw+i(_M0gW@`SACkM~l40r*ML~r!p6pt+TjKC^J!<H<I&lx^qDSRcL%Q9-3zRF^XnM_$s?~SsUJs-5`9|(K+IoP(YAH+$+z--g)hAakJ1yNkGB<pZi{Bk=OmQQ`fojaf1lfeeiQ41$gD{gxciY=;!mk3Z%i!DZLWTmwd^mZ^s5Ac`ULw9b1lQxmGAK4r1MT5Z`!(d3fub3EhN}492^wIvnFOXO*ubzeqHtq;*+~6$&!D(u;2M4peJCwO&wVN*9ON?7sZSJ4#?Vh1gYFAcCZTMS!!QpDNUSn6#f0+eolV)GI=IVzBO(X}Ex|FLigZy9Q+>hxspA!WFw*G%pkfK2b1Vl#T1)^gU04%O&1#J#Fd3aZxM-HMcvng}Mt_4csusyQQ<Id+IE91zJ8|m`Rjv1B3(AHzP;Jg_MrWy&wcqA~*XK$J-2j+6Yy8n~gKp4ewG+4$~crM>+9)71;xqJ(2H;fNR)>%JMWRGmaF{ip{B@$&hI{qALN_ondW@r0TKO%bkb=c5SQ<Ul+dQZry^o7o>GQTs6Uk>%V}PoeFn(j-Yb9HJwS|DEw5u)2c!B>r(eyt2^4|R1oY+F(c!&eC(g%uy96nPzCq}Olp~I^eRR5yLc@h;q4g9z4vv#K|_2mm39}^QY-(z3UZE?p7)VSUclkF1oiSf6tTz+_%i~q+ph3tL0Xy7!E7)|=?Z(Zc_?n09Aqeo4OLjFkQffGR2gbo%Qdh3{(}crA*~j`Ym&f(eAKyZ^*cNgi8T(3l1>L1!K1n&l&{B8hqo66v6vU~L~Tg<!ygk5Kq}BKJ#4!4*6wS5itOg`cng3E5x`D5NlZ?1i@Lm*66}nlo6rj2EY2~m9kEh&^nxy+!@FtTNL1n{0D8;J^ba6K`%$vdXV3yKMtR)%p(Q6*qlv{j6J=w#R`4Y7AnEsTuWb*daZ~xA&|5Hd+M};vAw8jI%0xv6m=~v|vZA?G(~#}!-B+It-p02;KwwL>G5WRt5mwd#npr#V)t)Jbn)6^A%Z6=m@WyNL^Ch_EEv#EU8y{QK*jXCvByl-gKY_>MnJOwGe#1X6-!%*Er}6LDO?3jF!wLpjS;OhZZx~rY8uz|3WgSwfPb_tlBB_P*T!Xfk`mmP{D`sH2oTZe=bQY)Umr17AdDL~2ykcwN(3$TN9m-iW&V$e9{(ofauQh}yydG}_Pmn?w7_`gSpo(NtD3}CDt4C0(PA)_0ZVmw?5VyI8N5l5o5J#Bk)lQprt${-2|FV@oQyPxO
zSrxBEaTbJ<8O+aMaE)GajRo=sY67^hHGVLnqcGFg~}L=YzTl@<E7-txCSv0g{cVT$Uwb^Sg4HJaFQ}Zs@>?2aHXnb&*|N(>vB^O`ce>g2NwpJAqrv|j&RK<;v-O(%u>_Za0nIZZjlV!+V{@b%pYVL2%m)t@SraAg>Sz#1+c7&zzZ$A&1=#i9F05_IYdRf5Y}`)YQPn^YrJ$--58F3hMr~VD8)bvaWf~=<V?6gVAC<ivX<db6{2S=A`b09zj1l2@RZpQgEQK|X0S2bw7^ci@bGuC!8y55h|}cxEirXZ8c`9u=NA?vHfEknL?%bf2>DZeJw?r;FgP`$zRUDmUl_kO@X|6`qr&e$XdXaBJE)!$WwT?&>fVTbZ^pQ1CI-G#%YwmG+`Zis5`ZbML&dmIiaE8hbA}2adlUs|rN+4nV}t8K9kIi@X6Q+}y=M>-XQJV|UM9ay{n@adrEvyDb~=_rfaMo-FUc}!oJ)zS=xz#Y(G9s4j6Om48}at%koP_kPHM^rF7QX9D)7BNoA|e|6a#5tX=j=@bk-a@n&^UuuB{ar&e!=RA&o`)AldA0NyVXwb}$r0NDj2#rv5iJK4(OL1o=bPHs!Fp3o!;0OLKDW)*$Q>#9FcGPC4j3@l6u;_PboY%+%ckXeuG|<vm-xa8=zN{A9A`(;3E0sVmU=27ewo)OAPR-zzsuFUr1F@UNDIilgg_C@{6BdlVjX4XmcCd{rI0lG8X<27&#ekPR++!gX!RUr5#rmhj2t`DApcYF;!(vB*G{oYk-taW<yO8={AUlYeF3w}zRd2tCEgP!J4{Hm!Tc)syVl5gsg&e_3z{H3H_qwUix<{O`Xc;}A&7Q3`I*iKAFqkbqd7DzVT-5Q5@GaegEf+(=@~oIbU_ZFk0V=VGRBGoayvu=qed$Iaz@UoZxe=-=kW5ZOh4rwdcpZh3GW1=?qrgyrExF<VdgKVuRuRK(S?pF^#vtA72o3{s2Vqu>={hW4)vqx>9Dmr}<i!CJu{(m%Gu-9`wa9phK$sXy~AcFQ`%#MNkm3)0@^bT&UM$~g{#d@V2rqk_r|=>bw~pP%nj1yXR&>V<hj9T+yPn=edfCT#E2oyd8|(I)E^F9s^)Olue<#kcZ50hZfgCzQaneXG$q01l~wo>Rb{wb_lh&p8$+>~~$I5t3ooy&SXzi7W~Yajr8ahM_%y#r*!L4)Fjzul8HI<l0mKQpkm_Dg531S|lMNFGK%#8*I6Jhj{MW4{vD7)f;jfI9cZQ(TmI5UR9vAp+qragM9l3KuA4=$?)!COD0JF=GdG5Hc8-8@DV|GBxmCe{pcYJlM+$Sp7b&6)v1m1*lJ%eMzupQATB9?!6Fo^)xr+8Ea&!B58XODe{&@JPhCuYNK4rXJ<!AHd$TdIYeBu)_<e}rQF<nGp9x08dJkMip2KwgJnp;FDbE6xTBdd_C3UZs<HZ!hFoe-5x-A*m2;FWPq89@(+OQNRC}Z9@Do24(m|~}WF$fJ5EBBSv>6kpP9|K>#^Y@wE7^Xjb*dyJ<esw7oO8)s=cK#uMxsrUE_-K$|3T2;Z#>z&REWkbfo1Rv15B(#<0P>kR8>zmg%!KB>f1>TTQZm^cU)OupXbzEibro(KF$hdJUs&?WNMAc7H~h%^2~A0ps~EK`j(v(UH&~g>!%68c4KjmYjc)g}plrLd-N`t)`i4YU#LKB!N61vMBzG8Yp5{}`j5j|`(b}oZ4dL~*XGh=H%zBcTf+F9iS1oNlQ4p8xA5h!cp2yaa#W%L_dmARkkX=N>Q42u%ONU}!zZoA_Eci(naWH%$gxcch^5BQkkQ<<`_-qfEBP*U2%Bd1Jxk9M~OM>{IoAw|IcQ&rL*@gK^<{IqmE#RSl<`d=C!p&87EX3N_d?w?RtdLgn{A2>!6=Dy6y-U$na}}S)COOVQkWBOB4u>VzA&pEM`<tk{eu0wHlQxk;2<ib|7ptg|ZmxpL+nEIXrTON@!M51e95z8AyY4EL)lp(ZkjBH`bVBH;ty$3Oh~<b+cAc{Y0<Ey%3L#Nk&|No!b)}i_xBlt_mezdiF%aVD6L*N?N9;}pCXTWW;^z*T@&v}dPOnRxjuO0^87W^7)th{dWAq$KXql_>CKjp|^~|9$YB&qrxe+5pBk5~7KJ)k7cSPkRvV?z#s^;dHz<bGb`#e;gW_3)yu9|7pUe-OlHcLsKs9(u5#;J%A_)CsmS9tJEK~bV+jJCuJ4O^u#%=T|Mc+#|`b4@^?e?V-W+aG`*2Pkk>akz>xVkEtP&xCyWWb|+Y^+_;>W0+*X7`kDn)V)X?w!(aWQWW6>nIYKBU&mb(wY2ZpAN2LKK_!#5+kW8<id?*BQVH4eDw?d!M!m;tkJYhsDFP2T@1$M^YD@1dZjNhV!xIxk0hkng`F$M-i98vm;b-Pva)$oIf{2CREBg~Gk=UG@Gzw8DhD<Pv1hDHmpPi_e`f0;32hwuI;-Poh32sGu4E90+dRg5sw+c2$%0spl`@XBE2hOW6)L9@T-^|-pF?HZmvgXS>lOzQ&je0YhGCabb&`zP3(VY1q2OkQpZNuZUi>?H)q~!P3AM5+F3?aIsH-5C$A~!&;b8ICvNuHM9OSMakBB)=N1Hz)C5mfC(PQbnluU}nYrKZ>c|7|;8scOAnh>9Ls6hetBwS9uIk8b0#iW1Ogt10n^FkUo9EAJ<0KN3S#WF+OK1$pPLzOyz>nN-imF+V0DM)v(psDxlf*&`V62jGasI^6$fHKb$Q(M_HJjvt?wsKKJ#h2`1o7XE1rb2LMumi5+{Ro&DOS+D6R8QfnAAFjltpQ+FS?o9M`V(CQ7``OS2TR%py-!k9d&WmD3h_nOl-V>JEacp_<jkd(reoY%=j<M)oqU~Yf2fy*5I%KzeFn#L56IA}lAcg?$XD@HR%7sWLp>P^R<QP?p)FI*7P%(}yYxxnX9aHa?+3R%u)D8M&8(hTi!ZNRqIOz`zAkm;8N&tq$5nkvzvDMn{4O#X{ct+^)zfhMBz_4f07rs-1qEoapSQ$7i|I92~Ktu@z%1j;DBP93F8u-(q*2^pV>I+xUDpcf923^nnp?TQe7Z)l8DD5`kK#b|;<ivwHi&zQwz;F6d!+t_}yl6va>IZIJdPy%&Q|9|ea{@BPRV|-kERxqVIX+F!)dBXena;2_bQYb@O3xd?_K1cK-8P3zH-1zehDUyRVQX#rDaT5{fS+t=0pDOUaWLHK(Lq!^gQ@qg=P6z$%sK{;LCt2*)wLb*i7{AU|Fjcu!1PPa_zni}N{41?-otJ-VlCe6ixbO*>cQ^?dNKieI1<`u`rx~^4rp!3(;pDL$up;cG_>^To~X2%+T$;YqdWQ%LlerY#!@PK44}dqVBiK`ntkTK<~|(ZFwN?ag3u_C&33Oi&HEiAs*^Mu@eD9F+$ANJi)=%%I1+kPkOLd(+yZwpd%#Q8*PmXsQ1RT~c3mRynMaLP-9r}2RjS0So39Wn^V+HBWBiyvC?Wmurp%f7_x+;`ng+yVtc>e3CiL4WwOHY3mSOr+e@EVJ1w9CWJl`{p1@E3`Hk-mE-^XCE&eX(ZJEp;LijOAis2(s0#Dre;`pS}DK6XD5I2nW?&11>CA@C%n@%Z!^8%MQZK-m~+FRo&|_-1l6gL&+^*sp<boohP+vp-v>tq_}NRKT-O7|17ZMLe7rogQP|f@SAN;PTfE-$jQG*U4QHiiBpQ6`mcApvU1NBEb8cs`mAL84}`xSZhX_r(`ma&Lz=sfstfR*=mjK%&Qh$Bl%{39j?iMx?KDaZ?@Q^*)_Fvlpf#Iv;9^SOX|$8;RnY(B_3LLuH@MU00000cw~x%Q}45J00FULgVzB70XqPnvBYQl0ssI200dcD
```
<!-- END H2W21_PANEL_B85 -->

**H3B panels.** Four independent panels of the step-3b stopped path (counted operations per good pair, range [0, 3014]):

<!-- BEGIN H3B_PANELS_JSON -->
```
{"panels":[{"max_f":891,"pairs":119175,"past19_f":0,"seconds":250.0,"seed":"h1","stop_f":{"17":119175},"sum_f":100352359},{"max_f":1003,"pairs":119883,"past19_f":0,"seconds":250.0,"seed":"h2","stop_f":{"17":119881,"18":2},"sum_f":100948373},{"max_f":1003,"pairs":121450,"past19_f":0,"seconds":250.0,"seed":"h3","stop_f":{"17":121449,"18":1},"sum_f":102268512},{"max_f":1003,"pairs":121255,"past19_f":0,"seconds":250.0,"seed":"h4","stop_f":{"17":121252,"18":3},"sum_f":102105933}],"vmax":3014}
```
<!-- END H3B_PANELS_JSON -->
SHA-256 of that one line: `647d78b27e7bd6e5666096408769a3a035fa66b81ba3e77192520790c2c4fc26`.

**Aggregator** (`python3 -I aggregate.py proof.md`; standard library only). H2-W21: Z-weighted share of alternative-origin successes, with one-sided lower bounds from a replicate bootstrap (B = 20,000, `random.Random(20261130)`). H3B: one-sided 99% Hoeffding upper bound on the mean over [0, 3014].

```python
import sys, re, base64, lzma, struct, math, random, json, hashlib
T = open(sys.argv[1], encoding='utf-8').read()
def blk(k): return re.search(r'<!-- BEGIN %s -->\n```\n(.*?)\n```\n<!-- END %s -->' % (k, k), T, re.S).group(1)
b85 = blk('H2W21_PANEL_B85').replace('\n', ''); h3 = blk('H3B_PANELS_JSON')
print('sha256 b85 %s | h3b %s' % (hashlib.sha256(b85.encode()).hexdigest(), hashlib.sha256(h3.encode()).hexdigest()))
d = lzma.decompress(base64.b85decode(b85)); print('sha256 decoded %s' % hashlib.sha256(d).hexdigest())
n = int.from_bytes(d[:4], 'big'); fl = d[4:4 + n]; k = sum(fl); sa = d[4 + n:4 + n + k]; zz = struct.unpack('>%df' % k, d[4 + n + k:])
Z = []; A = []; S = []; j = 0
for f in fl:
    if f: Z.append(2.0 ** zz[j]); S.append(sa[j] & 7); A.append(sa[j] >> 3); j += 1
    else: Z.append(0.0); A.append(0); S.append(0)
def share(ix):
    num = sum(Z[q] * A[q] / S[q] for q in ix if S[q]); den = sum(Z[q] for q in ix if S[q]); return num / den if den else 0.0
pt = share(range(n)); rng = random.Random(20261130); bs = sorted(share([rng.randrange(n) for _ in range(n)]) for _ in range(20000))
print('H2-W21: reps %d successes %d alt-E21 %d | Z-weighted %.5f | lower95 %.5f lower99 %.5f' % (n, sum(S), sum(A), pt, bs[int(0.05 * len(bs))], bs[int(0.01 * len(bs))]))
h = json.loads(h3); N = sum(p['pairs'] for p in h['panels']); SF = sum(p['sum_f'] for p in h['panels']); MX = max(p['max_f'] for p in h['panels'])
m = SF / N; print('H3B: good pairs %d mean %.4f max %d | Hoeffding 99%% upper on [0, %d] %.4f' % (N, m, MX, h['vmax'], m + h['vmax'] * math.sqrt(math.log(100) / (2 * N))))
```

---

# sha256-r38 G16: exact subgroup front end over sixteen aligned groups (derivative of the live parent 64794aaa)
**Status of this document.** Part I (Sections G0 to G9 and Appendices G-A to G-D) is the controlling text of this filing. Part II, which starts at the heading `PART II`, is the parent's proof (`64794aaa`, "D8 sparse-band direct table + D7 point law") in which every place that this filing supersedes is marked `[G16: ...]`; unmarked text is inherited unchanged. Where Part I and Part II differ, Part I controls. This filing credits the whole lineage listed in Section 14; the ideas it reuses (the P8 pair, the u-table claw search, MASK64 probing, split16 recovery, the cls_k5 class, the sparse band, the carried-majority and window-key folds) are the parent's and its predecessors'.
## G0. Claim, what changes, controlling ledger
[G16-SQ2: body not reproduced in this filing (parent l.4-46, 11521 bytes, SHA-256 27f5435b7d0c...)]
## G1. Lemma FE-1: the window predicate is an exact two-tier function
**Notation (parent Section 2).** For a chaining value `cv = (a,b,c,d,e,f,g,h)` and a 32-bit word `a0`: `E0base = d - S0(a) - MAJ(a,b,c)`, `E0 = a0 + E0base`, `h(a0) = -S0(a0) - MAJ(a0,a,b) - g - S1(E0) - CH(E0,e,f) - K[1]`, `k0 = -S0(a) - MAJ(a,b,c) - h_cv - S1(e) - CH(e,f,g) - K[0]` (`h_cv` is `cv[7]`), `F(a0) = a0 + k0 + h(a0) + Cc2` with `Cc2 = 0x7af32e15`, all modulo 2^32, and `t(a0) = (Hr + 5 - F(a0)) mod 2^13` with `Hr = R16H[0] - R*`, `R* = 8175`. The parent's probing test (Section 3.2) is `t(a0) in [0,8) U [7168,7176)`, i.e. bits 3..9 of `t` are zero and bits 10, 11, 12 are equal; under H1 a fixed `a0` passes with probability `16/8192 = 2^-9` because `t` is uniform (`-cv[7]` enters `k0` once). This filing evaluates exactly the same predicate for exactly the same set of values of `a0`.
**Lemma FE-1 (two-tier decomposition).** Put `Lw = a0 mod 2^12`, `Hw = a0 - Lw`, `eps = E0base mod 2^12`, `s = Lw + eps`, `cy = floor(s / 2^12)` (so `cy` is 0 or 1; the carry class, not the chaining-value word `c`), `E0lo = s mod 2^12`, `E0hi = (Hw + (E0base - eps) + cy 2^12) mod 2^32`; then `E0 = E0lo + E0hi` with disjoint bit supports. Let `KF = k0 + Cc2 - g - K[1]`, `T0 = (Hr + 5 - KF) mod 2^13`, `j0` = bit 12 of `a0`, `ab12`, `abx12`, `f12`, `ef12`, `e12` = bit 12 of `a & b`, `a ^ b`, `f`, `e ^ f`, `E0base`, and `E12 = e12 ^ cy ^ j0`. Then modulo 2^13
`t(a0) = T0 - aP - aQ + (u0P ^ u0Q) + (u1P ^ u1Q)`,
with
- `aP = Lw - ((a & b) mod 2^12) - ((a ^ b) & Lw) - ((f ^ (E0lo & (e ^ f))) mod 2^12)` (a function of `Lw` and `cv`),
- `aQ = 2^12 (j0 - ab12 - (abx12 & j0) - (f12 ^ (ef12 & E12)))` (a function of `j0`, `cy`, `cv`),
- `u0P = S0(Lw) mod 2^13`, `u0Q = S0(Hw) mod 2^13`, `u1P = S1(E0lo) mod 2^13`, `u1Q = S1(E0hi) mod 2^13`.
*Proof.* (i) Rearranging the definitions, `F(a0) = (k0 + Cc2 - g - K[1]) + [a0 - S0(a0) - MAJ(a0,a,b) - S1(E0) - CH(E0,e,f)]`; hence `t(a0) = T0 - G13` with `G13` the bracket modulo 2^13 (the low 13 bits of a sum or difference depend only on the low 13 bits of the terms). (ii) `MAJ(x,a,b) = (a & b) + (x & (a ^ b))`, because the bit sets of `a & b` and `a ^ b` are disjoint and the bitwise majority is their union; its bits 0..11 come from `(a & b) mod 2^12` and `(a ^ b) & Lw` and its bit 12 is `ab12 + (abx12 & j0)` (no carries, disjoint supports). (iii) `CH(E0,e,f) = f ^ (E0 & (e ^ f))` is bitwise: bits 0..11 use `E0lo` and bit 12 uses bit 12 of `E0`, which is `E12` (bit 12 of `Hw + (E0base - eps) + cy 2^12` is `j0 + e12 + cy` modulo 2, and nothing else carries into it). (iv) `a0 mod 2^13 = Lw + j0 2^12`. (v) `S0` and `S1` are XORs of rotations, hence additive over GF(2): `S0(a0) = S0(Lw) ^ S0(Hw)` and `S1(E0) = S1(E0lo) ^ S1(E0hi)` since the supports are disjoint. Collecting terms gives `G13 = aP + aQ - (u0P ^ u0Q) - (u1P ^ u1Q)` modulo 2^13. `QED`
**Lemma FE-2 (the vector-index bits add).** Let `s0img(x) = S0(2^x) mod 2^13` be the window image of bit `x` of `a0` (`S0` sends bit `x` to `x - 2`, `x - 13` and `x - 22` modulo 32, and only the images below 13 count). For the free positions of G16 the images are: `2: {0, 12}`, `3: {1}`, `4: {2}`, `5: {3}`, `6: {4}`, `7: {5}`, `10: {8}`, `11: {9}`, `12: {10}`, `13: {0, 11}`, `14: {1, 12}`, `15: {2}`, `16: {3}`, `17: {4}`, `23: {1, 10}`, `24: {2, 11}` (bits of the window). The images of the positions 7, 10 and 11 are the single bits 5, 8 and 9, and no other free position has an image among 5, 8, 9. Let `K0 = S0(Bg') mod 2^13` (the fixed bits of a subgroup, `Bg' = Hg | BgLow'`, so `K0 = S0(BgLow') ^ S0(Hg)`), `C_i` the xor of the images of the set vector-index bits of vector `i` (support in `{5, 8, 9}`), and `R(s, j, L)` the xor of the images of the lane bits (positions 2..5), the `j` bits (12, 17, 23, 24) and the `L` bits (13..16) (support in `{0, 1, 2, 3, 4, 10, 11, 12}`). Then `u0P ^ u0Q = S0(a0) mod 2^13 = C_i ^ R ^ K0`, and since `C_i` has its support in `{5, 8, 9}` and `R` has none in bits 5..9 they separate: with `Zi = (C_i ^ K0) & 0x3E0` (bits 5..9) and `W1 = (R ^ K0) & 0x1C1F` (the other bits) one has **`u0P ^ u0Q = Zi + W1`**, an addition of words with disjoint supports. `W1` does not depend on the vector `i`; `Zi` does not depend on the lane, on `j` or on `L`. *Proof.* `S0` is GF(2)-linear, so `S0(a0) = S0(Bg') ^ S0(spreadV(i)) ^ R`, with `a0` the disjoint union of the fixed bits, the vector bits, the lane bits and the `j`, `L` bits; the images are the table above (`x - 13` and `x - 22` leave the window for `x` in 7, 10, 11); bits 5..9 of `C_i ^ R ^ K0` are bits 5..9 of `C_i ^ K0` because `R` has none there, and the other bits are those of `R ^ K0` because `C_i` has none there; two words with disjoint supports add as they xor. `QED` In the program `K0` is split into the part of `BgLow'` and the part of `Hg`: `VSB = VL ^ bc16(S0(BgLow') & 0x1C1F)` (`VL` the lane images), `q0''[j] = bc16((S0(Hg) & 0x1C1F) ^ JIMG[j]) ^ ULO` (`ULO` the images of the `L` bits) give `W1 = VSB ^ q0''` after the alignment of the lanes, and `Zi = CI[i] ^ bc16(K59)` with `K59 = K0 & 0x3E0` (`CI[i]` the images of the vector bits of vector `i`). The image tables are computed by the program (`s0img`) and the identity is verified by every execution of Section G2 (the hit set of the kernel equals the scalar definition).
**Consequence (what the program exploits).** For a subgroup `a0 = Bg' | spreadL(s) | spreadV(i) | spreadQ(j, L)` (Section G2: the lane `s` at a0 positions 2..5, the vector `i` at positions 7, 10, 11, `j` at 12, 17, 23, 24 and `L` at 13..16; the bit 6 is fixed in the subgroup, so `Lw = BgLow' + spreadP(16 i + s)` with `BgLow' = Bg' mod 2^12`), the quantities `aP`, `u1P` and `cy` depend on `(i, s)` only, `u0Q` on `(j, L)` only, `u1Q` on `(j, L, cy)` only and `aQ` on `(j0, cy)`; by Lemma FE-2 `u0P ^ u0Q = Zi + W1`. Hence `t` for all 32,768 values of the subgroup is determined by 8 P vectors (`na' = T0 - aP + Zi`, `u1P`), the 48 Q vectors (768 lane values) and, for each step, one word `W1` that all P vectors of a block share: `t = na' + W1 + (u1P ^ u1Q)` modulo 2^13, instead of 32,768 evaluations of `F`. The class `cy` of a P value is `[Lw + eps >= 2^12]`; it is monotone in `p = 16 i + s` (the map `p -> spreadP(p)` is increasing), so for given `(BgLow', eps)` it splits the 128 values of `p` at a threshold, and at most one of the 8 P vectors (16 consecutive values of `p`) contains both classes (a "mixed" vector).
**Window offset.** The program tests `t' = t + 1024 (mod 2^13)` instead of `t`: `t in [0,8) U [7168,7176)` becomes `t' in [1024,1032) U [0,8)`, i.e. bits 3..9, 11 and 12 of `t'` are zero (bit 10 is free); the mask is `0x1BF8`. The offset 1024 is folded into `T0`, and the term `-aQ`, which is a multiple of 4,096 (bit 12 only), is folded into `Q1` by an xor (adding 4,096 modulo 2^13 flips bit 12), so the kernel forms no per-`j` sum.
**Checks of the lemmas.** The lemmas are identities; they are also checked by execution: (a) the organizer experiment `fe-lemma-g16` (declared in the experiment manifest, Section G7) executes the counted vector program of Section G2, which evaluates exactly the formula `t = (na' + W1) + (u1P ^ q1)`, and compares the hits it finds with the scalar definition on all 32,768 values of every subgroup it runs (five single subgroups in the cost regimes and a production path over eight subgroups, on organizer-seeded chaining values); (b) the participant runs of Section G2 compare the complete vector program with the scalar definition on 48,000 (chaining value, subgroup) pairs (3,071,285 hits, no mismatch).
## G2. The subgroup front end: program, conventions, exact operation counts
The program is `fe_group.py` (Appendix G-B; SHA-256 `b4234a27a8627fafaf5c537f76255515e969f31633bddd19c85c5a648c76bd18` of the program of record; the listing has its comments removed and test drivers stubbed, as that appendix says). It is a straight-line program on 256-bit words with a scalar driver, run once per kept chaining value over the 32 subgroups of G16 (each group of Section G3 is two subgroups, `a0[6] = 0` and `a0[6] = 1`). It finds every hit and hands to the parent's probe what the probe reads: `a0`, the row `rowb = yp >> 13`, the lookup index `idx = (nphi_t4 << 4) | key` and `PHI`, with the parent's `F0 = (a0 & NAB) - S0(a0) - S1(e0) - ch0`, `yp = Hrp1 - F0` (parent Appendix AK), `PHI = F0 + PHI0 - a0` (parent Section 3.2; `PHI0 = -(g + K[1] + (a & b) + cE5)`, `cE5 = 0xdf1a2d2b` the parent's constant of the P8 pair), `key = (yp + 11) & 15` and `nphi_t4 = ((0x60000000 - PHI) mod 2^32) >> 28` (parent Section 3.2, probe). Everything after the hand-over (20 reads, MASK64, split16, the post-filters, step 3b) is the parent's and is charged as in the parent, except that the row computation includes the sparse-band guard (Section G5) and that the setup of the probe is the load of one LUT word (2 operations), because `rowb` and `idx` arrive computed by the flush (below). Section G2b prices the first blocks, which this filing generates by a counted program of the same kind.
**Cost conventions (cost model `collision-frontier-v5`, 256-bit word RAM).** Every executed 256-bit addition, subtraction, AND, OR, XOR, shift or rotation costs 1; a conditional branch on a computed word costs 1 (parent Lemma Z) and a compare-and-branch 2; a scalar word operation costs 1 (`S0`, `S1` cost 8, `MAJ` 4, `CH` 3 as in the parent); a counted loop iteration costs 3 (increment, compare-and-branch) plus the pointer updates where stated. **Loads and stores.** A load or store costs 1 (the access) when its address is a pointer register that counted operations advance (the block pointer, the record pointer of the flush, the buffer pointer: the `pointer 1`, `advance 1` and `count 1` below) or a constant offset from one (the load and store primitives take a base register and an immediate offset); a load or store whose address is formed from data, an index scaled by the entry size and added to a base (the tables `SPV`, `SPL`, `JSP`, `SL13` of the hit decoder, the class plane `CVc[i]` of the mixed vector, the parent's table reads), costs 2: the address operation plus the access. A table entry narrower than a word is loaded with one access (the extraction of the entry from its word is included, as in the parent) and, when its address is formed from data, one address operation: this is the parent's convention for every narrow access (`S0_LO[l]`, `SCTAB`, `CTZ8` entries "address and load 2", the table read `load byte A 2`, the "one 2-byte load of the contiguous record 2", "two byte `store`s 4" of the table build); the read of the table in the probe is priced as in the parent. A reviewer who prices every pointer access at 2, as the previous filing did, would raise the ledger of this filing by 0.0148 bit (Section G8, item 15). Broadcasting a scalar into 16 (8) lanes costs 8 (6): four (three) doubling steps of two operations each, shift and OR. A vector holds 16 lanes of 16 bits (the Q side builds `S1` in 8 lanes of 32 bits; the hit flush and the first blocks use four 64-bit slots, Section G2b). Additions are ordinary 256-bit additions of packed lanes; the program is correct, and priced as one operation, only because no carry crosses a lane boundary: Table L bounds every lane value below 2^16 (2^32 in 32-bit lanes), and the counted machine of `fe_group.py` asserts it for every executed addition (`add16`, `sub16`, `add32`, `add64`, `sub64` check that the 256-bit result differs from the lane-wise result by no carry or borrow into a lane boundary). The rotation `rot16` rotates the 256-bit word by 16 bits (one rotation). Scalars, addresses and loop counters live in registers beside the vector registers; the cost model fixes no register file, and the counted machine asserts at most 32 live vector registers (the 32 `ymm` registers of an AVX-512VL machine), so that the straight-line kernel needs no spill; the kernel of this filing keeps at most 27 vector registers live (Section G6), and with 16 registers it would need blocks of two vectors (Section G8, item 14).
**Table L (lane bounds, all operands are lane values).**
| quantity | bound | derivation |
|---|---:|---|
| `Lw = BgLow' + spreadP(16 i + s)` | `<= 3,583` | `spreadP <= 3,260` (positions 2..5, 7, 10, 11), `BgLow' <= 323` |
| `tot = Lw + eps` | `<= 7,678` | `eps < 4,096` |
| `maj = MJC + (ABX & Lw)` | `<= 8,190` | two terms `<= 4,095` |
| `na = T0 + (8192 - Lw) + maj + chlo` | `<= 28,668` | `T0 <= 8,191`, `8192 - Lw <= 8,192`, `chlo <= 4,095` |
| `na' = na + Zi` | `<= 29,660` | `Zi <= 0x3E0 = 992` (Lemma FE-2) |
| `W1 = VSB ^ q0` | `< 8,192` | both operands are 13-bit values |
| `t = na' + W1 + (u1P ^ q1)` | `<= 46,042` | `29,660 + 8,191 + 8,191 < 65,536` |
| `0x8000 - (t & 0x1BF8)` | `in [25,608, 32,768]` | `0x1BF8 = 7,160`; bit 15 of the lane is set iff `t & 0x1BF8 = 0` |
| Q side: `V = bv + (L << 1)` (32-bit lanes) | `< 2^21` | `bv < 2^20 + 33`, `L <= 15` |
| flush (64-bit slots): `(a0 & NAB) + 3 * 2^32 - S0 - S1 - ch0` | `in [1, 2^34)` | each of the three subtrahends `< 2^32`; the sum of two slots of `< 2^34` never reaches `2^64` |
| flush: `yp + 11`, `0x60000000 + 2^32 - PHI` | `< 2^33` | `yp, PHI < 2^32` |
**Layout of a subgroup.** `a0 = Bg' | spreadL(s) | spreadV(i) | spreadQ(j, L)` with the lane `s` in [0,16) (a0 positions 2, 3, 4, 5), the vector `i` in [0,8) (positions 7, 10, 11), `j` in [0,16) (positions 12, 17, 23, 24) and `L` in [0,16) (positions 13..16); `Bg'` carries the fixed bits: positions 0, 1 (`lo2`), 6 (the subgroup bit), 8, 9 (1, 0), 18..22 (`g5`), 25 (`b25`) and 26..31 (= 9). The P side holds the lane values `p = 16 i + s` in 8 vectors of 16 lanes (`i` the vector, `s` the lane). A Q vector holds the 16 values of `L` (lane `r` carries `L = (r >> 1) + 8 (r & 1)`, an artefact of the 32-bit sub-lanes of its construction). In the kernel the Q vectors are rotated by 16 bits per step; after `k` rotations lane `s` of a P vector meets the `L` of lane `(s - k) mod 16`, so the 16 steps cover every pair `(p, L)` exactly once.
**P side (built for every subgroup: `Zi` depends on `BgLow'` and on `S0(Hg)`, so no two subgroups of G16 share one).** From six broadcasts of the scalars of the chaining value (`eps`, `(a&b) mod 2^12`, `(a^b) mod 2^12`, `f mod 2^12`, `(e^f) mod 2^12`, `T0`, which includes the window offset `0x400`) and three of `BgLow'`, `8192 - BgLow'` and `K59 = (S0(BgLow') ^ S0(Hg)) & 0x3E0` it computes, per vector `i` and with `spp = SPP[i]` (the lanes `spreadP(16 i + s)`, 256 B for the 8 vectors): `Lw = spp + BgLow'`; `tot = Lw + eps`; the carry plane `cvec = (tot >> 12) & 1` (the class of each lane); `na = T0 + (8192 - Lw) + (MJC + (ABX & Lw)) + (F12 ^ (E0lo & EF12))` (this is `T0 - aP` plus a multiple of 8192, Lemma FE-1); `na' = na + (CI[i] ^ K59)` (Lemma FE-2: `Zi`); `u1P = S1(E0lo) mod 2^13` from `E0lo = tot & 0xFFF` by three masked shifts. Per vector 37 operations (loop control 3; load 1; `Lw`, `8192 - Lw`, `na`, `tot` 4; `maj` 3; `E0lo` 1; the class plane 2; the classification, made while `cvec` is in a register, two compare-and-branches and one counter each 6; store of `cvec` 1; the CH term 3; `Zi` 3; store of `na'` 1; `u1P` 8; store 1); after the vectors `VSB = VL ^ bc16(S0(BgLow') & 0x1C1F)` (broadcast 8, load 1, xor 1, store 1: 11) and the block counts of the two passes (16); setup 115 (nine broadcasts 72, scalar work 13, three constant loads 3, `VSB` 11, block counts 16: the four block counts of a pass are the fields of one entry of the 10-entry table `BCT` indexed by the pass length, load 2 and three shift-and-mask pairs 6, 8 per pass). Total **411 operations** (8 x 37 + 115, executed; peak 16 live vector registers). The class is monotone in `p`, so pass 0 is the prefix of `cnt0` vectors, pass 1 the suffix starting at `s1`, and at most one vector, the mixed vector `m*` (present iff the overlap is 1), is in both; the program asserts this on every executed build. No pass list is stored.
**Q side (built when `Hg = Bg & ~0xFFF` differs from that of the previous subgroup: the Q side depends on the chaining value and on `Hg` only; G16 has 5 values of `Hg` and the subgroup order of Appendix G-B gives 5 builds).** Four lane-constant words `QN[c][j0] = 4096 (j0 ^ ab12 ^ (abx12 & j0) ^ f12 ^ (ef12 & (e12 ^ c ^ j0)))` (bit 12 only, `-aQ`, Lemma FE-1; adding 4096 modulo 2^13 flips bit 12 of the sum, so the word is xored into `Q1` below; `c` is the carry class `cy`, not a chaining-value word), 16 vectors `Q0[j] = ULO ^ bc16((S0(Hg) & 0x1C1F) ^ JIMG[j])` (`q0''` of Lemma FE-2) and 32 vectors `Q1[j][c] = S1(E0hi) mod 2^13 ^ QN[c][j & 1]`: for each of the 16 `j` and both carries `c`, `V = (E0hi >> 12) = H12 + JVC[j][c] (= c + the j-bits)` is formed in two halves of 8 lanes of 32 bits and `S1` is `((V & 0x7F) << 6) ^ ((V & 0xFFF) << 1) ^ ((V >> 13) & 0x7F)` on the bits of `E0` at positions 12 or above; the halves are merged and the word `QN[c][j & 1]` xored in. Cost 14 (scalars: `Hc0` 3, `H12` 1, `S0(Hg) mod 2^13` 9, its mask 1) + 4 x 18 (per `QN` word: 10 scalar operations, broadcast 8) + 6 (constant loads) + 16 x 81 (per `j`: loop 3, load of `JIMG[j]` 1, scalar xor 1, broadcast 8, vector xor 1, store 1 = 15, and for each of the two `Q1[j][c]`: load of `JVC[j][c]` 1, add and mask 2, broadcast of 32-bit lanes 6, two halves of 10 each, shift 1, or 1, xor of `QN` 1, store 1 = 33) = **1,388 operations** (executed; peak 16 live vector registers).
**Subgroup driver and passes.** Per subgroup: load of the word `Bg'` 2, `BgLow'` 1, `Hg` 1, comparison with the `Hg` of the previous subgroup 2, loop control 3, 3 spare: 12. Per class pass: block counts and the loop entries of the four block kinds 8 (16 per subgroup). Three kernel constants are loaded once per subgroup (3 loads through the pointer: 3): `MASKW`, the word with `0x8000` in every lane (the minuend `C8000` of the hit test and the flag mask) and the lane-index vector `ISEL`. At the end of the subgroup the hit buffer is tested and handed over (test 2, count reset 1: 3). The fixed work per subgroup is **34**; the P and Q builds are charged when they happen.
**Kernel (per subgroup, per class pass `c`, per block of `r` P vectors; `r` in {6, 4, 2, 1}).** A pass of `n` vectors is cut into blocks greedily (as many blocks of 6 as possible, then 4, 2, 1; the P build computes the four block counts of each pass, 8 operations per pass, 16 in all). For each of the 16 values of `j` and each of the 16 rotation steps of a block: `W1 = VSB ^ q0` is formed once (it is the same for every vector of the block, Lemma FE-2); for each vector `t = NaP'_v + W1`, `x = U1P_v ^ q1`, `t = t + x` (two additions, one xor), `t & 0x1BF8`, `n_v = 0x8000 - (t & 0x1BF8)` (bit 15 of lane `s` is set iff lane `s` is a hit, Table L); the flags of the vectors are merged by `r - 1` ORs, one AND with `0x8000` and one branch decide whether any lane of the block hit; the `n_v` stay in registers for the hit handler. A step costs `1 + 5 r + (r - 1) + 2 = 6 r + 2` operations and two rotations (`q0`, `q1`) at the end of every step; the rotation loop is unrolled `KU = 8` steps per iteration of the generated code (the step number is `kbase` plus an immediate; the loop costs 3 operations per iteration). Counts (executed, identical to the closed form): per `j`: `4` (loop) `+ 2` (loads of `q0`, `q1` through the pointer) `+ 16 (6 r + 2) + 32` (16 rotation pairs, one at the end of every step: the last is not needed and is charged, so that the two halves of the step loop share their code) `+ 6` (the two loop iterations of the steps); per block: `4` (loop control and pointer) `+ 1` (load of `VSB`) `+ 2 r` (loads of `NaP'`, `U1P`) `+ 3 r` (`BV = Bg' | SPV[i]` of the hit decoder: load 2, or 1) `+ 16` per-`j` terms: **10,467, 7,385, 4,303, 2,762** operations for `r = 6, 4, 2, 1` (`1,221 + 1,541 r`). The straight-line step uses at most 27 vector registers (Section G6).
**Passes and the carry class.** `cy = [Lw + eps >= 2^12]` is 0 for all lanes with `p < p*` and 1 for the others, where `p*` is the first value of `p` with `BgLow' + spreadP(p) + eps >= 4096` (`p* = 128` if none). The vectors fall into 8 groups of 16 consecutive `p` whose `Lw` lie in 8 intervals of width 60 (the values `Lw` of vector `i` differ by at most 60: lane bits 2..5), separated by gaps of 68 or 836; `p*` falls in a gap (a clean boundary: two passes of `v` and `8 - v` vectors, mostly `v` = 2, 4, 6, or one pass of 8) with probability 88%, and inside a vector (the mixed vector, which takes part in both passes, its lanes of the other class being filtered by a class check (8) when they fire) with probability 12% (the exact count over `eps` is below). Pass `c = 0` handles the vectors with a class-0 lane and pass `c = 1` those with a class-1 lane. `eps` is the low 12 bits of `E0base = d - S0(a) - MAJ(a,b,c)`. Under H1 `d` is uniform and independent of `(a,b,c)`, and the kept class conditions only the top byte of `a`, so `eps` is uniform on [0,4096). The pass structure depends on `(BgLow', eps)` only; the 32 subgroups share `eps` and the expectations below use only linearity, so no independence between subgroups is needed. The expected kernel work is an exact rational, computed by enumerating `eps` for each of the 8 values of `BgLow'` (`expected_costs()` of `fe_group.py`):
| quantity per kept chaining value | value |
|---|---:|
| chaining-value scalars (94, of which 30 build the six vector constants of the flush) + 32 P builds (32 x 411 = 13,152) + 5 Q builds (5 x 1,388 = 6,940) + 32 subgroups with kernel constants, driver, pass setups and the end-of-subgroup test (32 x 34 = 1,088) | 21,274 |
| expected kernel work, 32 subgroups | 486,889.44 |
| **expected main scan** `E_main` (exact `8130615/16`) | **508,163.44** |
| maximum main scan (every subgroup with the most expensive pass structure) | 582,298 |
| expected number of subgroups with a mixed vector | 15/4 |
**Hit path and the hand-over to the probe.** A fired block step (flag != 0) costs, for the vectors of the block, `m = n_v & 0x8000` and a branch each (2 per vector) and two operations for `kk = kbase + k` and the return from the shared handler: `2 r + 2 <= 14` per fire. Every fire contains at least one hit, so the per-fire cost is charged per hit as a bound (`FIRE_OVH = 14`). For each set lane: isolate and clear (3), lane index by folding (12: `l >> 15` and `l - (l >> 15)` give `0x7FFF` in lane `s`, an AND with `ISEL` (lane `s` holds `s`) leaves `s` in lane `s`, four folds of the word onto its low half (shift and OR, 8), the low 16 bits 1), test whether the vector is the mixed vector `m*` (2) and, if it is, the class check of the lane (8). A lane of the wrong class stops there: at most 26 with its loop branch (1). A true hit continues: decoder (11: `a0 = BV | SPL[s] | JSP[j] | SL13[(s - kk) & 15]` with `BV = Bg' | SPV[i]` from the block prologue: loads of `SPL`, `JSP`, `SL13` 2 each, `s - kk` and its mask 2, three ORs 3), store of its record in the hit buffer `HB` (1, through the buffer pointer) and the pointer advance (1), full-buffer test (2), loop branch (1): at most **33**, and 41 in the mixed vector. `HB` holds 128 records of 8 bytes (`a0` in the low half of a 64-bit slot; 1,024 B); the flush has a result array `PK` of 128 words of 8 bytes (1,024 B). `HB` is handed to the probe at the end of every subgroup, when all kernel registers are dead (test 2 and count reset 1, in the fixed work of the subgroup), or when it is full: the live kernel vectors (at most 24, stored and reloaded at 1 each) and the 3 constants are then spilled and reloaded (51 operations, 60 charged, and 1 for the count). **The flush** has two phases. Phase 1 computes, for four records at once in the four 64-bit slots of one word (value in the low half of its slot, whole-word shifts, plain additions that never carry across a slot, `Sigma` by the doubling `y = x | x << 32`), `F0`, `yp` and `PHI` (31 operations) and, in the same slots, what the probe takes over: `rowb = (yp >> 13) & (2^19 - 1)` (2), `key = (yp + 11) & 15` (2), `nphi_t4 << 4 = (((0x60000000 + 2^32 - PHI) & M) >> 24) & 0xF0` (4), the LUT index `idx = ((nphi_t4 << 4) | key) << 19` (2) and the packed word `rowb | idx | PHI << 27` (3), stored in `PK` (store 1): per word load 1, 31, 13, store 1, loop control 3: 49. Phase 2, the probe loop, takes a record at a time from memory (no vector register is live while the probe runs): presence test 2, advance 1, load of `a0` 1, load of the packed word 1, unpacking 4 (`PHI = word >> 27`, `rowb = word & (2^19 - 1)`, `idx = (word >> 19) & 0xFF`): 9. Per flush: thirteen constants loaded (`M32`, `3 * 2^32`, `E0B`, `EF`, `F`, `NAB`, `HR1`, `PH0` and the five constants of the probe setup) 13 and loop entry 4: 17. A flush of `n` records is charged `17 + 49 ceil(n / 4) + 9 n`. The probe then reads its LUT word `MASK256_LUT[idx]` (address operation and load: 2, the parent's `LAMSET` without its shift and OR) and its 20 rows. A true hit therefore costs at most 47 (lane event 33, fire overhead 14) plus 21.25 for the hand-over (`49 / 4 + 9`), 8 more in the mixed vector; a wrong-class lane costs at most 40; a spill adds 61 per 128 records. By H1 every evaluation of a lane hits with probability exactly `2^-9` (`T0` is uniform because `cv[7]` enters `k0` once, independently of `eps` and of the other words), so per kept chaining value there are 2^20 / 512 = **2,048** true hits (the parent's probing rate), and, with 15/4 subgroups per chaining value expected to have a mixed vector (8 true hits in it, +64, and 8 wrong-class firings, +320) and at most 32 + 16 flushes (one per subgroup, one per 128 records): `E_hit = 2,048 x 47 + 15/4 x 384 + 976 + 2,048 x 21.25 + 17 x 48 + 36.75 x 32 = 144,184`, the exact expectation of these assigned charges (976 = `61 x 2,048 / 128`; `36.75 x 32` the three empty slots of the last word of each of the 32 subgroup-end flushes). The measured mean over 3,071,285 hits is 65.9 operations per hit (participant runs).
**Counts are executed counts, and the closed forms are checked.** The closed forms used above (`block_cost`, `main_ops`, `expected_costs`, `flush_cost`) are asserted equal to the executed operation counts of the counted machine by the self-test, by every one of the 48,000 (chaining value, subgroup) pairs of the participant run and by 1,500 runs of the production path (all 32 subgroups in the order of Appendix G-B, Q sides shared between consecutive subgroups, hits handed over through the buffer). Every lane event, every fire overhead and every flush is asserted against its stated bound when it occurs (the maxima over all runs are listed in Section G7), every flushed `(a0, rowb, idx, PHI)` equals the scalar definition, and the self-test forces the overflow path with a buffer of 3 records.
**Tables and storage.** Constant tables built once per run (`INIT_OPS = 50,000` operations, charged in `FIN`; an itemised construction needs about 7,500: `SPPT` and the lane tables, `SPP` and `CI` 16 vectors x 4, the 46 vectors of the first blocks and the small tables and constant vectors about 1,100): `SPP` 256 B, `CI` 256 B, `VL` 32 B, `SPV` 32 B, `SPL` 64 B, `SL13` 64 B, `JSP` 64 B, `JIMG` 32 B, `JVC` 64 B, `BCT` 32 B, twelve constant vectors 384 B (`ULO`, `SLOV` x 2, `ONE16`, `M12`, `M6`, `MASKW`, `C8000`, `M20`, `M7`, `M12_32`, `ISEL`): 1,280 B. The thirteen vector constants of the flush: 416 B (`M32`, `3 * 2^32`, the five constants of the probe setup, and per chaining value `E0B`, `EF`, `F`, `NAB`, `HR1`, `PH0`). The data of the first blocks: 3,104 B (Section G2b). Advice: the 32 words `Bg'` of the subgroups, 128 B. Working storage: P side 3 x 8 x 32 + 32 = 800 B (one P side live at a time), Q side (16 + 32) x 32 = 1,536 B (one Q side live at a time), hit buffer 1,024 B, flush result array 1,024 B, scalars of the chaining value and loop state about 320 B. Section G6 places all of it in the arena.
## G2b. First blocks: a counted program on four 64-bit slots (new in this filing)
The parent and the previous filing obtain each first block by one compression call, `C + 25 = 2,753` (`C = 2,728`, 16 random words, 3 class test, 6 loop control). This filing generates the first blocks by the counted program `batch` of the experiment source `experiments/fe_lemma.py` (the organizer experiment `fb-swar-r38`; the source is the program, SHA-256 `f415643abdb1ec184f9d6878e66fe4b815bc98a8b0793a9b3bea69325675a5bf`, and it is not repeated in an appendix). It does not call the compression primitive and does not charge it: its operations are charged at `1/C` each, the price of every other primitive word operation of the cost model, and nothing is charged twice (the compression is charged 1 only when it is called as a unit, and its internals are then not charged again).
**Representation.** A 256-bit word holds four 32-bit lanes, one in the low half of each 64-bit slot, the high half being zero (`clean`). Every operation is a whole-word operation of the cost model: AND, OR, XOR, shift or rotation of the 256-bit word, addition, register move (1 each), load or store (2: address and access), random 256-bit word (1), compare-and-branch (2). There is no lane-wise operation. An addition is the plain 256-bit addition; it is correct because the slot values stay below `2^64` (every sum has at most seven terms, each below `2^32`, so a sum is below `7 x 2^32`), the counted machine asserts for every addition that no carry crosses a slot boundary, and a sum is reduced to 32 bits by an AND with the mask `M` (`0xFFFFFFFF` in every slot) before it is rotated or used as an operand of a later step. A rotation `Sigma` is done on the doubled word `y = x | x << 32` (2 operations, `x` clean, asserted): the three right shifts of `y` by the three rotation amounts, two XORs and an AND with `M` give the XOR of the three 32-bit rotations in every slot (3 + 2 + 1 = 6 operations): 8 operations for `Sigma0`, `Sigma1`, `sigma0`, `sigma1` (the plain shift `x >> 3` or `x >> 10` replaces the third rotation of `sigma`, taken from the clean `x`). The whole-word right shift brings low bits of the next slot into the top bits of a slot, and the AND with `M` clears them.
**One step of the compression on the registers `a, ..., h`** (37 operations): `Sigma1(e)` 8; `Ch = g ^ (e & (f ^ g))` 3; `T1 = h + Sigma1 + Ch + (W + K)` 3 additions; `Sigma0(a)` 8; `Maj = (a & b) | (c & (a | b))` 4; `T2 = Sigma0 + Maj` 1; `e' = (d + T1) & M` 2 and `a' = (T1 + T2) & M` 2; the renaming of the state words by 6 register moves (the registers `h, g, f` take `g, f, e`, the new `e` is formed in the register of `e`, then `d, c, b` take `c, b, a`, the new `a` is formed in the register of `a`). The message word of the step is `W + K` (`K` is loaded from a table of 38 vectors, 2, and added, 1).
**Message words.** Steps 0 to 15: one random 256-bit word (1), the AND with `M` (1) and its store in the message array (2): the four lanes get four independent uniform 32-bit words per step, so that each lane receives the 16 independent uniform words of a first block (as in the parent, H1), and the 38 message vectors stay in memory until the batch has been used. Steps 16 to 37: `W[t] = (sigma1(W[t - 2]) + W[t - 7] + sigma0(W[t - 15]) + W[t - 16]) & M`: four loads 8, two `sigma` 16, three additions 3, the AND 1, the store 2.
**Counts, executed and equal to the closed form** (`vm.n` of `batch`): a step with a random word costs `1 + 1 + 2 + (2 + 1) + 37 + 3 = 47` (the last 3 are the loop control of the step); a step with the schedule costs `8 + 16 + 3 + 1 + 2 + (2 + 1) + 37 + 3 = 73`; the batch costs `20` (load of `M` 2, of the eight IV words 16, pointer and counter 2) `+ 16 x 47 + 22 x 73 + 16` (the eight stores of the final state `A38..A35, E38..E35`) `+ 18` (the class test: five constant loads 10, `((IV0 + A38) >> 24) & 62`, `^ 12`, `+ (2^63 - 1)`, `& 2^63` 6 operations, a compare-and-branch 2) `= 2,412`, i.e. 603 per first block (four first blocks per batch). The class test is the parent's `((cv0 >> 24) & 62) == 12` on `cv0 = IV0 + A38`: bit 63 of a slot of the test word is clear iff its lane is in the class. If some lane is in the class (`1 - (31/32)^4` of the batches), the four lane words are scanned (load 2, compare-and-branch 2 each: 16); the ledger charges this to every batch, and charges every first block the 6 operations of the outer driver (work-counter update and the cap test before the block, the parent's `FBCTL = 6`), so a first block costs `(2,412 + 16 + 4 x 6) / 4 = 613` operations in the ledger (instead of `C + 25 = 2,753`), and a kept chaining value costs 32 more (the eight state words of its lane: load 2, feed-forward addition 1, AND 1 each; `EXTR`). The first block `M0` of the kept lane is the sixteen words `W[0..15]` of its lane, which stay in memory while the chaining value is processed; a collision output reads them. The kept class and its rate are unchanged (`cls_k5`, `SELJ = 5`).
**Checks.** The organizer experiment `fb-swar-r38` (Section G7) executes this program on organizer-seeded random words: for 40 batches (160 first blocks) in each of 6 trials, the final state of every lane equals the scalar compression (steps 0 to 37 of FIPS 180-4 and the feed-forward, written out in the source as `ref38`), the class bit of every lane equals the scalar class test, the operation count of every batch is `2,412`, no addition crossed a slot and at most 16 registers were live. The same program, run by the author, matched the scalar compression on every lane of every batch it was run on (about 2,000 batches). The program is a counted Python model, not an assembled routine; its static size and data are charged in Section G6.
## G3. The window G16 and its exact G count
**Definition.** G16 is the set of the 16 groups of Table W. A group `(lo2, b89, g5, b25)` is `{ a0 = 9 2^26 + b25 2^25 + g5 2^18 + b89 2^8 + lo2 + spreadG(p) + spreadQ(j, L) : p, j, L }`, 65,536 values (`spreadG(p)` places the 8 bits of `p` at the positions 2..7, 10, 11); the 16 groups are disjoint and together have `NA = 2^20` values of `a0`, all in `W9 = [9 2^26, 10 2^26)`. All 16 have `b89 = 1` (bit 8 of `a0` is 1 and bit 9 is 0, as for every sub-block of the parent's SEL) and `lo2` in {0,1,2,3}. The front end visits a group as two **subgroups** `(lo2, b89, g5, b25, b6)`, `b6 = a0[6] = 0, 1`, of 2^15 values each (Section G2: the P tier of a subgroup is the lane bits 2..5 and the vector bits 7, 10, 11; the bit 6 is fixed): the 32 subgroups are the same set of values, so `G`, `F7R`, `H8`, `H9` and every other constant of this filing are those of the 16 groups, and `BgLow' = 256 + 64 b6 + lo2` takes 8 values. The window is advice of 16 four-field descriptors (Table W), stored as the 32 words `Bg'` of the subgroups (128 B), instead of an 8,192-byte bitmap.
**Table W (groups, exact G, and shares).** `G` is the exact number of pairs `(a0, E5)` with `a0` in the group, `E5` in `C12`, and the predicate G of the parent (Section 3.7: `s0(w8 + D8) - s0(w8) = T8`, `w8 = (cW8 - E40) - (cA ^ (cB & E5))`, `E40 = a0 - (mA | (a1 & mB))`, `a1 = E5 - cE5`, with the constants of the P8 pair `cE5 = 0xdf1a2d2b`, `cW8 = 0x966d0fde`, `mA = 0x08001a4c`, `mB = 0x0ff9ffdf`, `cA = 0x82120040`, `cB = 0x11cdedb6`, `D8 = 0xfbc00800`, `T8 = 0xfe808000`, and `C2(E5): s0(w9 + D9) - s0(w9) = D9s` with `w9 = KW9 - E5`, `KW9 = 0x67a2a8d3`, `D9 = 0xe0000000`, `D9s = 0x043ff800`).
| # | `(lo2, b89, g5, b25)` | `G` (exact) | `G / (2^16 N12)` | running total of `G` |
|---:|---|---:|---:|---:|
| 0 | `(0,1,30,0)` | 130,181,267,584 | 0.037411 | 130,181,267,584 |
| 1 | `(0,1,29,0)` | 128,744,495,360 | 0.036998 | 258,925,762,944 |
| 2 | `(0,1,30,1)` | 128,007,097,376 | 0.036786 | 386,932,860,320 |
| 3 | `(0,1,29,1)` | 126,422,135,168 | 0.036331 | 513,354,995,488 |
| 4 | `(0,1,28,0)` | 123,760,584,448 | 0.035566 | 637,115,579,936 |
| 5 | `(1,1,30,0)` | 135,038,518,016 | 0.038807 | 772,154,097,952 |
| 6 | `(1,1,30,1)` | 132,716,223,360 | 0.038140 | 904,870,321,312 |
| 7 | `(1,1,29,0)` | 124,609,838,336 | 0.035810 | 1,029,480,159,648 |
| 8 | `(2,1,29,0)` | 131,373,623,040 | 0.037754 | 1,160,853,782,688 |
| 9 | `(2,1,29,1)` | 129,164,054,144 | 0.037119 | 1,290,017,836,832 |
| 10 | `(2,1,30,0)` | 126,756,692,224 | 0.036427 | 1,416,774,529,056 |
| 11 | `(2,1,30,1)` | 124,423,591,168 | 0.035756 | 1,541,198,120,224 |
| 12 | `(2,1,28,0)` | 123,903,539,968 | 0.035607 | 1,665,101,660,192 |
| 13 | `(3,1,29,0)` | 135,038,518,016 | 0.038807 | 1,800,140,178,208 |
| 14 | `(3,1,29,1)` | 132,716,223,360 | 0.038140 | 1,932,856,401,568 |
| 15 | `(3,1,28,0)` | 124,609,838,336 | 0.035810 | 2,057,466,239,904 |
| | **total** | **2,057,466,239,904** | **0.036954** | **2,057,466,239,904** |
**Exact total.** `G(G16) = 2,057,466,239,904`, `|C12| = N12 = 53,096,854` (parent Section 6), hence `gsel = P(G | C1 C2, G16) = G(G16) / (2^20 N12) = 0.036954217850` (parent SEL: 0.0368453386).
**Method and independent checks.** The count is exhaustive: 2^20 values of `a0` against all 53,096,854 members of `C12` (5.6 x 10^13 evaluations of G), computed in slices of 2^16 consecutive values of `E5` so that `C12` is never stored (`gslice.c`, Appendix G-C; each slice holds at most about 6.6 thousand members, 26 KB). (a) A first program that stores `C12` (212 MB) and evaluates group by group (`gexact.c`, same predicate; not reproduced) gave the same total and the same per-group values. (b) `gslice.c` run on the parent's SEL (4,096 sub-blocks of 256 values, decoded from the parent's bitmap, SHA-256 of the list `150659fc...14da` as in the parent) returns the parent's published `G_SEL = 2,051,404,269,120` exactly, which validates the predicate, the enumeration of `C12` and the slicing against an independently published count. (c) The count was repeated in bounded memory: 128 static single-thread processes (`gcc -O3 -march=native -static`, no OpenMP; a first attempt with `-O2` was eight times slower and was stopped) over disjoint ranges of 64 of the 8,192 slices (together covering them exactly once: yes), each reporting `VmHWM` (at most 828 kB); the sum of their counts is 53,096,854 members of `C12` and `G(G16) = 2,057,466,239,904`, with the per-group values of Table W.
**Selection.** The 16 groups are the candidates of largest sampled G mass among all 1,024 values of `(lo2, b89, g5, b25)` (the 16 other address bits randomised; 64 random `a0` per candidate, 2^20 sampled `E5` in `C12`). A first scan drew its `E5` from a stored list of `C12` (240 MB) and kept a 4 MB subsample (a development program, not reproduced). `gsel_bounded.c` (source not reproduced) is its bounded-memory form: the same 64 values of `a0` per candidate, `E5` by rejection from one fixed stream (test `C2`; the same stream for every group), nothing stored, 1,024 groups, static single-thread build (`gcc -O3 -march=native -static`, no OpenMP), `VmHWM = 708 kB`. It selects the same 16 groups (ranks 1 to 16; the densities of ranks 16 and 17 are 0.035432 and 0.035180, a gap of 0.7% against a sampling error of 0.07%), so the advice is produced inside the cap. The sampled mass is a function of the first rows only (the predicate G), exactly like the parent's selection of SEL; nothing in this proof uses the sampled values: `G(G16)` is the exact count above, and `F7R`, `H8` and `H9` are measured on G16 itself (Section G4), not on the scan pool. The scan showed that the G density depends on bits 0, 1, 8, 9, 18..22 and 25 of `a0` and not measurably on bits 2..7 and 10..17, which is why the groups are aligned on those bits; this observation is only the reason for the shape of the window.
## G4. Constants measured on G16: F7R, H8, H9
**Bounded memory and generators.** Every number charged below comes from a program that stores nothing large: the F7 rate from `f7direct_sm.c` and the profile panels from `msample4_sm.c` (E5 drawn by rejection from 29 random bits and the test `C2`; no list of `C12`, no bitmap), each built static and single-thread (`gcc -O2 -static`, no OpenMP) and run as one process per seed, each reporting `VmHWM` (at most 828 kB; the processes ran side by side on the host for throughput, the claim concerns each of them). All Monte Carlo programs use the splitmix64 generator. The first version of the direct F7 estimator used the xorshift64 generator (13, 7, 17) of the parent's development code (parent Appendix S, `msample.c`). On G16 it gave `0.119196` twice (two runs of 2 x 10^8 draws, standard error `3.1 x 10^-6` each), whereas the same estimator with splitmix64 gave `0.118994` (4 x 10^8 draws, standard error `2.2 x 10^-6`) and the Rao-Blackwell estimator gave `0.118989` (2 x 10^8 draws, standard error `1.25 x 10^-6`); the Rao-Blackwell estimator drawn with xorshift64 gave `0.118993` (10^8 draws, standard error `1.8 x 10^-6`), so the bias appears when the generator also feeds the class draws. The xorshift64 runs, including a first H8/H9 panel of this filing, were discarded and are not used anywhere. The source of the parent's F7 estimator is not in its proof. This filing does not rely on the parent's panels for G16.
**The class law of the profile sampler.** For a good pair with `q = MAJ(A2, a1, a0) - CH(E6, E5, E4)` and a chaining value `cv0` drawn uniformly in the class, the online attack keeps the pair iff `F7(w7)` with `w7 = KK7c - cv0 + q`, an event of probability `p(q)`. The pair law of the kept pairs is therefore proportional to the good-pair measure times `p(q)`, and the chaining value, given the pair, is uniform on the passing class values. For all `cv0` (no class) `p(q) = |F7| / 2^32 = 0.066895` for every `q`, because `w7` runs through all 2^32 words as `cv0` does (an identity, not a program output); the pair law is then the good-pair measure, and drawing class-free chaining values until one passes is an exact way to sample the conditional law. With the class, `p(q)` varies with `q` (standard deviation about 15% of its mean), so a pair must be kept with probability `p(q)`: `msample4_sm.c` draws ONE class chaining value per good pair and keeps the pair iff it passes, and redraws the pair otherwise. The first splitmix64 panels of this filing (the OpenMP builds `msample2_sm.c` and `msample3_sm.c`, which drew up to 100,000 class values per pair) kept a pair with probability `1 - (1 - p(q))^100000`, which is nearly 1 for every `q`: their class side did not sample the online law. They are reported below as cross-checks only; the charge uses the one-draw panels. The keep rate of the one-draw class panel is itself a third estimate of the class rate: the class side kept 2,500,000,000 of 21,010,212,476 good pairs, i.e. 0.11899 (standard error 2.2e-06), against the class rate F7R = 0.11899 of the two estimators above.
**F7R (the class rate).** Parent Section 3.8: the kept class is `cls_k5`: `((cv0 >> 24) & 62) == 12` (top byte in {0c, 0d, 4c, 4d, 8c, 8d, cc, cd}); `F7 = { w : s0(w + D7c) - s0(w) = F7d }` with `D7c = 0x20000000`, `F7d = 0x03bff800`, `|F7| = 287,309,824` (enumerated exhaustively over 2^32 words; the Rao-Blackwell program reproduces it); the class rate of a pair is the fraction of `cv0` in the class with `s0(w7 + D7c) - s0(w7) = F7d`, `w7 = KK7c - cv0 + q` (`KK7c = 0x40b794c4`). `F7R` is its mean over `a0` uniform in the window, `E5` uniform in `C12`, conditioned on G. Charged estimator (`f7direct_sm.c`, Appendix G-C, bounded memory: `E5` by rejection from 29 random bits and the test `C2`, `a0` by the group descriptors, G by rejection, 64 class values of `cv0` per draw; the standard error is computed over draws, which are the independent units): 1,980,000,000 draws (M = 64 class values per draw) in 44 static single-thread processes (disjoint seeds; `VmHWM` at most 784 kB): mean 0.118988987, standard error 9.91e-07, one-sided 99% bounds 0.1189867 and 0.1189913. Cross-check (`f7rb_sm.c` (source not reproduced here, Appendix G-C), Rao-Blackwell: for each drawn `q` the exact count of `F7` in the eight 2^24-word ranges of the class from a prefix-count table over `F7`, which needs a 512 MiB bitmap and is NOT bounded-memory, so it supplies no charged number): 2 x 10^8 draws, mean `0.118989441`, standard error `1.25 x 10^-6`; the earlier OpenMP run of the direct program (4 x 10^8 draws) gave `0.118994020` (standard error `2.2 x 10^-6`). The estimators agree (0.3 combined standard errors between the bounded estimator and the Rao-Blackwell one). Charged: `F7R = 0.1189866` (the bounded estimator's one-sided 99% lower bound, rounded down) and `F7R_HI = 0.1189913` (its upper bound, rounded up; it only enters the step-3b term).
**Control on the parent's window, and the parent's two measurements.** The Rao-Blackwell estimator on the parent's window SEL (decoded from its bitmap) gives `cls_k5 = 0.119340` (10^8 draws, standard error `1.7 x 10^-6`), the direct estimator (OpenMP build) `0.119344` (10^8 draws, standard error `4.4 x 10^-6`), and the Rao-Blackwell estimator restricted to the four top bytes of `cls_k6 = ((cv0 >> 24) & 63) == 12` (0c, 4c, 8c, cc) gives `0.120602` (10^8 draws, standard error `1.7 x 10^-6`; the program `f7rb_sm.c` with the array `TB` holding these four bytes, a loop over 4 bytes and the divisor `4 x 2^24` in place of `8 x 2^24`; source not reproduced here, Appendix G-C). The parent's proof contains two incompatible measurements of the `cls_k6` rate on this window. Its fresh control reports `0.120755220` (Section 3.8 and Appendix ZV.3, which also report `cls_k5 = 0.119682943`), but the program of its Appendix X13 holds the older `cls_k6` bounds `0.1205926` and `0.1206112` (in `ledger()`, the lines `f7lo=(D(F7R) if ncol==1 else D('0.1205926'))` and `f7hi=(D(F7R_HI) if ncol==1 else D('0.1206112'))`), an interval that contains my value `0.120602` and excludes the fresh control by about 88 of my standard errors. So the disagreement is between two measurements of the parent's lineage, and mine agrees with the older. There is no second parent measurement for `cls_k5`, and the cause of the difference is not established. This filing uses its own values for G16 and none of the parent's. These control runs are diagnostics (not bounded-memory, nothing charged).
**Notation for the acceptance rate.** `q3r0 = q3_P1 2^32 / 160` with `q3_P1 = 2^-96.0791`, i.e. `q3r0 = 2^-71.401028...`, is the parent's baseline rate (H2-P1, parent Section 9; the parent rounds it to 2^-71.4010). The success calculation uses the product `q3r0 x 2^MSG_LO x 2^MSG_CLS`, once; the parent's ledger program calls this product `q3r`, and so does Appendix G-A.
**H8 (the window factor).** Parent Section 3.7 declares H8: given the message-difference profile of a good pair (the differences of both members' `W16..W37`), the acceptance of rows 22..37 does not depend on the window, so the parent's `q3_P1` (measured on `W9`) applies to the window up to the ratio of the profile probabilities. This filing re-measures that ratio on G16 with the exact sampler of the good-pair law (`msample4_sm.c`, Appendix G-C: `a1` uniform in `C1 & C2`, `a0` uniform in the window, G, `cv[0..6]` uniform and F7, target `t` uniform in `S160`, `cv[7]` solved from `t`), window G16 against `W9`, both with all `cv0` (modes 0 and 1: the law is exact, see above), seeds 101..168 with 25,000,000 pairs per side and seed (the seeds of the parent's panel; planned in advance and run to completion; both sides of a seed start from the same generator state, so the standard error is the larger of the independent-sides one and the paired one, Section G7): 68 seeds, 1,700,000,000 pairs per side; counts of the message-difference profile 258,257 (G16) and 256,840 (W9) (the XOR condition on W23 alone: 212,519,075 and 212,511,843; the W25 condition alone: 3,889,314 and 3,887,773); log2 ratio G16/W9 = +0.007938, standard error 0.004020 (independent sides) and 0.004079 (paired per seed; the larger is used), one-sided 99% lower bound -0.001552. The one-sided 99% lower bound is charged: `MSG_LO = -0.0016` (log2). The per-seed counts are in Appendix G-C. Cross-check: the first panel of this filing (OpenMP build with `C12` in memory, same seeds) counted profile counts 258,509 (G16) and 257,939 (W9), log2 ratio +0.0032 (standard error 0.0040).
**H9 (the class factor).** Parent Section 3.8 declares H9 for the kept class. Re-measured on G16 with the exact class law: window G16 with all `cv0` against G16 with `cv0` in the class and one class draw per good pair (modes 0 and 2), seeds 201..300 with 25,000,000 accepted pairs per side and seed (planned in advance and run to completion): 100 seeds, 2,500,000,000 accepted pairs per side (the class side drew 21,010,212,476 good pairs and kept 2,500,000,000 of them: a keep rate of 0.11899); counts of the message-difference profile 380,035 (all cv0) and 380,234 (class); log2 ratio class/all = +0.000755, standard error 0.003309 (independent sides) and 0.003263 (paired per seed; the larger is used), one-sided 99% lower bound -0.006943. The one-sided 99% lower bound is charged: `MSG_CLS = -0.0070` (log2). The two bounds are separate one-sided 99% bounds; no joint confidence is claimed. Cross-check: the first class panel of this filing (the 100,000-draw loop, which does not sample the online law, profile counts 380,377 (all cv0) and 379,380 (class)) gave a ratio -0.0038 against the one-draw panel's +0.0008.
**Sensitivity to the choice of panel.** The one-sided bounds of the first panels (-0.0062 for H8, -0.0115 for H9) are more negative than the charged ones (-0.0016 and -0.0070) by 0.0046 and 0.0045 bit; each difference is below one standard error of the difference of the two panels (about 0.0057 and 0.0047). Charging the first panels' bounds instead of the corrected ones would raise `time_log2` by about 0.009 bit; the claim would stay below the bar of the board by a wide margin. The corrected class panel moved the estimate in the favorable direction and I charge it because its law is the right one, not because of its value.
**Which profiles count.** The success event of the attack is the parent's accepted event, defined by its trail P8 (parent Sections 1 and 2): as I read the parent's accounting, a pair is credited only if its message differences `W16..W37` equal the trail's (the profile the panels count) and its states then follow the trail (the factor `q3`). `q3_P1` is the acceptance probability of that complete event for a good pair, so the ratio of profile probabilities prices the ratio of the credited acceptance under H8 and H9. In the parent's estimator (function `deep`, Appendix Y) a pair is accepted iff rows 16..22 meet the trail's cell conditions (the message-word cells included) and the states of rows 34..37 of both members coincide. I have no stratification of the baseline mass by profile: that the profile ratio prices the credited acceptance is part of the declared premise of H8 and H9. Pairs with other profiles may also reach a collision at step 3b; they are not credited, which is conservative.
**Premises.** H8 and H9 keep the parent's declared premise (conditional independence of the deep state acceptance from the window and from the class once the message profile is fixed; rows 22..37 are not measurable at the claimed probability) and the parent's limitations; this filing only changes the measured factor and charges a one-sided bound instead of the point value (parent: -0.00248 and -0.00493; this filing: -0.0016 and -0.0070). The sensitivity of `time_log2` to each factor is 0.99 bit per bit of the factor (the success share): a deep acceptance on G16 lower than on `W9` by 2% (0.029 bit) would raise `time_log2` by 0.029 bit.
## G5. Success probability and the time ledger (parent Sections 5 and 7 with the constants of G16)
The structure is that of the parent and is not re-derived: Section 7's deterministic full-cycle product theorem (`E_{u,cv}[X] = 2^-5 NA (160 E / 2^32) q_pf q3r0 2^(MSG_LO + MSG_CLS)` with the baseline `q3r0` of Section G4, each profile factor once, the Bonferroni factor `1 - 2^-8.5` from H3-P1, `1 - 2^-25`, the parent's row-21 widening divisor `1 - s_low`, here with `s_low = 0`: the credit is dropped, item 5 of Section G0), the kept-class fraction `2^-5`, the table (`E = 469,854` retained rows, `NB = 492,624`, `COV = 1,477,894`, build `73,036,316,306` per epoch), and the work cap with its `2^-60` margin. Only the following inputs change:
| input | parent | this filing |
|---|---:|---:|
| window size `NA` (values of `a0` per kept chaining value) | 2^20 | 2^20 |
| `G(window)` / `gsel` | 2,051,404,269,120 / 0.0368453386 | 2,057,466,239,904 / 0.036954217850 |
| `F7R`, `F7R_HI` | 0.1196761, 0.1196898 | 0.1189866, 0.1189913 |
| `q_pf = (N12/2^32) gsel F7R` | 2^-14.1630 | 2^-14.1671 |
| `MSG_LO`, `MSG_CLS` (log2; point values in the parent, one-sided 99% bounds here) | -0.0024808, -0.0049255 | -0.0016, -0.0070 |
| front end per kept chaining value (parent: 1,024 setup + 2^20 x 238/256) | 975,872 | `E_main = 508,163.44` |
| extraction per hit (`EXTRACT_BS + A0_PROBE`) | 39 | `E_hit / 2,048 = 70.40` |
| probe (`setup + rows + 20 READC1`), mean | 148 (setup 10), rows `19 ROWJ 2 = 38` without a guard | 138.1130, rows and sparse-band guard 36.1130 (Section G5, below) |
| first block (parent: one compression call and 25 operations, `C + 25`) | 2,753 | 613 (Section G2b) |
| `K`, `N_CV` | 11,535,656,978,041, 49,545,269,458,560,285,147,136 | 11,618,209,548,244, 49,899,830,047,782,914,228,224 |
**Work of one kept chaining value (expected).** `CVSET 70 + CV_HOIST 3 + EXTR 32 + E_main + E_hit + NA (2^-9 x 138.1130 + ca x claw)` (`EXTR`: the eight state words of the kept lane, Section G2b), where `138.1130 = 2 + ROWS 36.1130 + 20 READC1 5` (the setup is the load of the lookup word, because `rowb` and `idx` arrive from the flush, Section G2; the parent has `SETUP_U10 6 + LAMSET 4`; probe at rate `2^-9`; the parent's `148` has `19 ROWJ 2 = 38` in place of `ROWS`, which here includes the sparse-band guard, see the paragraph after the next one), `ca = 160 E / 2^32 = 0.01749075949...` claws per `a0` and `claw = [3/2 (6 + 3 + 71 + 4) + 13 + 8 x 22 x p12 + 8 x 24 x p12g + 8 x q_pf_hi x (2,970 + 6)] / 8 = 17.819719628`, which times `1 + 40 / 469,854` (below) is `17.821617305`, operations per claw, with `p12 = N12 / 2^32`, `p12g = p12 gsel` and `q_pf_hi` the value of `q_pf` at `F7R_HI` (parent Section 4: the firing 3/16 of claws pay unpack, `Y`, recovery and exact C1; the post-filter chain `PF_C2 13`, `PF_G 22`, `PF_F7 24` runs with the rates of this filing). The mean also covers the extra lane hits of the recovery (Section G9): in every epoch at most 40 of the 469,854 retained entries have a second lane hit (an exhaustive census of all `2^32` words), and each adds at most one mean claw (an extra lane costs at most `5.45` operations in the mean against the `claw` charged), so `claw` is multiplied by `1 + 40 / 469,854 = 1.0000851` (about 4 x 10^-5 bit; premises H1 and H11). Every good pair that reaches step 3b is charged its maximum path, `2,970 + 6`; the parent's mean 840.361097 (premise H3B of the parent) is not used, which costs about 0.002 bit and removes that premise. The later folds of the parent (Appendices AJ and AK) set `STEP3B = 2,970`, which this ledger uses (its `SETUP_U10 = 6` and `LAMSET = 4` are replaced by 2, Section G2); the rows of Section 4 that show 13 and 3,014 are its earlier display. The probe and claw part is 609,711; with the front end and the hits the work of a kept chaining value is `1262163.33310883701605079118` (unrounded; about 1,262,163). `wbar = FB + per_cv / 2^5 = 40055.604159651156751587` per first block, with the unrounded `per_cv` and `FB = (2,412 + 16 + 4 x 6) / 4 = 613` (Section G2b; the parent has `FB = C + 25`).
**Row schedule and sparse-band guard (a change of this filing).** The table allocates `NB = 492,624` rows, but the 20 heads of a probe address `rowj = (rowb + T20[j]) & (2^19 - 1)` over all `2^19` rows, and a read of a row `>= NB` must return EMPTY without forming an address. The parent's executable witness does this (`guarded_load(tab, row)` returns `0` when `row >= NB`, Appendix D8-B: "the same pre-address guard used by online probes"), but the parent's counted probe takes the EMPTY value from a dictionary default (`tab.get(rowj, EMPTYW)`) and charges nothing for the test: `ROWJ = 2` is the add and the mask of one row, and `READC1 = 5` is the load, the rotation, the AND and the branch on the loaded bit. The parent's sentence "The already-charged sparse-band test rejects every row `>=492,624` before an address is formed, both while building and while probing" (Part II, in the parent's summary before its Section 1) is therefore not used for the probing side; this filing prices the guard. The heads are not independent positions: their offsets `T20[j] = (R16H[j] - R16H[0]) >> 13` form five tight clusters (heads of one cluster lie within 383 rows of each other, nearest heads of different clusters at least 5,889 rows apart), and one test per cluster certifies that all its rows are allocated.
| cluster | heads | row offset `B_c` of its first head | span `s_c` (rows) | probability of the exact rule, `(2^19 - NB + s_c) / 2^19` | expected operations |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 31,664 / 524,288 = 0.060394 | 2.000000 |
| 2 | 3 | 98,495 | 256 | 31,920 / 524,288 = 0.060883 | 6.487061 |
| 3 | 8 | 256,001 | 383 | 32,047 / 524,288 = 0.061125 | 12.405870 |
| 4 | 7 | 262,273 | 320 | 31,984 / 524,288 = 0.061005 | 11.220093 |
| 5 | 1 | 360,447 | 0 | 31,664 / 524,288 = 0.060394 | 4.000000 |
| all | 20 | | | | **36.1130** |
For each cluster in turn: `r_c = (rowb + B_c) & (2^19 - 1)` (2 operations; none for the first cluster, whose `B_c = 0` and `r_c = rowb`); a compare-and-branch `r_c < NB - s_c` (2). If it holds, every head of the cluster reads the row `r_c + (T20[j] - B_c)` (1 operation per head other than the first; these rows are below `NB` and do not wrap, so neither a mask nor a guard is needed). If not, each head takes the exact rule of the parent: its row `(rowb + T20[j]) & (2^19 - 1)` (2 operations for a head other than the first) and a guard, a compare-and-branch against `NB` (2); for a cluster of one head the test is the guard itself. The schedule reads exactly the rows that the parent reads and skips exactly the rows `>= NB`; this holds for every `rowb`, and `rows_schedule.py` (Appendix G-C) checks it for all `2^19` values together with the counted operations. With `rowb = yp >> 13` uniform (the probing test conditions only the low 13 bits of `yp`, and `-cv[7]` enters `F(a0)` once, premise H1, the uniformity that sets the probe rate) the schedule costs `18,933,625 / 524,288 = 36.1130` operations on average, the sum of the last column; its maximum over all `rowb` is 76, and 84 when every cluster takes the exact rule, which `a0max` uses. The parent charged `38` for the rows alone and nothing for the guard; a guard on every read would cost `78`. The probe is `2 + 36.1130 + 20 x 5 = 138.1130` in the mean and at most `186`; a read of an unallocated row is still charged `READC1 = 5`, as in the parent. This changes `time_log2` by `-0.00363` (the last row of the decomposition below).
**Cap (corrected maximum of one first block).** The halting rule of the pseudocode (Part II Section 3.4) tests the work counter before every epoch and before every first block, so the overshoot beyond `V_MAX` is at most the work of one iteration: `OVER = max(vmax, build)`, where `vmax` is the maximum work of one first block (a batch generates four first blocks before the halting test of the first: at most 3 x 613 operations of overshoot, 10^-24 of `N`, not charged separately). `vmax = FB + 32 + 73 + M_main + NA x a0max + W + 1,728` with `M_main = 582,298` (maximum main scan), `NA = 2^20` (charged as if every value of `a0` hit) and
`a0max = 78 + 186 + 20 (6 + 3 + 252 + 16 x (4 + 13 + 22 + 24 + 2,970 + 6))` `= 977,964`.
Here `78` is the worst true hit (lane event 41 in the mixed vector, fire overhead 14, and its share of the flushes at their worst: `(17 + 49 x 32) / 128 + 9 = 21.38` per record of a full buffer and `61 / 128 = 0.48` for the spill, 76.9 in all, 78 charged), `1,728 = 32 x (17 + 37)` is the thirty-two subgroup-end flushes at their worst (fixed 17 and three empty slots of the last word, 37), `186` is the probe at its worst row schedule, and each of the 20 reads costs at most `6 + 3 + 252` for the unpack, `Y` and the recovery plus the whole downstream path of every recovered preimage at its maximum: exact C1 `4`, post-filter `13 + 22 + 24`, step 3b `2,970 + 6`, in all `3,039` per preimage. The number of preimages of one read is at most `16` by construction: `recover_10_top4_v16` evaluates the 16 lanes `l = 0..15` and each lane yields at most one `u` (by the census of Section G9 at most two lanes of any read pass the cheap test and at most two are genuine; this bound does not use that), and `REC_OPS_MAX = 252` is at least `60 + 11 x 16 = 236`, the cost of the 60 setup and vector operations and of 16 confirmations at 11 operations each (the code of `recover_10_top4_v16`, Part II Appendix X13: `13 + 47` operations, then `11` per confirmed lane), so it already prices the confirmation of every lane. `W = 32 x 4,096 x 40 = 5,242,880` (every wrong-class lane evaluation of the mixed vectors of the 32 subgroups firing, 26 + 14). So `vmax = 1,025,475,406,888 > build = 73,036,316,306` and `OVER = vmax`. The parent's rule charged one preimage per read; with this filing's hit term it would give `a0max = 66,264`, `vmax = 69,488,667,688 < build` and `OVER = build`. The corrected cap raises `N` by `952,439,094,399` operations (a relative `4.8e-16`) and `time_log2` by `6.9e-16`, which is far below the five decimals of the claim. The Bernstein exponent at `K` is `eps^2 N_CV wbar / (2 vmax (1 + eps / 3)) = 886.4`, i.e. the Bernstein term is `exp(-886.4) = 10^-384.9`; it was computed with this `vmax` in the success bound below.
**Result.** `V_CV = ceil((1 + 2^-20) N_CV wbar) = 1,998,769,746,201,412,572,493,221,680`, `V_MAX = 2^32 build + V_CV = 1,998,770,059,889,986,133,184,581,424`, `N = ALLOW + V_MAX + OVER + FIN = 1,998,779,495,399,580,861,095,707,864` with `ALLOW = 3 x 2^60 x 2728`, `FIN = 6 x 2728 + 1,600 + 50,000 = 67,968` (the parent's 17,968 plus the 50,000 operations that build the tables of `fe_group.py`), `log2(N / 2728) = 79.27754995622257361369966561809270173029619675958228892386376915761629352960754215784713382029964297`, rounded up to `79.27755`. The success lower bound of parent Section 7, recomputed with `K = 11,618,209,548,244` (the minimal `K_min = 11,618,209,548,242` rounded up to a multiple of 4, so that every epoch processes whole batches of four first blocks, Section G2b), is `0.390000000000057398734773` (> 0.39); `K_min - 1` gives `0.389999999999979541448316` (< 0.39), each with its own Bernstein term, so `K_min` is minimal under the premises. The Bernstein term (corrected `vmax` per chaining value, `eps = 2^-20`) is `10^-384.9`.
**What each change contributes (exact ledger, parent constants otherwise).** parent: 79.73426; group front end of the previous filing: 79.52849; step 3b at its maximum: 79.53049; window G16: G and F7R: 79.53456; H8, H9 at the one-sided bounds of G16: 79.53576; row-21 widening credit dropped: 79.54077; cap with 16 candidates per read: 79.54077; extra lane hits charged (Section G9): 79.54080; row schedule with the sparse-band guard (Section G5): the previous filing: 79.53718; front end of this filing (kernel chain, shared Q side, lane index by folding, hit flush on four records per word, probe setup in the flush): 79.35260; first blocks by the SWAR program (Section G2b): 79.27755. (Differences: front end -0.20577, step 3b at its maximum +0.00200, window constants +0.00407, one-sided bounds +0.00119, row-21 credit dropped +0.00501, corrected cap +0.00000, extra lane hits +0.00003, row schedule with the sparse-band guard -0.00363 (this is the previous filing, 66218d24); this filing: front end -0.18457, first blocks -0.07505, then the memory term of the scalar +0.01681.)
## G6. Memory: the arena of the parent plus three pages, with new contents
The parent's envelope is one raw `SYS_MMAP` arena of exactly 1,024,000 B = 250 pages (the table `492,624 x 2 = 985,248` B and its 32 B pad, then a region of `uni_bytes = 29,120` B and `adv_bytes = 9,600` B, 38,720 B), plus 2 image pages and 4 stack pages: 256 pages = 1,048,576 B = 2^20 B (parent Section 10, Appendix ZW). The previous filing (66218d24) kept that envelope and placed its objects and the text of its front end in the 38,720-byte region. This filing adds data (the first-block tables, the message array, the flush constants) and program text (the first-block loops, the flush, the four kinds of kernel blocks) that do not fit in that region (below), and **extends the region by three pages**: the arena request becomes 1,036,288 B = 253 pages and the complete mapped envelope 259 pages = 1,060,864 B, so `memory_log2_bytes = log2(1,060,864) = 20.0168083`, rounded up to **20.01681**, and the memory term of the scalar is `20.01681 - 20 = 0.01681` (one page costs 0.00562). The table and its pad are the parent's; the claim charges mapped pages, not resident pages, so the parent's witness of the table-build phase (Appendix D8-B: `985,248 + 32 + 29,120 + 9,600 = 1,024,000` B requested, measured peak 1,044,480 B) is evidence about the table phase only and is not used for the three added pages.
| object | parent (B) | previous filing (B) | this filing (B) |
|---|---:|---:|---:|
| front-end tables of the parent: 396 column planes `CT` (12,672), compressed index tables `SP_*` (5,376), `CTZ8` (256), `S0_LO` (1,024) | 19,328 | 0 | 0 |
| `MASK256` product LUT (256 x 32) | 8,192 | 8,192 | 8,192 |
| `SCTAB` | 1,024 | 1,024 | 1,024 |
| other inherited LUTs (the remainder of the parent's 19,904; kept) | 576 | 576 | 576 |
| advice: the window bitmap `SEL` (65,536 bits, one per sub-block) | 8,192 | 0 | 0 |
| advice: P8 pair and constants | 1,408 | 1,408 | 1,408 |
| advice: the words `Bg` (16 groups) resp. `Bg'` (32 subgroups) | 0 | 64 | 128 |
| tables of `fe_group.py` (Section G2) | 0 | 2,608 | 1,280 |
| working storage of `fe_group.py`: P side 800, Q side 1,536, hit buffer 1,024, flush result array 1,024, scalars and loop state 320 (previous filing: 2,048, 1,664, 1,024, 1,024, 320) | 0 | 6,080 | 4,704 |
| vector constants of the flush (Section G2) | 0 | 0 | 416 |
| data of the first blocks (Section G2b): `K` 1,216, IV 256, class constants 160, message array 1,216, final state 256 | 0 | 0 | 3,104 |
| alignment padding | 0 | 16 | 0 |
| **total** | **38,720** | **19,968** | **20,832** |
| region (the parent's 38,720 B; this filing: plus three pages) | 38,720 | 38,720 | 51,008 |
| free: receives the program text | 0 | 18,752 | 30,176 |
**Layout of the region** (offsets in bytes from the first byte after the table and its 32-byte pad, which is 32-byte aligned; vectors are 32-byte aligned): `MASK256` LUT 0..8,191; `SCTAB` 8,192..9,215; kept LUTs 9,216..9,791; P8 advice 9,792..11,199; the 32 words `Bg'` 11,200..11,327; `SPP` 11,328..11,583; `CI` 11,584..11,839; `VL` 11,840..11,871; twelve constant vectors 11,872..12,255; `SPV` 12,256..12,287; `SPL` 12,288..12,351; `SL13` 12,352..12,415; `JSP` 12,416..12,479; `JIMG` 12,480..12,511; `JVC` 12,512..12,575; `BCT` 12,576..12,607; P side (`NaP`, `U1P`, `CVc`, 256 B each, and `VSB`) 12,608..13,407; Q side (`Q0` 16, `Q1` 32 vectors) 13,408..14,943; hit buffer 14,944..15,967; flush result array 15,968..16,991; scalars and loop state 16,992..17,311 (the objects up to here are the previous filing's, as changed in this filing); flush constants 17,312..17,727; `K` vectors 17,728..18,943; IV vectors 18,944..19,199; class constants 19,200..19,359; message array 19,360..20,575; final state 20,576..20,831; free `20,832..51,007`, which receives the program text (relation below).
**Vector registers.** The counted machine asserts at most 32 live vector registers. Kernel, block of six vectors: `u1_v` and `na'_v` of the six vectors (12), the flags `n_v` (6), `VSB`, `q0`, `q1` (3), `W1`, `x` and `t` (3) and `MASKW`, `C8000` and `ISEL` (3): 27, reached when the sixth flag is created (the accumulator `a` is not live then); the hit handler forms the lane mask `m` from `n_v` (which is then dead) and uses the isolated lane `l` and a shift temporary: at most 27 live. A flush forced by a full buffer stores the live vectors (at most 24) before the hand-over and reloads them and the three constants after it (Section G2); at the end of a subgroup no kernel vector is live. The flush holds thirteen constants and up to seven temporaries (peak 20 live) and no vector while the probe runs; the first-block program the mask, the eight state words and up to seven temporaries (16 live, Section G2b). The P build and the Q build peak at 16. Scalars, addresses, the count of `HB`, `cnt0`, `s1`, `m*` and the loop counters are scalar registers. With 16 registers the kernel would use blocks of at most two vectors (Section G8, item 14).
The live best 9a9d38b1 had 23,328 B of objects (tables 2,608, working storage 6,080, flush constants 256, first-block data 3,104) in a region of 46,912 B (258 pages). The parent's 19,328 bytes of front-end tables are computed from its own descriptions (Section 3.5); its 19,904-byte LUT budget is not itemised.
**Relation to the parent's premise (what is shown and what is not).** No complete executable of the attack exists in this filing or in the parent. The parent's zero-libc witness (Appendices D8-B, ZV.4 and ZW, and the replay of the D8 arena recorded in the notes of Part II) implements and measures the table-build phase only (Appendix ZW: 6,129 B of text in two image pages; the replay of the D8 arena: 1,024,000 B requested, measured peak 1,044,480 B); the other phases (probe, recovery, post-filters, step 3b, claws) are placed by the parent's accounting. That the whole program, run phase after phase, fits in the mapped envelope is the parent's premise `H6`, inherited, here at 259 pages instead of 256. What this filing owes is that the envelope it claims holds its own objects and text, by arithmetic. (a) *Data.* Objects removed from the 38,720-byte region: the parent's front-end tables (19,328 B) and the `SEL` bitmap (8,192 B), 27,520 B in all; objects added: 128 + 1,280 + 4,704 + 416 + 3,104 = 9,632 B, of which 416 + 3,104 are new in this filing; the region of this filing is 51,008 B and its objects 20,832 B, which leaves 30,176 B. (b) *Program text.* The parent's bit-sliced front-end text (its `GBS = 221` operations and the 24-operation extraction) is not needed. The text of this filing's front end, flush and first-block program is at most 1,915 instructions by a static count of the programs of Sections G2 and G2b: the kernel blocks of six, four, two and one vectors 364, 258, 153 and 100 (each has the 8 unrolled steps with their two rotations: `8 (6 r + 4)` instructions, the `j` loop, the loads and the block prologue; the hit handler is one shared out-of-line routine entered by the counted branch and left by a counted jump), hit handler with the buffer, the lane fold, the overflow spill and the hand-over about 190, P build about 95, Q build about 85, scalars about 100 (the 64 of the chaining value and the six broadcasts of the flush), subgroup driver about 40, flush about 90, first-block loops (two loops of single steps, the initialisation, the class test, the lane scan and the extraction of a kept lane) about 190, table construction about 250: 1,915 in all. Placed in the free bytes of the region (the complete build maps it readable, writable and executable; the parent's witness keeps its text in two image pages), it takes at most 1,915 x 15 = 28,725 B even at the architectural maximum of 15 bytes per x86-64 instruction, against 30,176 B free; so the placement does not rest on an average instruction length: a count of up to 2,011 instructions would still fit at 15 B each and up to 3,772 at 8 B each. With two pages (26,080 B free) it would not fit at 15 B, which is why the claim charges three pages. (c) *Everything else* (the table, the two image pages, the four stack pages, the parent's other program text) is the parent's and unchanged. The memory premise that this filing needs is therefore the parent's `H6` at the larger envelope. Not shown: that the parent's executable exists; and the text size is a static count of counted programs, not a native build. Each page beyond the parent's 256 raises `memory_log2_bytes` by about `log2(1 + 4,096 / 1,048,576) = 0.00562`; this claim pays for three.
No object of this filing exists outside the arena (the register working state is charged in bytes on top of the mapped pages, at most 1,008 B, Part 0 W5): hits wait in the 1,024-byte buffer until its flush, the P side is rebuilt for every subgroup and the Q side only when `Hg` changes (the subgroups are visited in the order of Appendix G-B, one P side and one Q side live at a time), and the working storage of the schedule words of the first blocks is the message array of the table above.
**Memory of the development computations.** Every measured constant charged in this filing comes from a bounded-memory run: the exact G count (`gslice.c`: slices of 2^16 values of `E5`, at most 26 KB of `C12` at a time), the F7 rate (`f7direct_sm.c`, which stores nothing) and the profile panels (`msample4_sm.c`, `E5` by rejection, nothing stored), each built static and single-thread without OpenMP (`gcc -O3 -march=native -static` for `gslice.c`, `gcc -O2 -static` for the other two) and run as one process per slice range or seed, with `VmHWM` (the peak resident set, the figure the parent reports for its witness) at most 828 kB per process (Sections G3, G4; `gslice.c` declares its slice array for 65,536 members, 256 KB, of which about 6.6 thousand are touched per slice); the processes ran side by side on the host for throughput, and a sequential run of them needs the same memory. The large-memory programs (the Rao-Blackwell F7 estimator with a 512 MiB bitmap, the first panels with the list of `C12` in memory (212 MB), the first exact count with that list) are cross-checks and set no charged number. The window itself, 16 groups of advice, was found by a sampled scan; the first scan drew a subsample of `C12` (4 MB, from a stored list of 240 MB) and ran on the host in parallel, and its bounded-memory form (`gsel_bounded.c`, `E5` by rejection, nothing stored, `VmHWM = 708 kB`, source not reproduced) selects the same 16 groups (Section G3). The bounded-memory computations among these are charged in `DEV = 2^60` (G16 development: below 2^42 target compressions in all); the large-memory runs set no charged number and are outside the claim (Section G8, item 11).
## G7. Evidence, run inventory and checks
**Organizer experiments** (declared in `experiments/manifest.json`; executed by the organizer's isolated executor, standard library only; each request is repeated in a fresh container and must give byte-identical output).
- `a0p-online-r38` and `a0p-q3-r38`: the two experiments of the parent (`experiments/a0p38.py`; Part II Appendix Y). The file is the parent's (SHA-256 `460f5c4d...eb60e`, 51,409 bytes) with four changes, SHA-256 `1b969feafffe32e085f2a6eee1438af5a003ba1dab2eacadb1ad2d7d8e520605`. (1) The comments are removed (4,926 bytes, header block kept). (2) The command-line entry points `selftest` and `calibrate` (4,423 bytes with the two lines that call them; the organizer never calls them) are removed. Both keep the experiment sources and the judge evidence within their size budgets. (3) The tail of `smc_replicate` (rows 23 to 37 for the 192 samples of each of the 64 states: up to 122,880 samples per request, all of them on the organizer's own request) is evaluated for all samples of one state at once in 64-bit lanes of Python integers (`vtail`) instead of one sample at a time: the scalar loop took 16 s of the executor's 20-s limit on a quiet host and 19 to 23 s at host load 40 to 48. The draws are the same and in the same order; the success path (`rebuild`, the two 38-step compressions, the acceptance tests) is unchanged and runs for each lane whose eight output words agree; `tail_ref` (the same recurrences by the file's own definitions `s0`, `s1`, `S0`, `S1`, `CH`, `MAJ`) is run for one sample of every state (lane 3s + 2 of state s: every third lane, 2 to 191, over the 64 states) and compared with that lane, and a difference raises an error and fails the experiment. The output did not change: for `a0p-q3-r38` on the organizer's own request (public seed) the parent's program, run through the organizer's executor with a 120-s limit, gave stdout SHA-256 `936b4abe7eaa0addbaec3258583e6fee0bfa6223f2b3c374ee0c5055e11de505`, the `stdout_sha256` of this experiment in the organizer's report for that request; on three requests with other seeds (30 more replicates) and, for `a0p-online-r38`, on two requests the outputs of the two programs are byte-identical too (these runs and the tests below are the author's, through the same executor or on the host, not organizer-run); a test of `vtail` against an independent scalar implementation on 11,520 random and extreme samples found no difference; a deliberately wrong rotation constant in `vtail` makes the check raise, and with the check removed it changes the output (author's controls). (4) Twelve top-level definitions that nothing reachable from `run_request` uses (`process_fb`, `step_m`, `w7test`, `e16x`, `s1m`, `MAJm`, six constants: 1,663 bytes, by a static reachability analysis of the syntax tree) are removed, so that the new experiments fit the 64-KiB source budget; the output on the six requests above is byte-identical. Their scope and limits are those of Part II Appendix Y.
- `fe-lemma-g16` (new; `experiments/fe_lemma.py`, SHA-256 `f415643abdb1ec184f9d6878e66fe4b815bc98a8b0793a9b3bea69325675a5bf`, comments removed except the header; the same file serves `fb-swar-r38` below). It EXECUTES the main scan of the subgroup front end of Section G2: the register file with at most 32 live 256-bit registers, the P-side build (411 operations), the Q-side build (1,388), the class passes, the kernel blocks of six, four, two or one vectors with the shared word `W1`, the rotating Q tier and the hit test `0x8000 - (t & 0x1BF8)`, and a lane-carry check on every packed addition, with every operation counted as in Appendix G-B. It runs on chaining values seeded by the organizer (SHAKE-256 of the experiment id and the trial seed) and compares the hit set of the vector program with the scalar definition `t(a0) = (Hr + 5 - F(a0)) mod 2^13 in [0,8) U [7168,7176)` on all 32,768 values of each subgroup it runs. Trials 0 to 4 run one subgroup each: a seed value; an edge value `eps = 4095` (one pass of eight vectors: blocks of six and two); chaining values built so that the class boundary falls inside a vector at `p* = 50` (a mixed vector, 9 vectors in the two passes), between two vectors at `p* = 80` (passes of 5 and 3 vectors: blocks 4 + 1 and 2 + 1, a block of one vector) and at `p* = 96` (passes of 6 and 2 vectors). Trial 5 runs the production path over eight consecutive subgroups of the order of Appendix G-B (two Q sides, one shared by subgroups of equal `Hg`). A token pair (two distinct 128-byte messages that are not a collision) is returned for a trial only if the vector program found exactly the hits of the definition on every value, no lane addition crossed a lane, at most 32 vector registers were live and the executed operation count equals the closed form of Section G2; a returned token shows that the organizer's execution of this source took the branch that returns it (the checks are participant code), and the counts reported next to it (hits, operations, peak registers) are untrusted participant numbers. The program text is the main scan of `fe_group.py` without the hit path (lane decoding, the hit buffer, the flush, the extraction of `rowb`, `idx` and `PHI`), the probe, the claws and the table build, which the organizer does not execute. Like the parent's experiments it observes no collision.
- `fb-swar-r38` (new; the second part of `experiments/fe_lemma.py`, one program of 21,450 bytes for both new experiments; the experiment id selects the part). It EXECUTES the first-block program of Section G2b: batches of four lanes on 64-bit slots, one random 256-bit word per step from SHAKE-256 of the experiment id and the trial seed, the 38 steps with the schedule, the class word and the class test, every operation counted, with the 16-register and slot-carry assertions. Trials 0 to 5 run 40 batches (160 first blocks) each. A token pair (two distinct 128-byte messages, not a collision) is returned for a trial only if the final state of all lanes of all batches equals the scalar compression (`ref38` in the source: steps 0 to 37 and the feed-forward), the class flag of every lane equals the scalar class test, the executed count of every batch is 2,412 and no slot carry or register overflow occurred; as for `fe-lemma-g16`, the counts next to the token are untrusted. It does not execute the front end, the probe or the claws.
**Participant checks of the front end** (run by the author; `fe_group.py`, Appendix G-B; not organizer-run).
1. `python3 fe_group.py selftest`: for random chaining values and subgroups, the set of hits found by the counted machine equals the set of all 32,768-value `a0` of the subgroup for which the scalar definition (`RefCV`, the parent's `F`) gives `t in [0,8) U [7168,7176)`; every flushed record equals the scalar definition (`rowb = yp >> 13` with `yp = Hr + 1029 - F(a0)`, `key = (yp + 11) & 15`, `nphi_t4`, `idx`, and `PHI = F(a0) - a0 - K2E5`, computed by the independent route `RefCV.PHI`); the executed main-scan operation count equals the closed form; every lane event, fire overhead and flushed record is within its stated bound when it occurs; the overflow path of the hit buffer is forced with a capacity of 3 records and still returns the same hit set. `python3 fe_group.py full n` runs the production path (all 32 subgroups through `scan_cv` in the order of Appendix G-B, Q sides shared between consecutive subgroups, hits handed over through the buffer and the flush) against the scalar reference on all 2^20 values of the window for `n` chaining values.
2. A large run (`massive3.py`, not shipped: for each chaining value the same `check_group` on each of the 32 subgroups and the production check `check_cv_full`, over chaining values from SHAKE-256 and 64 edge-case chaining values with `eps` at 0, 1, 255, 256, 1024, 2048, 3072, 3840, 4094, 4095 and all-zero or all-one words): 1,500 chaining values (64 edge cases and 1,436 SHAKE-256 chaining values), each through the 32 subgroups separately (48,000 (chaining value, subgroup) pairs) and through the production path (all 32 subgroups at once), 3,071,285 hits (the same hits as the 3,071,285 of the previous program on the same chaining values): no mismatch of the hit set, of `rowb`, `idx` or `PHI` with the scalar definition in either run; the executed main-scan operation count equals the closed form in every case; every lane event, fire overhead and flush is within its bound (maxima 33, 41 and 26 for the lane events, 14 for the fire overhead; every flush equals `flush_cost(n)`); mean hit path 65.9 operations per hit; at most 27 live vector registers in the kernel and the hit handler, 20 in the flush.
3. Lane and slot assertions (`add16`, `sub16`, `add32`, `add64`, `sub64`) and the 32-register assertion are executed on every instruction of every run above; none fired. The kernel and the hit handler peak at 27 live vector registers, the flush at 20, the P build and the Q build at 16. The first-block program, run by the author on copies of the experiment source, matched the scalar compression on every lane of 2,000 batches and of four batches of extreme words. Negative controls (copies of the source on the host): a wrong rotation amount in `Sigma1`, a missing register move or an operation count off by one makes `fb-swar-r38` return no token, and an inverted hit flag makes `fe-lemma-g16` return none.
**Run inventory.** Every run whose number is used in this filing is listed; the other development runs (window scans by sampled G mass, the head-dependence study, earlier builds of the front end) set no charged number. Sources are in Appendices G-B and G-C. Every measured constant charged in the ledger comes from a bounded-memory static single-thread run.
| quantity | program and run | result used | other runs of the same quantity |
|---|---|---|---|
| `G(G16)` | `gslice.c`, 128 static single-thread processes over disjoint ranges of 64 slices covering the 8,192 slices once | 2,057,466,239,904 | the OpenMP run of the same program (one run, all slices): same total; `gexact.c` (first implementation, list of `C12` in memory, not shipped): same total; control: `gslice.c` on the parent's SEL gives the parent's exact 2,051,404,269,120 |
| window selection | `gsel_bounded.c` (source not reproduced: the window sets no charged number, `G` is exact for any window), 8 static single-thread processes of 128 groups each (`VmHWM` 708 kB) | the 16 groups of G16 (ranks 1 to 16) | the first scan (stored list of `C12`, 4 MB subsample): the same 16 groups |
| `F7R` (charged) | `f7direct_sm.c`, 1,980,000,000 draws in 44 static single-thread processes (disjoint seeds), mean 0.118988987 (se 9.91e-07) | `F7R = 0.1189866`, `F7R_HI = 0.1189913` | OpenMP run, 4 x 10^8 draws, seed 32: 0.118994020; `f7rb_sm.c` mode 1 (Rao-Blackwell, 2 x 10^8 draws, 512 MiB bitmap, cross-check, source not reproduced): 0.118989441; controls on the parent's window (RB mode 0, 10^8 draws: 0.119339090; `cls_k6`, 10^8 draws: 0.120602); a xorshift64 build, discarded |
| H8 panel (charged) | `msample4_sm.c` modes 0, 1: seeds 101..168, all 68 completed, 25 x 10^6 pairs per side | `MSG_LO = -0.0016` | the first panel (OpenMP, `C12` in memory, same seeds): profile counts 258,509 (G16) and 257,939 (W9), log2 ratio +0.0032 (standard error 0.0040); xorshift64 panel of the same 68 seeds, discarded |
| H9 panel (charged) | `msample4_sm.c` modes 0, 2 (one class draw per good pair): seeds 201..300, all 100 completed, 25 x 10^6 accepted pairs per side | `MSG_CLS = -0.0070` | the first class panel (100,000-draw loop, OpenMP, not the online law): profile counts 380,377 (all cv0) and 379,380 (class); xorshift64 panel of the same 100 seeds, discarded |
| extra lane hits (Section G9) | `census.c`, 512 static single-thread processes (each enumerates all `2^32` words; `VmHWM` at most 880 KiB), merged by `merge_census.py` | 56 covered words with a second lane hit, 8 genuine; 50 rows below the guard | none (one run; control: it reproduces the parent's covered, removed, retained and `multi_preimage` counts) |
| row schedule (Section G5) | `rows_schedule.py`, one process, 7 s | 524,288 values of `rowb`, 0 mismatches against the parent's reads, mean `18,933,625 / 524,288 = 36.1130`, maximum 76 | none |
| front-end checks | `fe_group.py selftest`, `full 1`, `massive3.py` on the final bytes | Section G7 items 1 to 3 | runs on earlier builds (before the hit buffer and the itemised driver charges), superseded and not reported |
**Selection and independence of the measurements.** The seeds of the panels are consecutive integers fixed before the runs (101..168 are the seeds of the parent's panel); no seed was skipped or repeated. The charged panels are the second set of splitmix64 panels: the first set (OpenMP, `C12` in memory) was replaced because its class side did not sample the online law (Section G4) and its memory was not bounded, after the cause was found by reading the sampler, not by looking at the numbers; the first set's all-`cv0` side and the window comparison are statistically the same experiment as the charged one and give profile counts 258,509 (G16) and 257,939 (W9), log2 ratio +0.0032 (standard error 0.0040) for H8. The discarded xorshift64 runs (Section G4) were discarded because the direct F7 estimator disagreed with the Rao-Blackwell estimator and the disagreement was traced to the generator; their H8 and H9 panels (log2 ratios +0.0068 and +0.0006; one-sided 99% lower bounds -0.0025 and -0.0071) differ from the numbers charged (-0.0016 and -0.0070) by 0.0009 and 0.0001 bit, the discarded ones being the more conservative, so discarding them moved the claim by at most 0.0010 bit. Both sides of a panel seed start from the same generator state, so their counts need not be independent. The charged bounds use the larger of the independent-sides standard error and the paired one (delta method on the per-seed pairs): H8: independent-sides standard error 0.004020, paired per seed 0.004079 (used), sample covariance of the per-seed counts -236; H9: independent 0.003309 (used), paired 0.003263, covariance -135. The per-seed counts are in Appendix G-C and are consistent with independent Poisson counts: the dispersion index (the sum of squared deviations from the mean, divided by the mean and by the number of seeds minus 1) is H8 window G16 0.809 (z = -1.10); H8 window W9 1.124 (z = +0.72); H9 all cv0 0.935 (z = -0.46); H9 class 0.940 (z = -0.42). No holdout and no correction for multiple comparisons is claimed; the two bounds of H8 and H9 are separate one-sided 99% bounds; the organizer cannot reproduce the panels (they need about 10^9 samples, and the executor runs one CPU for 20 seconds). The claim treats the provenance of these numbers as the declared premise H10.
**Evidence boundary.** Everything stated about the success probability rests on the declared heuristics. The organizer executes the main scan of the front end (about 40% of the work of a kept chaining value, Section G2), the first-block program (Section G2b) and the parent's two bounded controls; the new measurements (G, F7R, H8, H9), the hit path, the closed forms of the expectations and the memory layout are participant-produced (exhaustive for G and for the census of Section G9, Monte Carlo for the rest, with the stated errors), cross-checked as listed in the inventory.
## G8. Removed archives, limitations and open risks
**Removed archives.** The parent's proof contains four encoded blocks that are not readable text: Appendix V (81,789 characters: base85 of an xz archive of 38 development sources and 12 support sections; decoded size 247,022 bytes, SHA-256 `e39d6ff58771f977f17b6efadc6760a9e7eefb2c947dd02e62a9f59ec8179731`), Appendix T.5 (53,204 characters, the `H7PACKET` frames), Appendix ZV.5 (14,280 characters: base64 of an lzma archive of the five zero-libc witness sources, SHA-256 `407bb5f50cf50f48c3e7494be4f4102e64007f3839141a273eb2ed5a605988a7`) and Appendix U.5 (2,792 characters: base64 of an lzma archive of `compact30_native_witness.rs`, the native witness of an earlier compact-record layout, decoded size 5,922 bytes, SHA-256 `53166da80d544ccf8395d0e6a4df3c6315b220e3850a4e4040d80f8b2ac064ef` of the decoded source). A reviewer cannot read them and the judge evidence of a package has a fixed budget, so they are not reproduced; in Part II each block is replaced by a marked note that keeps its size and hash. **Three sections of the archive are reproduced.** `support-8` and `support-9` are the registered support of H3-P1 (the 24-chaining-value panel and the registered dependence tests) and of H2-P1 and H2b (the registered q3 runs, the paired P1 runs and the two transfer premises); `historical-13` is the parent's Section 13, the full-scale development record of the u-table, with the H7 panel (the forced-bit events of rows 17 to 21 of 667,218,763 claws and 9,185 good pairs, split by the retention of their bucket). They were decoded from the parent's block (the SHA-256 of the decoded archive equals the hash recorded by the parent, and each section matches its own recorded `source_sha256`) and stand verbatim in Appendix G-D. What stays omitted, and what Part II means where it says that something is "retained in Appendix V" or "in the archive" (the parent's archive): the per-seed records of the q3 level runs and the registrations and run records of the paired q3 study and of the H3-P1 panel (the parent's Appendices P, H, Q and R.1), the other nine support sections (among them the historical H8 and H9 panels, `support-3.7` and `support-3.8`, and the parent's earlier allowances and checks), the development sources `AS01` to `AS38` and the H7 file tree. Those records are inherited as the parent's evidence; this filing adds no measurement to them and claims none. The Phase F witness source (Appendix D8-B) is readable text and is kept.
**Limitations and open risks (stated, not resolved).**
1. *Inherited premises.* H1, H1-P1, H2-P1, H2b, H3-P1, H4a, H4b, H5', H6 and H7 are the parent's (the parent's premise H3B on the mean cost of step 3b is not used: Section G5 charges every call its maximum), unchanged and with the parent's limitations: no organizer experiment measures `q3r0` (about 2^-71 per good pair), the within-chaining-value dependence, the retention law or the success frequency. The time of this filing is conditional on all of them in exactly the way the parent's is. H4c is the parent's allowance premise narrowed to what the claim covers (item 11).
2. *New premises are the parent's premises at new values.* H8 and H9 are re-measured on G16 and charged at their one-sided 99% bounds, but the transfer from the measured message-profile ratio to the deep state acceptance is the parent's declared premise, and H9 conditions on a chaining-state word while the observations count message profiles. There is no observation of the deep state acceptance on G16; the sensitivity is 0.99 bit of `time_log2` per bit of the factor (Section G4). The window was selected by sampled G mass (a first-rows condition) before F7R, H8 and H9 were measured on it; the exact G count does not depend on the selection.
3. *Two measurements of the parent's class rate disagree.* Section G4: the parent's fresh `cls_k6` control disagrees with the older bounds in its own ledger program, mine agrees with the older, and the parent's `cls_k5` value (0.11968) is 0.29% above mine on its own window (0.11934). This filing uses its own measurements. A 0.3% error of the class rate changes `time_log2` by 0.004 bit: if the parent's value were right and ours 0.3% too low, the claim would be conservative by that amount; if ours were 0.3% too high, the claim would be optimistic by it.
4. *Cost conventions for packed 16-bit lanes and narrow tables.* The front end prices a 256-bit addition of 16 packed 16-bit lanes as one operation. It is correct only because no carry crosses a lane boundary (Table L, asserted on every executed addition); the same convention is used by the parent's split16 recovery. A narrow table entry costs one address operation and one access, as in the parent (`S0_LO`, `SCTAB`, `CTZ8`). The flush and the first blocks use the same convention for four 64-bit slots (Section G2b): plain 256-bit additions asserted not to carry across a slot, a rotation done as three right shifts of the doubled word `x | x << 32`, and no lane-wise operation. The cost model fixes no register limit; the counted machine tracks only the vector temporaries and asserts at most 32 of them (items 14 and 15), and the hand-over of hits to the probe through a buffer is priced so that no live vector has to be saved around the probe except when the buffer is full.
5. *Program text and the complete executable.* No complete executable of the attack exists, here or in the parent: the parent's native witness covers the table-build phase only. That all phases fit in the 259 pages is the parent's premise H6, inherited; Section G6 shows that this filing does not make it harder (the region of this filing is three pages larger than the parent's and holds this filing's objects and the text of its programs, at most 1,915 instructions by a static count: at most 28,725 B at 15 B per instruction against 30,176 B free). The count is of a counted program, not of a native build, and the counted machine is a Python model: loops and scalar work are priced by itemised constants (Section G2), not by an assembled program.
6. *Hit path.* The per-event bounds (33 for the lane event and 14 for the fire overhead, +21.25 for the hand-over, +8 in the mixed vector, 40 per wrong-class lane, and `17 + 49 ceil(n / 4) + 9 n` per flush of `n` records) are worst-case path costs asserted when each event occurs; the numbers of events are expectations under H1 (every lane evaluation hits with probability exactly 2^-9). The mixed-vector and wrong-class terms are exact expectations over `eps` of the assigned charges. The probe that consumes the hand-over is the parent's and is charged as in the parent.
7. *Development memory.* See item 11.
8. *No collision witness.* No collision of sha256-r38 is found or asserted. The experiments return token pairs that are not collisions.
9. *Participant-run measurements (premise H10).* The exact count `G(G16)`, the census of Section G9, the F7R estimators, the H8 and H9 panels and the hit-path counts are produced by programs the organizer does not run; only the main scan of the front end, the first-block program and the parent's two bounded controls are organizer-executed (Section G7). The inventory of Section G7, the control runs on the parent's window and the Poisson dispersion of the per-seed counts support the statement that the numbers are what the committed programs print; they do not make them organizer measurements, and no holdout is claimed.
10. *Extra lane hits (premise H11).* The mean claw cost carries the factor `1 + 40 / 469,854` (Section G9). It rests on an exhaustive census that is participant-run (H10), and on the uniform target of a claw (H1, as in `ca`); without that uniformity the extra work could raise the expected work per first block (`wbar`) by up to 7.8% (+0.108 bit). The deterministic cap does not use it.
11. *What the claim covers: development computations and studies.* The claim covers the attack: its advice (1,536 B), the constants it reads and its online phase, and the computations that produce them. These are the parent's phases A to E (the P8 pair and its Step-1 solution, the fill ratio `R*`, the window and class checks: `sfs_1m.c`, `gmass_1m.c`, `fillr2_1m.c` and `msample_1m.c`, `VmHWM` at most 724 KiB, Appendix ZV.4; the full-scale searches of phases A and B are the declared premises H4a and H4b) and this filing's window scan, exact count, estimators, panels and census (Sections G3, G4 and G9: static single-thread C processes, `VmHWM` at most 880 KiB, declared arrays at most 512 KiB). Their time lies in the allowances `A_C`, `A_S` and `DEV`, and each of these processes had a peak resident set below 1,048,576 B (2^20 B, below this claim's envelope of 1,060,864 B); the arena of phase F is the largest object of the attack. The author's Python programs (the self-test and the large run of the counted front end, the row-schedule enumeration, the ledger program) check identities and closed forms and recompute the numbers of the ledger; no measured constant comes from them, and the claim covers neither their time nor their memory. The large-memory runs of this filing (Section G6) and its design work (Section G7: window scans by sampled G mass, the head-dependence study, earlier builds of the front end) are cross-checks: they set no constant of the attack that a bounded-memory run above does not reproduce, and the claim does not cover them. The claim does not cover the lineage's studies of the inherited premises H1-P1, H2-P1, H2b, H3-P1 and H7: the q3 level, ratio and paired runs, the 24-chaining-value panel, the H7 instrument, and the table-law, walk and stopping counts of the parent's earlier tables (Appendices T, U and AA, Appendix G-D). They are not required preprocessing or advice construction. The attack neither runs them nor reads their output, no advice byte comes from them, and what it takes from them is the value of the declared premises, from which `K` and the cap `V_MAX` follow by the arithmetic of Section G5; any larger `K` has at least the same success and needs no study, and the premises, with the studies behind them, only justify how small `K` may be. The claim states neither time nor memory for them. Several of them used more than 1,048,576 B (the H7 instrument: Appendix T), so the parent's statement that all its development computations peaked at 1,105,920 B or less is not repeated here. Where Part II says that such a study or a rerun is charged to, or inside, `DEV`, that is the parent's accounting of its own development, which it bounds below 2^59 target compressions in all (Appendix U.5); adding that much time to `N` would move `time_log2` by less than 10^-6.
12. *First blocks by a counted program (Section G2b).* The cost of a first block, 613 operations, rests on the counted program of Section G2b, an exact computation of the 38-step compression and the class test that the organizer executes against the scalar compression; its operations are charged at `1/C` each, as the cost model prices every operation that is not a call of the compression. The counts are executed counts of a Python model (no native build) with the conventions of the front end. A reviewer who prices a first block as the parent does (one call and 25 operations, 2,753) would raise `time_log2` by 0.0751 bit; besides it, only `K` (rounded up to a multiple of 4), `EXTR` and the cap `vmax` depend on this program.
13. *Parent entry points not reproduced.* In Part II Appendix X13 the bodies of twenty-three definitions of the parent's program are replaced by stubs that keep the size and a hash prefix of the body: the front-end functions superseded here (`bs_mask`, `bs_mask_rm`, `RM`, `bs_check`, `ledger`) and development entry points that measure or test and count nothing of the attack (`sel_rates`, `cls_rates`, `cls_msg`, `selftest`, `main`, `run_request`, `online_trial`, `dense_trial`, `wcv_obs`, `probe_exhaustive`, `probe_c1_exhaustive`, `column_parameters`, `cv_from_seed`, `spair_obs`, `r17`, `sm`, `g_draw`, `ref_claws`). Statements of Part II about their outputs are the parent's statements about its own program.
14. *Thirty-two vector registers.* The kernel keeps up to 27 256-bit vector registers live (Section G6) and the counted machine asserts at most 32, the number of `ymm` registers of an AVX-512VL machine (and of an SVE machine with 256-bit vectors). The cost model fixes no register file (and, if scalars and pointers had to share the vector registers, even 16 could not be assumed); the previous filing's assertion of 16 registers "only keeps the straight-line kernel free of spills". A machine with 16 registers would run blocks of at most two vectors: the kernel work of Section G2 would then be `563,736.1` instead of `486,889.44` operations per kept chaining value, `E_hit` would fall from 144,184 to 127,560 (a fire overhead of 6 instead of 14) and `time_log2` would be 0.0662 bit higher (the kernel alone, with `E_hit` unchanged: 0.0840 bit). At 16 registers the flush (20 live) would also reload a few constants per word (about 0.002 bit, not priced).
15. *Pricing of pointer accesses.* A load or store through a pointer register that counted operations advance, or at a constant offset from one (the load and store primitives take a base register and an immediate offset), is priced at 1; a table access whose address is formed from data at 2 (Section G2; the loop-indexed load of `Bg'` is priced at 2). The previous filing priced both at 2: a reviewer who does the same raises `time_log2` by 0.0148 bit (the same programs with every access at 2: `E_main = 513,075.9` and `E_hit = 152,504` instead of `508,163.4` and `144,184`); a reviewer who prices only the constant-offset accesses at 2 raises it by about half of that. The parent's own table reads and narrow loads keep their price of 2. The first-block program (Section G2b) keeps the price 2 for its 186 accesses per batch; at 1 the first block would be 46.5 operations cheaper (0.0017 bit).
## G9. Extra lane hits of the recovery: an exhaustive census (replaces the parent's "13 multi-preimage entries")
**The question.** A read of a retained entry that passes MASK64 unpacks `(u10, u_top4, res)` of the retained word `w` of its row, forms `Y = ((row << 13) | res) + 8175 = P(w)` with `P(u) = s0(u) - u mod 2^32`, and evaluates the 16 lanes `l = 0..15` of `recover_10_top4_v16` (Part II Appendix X13). A lane *hits* when `s0_hi == z_hi`. A hit costs 11 operations (the confirmation `P(u') == Y`), and a genuine preimage `u'` goes on through exact C1 and the post-filter like `w`. The lane of `w` always hits. The parent's counter `multi_preimage` (witness C, Appendix D8-B: `if (hits > 1) multi++`) counts the rows whose retained word has a second hit; it gave 13 at each of three starts of the epoch (Appendix ZV.4). The parent's text (Sections 3.2 and ZV.1) calls them rows with several valid `u`, which the census below shows to be wrong in most cases, and a count at three starts does not bound the count at the other `2^32 - 3` starts.
**Census (exhaustive).** The recovery of a row depends only on its retained word `w` (`u10`, `u_top4` and `Y = P(w)` are functions of `w`), and at every start the retained word of a row is one of the covered words of that row (`(P(u) - 8175) mod 8192 < 3`). `census.c` (Appendix G-C) enumerates all `2^32` words in each of 512 slices of 1,024 rows, keeps the covered words of its rows, runs the 16 lanes for each of them and counts; the processes are static and single-threaded, `VmHWM` at most 880 KiB. `merge_census.py` sums the 512 outputs, asserts that the slices tile the rows exactly once, that no word has more than one extra hit or one extra genuine preimage (the counters `maxx` and `maxv`) and the invariants of the last column. Totals:
| quantity | value | the parent's value |
|---|---:|---:|
| covered words | 1,572,864 | 1,572,864 |
| covered words in rows at or above the guard (removed) | 94,970 | 94,970 |
| rows holding a covered word / of these below the guard (`E`) | 500,109 / 469,854 | 500,109 / 469,854 |
| covered words whose own lane fails the test or the confirmation | 0 | `rec_mismatches = 0` |
| covered words with a second lane hit (`maxx = 1`: no word has a third) | 48 | - |
| of these, with a second genuine preimage (`P(u') = Y`; `maxv = 1`; 4 pairs, one pair per row) | 8 | - |
| rows holding a word with a second hit / of these below the guard | 44 / 40 | - |
| retained rows whose word has a second hit at the starts `0`, `0x9e3779b9`, `0xff357892` (unguarded rows) | 15, 17, 15 | `multi_preimage = 13, 13, 13` (at R* = 8175) |
The 52 rows (the last two are above the guard): 2797, 2801, 4430, 4432, 20077, 20081, 21966, 21968, 39574, 39576, 55062, 55064, 79078, 79080, 120118, 120120, 125206, 125208, 127502, 127504, 141541, 141545, 157029, 157033, 207557, 207561, 289061, 289065, 306006, 306008, 308655, 321238, 321240, 323887, 339406, 339408, 362710, 362712, 423574, 423576, 436933, 436937, 438767, 452421, 452425, 465671, 469485, 469489, 480534, 480536, 501989, 501993. The census reproduces the parent's counts (covered words, retained rows, the words removed by the guard: parent Section 3.1; recovery mismatches 0 and `multi_preimage = 13` at three starts: Appendix ZV.4, a C witness on the real table) with a different program; this tests the model used here (the first covered word that the scan reaches is retained; the lanes as coded in the witness).
**What follows.** At any start at most one word per row is retained, so at most 50 retained entries have a second lane hit, one each; rows at or above the guard are never read. (i) The cap of Section G5 charges 16 candidates per read by construction and does not use the census. (ii) The mean: a claw is a read of a retained entry whose residue matches (`ca = 160 E / 2^32` per value of `a0`, Section G5); under H1 the entry read is uniform over the `E` retained entries (the use of H1 that gives `ca`; the match counts of `RES_REP64` in Appendix X13 are 1, 2, 2 of the 8 main-window keys and 3, 2, 2 of the 8 next-window keys for the residues 0, 1, 2, so the claw rates of two residues differ by at most a factor 2), so a claw lands on an entry with a second hit with probability at most `50 / E = 1.065 x 10^-4`. If the claw then fires (3/16 of the claws pass the top-4 test of MASK64), the second lane costs at most 11 + 4 + 3 (confirmation, exact C1, loop control) = 18 operations and, if it is genuine, one more post-filter chain (`2.07` operations in the mean of Section G5, which is the part of `claw` beyond the `3/16 x 84` of the firing path): at most `5.45` in the mean against the `17.82` of a whole mean claw. Charging each of these entries one more mean claw is therefore an upper bound with a factor `3.3` to spare, which also covers the residue-class differences. The ledger multiplies `claw` by `1 + 40 / 469,854 = 1.0000851` (about 4 x 10^-5 bit). (iii) Sensitivity: without the uniform target of H1, if every one of the `18,340` claws of a kept chaining value landed on these entries, the extra work would be `99,893` operations per kept chaining value, which raises the expected work per first block (`wbar`, Section G5) by `7.8`%, that is `+0.108` bit of `time_log2`.
**Premises.** (1) The census program computes what it says: it is participant-run (premise H10); its source is in Appendix G-C, its outputs are in this section, and it reproduces the independent counts of the parent. (2) H1 for the target of a claw, as in `ca`. Both are declared in H11.
---
# PART II. The parent filing 64794aaa (inherited text; places superseded by this filing are marked `[G16: ...]`)
*[G16: Part II is the parent's proof as filed ("sha256-r38 D8 sparse-band direct table + D7 point law", live parent 79.73427), with exactly these changes: every place that Part I supersedes carries a `[G16: ...]` note; Sections 5, 10 and Appendix A show the values of this filing (the parent's values are named in the notes); the encoded archives are replaced by marked notes (Section G8), except that the sections `support-8`, `support-9` and `historical-13` of the archive of Appendix V are reproduced verbatim in Appendix G-D; Appendix Y states the experiments of this filing. All other text, including every premise H1 to H9 in the form declared by the parent, is unchanged. The summary immediately below is the parent's own: its score, `K`, `N`, arena figures and "controlling ledger" are the parent's and are superseded by Sections G0 and G5. Where Part II says that the claim charges 2^20 B or `memory_log2_bytes = 20`, that is the parent's statement: this filing charges 1,060,864 B, `memory_log2_bytes = 20.01681` (Section G6).]*
[G16: this summary is the parent's, kept for its description of the sparse-band table and of the arena; its ledger bullets are replaced by the values of this filing (Sections G0 and G5). H8 and H9 are charged at their one-sided 99% bounds on the window G16 (Section G4), not at measured points; the fused split16 recovery is result-identical; the row-21 widening credit of the parent (`s_low = 0.00347`, premise H2-W21-widened-q3) is NOT used: this filing takes `s_low = 0`.]
The 19-bit row space is split into sixteen aligned 32,768-row bands. Exhaustive
enumeration at the frozen `R*=8175` gives the smallest occupied band at index 15:
`98,282` covered values and `31,310` retained rows. D8 excludes that band from row
`492,624` onward, but allocates its first `1,104` rows: band-15 exclusion is a
**cost choice, not a structural limit**, so a prefix of the band is legal and it
fills the arena to exactly `250` pages. The active table therefore has `1,477,894`
covered values and exactly `469,854` retained rows. It is physically compact: only
rows `0..492,623` are allocated.
The already-charged sparse-band test rejects every row `>=492,624` before an
address is formed, both while building and while probing. [G16: the probing side of this sentence is not used. The parent's counted probe charges no operation for the test (its row computation is `19 ROWJ 2` and its reads are `READC1 5`); this filing prices it through the row schedule of Section G5.] Empty is encoded as
zero and occupied residues 0, 1, 2 as codes 1, 2, 3. The residue mask is
permuted accordingly, so the online load, mask, branch, unpack and recovery
operation counts after that guard are unchanged. [G16: the counted Python of Appendix X13 is the parent's earlier encoding (the record field `res` holds 0, 1, 2 and `EMPTYT = 3` marks an empty record); the witness of Appendix D8-B stores the D8 code `res + 1` (empty 0). The two differ by a constant only. With the code, the online reader forms `Y = ((rowj << 13) | code) + (R* - 1)`, the same shift, OR and add as the counted `Y = ((rowj << 13) | res) + R*` (3 operations) with `R* - 1 = 8,174` in place of `R* = 8,175`, and `code = (d >> 4) & 3` is the same two-operation field extraction as `res`; indeed `g = P(u) - R* = (row << 13) | res` and `code = res + 1 <= 3 < 2^13`, so `((row << 13) | code) + (R* - 1) = g + 1 + R* - 1 = P(u)` modulo 2^32. The `- 1` in the decoder of the witness turns the code back into `res` before it forms `Y`; an online reader that keeps the code folds that subtraction into the constant, as above. The mask permutation is the parent's (Lemma B''-u10). The operation counts of the unpack, of `Y`, of the prefilter and of the recovery are therefore those of the counted program under either encoding.]
The exact controlling ledger of this filing is:
- `K = 11,618,209,548,244`, `N_CV = 49,899,830,047,782,914,228,224`;
- `N = 1,998,779,495,399,580,861,095,707,864` primitive operations;
- `log2(N/2728) = 79.2775499562225736136996656180927017302961967595822889238637691576162...`;
- success lower bound `0.3900000000000573987347737910...` (parent Section 7 with the constants of Section G5);
- requested allocation `1,036,288 B` (the parent's 1,024,000 B plus three pages, Section G6); page-rounded mapping `1,036,288 B`;
- complete mapped envelope `1,060,864 B` (259 pages), charged memory `1,060,864 B`, `memory_log2_bytes = 20.01681`;
- upward claim `time_log2 = 79.27755`; rounded-field scalar **`79.29436`**.
The zero-libc witness embedded verbatim in Appendix D8-B (SHA-256
`d49a2ed4d0ad43eb0f6b3e04d25997d94381b3c8491a3aa82b235395da884c86`)
allocates the compact
arena and exhaustively rebuilds the `2^32`-word table and checks recovery. Its
requested arena is exactly `985,248 + 32 + 19,904 + 1,024 + 8,192 + 9,600 = 1,024,000`
bytes. Linux rounds that one mapping to exactly `250` pages = `1,024,000` bytes. Adding
the filed two image pages and four stack/argument pages gives `256` mapped pages
= `1,048,576 B`, exactly the charged 1 MiB (`0 B` slack). This proof does not
use RSS or any demand-paging residency behavior.
## Notes on the memory arena and the inherited premises (parent text, informational)
[G16-SQ2: body not reproduced in this filing (parent l.282-287, 1132 bytes, SHA-256 341ee7cba44b...)]
## 1. Target and output
SHA-256 steps 0..37 on every padded block, the standard IV once, FIPS 180-4 padding, feed-forward, all eight digest words. The procedure outputs two distinct 128-byte messages m = M0||M1 and m' = M0||M1' with a common first block M0 (FIPS padding appends the same third block).
**Lemma 1.** Let cv = F_38(IV, M0). If the second-block computations of M1 and M1' from cv end with equal state words A34..A37, E34..E37, the digests of m and m' are equal. *Proof:* the second-block output is cv plus (A37, A36, A35, A34, E37, E36, E35, E34), and the third block is the same for both. m != m' because M1 and M1' differ in W7. Every output is therefore a collision of the target.
## 2. Data and the P1 pair
- **P8 (1a695f0b, transcribed as data).** The 38-step semi-free-start pair (PCV, PMX, PMY), the cells of rows 7..37 (`CELLS`: for A, E, W the mask of fixed bits, their values and the XOR difference), the '+' pairs (`PQE`, the printed pairs except E18 = E17 at row 18) and the two-bit conditions (`X2`). S denotes the state words of the pair: A2..A15 and E6..E15 of member x (= PMX) and member y (= PMY). The program checks that PCV, PMX, PMY reproduce the pair and that step 3b accepts it (Section 12).
- **The P1 pair.** For a chaining value cv and two free words a0, a1, both members take A0 = a0, A1 = a1, A2..A15 and E6..E15 from S; E0..E5 and W0..W15 follow from the step equations (`variantW_P1`). W10..W15 are S's words; W0..W9 depend on (cv, a0, a1); W0..W6 and E0..E5 are equal in the two members. With a0 = A0, a1 = A1 and cv = PCV this is the P8 pair.
- **Row 16.** W16 = s1(W14) + W9 + s0(W1) + W0, so E16 of member x is E16x = C16 + W0 + s0(W1). From the step equations of steps 0 and 1, W1 = u := a1 + h(a0, cv) and W0 + C16 = F(a0) - u with F(a0) := Cc2 + a0 + k0(cv) + h(a0, cv) (Cc2 = 0x7af32e15; k0, h are written out in `cv_consts`, `hfun`), hence **E16x = F(a0) + P(u), P(u) := s0(u) - u**. S160 is the set of 160 words that pass every row-16 cell and condition of P8: the 20 heads `R16H` (all equal mod 2^13: head j is R16H[0] + 2^13 t_j with 20 distinct t_j < 2^19) plus the 8 offsets OFFS = {0, 1, 4, 5, 1024, 1025, 1028, 1029} (bits 0, 2, 10 free). A **claw** is a pair (a0, u) with F(a0) + P(u) in S160; every claw is a row-16 pass of member x, and a1 = u - h(a0, cv).
- **Post-filters.** For a claw, C1, C2, G and F7 retain exactly the accepted P8 definitions. A good pair passes all four. The counted chain uses Lemma D's six-operation partial `s0` and Lemma Z's zero branches: the C1 prefix is 6 operations and the later segment maxima are 13, 22 and 24. `pf_ref` evaluates the real words independently; historical participant controls and the current selftest report zero predicate mismatches.
## 3. The procedure: the u-table
### 3.1 The table and the epoch
The active table uses **sub-column coverage `C = 3` residues (`res in {0, 1, 2}` mod `8192`) x `492,624` rows x `L = 1` algebraic-compressed 16-bit (`uint16_t`) lane (`2` bytes/row)**. Rows `492,624..524,287` are rejected before addressing and are not allocated. The table payload is `492,624 x 2 = 985,248` bytes plus a `32`-byte terminal pad (`985,280` bytes total). Each 2-byte aligned bucket packs:
```
lane (bits 0..15), BYTE-SPLIT: low byte A = [u_top4: bits 0..3 = u >> 28][res: bits 4..5 = res in 0..2 or EMPTYT = 3][u10 bits 0..1: bits 6..7]; high byte B = u10 >> 2
```
[G16: this is the encoding of the counted program (Appendix X13). The D8 table of the summary above and of the witness (Appendix D8-B) stores the code `res + 1` with empty `0`; the difference is the constant `R* - 1` in `Y`, see the note in the summary of Part II.]
An **epoch** runs deterministically through all **`ustart = 0, 1, ..., 2^32 - 1`** (`N_E = 2^32 = 4,294,967,296` epochs, `K = 11,618,209,548,244` first blocks per epoch [G16: the parent's `K` was 11,535,656,978,041; Section G5]) at frozen alignment **`R* = 8175`**. Full coverage has `1,572,864` words; the pre-address band guard removes `94,970` (all of band 15 above row `492,623`), leaving `1,477,894`. The first matching `u` entering each remaining row is retained (`L = 1`), giving exact retained count **`E_D8 = 469,854`**.
### 3.2 The scan of one chaining value
[G16: step 1 below is superseded by Sections G1 and G2 (window G16, group front end); steps 2 and 3 are unchanged.]
For each `a0` of `SEL` (`2^20` `a0` in `W9`):
1. The tightened split-LUT bitsliced front end (`Section 3.5`) computes `F0(a0)` and tests probing threshold `t < COV_RES + 5 = 8` (`2^3`, equivalently `T[3..9] == 0` with `T10 == T11 == T12`) in `221` constant-time register operations per `256`-`a0` batch (`GBS = 221`, D6; `223` in the parent). Conditional on probing (`2 * 8 / 8192 = 16 / 8192 = 2^-9`), `22 + 17 = 39` operations (D7; `EXTRACT_BS = 22` using `256 B` `CTZ8`; `A0_PROBE = 17` = `a0 = B | l` 1 + `e0` 1 + `ch0` 2 + `S0_LO[l]` address and load 2 + xor 1 + `S1(e0)` 3 rotates and 2 xors 5 + `F0` and and 3 subtractions 4 + `y` 1; the parent's `F` 1 is no longer formed, Section 1 (g)) extract `a0`, `F0`, `yp = Hr + 1029 - F(a0)`.
2. **Probe (`C = 3, L = 1`).** From `u0 = (yp & 127) + 3`, `w = u0 & 7`, `c1 = u0 >> 3`, `c = c1 - 1`: either `c == 0` (`main` window, `off = 0`) or `w >= 3 and c1 == 0` (`next` frame-crossing window, `off = 8`). Across all `16` probing values, each of the `20` heads makes **exactly 1 read** (`20` reads/probe, `100%` interior to the single active sub-column `0`). The exact 256-entry `MASK64_LUT[(nphi_t4 << 4) | key]` replaces the product `RES_REP64[key] * C1_MASK16[nphi_t4]`, so the charged mask setup is `LAMSET = 4` (`shift`, `or`, address+load) instead of `7`; `ROWJ = 2 x 19 = 38`. [G16: in this filing the row computation of the 20 reads includes the sparse-band guard and costs 36.1130 operations in the mean in place of the 38 (row schedule, Section G5).]
3. **`MASK64` Tag + Coarse-`C1` + `3/16` Prefilter Read (`READC1 = 5`) and 16-Lane `split16` `u`-Recovery:** Each record is tested in `5` operations: load byte `A` `2`, `ror256(MASK256, A)` `1` (rotation count `A <= 255 < 256`, a plain v5 `shift or rotation`), `& 1` `1`, `bz` `1`; `MASK256` is the `MASK64` LUT word replicated four times, so bit `A mod 64` is bit `key6`. `MASK64` simultaneously enforces exact `res` match, rejects `EMPTYT = 3`, and enforces `(u_top4 + nphi_t4) & 0xf in {0, 1, 15}` (`3/16` of claws pass). On firing: unpack `6` (one 2-byte load of the contiguous record `d = A | B << 8` `2`; `u10 = d >> 6` `1`; `u_top4 = d & 15` `1`; `res = (d >> 4) & 3` `2`), compute `Y = (((rowj << 13) | res) + R*) & M` (`3`), run 1-pass 16-lane `uint16_t` `recover_10_top4_v16` (`REC_OPS = 71`: `13` setup with the `SCTAB` load priced 2 + `47` vector + `11` confirm, yielding all matching preimages so all `13` multi-preimage entries are recovered without loss) [G16: `13` is the parent's counter `multi_preimage`, the number of rows whose retained word has a second lane hit at its three starts; Section G9 gives the exhaustive census over every start, in which few second hits are genuine preimages], check exact `C1` (`EXACT_C1_OPS = 4`: `E5 = (u - PHI) & M` 1 + test 3), and run `pf_tail` + `step3b` unchanged.
### 3.3 Lemma S: the selection is exactly uniform
**Lemma S (fixed-alignment form).** A word `u` is covered iff `(P(u) - 8175) mod 8192 < 3`, a fixed subset of `3 x 2^19 = 1,572,864` words. Every deterministic epoch `ustart in 0..2^32-1` retains `E(8175, C=3, L=1) = 500,109` entries (`witness_u10_1125m.c` & `fillr2_1m.c`). Under strengthened `H7`, averaged uniformly across all `2^32` tables `ustart` and uniform chaining values, acceptance is independent of coverage class and retention. This is a declared premise, not a theorem; rejecting it reverts to H8f.
### 3.5 The bitsliced front end: direct-t register program (binding) [G16: SUPERSEDED by Sections G1 and G2; body not reproduced]
[G16: the two paragraphs of this section (the parent's bit-sliced direct-t register program: bit planes `A_0..A_31` of a batch of 256 values of `a0`, executed on 16 registers of 256 bits by `bs_mask_rm` of Appendix X13, `GBS = 221` operations per batch = 70 scalar setup + 151 core operations; 238 per batch of 256 with the batch loop, i.e. 0.9297 per `a0`) are not reproduced here to keep the judge evidence within its size budget; they are superseded by Sections G1 and G2, and the parent's figures used in Part I are the ones named above.]
### 3.6 `MASK256` Tag + Coarse-`C1` Prefilter Read, byte-split rotate (`READC1 = 5`) and 16-Lane `split16` `u`-Recovery (`Appendix ZV.1`)
Every 2-byte single-lane record (`A = u_top4 | res << 4 | (u10 & 3) << 6`, `B = u10 >> 2`) is tested using the window mask `MASK256 = MASK256_LUT[(nphi_t4 << 4) | (off + w)]`, the 64-bit product replicated to 256 bits (`(ror256(MASK256, A) & 1) != 0`, `READC1 = 5` ops total):
- **Lemma B''-u10 (`MASK64` Exact Residue + Empty Rejection + `3/16` Coarse-`C1`):** Bits `4..5` of `key6 = d >> 10` index `res in {0, 1, 2, EMPTYT=3}`. Only residue slots satisfying `res + off - w in {0, 1, 4, 5}` receive a 16-bit copy of `C1_MASK16[nphi_t4]` (never slot `res = 3 = EMPTYT`). Inside each active residue, bit `t4 = u_top4` is set iff `(u_top4 + nphi_t4) & 0xf in {0, 1, 15}` â€” which covers BOTH `carry = 0` (`sum & 0xe == 0`) and `carry = 1` (`(sum + 1) & 0xe == 0`) into bits `28..31` with `0` false negatives (`16,384` exhaustive checks, `0` mismatches, exact `3/16` pass rate).
- **Zero Lane-Walking (`L = 1`):** `walk = 0` (`WT` and `H1W` are completely retired).
- **1-Pass 16-Lane `uint16_t` `split16` Recovery (`REC_OPS = 71`):** When `MASK64` fires (`3/16` of claws), the scan unpacks `(u10, u_top4, res)` (`UNPACK_PREF = 6`: one 2-byte load of the byte-split record, `u10 = d >> 6`, `u_top4 = d & 15`, `res = (d >> 4) & 3`), computes `Y = (((rowj << 13) | res) + R*) & M` (`3`), evaluates all `16` guesses `l in 0..15` of `u[10..13]` simultaneously across one 256-bit register of `16` `uint16_t` lanes (`13` setup + `47` vector + `11` confirm ops, `REC_OPS_MAX = 252` in `a0max`, recovering all preimages including all `13` multi-preimage entries) [G16: the cap `a0max` charges the whole downstream path (exact C1, post-filter, step 3b) of up to 16 recovered preimages per read, Section G5; the parent's `a0max` charged one; the `13` counts rows with a second lane hit, Section G9], checks exact `C1` (`4` ops: `E5 = (u - PHI) & M` 1 + test 3), and feeds `E5` into `pf_tail` + `step3b` (`Appendix X13` `selftest`: `0` mismatches).
### 3.7 The inherited SEL window and H8 [G16: SUPERSEDED by Sections G3 and G4; the parent's SEL and its H8 charge are retained as the parent's record]
SEL is the fixed 4096 selected 256-a0 sub-blocks of W9, totaling 2^20 a0, with the unchanged bitmap/hash in the program. Exact N12=53096854 and G_SEL=2051404269120 give the stated postfilter rate. The charged message factor is 2^-0.011821. H8 assumes the conditional state acceptance is independent of the selected sub-blocks given the message-difference profile. The complete original argument, exact counts, registration, paired message-profile/forced-bit records, confidence bounds and limitations are retained as Appendix V section `support-3.7`. The active `u10t4` (`C = 3, L = 1`) `cls_k5` geometry and deterministic full-cycle `ustart` iteration do not turn those historical measurements into new probability evidence.
### 3.8 The `cls_k5` kept CV class (`((cv0 >> 24) & 62) == 12`) and fresh `H9` evidence [G16: the class is unchanged; the F7 rates and the H9 charge below are the parent's, measured on SEL, and are superseded by Section G4]
Keep `((cv0 >> 24) & 62) == 12` (`cls_k5`: top byte `cv0 >> 24` in `{0x0c, 0x0d, 0x4c, 0x4d, 0x8c, 0x8d, 0xcc, 0xcd}`, a `2^-5` class under `H1`, `SELJ = 5`), trading `1` bit of `cv0` selectivity (`2^-6 -> 2^-5`) against a factor-of-2 reduction in first-block filtering while preserving high `F7` enrichment (`1.789x` uniform):
1. **Exhaustive `2^32` + Rao-Blackwell `F7` Rate (`f7_exact_rb.c`):** Enumerating `s0(w + D7c) - s0(w) == F7d` over all `2^32` words reproduces `|F7| = 287,309,824` (`match = 1`). Over `32,100,000` independent `G`-conditioned `Q` draws (`SEL x C1 & C2, G`), closed-form Rao-Blackwell averaging across `low24 in 0..2^24-1` (identical to 9 decimal places under both per-top-byte and `2^20`-subchunk densities) gives `cls_k5` mean **`0.119682943 Â± 0.000002915`**, with one-sided 99% lower bound **`F7R = 0.1196761`** (`99lo = 0.119676162`) and upper bound **`F7R_HI = 0.1196898`** (`99hi = 0.119689724`); controls match `cls_k6` (`0.120755220 Â± 0.000003022`) and exact uniform (`0.06689453125`).
2. **Pre-registered `10^8`-pair P8 Whole-Message-Profile Panel (`msample_k5_profile.c`):** Implementing `Appendix V`'s `AS38` (`msample.c`) good-pair rejection law over `4` seeds (`1..4`) x `25,000,000` = **`100,000,000` good pairs/side** over `SEL` gives `e16_fail = 0` on both sides, `ALL`: `dW23xor = 12,507,211`, `dW25 = 229,201`, **`profile = 15,257`** (`3864 + 3810 + 3759 + 3824`); `CLS_K5`: `dW23xor = 12,494,841`, `dW25 = 229,097`, **`profile = 15,205`** (`3890 + 3771 + 3753 + 3791`). Pooled log2 ratio **`R = -0.004925`**, `SE = 0.016532`, one-sided 99% lower bound **`LB_99 = -0.043385`**, conservatively charged at **`MSG_CLS = -0.0434`** (`H9` retains the unchanged conditional-state transfer premise; OpenMP was used solely for host throughput while single-thread `msample_1m.c` verifies `< 45 KiB` execution below the `1,024 KiB` D8 cap).
### 3.4 Pseudocode
[G16: in the pseudocode, the loop "for each sub-block of SEL ... extract it, F0, yp (V += 41)" is replaced by: for each subgroup of G16 (in the order of Appendix G-B) the subgroup front end of Section G2 records every hit in its buffer and hands (a0, rowb, idx, PHI) to the probe at the end of each subgroup, charging its counted work to V; the probe and everything after it are unchanged. The first block of each iteration is generated by the program of Section G2b (charged at its operation count instead of `C + 25`).]
```text
input: N_E = 2^32, K = 11,618,209,548,244 [G16: parent 11,535,656,978,041], N_CV = N_E * K, V_MAX, the advice (P8 constants and the 16 group descriptors of G16, 1,536 B) [G16: parent 9,600 B (SEL + P8)] (all D8 phases execute under the charged 2^20-byte resident bound).  V = 0 (work register)
for ustart = 0 .. 2^32 - 1:                                    # deterministic full cycle over all 2^32 ustart
    if V > V_MAX: halt (failure)
    use fixed alignment r = R* = 8175
    reset the 492,624 (2-byte uint16_t) records to EMPTY; for n = 0 .. 2^32-1: u = (ustart + n) mod 2^32; if (P(u)-R*) mod 8192 < 3, reject row >= 492,624 before addressing, otherwise insert (u10, u_top4, res) (Section 3.1)
    V += the epoch's counted work
    for j = 1 .. K:                                            # a first block
        if V > V_MAX: halt (failure)
        draw M0 (16 random words); cv := F_38(IV, M0)
        if (cv[0] >> 24) & 62 != 12: V += C + 25; next j       # the kept class (Section 3.8); one V add per first block
        the claw scalars of cv; Hr = R16H[0] - r
        V += C + 25 + 70 + 1,024                                # this first block and the kept chaining value's fixed work (+ front-end setup)
        for each sub-block of SEL (V += 7), its batch of 256 consecutive a0: the front end (V += its charge); for each a0 of the output mask:
                      extract it, F0, yp (V += 41), probe: nphi, WBL0, WBL1, the combined test on every read (V +=
                      the probe's counted work); a read with a fired lane: ordered lane tree; per C1-claw: E5 from s, the chain's
                      segments 2..4 (each adds its own cost to V); a good pair runs step 3b; if it accepts: output, halt
halt (failure)
```
The procedure draws only its own first blocks; each costs one compression, 16 random-word operations for M0, the 3 operations of the class test and 6 control operations (cap test 2, its single work-counter add 1, loop control 3), kept or not; a kept one adds the 70 operations of the chaining value's setup (the lineage's cv_begin 75 less its V add, cap test and loop, which are the per-block control above, plus Hr), inside the fixed part. No other first-block enumeration is executed, so none is charged.
## 4. Pricing (H5')
[G16: the table rows "per selected sub-block (`SEL`)" and "per probing `a0` (`16/8192 = 2^-9`): `EXTRACT_BS 22 + A0_PROBE 17`" price the parent's bit-sliced front end and extraction and are superseded by Section G2 (the front end costs `E_main` per kept chaining value and a hit costs `E_hit / 2,048`); the row "per first block, kept or not (`C + 25`)" is superseded by Section G2b (the first block costs the ledger's `FB`), the setup row of a kept chaining value gains `EXTR 32`, and every other row, including the reads, firing, recovery and post-filter rows, is unchanged, except that the row `19 ROWJ` of the probe (38 operations, no charge for the sparse-band guard) is replaced by the row schedule with the guard of Section G5 (36.1130 operations in the mean). The rows that show `SETUP 13` and `STEP3B 3,014` are the parent's earlier display: its Appendices AJ and AK set `SETUP_U10 = 6` and `STEP3B = 2,970`: Section G5 uses `STEP3B = 2,970` and replaces `SETUP_U10 + LAMSET` by 2 (Section G2). The row for exact C1 that prices step 3b at its mean (`842.361097`, premise H3B) is replaced by the maximum path `2,970 + 6` for every call (Section G5); H3B is not used.]
`collision-frontier-v5`, 256-bit word RAM: load, store, address, arithmetic, logic, shift, immediate and random word cost 1; compare-and-branch costs 2; a conditional branch reading a computed zero/nonzero word costs 1 (Lemma Z); `S0`, `S1`, `s0`, `s1` cost 8 except Lemma D's 6-op partial `s0`; CH costs 3; folded MAJ/CH costs 2; one target compression `C = 2728`. `Appendix X13`'s `selftest` verifies `counted scan ops (88,338) <= itemised charge (88,338)` identically.
| segment | operations |
|---|---:|
| per word `u` of an epoch: `u = (ustart + n)`, `s0` 8, sub 1, `- r` 1, `& 8191` 1, loop 3, `< 3` branch 2 | `17` |
| covered (`1,572,864`) and inserted (`500,109`): `row` 1, `load` 2, empty test 3, byte-split `pack` 8, two byte `store`s 4 -> `+18` (+`4` safety vs 22) | `+22` |
| covered and dropped (`1,073,243`) | `+9` |
| reset, per row (`524,288` rows x 5); epoch setup (`EPSET`) | `5`; `6` |
| per first block, kept or not (`C + 25`); per kept CV setup (`CVSET`) + the hoisted `HrK = Hr - K_cv` and `PHI0 = KFm - K2E5` plus the hoisted `Hrp1 = Hr - KFm + 1029` (Appendix AK) (`CV_HOIST = 3`) | `C + 25`; `70 + 3` |
| per selected sub-block (`SEL`): `7 / 256` per `a0`; tightened batch front end `GBS = 221 + 8 + 2 = 231 / 256` (D6: dead XOR removed, `HrK` hoisted); per-CV `CV_BS = 1,024` | `238/256`; `1024` |
| per probing `a0` (`16/8192 = 2^-9`): `EXTRACT_BS 22 + A0_PROBE 17`; window `SETUP 13 + LAMSET 4 + 19*ROWJ 38` (`MASK64_LUT[(nphi_t4 << 4) | (w | off)]`) | `39 + 55` |
| per bucket read (`20` reads/probe): `load 2 + ror256 1 + &1 1 + bz 1` (`READC1 = 5`) | `5` (x 20 = `100`) |
| `MASK64` firing (`3/16` of claws): `UNPACK_PREF 6 + Y 3 + split16 71 + exact C1 4` (fused split16 = `13` setup with the `SCTAB` load priced 2 + `47` vector + `11` confirm; exact `C1` = `E5 = (u - PHI) & M` 1 + test 3; `REC_OPS_MAX = 252` in `vmax`); `L = 1` means `0` walk (`WT` retired) | `84`; `0` walk |
| exact `C1` (`1/8` of claws): `PF_C2 13 + 22*P(C2|C1) + 24*P(C2 G|C1) + (q_pf_hi/P(C1))*842.361097` (`H3B`, `max 3014` in `vmax`) | postfilter + `step3b` |
## 5. The controlling ledger [G16: replaced by the values of this filing]
[G16-SQ2: body not reproduced in this filing (parent l.363-382, 1428 bytes, SHA-256 a3a082be86cd...)]
## 6. The post-filter law q_pf (H1-P1)
[G16: the rates quoted for the window SEL at the end of this section (`P(G | C1 C2, SEL) = 0.0368453386`, `q_pf(SEL) = 2^-15.0022`, `q_pf(SEL, cls_k5) = 2^-14.1630`) are the parent's; for G16 they are `0.036954217850`, `2^-14.1671` and Section G4's `F7R` (Section G5). The law itself is unchanged.]
Exact counts over all 2^32 values (own exhaustive program of the lineage): P(C1) = 1/8; |C1 and C2| = 53,096,854 (C1, C2 read only a1); for a0 in W9 the (a1 in C1 and C2)-summed count of G is 57,726,359,870,197, so P(C1 C2 G) = 57,726,359,870,197 / 2^58; |F7| = 287,309,824. Hence q_pf = 57,726,359,870,197 x 287,309,824 / 2^90 = 2^-16.1877.
**Why these rates bind the claws of the u-table (derived from H1).** For a uniform chaining value, F(a0) = Cc2 + a0 + k0 + h(a0) contains -cv[7] once (in k0) and h(a0) contains -cv[6] once (cv[6] enters k0 only through CH(e, f, g), inside F): so F(a0) and h(a0) are uniform and independent, and cv[0] is uniform given both. The table is fixed by the epoch, the claw's u depends only on F(a0) and the table, so **a1 = u - h(a0) is uniform and independent of the claw event**; C1 and C2 (a1 only) pass at the exact rates; every a0 of W9 has the same expected claw count (y is uniform for every a0), so the G rate of a claw is the W9-summed count above; and W7 = KK7c + MAJ(A2, a1, a0) - CH(E6, E5, E4) with KK7c = E7 - 2 A3 - cv[0] + ... is uniform given (a0, a1), so F7 passes at |F7|/2^32 (the lineage's statement "F7, averaged over a uniform chaining value, has probability |F7|/2^32 for any law of (a0, a1)"). H1-P1 is the premise that these rates hold for the claws the procedure finds; under H1 it is a consequence, and it is measured at full scale: the C port (Section 13) on seven chaining values, 778,357,004 claws, pooled C1 0.124995 (exact 1/8), C2|C1 2^-3.3380 (exact 2^-3.3379), G|C1C2 2^-5.9437 (exact 2^-5.9478), F7|C1C2G 0.0812 (|F7|/2^32 = 0.0669). F7 reads cv[0] and is strongly overdispersed across chaining values (per-chaining-value good-pair counts 605 to 2,495 on equal claw counts), so seven chaining values do not resolve its mean; the lineage's 24-chaining-value panel pooled 0.06618 (Appendix H.1), and the charge uses the exact |F7|/2^32, which holds in expectation over a uniform chaining value as derived above. **With the window (Section 3.7)** the same derivation holds with a0 uniform over SEL instead of W9. The G rate of a claw is then the exact SEL count, P(G | C1 C2, SEL) = 2,051,404,269,120 / (2^20 x 53,096,854) = 0.0368453386, and F7 stays at |F7| / 2^32. So **q_pf(SEL) = (53,096,854 / 2^32) x 0.0368453386 x 287,309,824 / 2^32 = 2^-15.0022** (W9: 2^-16.1877). With `cls_k5` (`Section 3.8`, `F7R = 0.1196761`), **`q_pf(SEL, cls_k5) = (53,096,854 / 2^32) x 0.0368453386 x 0.1196761 = 2^-14.1630`** (and step-3b cost at `F7R_HI = 0.1196898` uses `2^-14.1629`), which is the rate every success computation below uses.
## 7. Success probability
[G16: the formulas of this section are used unchanged with the constants of Sections G4 and G5 (window G16, `F7R`, the one-sided H8 and H9 bounds, `K`); numbers quoted below are the parent's and are superseded where they differ. In particular the paragraph "Which H8/H9 pair controls" describes the parent's point factors; this filing charges `MSG_LO = -0.0016` and `MSG_CLS = -0.0070`. The sentence of that paragraph that calls the point factors the conservative direction has the direction reversed: a more negative factor lowers the success probability and raises the cost, so the one-sided lower bounds charged here are the conservative direction. The row-21 widening divisor `1 - s_low` (`s_low = 0.00347`) of the formulas below is set to 1 in this filing (`s_low = 0`): its credit is not used.]
Let `X(u, cv)` be the number of accepted good pairs in one chaining value `cv` scanned against epoch table `T(u)` (`u in {0, ..., 2^32 - 1}`), and let `q3r >= 2^-71.4010` be the baseline good-pair acceptance probability (`H2-P1`).
**Which H8/H9 pair controls this filing.** Sections 3.7 and 3.8 also quote the *inherited full-population one-sided bounds* `2^-0.011821` (H8) and `-0.0434` (H9). Those are **not** the values this filing's success bound uses. The controlling pair is the **measured point factors** `MSG_LO = log2(257983/258427) = -0.0024808069401958...` (H8) and `MSG_CLS = log2(15205/15257) = -0.0049254950427398...` (H9), taken from the same registered panels (`10^8`/side `msample_k5_profile` for H9; the registered per-seed H8 records for `MSG_LO`). Both point factors are weaker charges than the conservative bounds (i.e. they claim *less* credit), so using them is the conservative direction for the attack cost; the `1.1122`-bit H8 sensitivity and the H9 one-sided width are therefore not relied on. This resolves the alternation: **every success computation below, and `claim.json`'s `H8`/`H9` heuristics, use `MSG_LO` and `MSG_CLS`.**
- **Average accepted count over `(u, cv)` (`H7`, including its explicit D8 retained-band scope):** Because every compact deterministic table `T(u)` has exact cardinality `|T(u)| = E_D8 = 469,854`, `E_{u,cv}[X(u, cv)] = 2^-5 * 2^20 * (160 * 469,854 / 2^32) * q_pf(SEL, cls_k5) * q3r * 2^(MSG_LO + MSG_CLS)` [G16: with `q_pf(G16, cls_k5) = 2^-14.1671`, `MSG_LO`, `MSG_CLS` of Section G4].
- **Deterministic Full-Cycle `ustart` Product Theorem (zero epoch-mixture gap):**
  1. For each fixed deterministic `u in {0, ..., 2^32 - 1}`, fresh i.i.d. first blocks (`H1`) make `{X(u, cv_{u,j}) >= 1}` i.i.d. with probability `p(u)`, so epoch `u` fails with exact probability `(1 - p(u))^K`.
  2. By per-table Bonferroni + linearity of expectation over all `2^32` tables `u`: `p-bar = 2^-32 sum_{u=0}^{2^32-1} p(u) >= E_{u,cv}[X] - 0.5 E_{u,cv}[X(X-1)] >= (1 - 2^-8.5) E_{u,cv}[X]` (`H3-P1`).
  3. Pointwise `1 - x <= exp(-x)` gives `prod_{u=0}^{2^32-1} (1 - p(u))^K <= exp(-N_CV * p-bar) <= exp(-N_CV * (1 - 2^-8.5) * E_{u,cv}[X])` with NO convexity direction reversal, NO mixture gap, and NO per-table `Lemma T` / `a-bar` upper bound (`1 - 2^-25` retained conservatively in `x13_u10.py`).
Inverting the widened rate (row-21 E widening, next paragraph) for `0.39` with the `2^-60` cap-failure margin uses `K = 11,618,209,548,244`, `N_CV = N_E * K = 49,899,830,047,782,914,228,224`, and overall success lower bound **`0.3900000000000573987347... > 0.39`** [G16: parent values `K = 11,535,656,978,041`, bound `0.3900000000000035...`]. **Row-21 E widening (this derivative; declared premise `H2-W21-widened-q3`).** The online rowtest at row 21 also accepts the alternative E21 cell n30u29 (XOR `0x60000000`, x30 = 1, x29 = 0: the same modular difference `-2^29` as the base n29 cell; the other E21 value bits unchanged; PQE and the row-21 two-bit conditions unchanged). The extra test (alternative value test 3 + alternative XOR test 3 = 6 operations) runs at most once per step-3b call. It is charged on the max path (`a0max` uses `STEP3B + 6`, program vmax +125,829,120, so `VMAX_ONE_CV = 69,403,078,410`, still below BUILD, OVER = BUILD) AND in the average path: the controlling claw term charges `STEP3B_MEAN + 6`, i.e. the test on EVERY step-3b call (an upper bound on its execution count), exact per_a0 +0.00000608836... (program ledger), so wbar = 55,366.13191456190918085.... The widened accepted event contains the base event, so q3r_widened = q3r / (1 - s), s = the share of widened acceptances that use the alternative cell. On the filed q3_P1 SMC (`experiments/a0p38.py`, `smc_replicate`, run with the widened row test; 2,464 independent replicates, 16 of them carry an alternative-cell success) the Z-weighted share is 0.00667. The ledger charges s_low = 0.00347, the one-sided 2.5% quantile of a nonparametric bootstrap over REPLICATES (the independent unit; B = 20,000), floored to 5 decimals. Recovering lam from the source stage-v2 bound `0.3900000000000009275720447621...` and setting lam' = lam / (1 - s_low), exact inversion of the success target gives `K' = 11,618,209,548,242`, success `0.3900000000000054938771...`; K' - 1 gives `0.3899999999999795414483...` < 0.39, so K' is minimal under the premise [G16: parent values `K' = 11,535,656,978,041`, `0.3900000000000035...`, `0.3899999999999722...`; the new values are recomputed in Appendix G-A with the constants of Section G5; this filing uses `K = 11,618,209,548,244`, the minimal `K'` rounded up to a multiple of 4, so that every epoch processes whole batches of four first blocks]. The embedded program's internal `ledger` keeps the inherited `Q3P1` (its legacy `ncol = 10` calibration asserts it); Appendix D8-A controls.
## 8. Inherited within-CV dependence premise H3-P1
H3-P1 gives E[J(J-1)]<=2^-7.5*E[J], counting one pair per endpoint-sharing group. Bonferroni then supplies 1-2^-8.5. The full argument and the original registered 24-CV panel are reproduced verbatim in Appendix G-D (section `support-8` of the parent's archive) [G16]. Finite restriction checks do not prove this premise. Historical participant-retained shallow control: utab-rows-r38 trial 6 (claim.json, H3-P1 extrapolation).
## 9. Inherited P1 q3 transfer H2-P1 and estimator validity H2b
Charge q3_P1=2^-96.0791 from the registered level-96.0133 and paired correction-0.0658; q3r=q3_P1*2^32/160=2^-71.4010. H2-P1 transfers this rate to good pairs, and H2b asserts estimator validity. Under the deterministic full-cycle `ustart` product bound of Section 7, neither `Lemma T` nor `a-bar <= 2^10 * q3r` is needed. The original registrations and the results of the registered runs are reproduced verbatim in Appendix G-D (section `support-9` of the parent's archive); the per-seed records (the parent's Appendices P, Q and R.1) are not reproduced (Section G8) [G16]. No current small experiment measures this rare event. Historical participant-retained shallow known-answer control: utab-rows-r38 trial 8 (claim.json, H2b extrapolation). This derivative charges q3r / (1 - s_low), s_low = 0.00347, for the row-21 E widening (Section 7, `H2-W21-widened-q3`). [G16: this filing takes `s_low = 0`: it claims no widening credit and does not declare that premise (Section G0, item 5).]
## 10. Memory (H6) and advice — D8 controlling schedule
[G16: the table and its pad are the parent's; the region after the table is three pages larger than the parent's 38,720 B (arena request 1,036,288 B = 253 pages, complete mapped envelope 259 pages = 1,060,864 B, memory_log2_bytes = 20.01681); its contents are those of Section G6 (the 8,192-byte SEL bitmap and the parent's front-end tables are gone; tables of 1,280 B, working storage of 4,704 B, 128 B of subgroup words, the flush constants and the data of the first blocks are in it).]
D8 allocates the first fifteen bands plus the first 1,104 rows of band 15, i.e. rows `0..492,623`. The exact arena layout is: table `492,624 x 2 = 985,248 B`; terminal pad `32 B`; inherited uniform LUTs `19,904 B`; SCTAB `1,024 B`; exact 256-entry MASK256 product LUT (each 64-bit product replicated to 256 bits) `8,192 B`; nonuniform advice `9,600 B`; total requested allocation `1,024,000 B`. The objects are contiguous and the LUT/advice region follows the compact table; there is no excluded-band hole. The arena uses one raw `SYS_MMAP` request, so there is no user-space allocator metadata; the page-rounded mapping is charged below.
Linux maps the request in exactly `250` pages = `1,024,000 B` (the request is already page-aligned, so the rounding is exact and `0 B` of the request is wasted). Adding the filed two image pages and four stack/argument pages gives the complete mapped-byte envelope `256` pages = `1,048,576 B`, exactly `2^20` (`0 B` slack). The claim charges exactly `2^20 = 1,048,576 B`, so `memory_log2_bytes = 20`. This bound counts allocation/mappings, not RSS, and does not depend on paging residency. Earlier D6/D7 arena and peak figures belong only to registered lineage and are not resource claims of D8.
## 11. Allowances and development
`A_C = A_S = DEV = 2^60` target compressions remain charged in full (`H4a-H4c`, `preprocessing_log2 = 61.58497`, `ALLOW = 9,435,509,593,702,435,651,584` ops = `0.3259%` of `N` [G16: this percentage is wrong in the parent; `ALLOW / N` is `0.000472%` for this filing's `N` and `0.000344%` for the parent's]). `sfs_1m.c` witnesses the fixed `< 512 KiB` bounded-memory solver architecture (`128 KiB` trail + `4,096`-slot `180 KiB` FIFO nogood ring); full unguided 38-step search runtime remains an explicitly disclosed exploratory time-allowance premise under `A_C = A_S = 2^60`. Single-thread `msample_1m.c` witnesses `< 45 KiB` Phase E memory for both `cls_k5` `G+F7` and P8 profile checks within `DEV = 2^60`. [G16: in this filing `DEV` bounds the computations that produce the advice and the constants of the attack (Section G8, item 11), not the lineage's studies of the premises; wherever Part II says that such a study or a rerun is charged to, or inside, `DEV`, that is the parent's accounting of its own development.]
## 12. Finite checks
`Appendix X13` (`x13_u10.py`) runs `selftest` and `ledger` (`SELFTEST PASS`), verifying: `|S160| = 160`, step-3b P8 pair (`3,014` ops), `16,384` exhaustive single-lane `MASK64` checks (`0` mismatches), `16,144` `u10t4` `split16` recovery + prefilter checks (`576` prefilter pass, `0` mismatches), tightened split-LUT bitsliced front end at `lim = 8` (`64` batches, `bs_gates_max = gbs_worst = 221`, `0` mismatches), `2` online (`U=2^20, NA=2^20`, `c1_claws_equal_ref = 1`, `postfilter_ref_mismatch = 0`) and `2` dense trials (`0` mismatches), counted scan ops `88,338 <= 88,338`, `SEL`/`cls_k5` rate checks, and `ncol=10` legacy calibration (`N = 288571296909245816569560843`, `True`). `Appendix ZV.4â€“ZV.5` embed and verify all 5 standalone zero-libc ELF witnesses and the fresh `cls_k5` `H9` panels (`f7_exact_rb.c` and `4 x 25M` `msample_k5_profile.c`).
[G16: the checks of the subgroup front end (self-test, 48,000 subgroup checks, executed counts equal to the closed forms) and the organizer experiment `fe-lemma-g16` are in Section G7.]
## 13. Historical 15-column full-scale evidence
Inherited historical census and H7 panels: the H7 panel and the table-law record are reproduced verbatim in Appendix G-D (section `historical-13` of the parent's archive); the retained-entry census is Appendix AA (their historical memory figures are superseded by `Section 10`) [G16].
## 14. Lineage and credits
[G16-SQ2: body not reproduced in this filing (parent l.413-414, 950 bytes, SHA-256 773d549ee290...)]
## Appendix A. Exact D8 sparse-band ledger [G16: values of this filing; the parent's are named in Section G5]
[G16-SQ2: body not reproduced in this filing (parent l.416-425, 700 bytes, SHA-256 d11bf4cb3477...)]
## Appendix D. The development sources of Section 13 (not shipped as experiments; reproduced unchanged from 55328d60 so the full-scale measurements can be audited; they use that filing's lane format and tag-only test)
[G16-SQ2: body not reproduced in this filing (parent l.427-434, 1597 bytes, SHA-256 f98e688b7771...)]
## Appendices P, H and Q. Inherited registered evidence
[G16-SQ2: body not reproduced in this filing (parent l.436-436, 448 bytes, SHA-256 1c382d0ee345...)]
## Appendix R. Historical A0-variant records
[G16-SQ2: body not reproduced in this filing (parent l.438-440, 1640 bytes, SHA-256 0df898ef2a21...)]
## R.5 and R.6. Historical memory measurements
[G16-SQ2: body not reproduced in this filing (parent l.442-442, 129 bytes, SHA-256 42b60772edf1...)]
## R.6D The signed-search cell as a rescheduling of the computation that found P8 [G16: body not reproduced; earlier memory schedule, superseded]
[G16-SQ2: body not reproduced in this filing (parent l.444-444, 584 bytes, SHA-256 925416e37132...)]
## Appendix S. The development sources of Section 3.7 (own code; not shipped as experiments; reproduced so the window's numbers can be audited)
[G16-SQ2: body not reproduced in this filing (parent l.446-455, 1641 bytes, SHA-256 3b4449e2e6de...)]
## Appendix T. Five-partition H7 execution and selected evidence
### T.1 Scope and exact output preservation
This appendix concerns the H7 instrument, not the online u-table algorithm. The direct base is ecfe5a97-323a-4321-9162-2068ff243fc7. The source development commit is ce326a1f8f75f87a6a903609b39a9723141ef055. Its full package-provenance SHA-256 is 30fdd5aa70812a206bfc6ad884c655365b08e8524cd120ade28d2a9d9d869cd8. Essential source, commands, receipts and a strict replay verifier are included below. [G16: the H7 instrument is a study of the premise H7, not a computation of the attack; the claim covers no time or memory of it (Section G8, item 11).]
Partition the 15 columns into [0,3), [3,6), [6,9), [9,12), [12,15). For each partition, replay u=ustart+n modulo 2^32 in the original order and retain only its buckets. A bucket's updates depend only on that bucket. It therefore receives the identical ordered subsequence, retains the identical first six words, and marks overflow on the identical seventh visit. The W256 layout and spare overflow bit are unchanged. The largest table allocation is exactly 3*2^19*32 = 41,943,040 bytes.
The build consumes no RNG output. Precomputing the three CVs before the passes preserves the original draws. Each query keeps its original CV/a0/window/head/side/lane identity and is processed in exactly one owning partition, including column-zero straddles and row wrap. It sees the same bucket and calls the same postfilter and row-trace functions. Integer counters add to the same totals; their source bounds are below uint64 wrap. Each logical claw is traced once. Hashing columns in order gives the original canonical table byte stream. Each column/CV event subsequence has its original order, so its separate digest is unchanged.
This argument is universal for the original fixed three-CV H7 computation. The numerical H7 panel in Section 13 is retained unchanged.
### T.2 Measured storage, maximum and limits
The approved five-partition run has cgroup peak 51,298,304 bytes, worker maximum RSS 51,724 KiB, wall 117.651776734 seconds and worker CPU 117.527843 seconds. Its native worker and meter share one fresh cgroup: memory.max=58,720,256, swap.max=0, pids.max=2, one CPU. Exit=0, timeout=false, oom_kill=0 and cleanup_complete=true. The complete conservative envelope adds 7,675,440 bytes for full mapped external runtime images, 4,194,304 for all retained experiment files and 2,097,152 for precharged observer/startup state and late I/O, totaling 65,265,200 bytes. This leaves 1,843,664 bytes below 64 MiB. The native observer is counted.
The scope is little-endian x86_64 Linux with cgroup v2 and the recorded build/runtime. The allocation and bounded working-state structure do not depend on the seed. The compact extraction plus its compiled programs fits within the same 4 MiB retained-file allowance.
| Phase / Cell | Status in this filing | Bytes |
| --- | --- | ---: |
| **Historical D7 All-Phases `<= 1,080 KiB` Sequential Schedule (`Appendix ZV`); the active schedule is D8 `1,024 KiB` (`Section 10`)** | **HISTORICAL** (`sfs_1m` `212,992 B`, `gmass_1m` `741,376 B`, `fillr2_1m` `544,768 B`, `msample_1m` `45,056 B`, `witness_u10_1125m` `1,105,920 B` max) | **`1,105,920`** |
| Retired predecessor `74ec8ef` cells (`H7`/`p8fam`/`Phase R`/`gmass.c`) | Retired historical schedule (`replaced completely by ZV.3â€“ZV.4`) | `51,298,304..136,433,664` |
*(Retired archival note: all `51..136 MiB` historical numbers in `T.2`, `W`, `Z`, `ZS` belonged solely to `74ec8ef` and are replaced by `Section 10` & `Appendix ZV`'s measured `1,105,920 B` schedule, charged in this D6 revision as `1,106,944 B` / `20.07816` / scalar `79.86086`.)*
### T.3 Repeated work remains inside DEV
[G16: the parent's accounting of the H7 instrument; this filing's claim does not cover it (Section G8, item 11).]
Each full five-partition run visits 5*2^32 = 21,474,836,480 words and performs 5*3*2^26 = 1,006,632,960 front-end a0 evaluations. It traces 333,509,526 logical claws once and obtains 4,005 good pairs, with zero scalar-reference mismatches. All five retained full runs, including the earlier 7+7+1 schedules, have identical logical counters, canonical table digest and all 45 column/CV event digests. The table digest is 34f91399f0d8c2d5c9cc499bed3a6f075cb5c6a555fbf1e9758e364751962c72.
All repeated scans, resets, traces, digest work, failed attempts and checks are charged to DEV=2^60. The source record has 171 native invocations, five full runs and 166 smaller invocations. Conservatively give each smaller invocation four passes of 2^24 words and four passes of three CVs of 2^16 a0. At most 80 buckets with six lanes are visited per a0. Even charging every possible smaller-run lane as a trace, the combined visit count is below 2^37, front-end count below 2^33 and trace/event count below 2^36. Straight-line bounds of 2^12 word operations per visited word, 2^16 per front-end a0 excluding its trace calls, and 2^20 per trace/event (including the 22-step trace, postfilters and streamed SHA-256 digest) exceed the explicit loops and standard 64-round digest computation. Table/file hashing and fixed initialization are smaller. Dividing by C=2,728 puts the concrete subtotal below 2^46 target compressions. Reserving 2^48 for this development line also covers the preparation, compilation, failed smoke tests and packaging checks.
### T.4 Selected evidence and verification
The full development packet contained 976 provenance-covered files and 171 mandatory native receipts. This candidate includes a deliberate 38-run subset: all 27 final bounded controls, the six-run initial LSan attempt including its failure, and all five complete production runs. Selected records, original source hashes and provenance commitments are retained and hashed.
The compact verifier requires this exact run inventory and every command/stdout/stderr/resource/memory-stat companion. The sole missing command is the documented initial LSan failure. The provenance file hashes every framed artifact and binds claim.json.
H7PACKET below contains the complete H7 file tree in bounded XZ/base85 form, with decoded size and SHA-256 commitments. The readable Appendix U verifier contains its decoder and the checks of the 38 complete record sets, sources and current-resource bindings.
No P8 solve, online construction, success claim or probability premise is replaced.
### T.5 Framed evidence artifacts
<!-- H7PACKET -->
```json
{"data":"[not reproduced in this filing: 53050 characters of xz-base85-v1; Section G8]","encoding":"xz-base85-v1","uncompressed_bytes":101664,"uncompressed_sha256":"2b6edef0cee4c9b2046656217a74645417445e3726f5a7db80e6e17d9bd935ad"}
```
<!-- ENDH7PACKET -->
## Appendix U. Measured ten-column compact restriction
[G16-SQ2: body not reproduced in this filing (parent l.486-517, 11875 bytes, SHA-256 1a2e3163cca5...)]
## Appendix V. Lossless inherited historical archive [G16: block not reproduced; three of its sections are reproduced in Appendix G-D]
[G16-SQ2: body not reproduced in this filing (parent l.519-524, 891 bytes, SHA-256 c0feed44e2bb...)]
## Appendix W. The P8 signed-search cell under the record-and-regenerate schedule (P8RR) [G16: body not reproduced; earlier memory schedule, superseded]
[G16-SQ2: body not reproduced in this filing (parent l.526-526, 487 bytes, SHA-256 1aec33aee02c...)]
## Appendix X13. Current `u10t4` (`C = 3, L = 1`, `MASK64`, `split16`, `GBS = 221`, `cls_k5`, D6) charged implementation, ledger and replay binding
[G16: this is the parent's program of record. Its bit-sliced front end (`bs_mask`, `bs_mask_rm`, the column tables built by `cv_consts`, the batch path of `scan_cv`) and its `ledger()` are superseded by Appendices G-B and G-A; its other functions (table build, recovery, probing, post-filters, step 3b) are used unchanged. The selftest and ledger outputs quoted in this appendix are the parent's statements about its own program. The bodies of seventeen definitions (five superseded by this filing and twelve development entry points that count nothing of the attack, listed in Section G8, item 13) are not reproduced, to keep the judge evidence within its size budget; each is shown with its size and the start of its SHA-256 in a marked line.]
The active charged implementation is the exact fused **single-lane `2 B/row` `u10t4` + `MASK64` + 1-pass `split16` + `GBS=221` + `cls_k5` + full-cycle `ustart`** source embedded below in plaintext and shipped as `x13_u10_point.py` (56,280 raw bytes, SHA-256 `b4c96c0f034fb7f1fe521635d3c3ec27f6deba82f2f280f4754b8fc02d07ceb7`).
**Fresh execution receipts (`python3 x13_u10.py selftest` and `ledger`):**
- `selftest`: `|S160| = 160 OK`, step 3b on P8 (`3,014` ops), `16,384` exhaustive single-lane `MASK64` checks (`0` mismatches), `16,144` `u10t4` `split16` recovery + prefilter checks (`576` prefilter pass, `0` mismatches), tightened split-LUT bitsliced front end at `lim = 8` (`64` batches, `bs_gates_max = gbs_worst = 221`, `0` mismatches), `2` online (`U=2^20, NA=2^20`, `c1_claws_equal_ref = 1`, `postfilter_ref_mismatch = 0`) and `2` dense trials (`0` mismatches), counted scan ops `88,338 <= 88,338` (this program: D6 with the counted `CV_HOIST` op, byte-split read, UNPACK 6 and fused split16), `SEL`/`cls_k5` sanity checks, `ledger time_log2 = 79.7826919`, `success >= 0.39`, `ncol = 10` legacy calibration `N = 288571296909245816569560843` (`True`), **`SELFTEST PASS`**.
<!-- BEGIN DB38_U10_C3L1_SOURCE d5b72db28428394c6bfc7180cd2b849ebdd555ae1f00c83252996222317b2d15 -->
```python

if not __debug__:
  raise SystemExit('assertions required')
import sys,json,hashlib,struct,math,random,zlib,base64
from decimal import Decimal as D,getcontext
M=0xffffffff;NR=38
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,
     0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,
     0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,
     0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
def ror(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return ror(x,2)^ror(x,13)^ror(x,22)
def S1(x): return ror(x,6)^ror(x,11)^ror(x,25)
def s0(x): return ror(x,7)^ror(x,18)^(x>>3)
def s1(x): return ror(x,17)^ror(x,19)^(x>>10)
def CH(x,y,z): return (x&y)^(~x&z&M)
def MAJ(x,y,z): return (x&y)^(x&z)^(y&z)
def trace(cv,w16,n=NR):
  W=list(w16)
  for i in range(16,n): W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M)
  A={-1-i:cv[i] for i in range(4)}; E={-1-i:cv[4+i] for i in range(4)}
  for i in range(n):
    E[i]=(A[i-4]+E[i-4]+S1(E[i-1])+CH(E[i-1],E[i-2],E[i-3])+K[i]+W[i])&M
    A[i]=(E[i]-A[i-4]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M
  return A,E,W
def compress(cv,w16,n=NR):
  A,E,W=trace(cv,w16,n); f=[A[n-1],A[n-2],A[n-3],A[n-4],E[n-1],E[n-2],E[n-3],E[n-4]]
  return [(cv[i]+f[i])&M for i in range(8)]
PCV = [0x95a24959,0xb4053f95,0x1bf0473e,0x1eab3b7c,0x650c63d3,0xe6493d3b,0xed004f1d,0xeb7eaad3]
PMX = [0xbd047e95,0x1dc94891,0x4bbe458b,0xc7dc3c0a,0x8b6235e1,0x9d7630ee,0x569da3a0,0x94ddb1c2,0x464e545d,0xa804c932,0xacecbe75,
       0xc8280172,0x9a4d6768,0x16139532,0xe00d6a99,0x5fb2827b]
PMY = [0xbd047e95,0x1dc94891,0x4bbe458b,0xc7dc3c0a,0x8b6235e1,0x9d7630ee,0x569da3a0,0xb4ddb1c2,0x420e5c5d,0x8804c932,0xa9edacdf,
       0xc8200d72,0x9a4d6768,0x16139532,0xe00d6a99,0x5bf28a7b]
_ROWS = ("=nu============================= uuu============================= ==n=============================|"
 "=========n=====n====n======n==== ==n=u====n==nu=====nu===u==n==== =====u===u==========n===========|"
 "================================ ======nn===n================n=nn ==u=============================|"
 "===============n===========u==== =u=============n===========u==== =====u=n=======n===u==u=n=u=n=n=|"
 "====n===============n========u== ==n==n==u=====un================ ============u=======nn==========|"
 "==u====u==u==========uu=======u= =nu=u==n==n=====u=n=nn=========u ================================|"
 "==n============================= =========n============n=nuu==uu= ================================|"
 "====n=========n=========n==n==== ====u=========n================= ================================|"
 "======n=u======un=============== ====================n===u======= =====u===n==========n===========|"
 "================================ =u==1====n===+u====u0=u=0==+==== ==u=============================|"
 "==u============================= =0=====++0===+0=+==01=0=0==+==== ================================|"
 "================================ =0=====++1===n1=+==1==1====n==== ================================|"
 "================================ ==+====nn=======u=============== ================================|"
 "================================ ==+====00====1==0==========1==== ================================|"
 "================================ ==u====10=======1=============== ================================|"
 "================================ ==0============================= ================================").split('|')
CELLS=[[(0,0,0)]*NR for _ in range(3)]; PQ=[0]*NR; _PL={}
for _r,_l in enumerate(_ROWS):
  for _k,_s in enumerate(_l.split()):
    m=v=x=p=0
    for _j,_c in enumerate(_s):
      b=1<<(31-_j); m|=b*(_c in 'un01'); v|=b*(_c in 'u1'); x|=b*(_c in 'un'); p|=b*(_c=='+')
    CELLS[_k][_r+7]=(m,v,x); _PL[_r+7]=_PL.get(_r+7,0)|p
for _i in _PL: PQ[_i]=_PL[_i]&_PL.get(_i-1,0)
PQE=list(PQ); PQE[18]=0
X2=[]
for _t in ('E16 7 = E16 26,E16 14 ! E16 28,A15 4 = A16 4,E16 11 = E16 16,A15 7 = A16 7,A14 15 = A16 15,A14 16 = A16 16,A15 17 = A16 17,'
           'A14 23 = A16 23,A14 25 = A16 25,A15 27 = A16 27,E16 3 ! E16 8,E16 4 = E16 23,W16 20 ! W16 27,W16 22 = W16 31,W16 4 ! W16 6,'
           'A15 29 = A16 29,W16 14 = W16 18,W16 8 = W16 25,W16 1 ! W16 12,A17 9 ! A17 20,A16 15 = A17 15,A17 6 = A17 18,A16 16 ! A17 16,'
           'A16 23 = A17 23,A16 25 = A17 25,A17 8 ! A17 17,E18 0 = E18 13,E18 17 = E18 22,E18 5 ! E18 23,A16 29 = A18 29,E18 9 = E18 23,'
           'E21 10 = E21 15,E21 11 = E21 24,E21 2 = E21 16').split(','):
    _a,_b,_e,_c,_d=_t.split()
    X2.append(('AEW'.index(_a[0]),int(_a[1:]),int(_b),int(_e=='='),'AEW'.index(_c[0]),int(_c[1:]),int(_d),max(int(_a[1:]),int(_c[1:]))))
def cellok(k,i,x,y):
  m,v,df=CELLS[k][i]; return (x&m)==v and (x^y)==df
def exact(tx,ty): return all(tx[k][i]==ty[k][i] for k in (0,1) for i in range(34,38))
def rowok(tx,ty,i):
  if i<0: return True
  (Ax,Ex,Wx),(Ay,Ey,Wy)=tx,ty
  if not (cellok(0,i,Ax[i],Ay[i]) and cellok(1,i,Ex[i],Ey[i])): return False
  if i not in (7,8) and not cellok(2,i,Wx[i],Wy[i]): return False
  if (Ex[i]^Ex[i-1])&PQE[i]: return False
  for (k1,i1,b1,eq,k2,i2,b2,row) in X2:
    if row==i and (((tx[k1][i1]>>b1)^(tx[k2][i2]>>b2))&1)!=(0 if eq else 1): return False
  return True
_tx=trace(PCV,PMX); _ty=trace(PCV,PMY)
SAx=[_tx[0][i] for i in range(16)]; SAy=[_ty[0][i] for i in range(16)]
SE={i:_tx[1][i] for i in range(4,16)}
_A,_E=_tx[0],_tx[1]
C16=(_A[12]+_E[12]+S1(_E[15])+CH(_E[15],_E[14],_E[13])+K[16]+s1(PMX[14])+PMX[9])&M
R16H=[int(t,16) for t in ('4b02d320 7b1ab320 7b22b320 7b3ab320 c802f320 c80ad320 c80af320 c812d320 c822f320 c82ad320 c82af320 c832d320 '
                          'cb12f320 cb1ad320 cb1af320 cb22d320 cb32f320 cb3ad320 cb3af320 fb02b320').split()]
R16F=0x405
def r16ok(e): return (e&~R16F&M) in R16H
T20=[(h-R16H[0])>>13 for h in R16H]
assert all((R16H[0]+(t<<13))&M==h for h,t in zip(R16H,T20)) and len(set(T20))==20
OFFS=(0,1,4,5,1024,1025,1028,1029)
T160=sorted(h+o for h in R16H for o in OFFS)
Cc2=0x7af32e15
QPF=(57726359870197/2**58)*(287309824/2**32)
ONES=(1<<256)-1
LANEPL=[sum(((l>>i)&1)<<l for l in range(256)) for i in range(8)]
AP=[(LANEPL[i],LANEPL[i]^ONES) for i in range(8)]
B2=(0,ONES)
SP_S0=[(((x>>0)&1)<<0)|(((x>>1)&1)<<4)|(((x>>2)&1)<<8)|(((x>>3)&1)<<11)|(((x>>4)&1)<<14)|(((x>>5)&1)<<17)|(((x>>6)&1)<<34)|(((x>>7)&1)<<39) for x in range(256)]
SP_S10=[(((x>>0)&1)<<1)|(((x>>1)&1)<<5)|(((x>>2)&1)<<22)|(((x>>3)&1)<<26)|(((x>>4)&1)<<30)|(((x>>5)&1)<<35)|(((x>>6)&1)<<40) for x in range(128)]
SP_K0_LO=[(((x>>0)&1)<<3)|(((x>>1)&1)<<7)|(((x>>2)&1)<<9)|(((x>>3)&1)<<12)|(((x>>4)&1)<<15)|(((x>>5)&1)<<18) for x in range(64)]
SP_K0_HI=[(((x>>0)&1)<<20)|(((x>>1)&1)<<24)|(((x>>2)&1)<<28)|(((x>>3)&1)<<32)|(((x>>4)&1)<<37)|(((x>>5)&1)<<42)|(((x>>6)&1)<<44) for x in range(128)]
SP_K1_LO=[(((x>>0)&1)<<10)|(((x>>1)&1)<<13)|(((x>>2)&1)<<16)|(((x>>3)&1)<<19)|(((x>>4)&1)<<21) for x in range(32)]
SP_K1_HI=[(((x>>0)&1)<<25)|(((x>>1)&1)<<29)|(((x>>2)&1)<<33)|(((x>>3)&1)<<38)|(((x>>4)&1)<<43)|(((x>>5)&1)<<45) for x in range(64)]
def cv_consts(cv):
  a,b,c,d,e,f,gg,h=cv
  k0=(-S0(a)-MAJ(a,b,c)-h-S1(e)-CH(e,f,gg)-K[0])&M
  E0base=(d-S0(a)-MAJ(a,b,c))&M
  PP=a&b; QQ=a|b; NAB=(~(a^b))&M; EF=e^f; FF=f; KF=(k0+Cc2-gg-K[1])&M; KFm=(KF-PP)&M; K2=(Cc2+k0)&M
  E=[]; c8=0
  for i in range(8):
    ai=LANEPL[i]; ei=(E0base>>i)&1
    if i==0: E.append((ai^ONES) if ei else ai); c8=ai if ei else 0
    elif ei: E.append(ai^c8^ONES); c8=ai|c8
    else: E.append(ai^c8); c8=ai&c8
  nc8=c8^ONES; G=(0,nc8,c8,ONES)
  EG=[(E[i],E[i]^nc8,E[i]^c8,E[i]^ONES) for i in range(8)]
  nab=(~(a^b))&255; U=[]; cu=0
  for i in range(8):
    xi=(LANEPL[i]^ONES) if (nab>>i)&1 else 0
    ei,fi=(e>>i)&1,(f>>i)&1
    yi=(ONES if ei else 0) if ei==fi else (E[i] if ei else (E[i]^ONES))
    t=xi^yi; U.append(t^cu); cu=(xi&yi)|(cu&t)
  U.append(cu)
  K_cv=(KF+(~QQ&255)-(PP&0x1F00)-5)&8191
  def _csa3(p,q,r): u=p^q; return ((p&q)|(u&r),u^r)
  T0=[]; T1=[]
  for idx in range(16):
    p,q,r,s=U[0],AP[2][idx&1],EG[6][(idx>>1)&3],B2[(idx>>3)&1]
    c1,s1=_csa3(p,q,r); cs=c1&s1; T0.append((s1^s,c1^(s1&s),cs&s))
    p,q,r,s=U[1],AP[3][idx&1],EG[7][(idx>>1)&3],B2[(idx>>3)&1]
    c1,s1=_csa3(p,q,r); T1.append((c1,s1,s1^ONES) if s else (c1,0,s1))
  CT=[T0,T1]
  for i in range(2,6): CT.append([_csa3(U[i],AP[i+2][idx&1],G[(idx>>1)&3]) for idx in range(8)])
  CT.append([(U[6]&G[idx],U[6]^G[idx]) for idx in range(4)])
  for i in (7,8): CT.append([_csa3(U[i],EG[i-7][idx&3],G[(idx>>2)&3]) for idx in range(16)])
  CT.append([(EG[2][idx&3]&G[(idx>>2)&3],EG[2][idx&3]^G[(idx>>2)&3]) for idx in range(16)])
  for i in (10,11): CT.append([_csa3(AP[i-10][idx&1],EG[i-7][(idx>>1)&3],G[(idx>>3)&3]) for idx in range(32)])
  CT.append([(LANEPL[2]^EG[5][idx],) for idx in range(4)])
  return dict(k0=k0,E0base=E0base,PP=PP,QQ=QQ,NAB=NAB,EF=EF,FF=FF,KF=KF,KFm=KFm,K2=K2,
        E0base_hi=E0base&~255,NAB_hi=(~(a^b))&0x1F00,FF_hi=f&0x1F00,EF_hi=EF&0x1F00,K_cv=K_cv,G=G,EG=EG,U=U,CT=CT)
def hfun(cv,a0):
  a,b,c,d,e,f,gg,h=cv; E0=(a0+d-S0(a)-MAJ(a,b,c))&M
  return (-S0(a0)-MAJ(a0,a,b)-gg-S1(E0)-CH(E0,e,f)-K[1])&M
def Ffun(cv,a0,co): return (a0+co['k0']+hfun(cv,a0)+Cc2)&M
def spair_claw_consts():
  cvS=[_tx[0][3],_tx[0][2],_tx[0][1],_tx[0][0],_tx[1][3],_tx[1][2],_tx[1][1],_tx[1][0]]
  def Wof(A,E):
    return [(E[i+4]-A[i]-E[i]-S1(E[i+3])-CH(E[i+3],E[i+2],E[i+1])-K[i])&M for i in range(16)]
  Ax={i:_tx[0][i] for i in range(-4,16)}; Ex={i:_tx[1][i] for i in range(-4,16)}
  Ay={i:_ty[0][i] for i in range(-4,16)}; Ey={i:_ty[1][i] for i in range(-4,16)}
  Wx=[(Ex[i]-Ax[i-4]-Ex[i-4]-S1(Ex[i-1])-CH(Ex[i-1],Ex[i-2],Ex[i-3])-K[i])&M for i in range(16)]
  Wy=[(Ey[i]-Ay[i-4]-Ey[i-4]-S1(Ey[i-1])-CH(Ey[i-1],Ey[i-2],Ey[i-3])-K[i])&M for i in range(16)]
  return dict(D7=(Wy[7]-Wx[7])&M, D8=(Wy[8]-Wx[8])&M, D9=(Wy[9]-Wx[9])&M,
        T8=(s0(Wy[8])-s0(Wx[8]))&M, F7d=(s0(Wy[7])-s0(Wx[7]))&M, D9s=(s0(Wy[9])-s0(Wx[9]))&M)
SPC=spair_claw_consts()
assert (SPC['F7d'],SPC['T8'],SPC['D8'],SPC['D7'],SPC['D9s'])==(0x03bff800,0xfe808000,0xfbc00800,0x20000000,0x043ff800), SPC
class Mach:
  __slots__=('ops','nld')
  def __init__(self): self.ops=0; self.nld=0
  def op(self,n=1): self.ops+=n
  def br(self): self.ops+=2
  def bz(self): self.ops+=1
  def ld(self): self.ops+=2; self.nld+=1
  def st(self): self.ops+=2
def pf_consts(cv):
  A2,A3,A4,A5=SAx[2],SAx[3],SAx[4],SAx[5]; E6,E7,E8,E9=SE[6],SE[7],SE[8],SE[9]
  cE5=(A5-S0(A4)-MAJ(A4,A3,A2))&M; co0=cv_consts(cv); K2E5=(co0['K2']+cE5)&M; KNPHI=(0x60000000+K2E5-co0['KFm'])&M
  KW9=(E9-A5-S1(E8)-CH(E8,E7,E6)-K[9])&M; cW9=(KW9-cE5)&M
  cE4=(A4-S0(A3))&M; mA=A3&A2; mB=A3|A2; mX=A3^A2
  KW8=(E8-A4-S1(E7)-K[8])&M; cW8=(KW8-cE4)&M; cA=E7&E6; cB=~E7&M
  cW8f=(cW8+mA-cA)&M; cE4f=(cE4-mA)&M
  KK7c=(E7-2*A3-cv[0]+S0(A2)-S1(E6)-K[7])&M
  D7c=(_ty[1][7]-_tx[1][7])&M
  return dict(cE5=cE5,K2E5=K2E5,KNPHI=KNPHI,KW9=KW9,cW9=cW9,cE4=cE4,cE4f=cE4f,mA=mA,mB=mB,mX=mX,KW8=KW8,cW8=cW8,cW8f=cW8f,cA=cA,cB=cB,A2=A2,E6=E6,KK7c=KK7c,D7c=D7c)
PF_C2=13; PF_G=22; PF_F7=24
def s0d(x): x|=x<<32; return x^x>>4^x>>15
def postfilters(m,cv,a0,u,F,pf):
  E5=(u-PHI)&M; m.op(3)
  m.br(); m.op(1)
  if (E5&0xE0000000)!=0xA0000000: return 0,0,0,0
  return (1,)+pf_tail(m,a0,E5,pf)
def pf_tail(m,a0,E5,pf):
  s2=s3=s4=0
  w9=(pf['KW9']-E5)&M; s9=s0d(w9); m.op(1+6)
  m.op(1); m.bz()
  ok2=((s9&0x22004000)==0x4000) if (w9&0x20000000) else ((s9&0x6600c000)==0x22008000)
  m.op(1); m.br(); m.op(1)
  if ok2:
    s2=1
    a1=(E5-pf['cE5'])&M; E40=(a0-(a1&pf['mX']))&M; w8=(pf['cW8f']-E40-(pf['cB']&E5))&M; m.op(6)
    s8=s0d(w8); z8=(s8&0x3c0c0000)|((w8>>2)&0x3300600); m.op(6+4)
    m.op(1); m.br()
    if (z8&0x15140200)==0x11100000: ok3=True; m.op(1)
    else:
      m.br(); m.op(1)
      ok3=(z8==0x26240200)
    if ok3:
      s3=1
      E4=(E40+pf['cE4f'])&M; maj2=MAJ(pf['A2'],a1,a0); ch2=CH(pf['E6'],E5,E4); w7=((pf['KK7c']+maj2)-ch2)&M; m.op(1+4+3+2)
      s7=s0d(w7); m.op(6)
      m.op(1); m.bz()
      if (w7&0x20000000)==0:
        m.op(1); m.br(); m.op(1)
        if (s7&0x22004000)==0x2004000: s4=1
      else:
        m.op(1); m.bz()
        ok4=((s7&0x6600c000)==0x24008000) if (w7&0x40000000)==0 else ((s7&0xee01c000)==0x68010000)
        m.op(1); m.br(); m.op(1)
        if ok4: s4=1
  return s2,s3,s4
def rowtest(m,tx,ty,i):
  (Ax,Ex,Wx),(Ay,Ey,Wy)=tx,ty
  if i==19:  # ROW-19 WIDENING (R-59fc0ac7): accepted event = priced (signed-difference) event
    for k,(x,y) in enumerate(((Ax[i],Ay[i]),(Ex[i],Ey[i]),(Wx[i],Wy[i]))):
      msk,v,df=CELLS[k][i]; m.op(3)
      if (x^y)!=df: return False
      if df:
        m.op(3)
        if (x&df)!=(v&df): return False
    return True
  for k,(x,y) in enumerate(((Ax[i],Ay[i]),(Ex[i],Ey[i]),(Wx[i],Wy[i]))):
    if k==2 and i in (7,8): continue
    msk,v,df=CELLS[k][i]
    if k==1 and i==21:   # ROW-21 E WIDENING (Wren T-beb66215): also accept n30u29, +6 charged ops only when the base cell fails
      m.op(3)
      if (x&msk)!=v or (m.op(3) or (x^y)!=df):
        m.op(6)
        if (x&0x61808000)!=0x41008000 or (x^y)!=0x60000000: return False
      continue
    if msk:
      m.op(3)
      if (x&msk)!=v: return False
    m.op(3)
    if (x^y)!=df: return False
  if PQE[i]:
    m.op(4)
    if (Ex[i]^Ex[i-1])&PQE[i]: return False
  for (k1,i1,b1,eq,k2,i2,b2,row) in X2:
    if row==i:
      m.op(6)
      if (((tx[k1][i1]>>b1)^(tx[k2][i2]>>b2))&1)!=(0 if eq else 1): return False
  return True
def step3b(m,cv,a0,a1):
  m.op(2*(6*15+10*16))
  wx,Ax,Ex=variantW_P1(cv,a0,a1,SAx,SExF,1); wy,Ay,Ey=variantW_P1(cv,a0,a1,SAy,SEyF,1)
  tx=(Ax,Ex,wx); ty=(Ay,Ey,wy); ok=True
  def one(i):
    for A,E,W in (tx,ty):
      W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M)
      E[i]=(A[i-4]+E[i-4]+S1(E[i-1])+CH(E[i-1],E[i-2],E[i-3])+K[i]+W[i])&M
      A[i]=(E[i]-A[i-4]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M
  for i in range(16,22):
    m.op(98); one(i)
    if not rowtest(m,tx,ty,i): ok=False; break
  if ok:
    for i in range(22,38): m.op(98); one(i)
    m.op(17); ok=exact(tx,ty)
  m.op(1)
  return ok,wx[:16],wy[:16]
SExF=[_tx[1][i] for i in range(16)]; SEyF=[_ty[1][i] for i in range(16)]
def variantW_P1(cv,a0,a1,SA,SEF,state=False):
  A={-1:cv[0],-2:cv[1],-3:cv[2],-4:cv[3]}; E={-1:cv[4],-2:cv[5],-3:cv[6],-4:cv[7]}
  A[0]=a0; A[1]=a1
  for i in range(2,16): A[i]=SA[i]
  for i in range(6): E[i]=(A[i]+A[i-4]-S0(A[i-1])-MAJ(A[i-1],A[i-2],A[i-3]))&M
  for i in range(6,16): E[i]=SEF[i]
  W=[(E[i]-A[i-4]-E[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i])&M for i in range(16)]
  return (W,A,E) if state else W
def pf_ref(cv,a0,a1):
  wx=variantW_P1(cv,a0,a1,SAx,SExF); wy=variantW_P1(cv,a0,a1,SAy,SEyF)
  c1=((wy[8]-wx[8])&M)==SPC['D8']; c2=((s0(wy[9])-s0(wx[9]))&M)==SPC['D9s']; g=((s0(wy[8])-s0(wx[8]))&M)==SPC['T8']
  f7=((s0(wy[7])-s0(wx[7]))&M)==SPC['F7d'] and ((wy[7]-wx[7])&M)==SPC['D7']
  return (int(c1),int(c1 and c2),int(c1 and c2 and g),int(c1 and c2 and g and f7))
def e16_real_p1(cv,a0,a1):
  W=variantW_P1(cv,a0,a1,SAx,SExF); return trace(cv,W)[1][16]
NCOL=1; COV_RES=3; ROWB=19; RMASK=(1<<ROWB)-1; LANES=1; STR=16; TOP4_SH=10; FLD=14; EMPTYT=3; KEP=16; KEP_EPOCH=40
RECORD_BYTES=2; PAYLOAD_BITS=16; TERMINAL_PAD=32; COMPLETE_PEAK_BYTES=1113088; E_SEL_U10=499621
# R_STAR: the frozen epoch alignment (E(R_STAR, C=3, L=1) = 500,109 verified in C & slice-enumerated).
R_STAR=8175
EMPTYW=EMPTYT<<4  # BYTE-SPLIT (Wren T-c03c0580): record = A | B<<8, A = u_top4|res<<4|(u10&3)<<6, B = u10>>2
def bs_pack(u10,u_top4,res): return (u_top4|(res<<4)|((u10&3)<<6))|((u10>>2)<<8)
def bs_A(d): return d&0xff
def bs_unpack(d): return d>>6, d&15, (d>>4)&3   # one 2-byte load of the contiguous record d = A|B<<8; u10 = d>>6
def ror256(x,k): assert 0<=k<256; return ((x>>k)|(x<<(256-k)))&((1<<256)-1)
def rep256(m64): return m64|(m64<<64)|(m64<<128)|(m64<<192)
C1_MASK16=[sum((1<<t4) for t4 in range(16) if ((t4+nt4)&15) in (0,1,15)) for nt4 in range(16)]
SCTAB=bytes(((u>>7)^(u>>3))&0x7f for u in range(1024))
RES_REP64=[sum((1<<(16*r)) for r in range(3) if (r+(8 if kind else 0)-w) in (0,1,4,5)) for kind in range(2) for w in range(8)]; MASK256_LUT=[rep256(RES_REP64[key]*C1_MASK16[nt4]) for nt4 in range(16) for key in range(16)]  # precomputed, 256 x 32 B = 8,192 B
W9=9<<26; QPF=(57726359870197/2**58)*(287309824/2**32)
U_BASE=17; U_INS=22; U_DROP=9; RESET=5; A0_BASE=35; A0_RES=7; SETUP=14; SETUP_U10=6; ROWJ=2; XCROSS=0; READ=9; WALK=0
EXTRACT=2; CVSET=70; FBCTL=6; EPSET=6; STEP3B=2970; CV_HOIST=3
LAMSET=4; READC1=5; UNPACK_PREF=6; REC_OPS=71; REC_OPS_MAX=252; EXACT_C1_OPS=4
S0_LO=[S0(l) for l in range(256)]
LOG2_16={1<<i:i for i in range(16)}
WALK_INIT=0; WALK_PROVEN=0; WALK_MEAN=D(0); WALK_MAX_READ=0; WALK_MAX_CLAW=0
STEP3B_MEAN=D('840.361097')
# Dense / legacy 6-lane constants retained solely for offline H3 (wcv_obs) & calibration (ncol=10) controls
DLANES=6; DSTR=39; DFLD=33; DCNT=234; DEMPTYT=22
def dlanes_const(v): return sum(v<<(DSTR*L+DFLD) for L in range(DLANES))
DEMPTYW=dlanes_const(DEMPTYT); DMASKW=dlanes_const(0b011010); DW8L=dlanes_const(8); DGW=dlanes_const(32)
DMT3W=DMASKW|sum((7<<29)<<(DSTR*L) for L in range(DLANES))
def dwbl(w,PHI):
  nphi=(0x60000000-PHI)&M; lv=nphi|((32-w)<<DFLD)
  b=lv|(lv<<DSTR); b|=b<<(2*DSTR); return b|((b<<(4*DSTR))&((1<<240)-1))
def recover_10_top4_v16(Y,u10,u_top4,m=None):
  # Fused split16: 13 setup + 47 vector ops + 11*hits confirm.
  Ylo=Y&0xffff; Yhi=Y>>16; sc18=SCTAB[u10]
  if m: m.op(13+47)
  out=[]
  for l in range(16):
    u14=u10|(l<<10); z14=(Ylo+u14)&0x3fff
    u_18_24=(z14^sc18^(l<<3))&0x7f
    u_14_16=((z14>>11)^u_18_24^(u_top4>>1))&7
    f911=((z14<<2)^(u_14_16<<9)^(l<<9))&0xE00
    f1=((z14>>9)^((u_top4&1)<<1)^(l>>2))&2
    ulo16=u14|((u_14_16<<14)&0xffff)
    uhi16=(u_14_16>>2)|f1|(u_18_24<<2)|f911|(u_top4<<12)
    s0_hi=(((uhi16>>7)|(ulo16<<9))^((ulo16>>2)|(uhi16<<14))^(uhi16>>3))&0xffff
    z_hi=(Yhi+uhi16+((Ylo+ulo16)>>16))&0xffff
    if s0_hi==z_hi:
      if m: m.op(11)
      uf=ulo16|(uhi16<<16)
      if P(uf)==Y: out.append(uf)
  return out
def P(u): return (s0(u)-u)&M
def build_table(r,ustart,U,m=None,cov_res=COV_RES,dense=False):
  tab={}; ent=drop=0
  if m: m.op(EPSET)
  if dense:
    for n in range(U):
      u=(ustart+n)&M; g=(P(u)-r)&M; lo=g&8191
      if lo>=cov_res: continue
      k=((lo>>3)<<ROWB)|(g>>13); d=tab.get(k,DEMPTYW); c=d>>DCNT
      if c>=DLANES: drop+=1; continue
      sh=DSTR*c; lane=u|((g&7)<<DFLD)
      d=(d&~(DEMPTYT<<(sh+DFLD)))|(lane<<sh); d+=1<<DCNT; tab[k]=d; ent+=1
    return tab,ent,drop
  for n in range(U):
    u=(ustart+n)&M; g=(P(u)-r)&M; lo=g&8191
    if m: m.op(15); m.br()
    if lo>=cov_res: continue
    row=g>>13; d=tab.get(row,EMPTYW)
    if m: m.op(3); m.ld(); m.op(1); m.br()
    if (bs_A(d)&0x30)!=0x30: drop+=1; continue
    lane=bs_pack(u&0x3ff,u>>28,lo)
    if m: m.op(8); m.st(); m.st()
    tab[row]=lane; ent+=1
  return tab,ent,drop
def table_entries(tab,r=R_STAR,dense=False):
  if dense:
    for k,d in tab.items():
      col=k>>ROWB; row=k&RMASK
      for L in range(d>>DCNT):
        ln=d>>(DSTR*L); yield ((row<<13)|(col<<3)|((ln>>DFLD)&7))&M, ln&M
    return
  for row,d in tab.items():
    u10_,top4_,res=bs_unpack(d)
    if res==EMPTYT: continue
    Y=(((row<<13)|res)+r)&M
    for u in recover_10_top4_v16(Y,u10_,top4_):
      yield ((row<<13)|res)&M, u
def wbl_u10_key(key,PHI):
  nphi_t4=((0x60000000-PHI)>>28)&0xf
  return MASK256_LUT[(nphi_t4<<4)|key], nphi_t4
def wbl_u10(w,PHI,off=0):
  return wbl_u10_key(w|off,PHI)
def probe_word_u10(d,MASK64):
  return (ror256(MASK64,bs_A(d))&1)!=0
GATE2=4; GATE1=3; BATCH=8; EXTRACT_BS=22; A0_PROBE=17; A0_PROBE_LEGACY=21; CV_BS=1024; GBS=221
class Planes:
  def __init__(self,m): self.m=m; self.g=0
  def x(self,a,b): self.g+=GATE2; return a^b
  def a(self,a,b): self.g+=GATE2; return a&b
  def o(self,a,b): self.g+=GATE2; return a|b
  def n(self,a): self.g+=GATE1; return a^ONES
def bs_mask(co,cv,Hr,base,pl,ncol=NCOL):
  # [G16: body of bs_mask not reproduced (1720 bytes, SHA-256 347f36fa8ccb...), Section G8 item 13]
  raise NotImplementedError
class RM:
  # [G16: body of RM not reproduced (625 bytes, SHA-256 ec2d67219436...), Section G8 item 13]
  pass
def bs_mask_rm(co,cv,HrK,base,rm,ncol=NCOL):
  # [G16: body of bs_mask_rm not reproduced (3116 bytes, SHA-256 dc70ee912128...), Section G8 item 13]
  raise NotImplementedError
def gbs_worst():
  cv=[0,M,0,0,M,0,0,0]; co=cv_consts(cv); rm=RM()
  HrK=(8191-6)-co['K_cv']; bs_mask_rm(co,cv,HrK,W9,rm); return rm.ops
def bs_check(seed,nb=16):
  # [G16: body of bs_check not reproduced (602 bytes, SHA-256 38ca22442cf2...), Section G8 item 13]
  raise NotImplementedError
def scan_cv(cv,tab,r,a0s,m=None,cov_res=COV_RES,bs=True,dense=False):
  co=cv_consts(cv); pf=pf_consts(cv); Hr=(R16H[0]-r)&M; HrK=Hr-co['K_cv']; mm=m or Mach()
  PHI0=(co['KFm']-pf['K2E5'])&M
  if m: m.op(CV_HOIST)
  st=dict(a0=0,probes=0,reads=0,fired=0,pref_pass=0,claws=0,passes=[0,0,0,0],good=[],coll=[],batches=0,gates=0)
  def probe(a0,y,win,PHI,yp=None):
    if not dense:
      if yp is None: yp=(y+1029)&M
      rowb=yp>>13; key=(yp+11)&15
      MASK64,nt4=wbl_u10_key(key,PHI)
      if m: m.op(SETUP_U10+LAMSET)
      st['probes']+=1
      for j in range(20):
        rowj=(rowb+T20[j])&RMASK
        if m and j: m.op(ROWJ)
        d=tab.get(rowj,EMPTYW); st['reads']+=1
        ok_pref=(ror256(MASK64,bs_A(d))&1)!=0
        if m: m.ld(); m.op(2); m.bz()
        if not ok_pref: continue
        st['fired']+=1; st['pref_pass']+=1
        u10,u_top4,res=bs_unpack(d)
        if m: m.ld(); m.op(UNPACK_PREF-2)
        Y=(((rowj<<13)|res)+r)&M
        if m: m.op(3)
        for u in recover_10_top4_v16(Y,u10,u_top4,m):
          E5=(u-PHI)&M
          if m: m.op(EXACT_C1_OPS)
          if (E5&0xE0000000)!=0xA0000000: continue
          st['claws']+=1
          fl=(1,)+pf_tail(mm,a0,E5,pf)
          for i in range(4): st['passes'][i]+=fl[i]
          if fl[3]:
            a1=(u-hfun(cv,a0))&M; st['good'].append((a0,a1,u))
            ok,wx,wy=step3b(mm,cv,a0,a1)
            if ok: st['coll'].append((a0,a1,u,wx,wy))
      return
    yw=(y+(win<<10))&M; rowb=yw>>13; c=(yw>>3)&1023; w=yw&7; c1=c+1
    PHI=(F-a0-pf['K2E5'])&M; WBL0=dwbl(w,PHI); WBL1=WBL0+DW8L
    st['probes']+=1
    for j in range(20):
      rowj=(rowb+T20[j])&RMASK
      rd=[]
      if 0<=c<1024: rd.append((c,rowj,WBL0))
      if w>=3:
        if c1<1024: rd.append((c1,rowj,WBL1))
        elif c==1023: rd.append((0,(rowj+1)&RMASK,WBL1))
      for (cc,rr,WBL) in rd:
        d=tab.get((cc<<ROWB)|rr,DEMPTYW); st['reads']+=1
        z=(DGW-((d+WBL)&DMT3W))&DGW
        if not z: continue
        st['fired']+=1
        s=d+WBL
        for L in range(DLANES):
          if not ((z>>(DSTR*L+DFLD+5))&1): continue
          u=(d>>(DSTR*L))&M; st['claws']+=1
          E5=((s>>(DSTR*L))&M)|0xA0000000
          fl=(1,)+pf_tail(mm,a0,E5,pf)
          for i in range(4): st['passes'][i]+=fl[i]
          if fl[3]:
            a1=(u-hfun(cv,a0))&M; st['good'].append((a0,a1,u))
            ok,wx,wy=step3b(mm,cv,a0,a1)
            if ok: st['coll'].append((a0,a1,u,wx,wy))
  if bs and not dense:
    if m: m.op(CV_BS)
    a0s=list(a0s); assert len(a0s)%256==0
    bases=a0s[::256]; assert all(b%256==0 and a0s[i*256:(i+1)*256]==list(range(b,b+256)) for i,b in enumerate(bases))
    Hrp1=(Hr-co['KFm']+1029)&M
    for base in bases:
      rm=RM(); mask=bs_mask_rm(co,cv,HrK,base,rm); st['batches']+=1; st['gates']+=rm.ops; st['a0']+=256
      if m: m.op(rm.ops+BATCH+SBLOOP); m.br()
      s0b=S0(base)
      while mask:
        low=mask&-mask; mask^=low; l=low.bit_length()-1; a0=base|l
        e0=(a0+co['E0base'])&M; ch0=co['FF']^(co['EF']&e0); s0a=s0b^S0_LO[l]
        F0=((a0&co['NAB'])-s0a-S1(e0)-ch0)&M; yp=(Hrp1-F0)&M
        PHI=(F0+PHI0-a0)&M
        if m: m.op(EXTRACT_BS+A0_PROBE)
        probe(a0,None,0,PHI,yp=yp)
    return st
  for a0 in a0s:
    F=Ffun(cv,a0,co); y=(Hr-F)&M; st['a0']+=1
    wins=(0,1) if dense else ((((y+5)>>10)&7)==0 and (0,) or (((y+5)>>10)&7)==7 and (1,) or ())
    if not dense and ((y+5)&1023)>=cov_res+5: continue
    for win in wins: probe(a0,y,win,(F-a0-pf['K2E5'])&M)
  return st
def ref_claws(cv,tab,r,a0s,dense=False):
  # [G16: body of ref_claws not reproduced (315 bytes, SHA-256 e7caaac18e0e...), Section G8 item 13]
  raise NotImplementedError






T20S=set(T20)
class Shake:
  def __init__(self,label): self.buf=b''; self.n=0; self.lab=label.encode()
  def word(self):
    if not self.buf: self.buf=hashlib.shake_256(self.lab+struct.pack('<I',self.n)).digest(256); self.n+=1
    w=struct.unpack('<I',self.buf[:4])[0]; self.buf=self.buf[4:]; return w
def cv_from_seed(seed):
  # [G16: body of cv_from_seed not reproduced (178 bytes, SHA-256 3afd2b46d93e...), Section G8 item 13]
  raise NotImplementedError



def spair_obs():
  # [G16: body of spair_obs not reproduced (138 bytes, SHA-256 f3c435104075...), Section G8 item 13]
  raise NotImplementedError
def probe_exhaustive():
  # [G16: body of probe_exhaustive not reproduced (1038 bytes, SHA-256 b1f65435d860...), Section G8 item 13]
  raise NotImplementedError
def probe_c1_exhaustive():
  # [G16: body of probe_c1_exhaustive not reproduced (821 bytes, SHA-256 916c16888f45...), Section G8 item 13]
  raise NotImplementedError
def c1_of(cv,a0,u): return pf_ref(cv,a0,(u-hfun(cv,a0))&M)[0]
def online_trial(seed,U=1<<19,NA=1<<19):
  # [G16: body of online_trial not reproduced (1171 bytes, SHA-256 52d634b0ee2c...), Section G8 item 13]
  raise NotImplementedError
def dense_trial(seed,U=1<<16,NA=1<<13,rows=True):
  # [G16: body of dense_trial not reproduced (1344 bytes, SHA-256 59be9398e228...), Section G8 item 13]
  raise NotImplementedError
NON=4; NDE=4
def wcv_obs(seed,K=16,U=1<<16,NA=1<<10):
  # H3 control: one seed table, K seed CVs on one a0 range; J = endpoint-sharing groups (a0 or u) of row-16 claws
  # [G16: body of wcv_obs not reproduced (774 bytes, SHA-256 d235f8cb5031...), Section G8 item 13]
  raise NotImplementedError
def r17(s):
  # [G16: body of r17 not reproduced (311 bytes, SHA-256 8234c9bc7a37...), Section G8 item 13]
  raise NotImplementedError






def sm(s):
  # [G16: body of sm not reproduced (244 bytes, SHA-256 c411a3ea744c...), Section G8 item 13]
  raise NotImplementedError


def run_request(req):
  # [G16: body of run_request not reproduced (1649 bytes, SHA-256 764cf156ddd6...), Section G8 item 13]
  raise NotImplementedError
SEL_Z='eNrt2b9KxDAcB/BvYjkiOHS8sfSE7h5cRiP4Dj7ADV3FwmVNwaGDg4/gOzi4trj4Jl3dbqy/Xr3BAwep0Dv4fpp/TUKHhF8yFCCiiUS/9H92I20HreROyva9LEvV3JRKSRJceqJpJYB2Q1MfDN2Pjf9r/2o3vrvzb+1ma/2Mq010RLGfpDqRqE+llidJf3oYG/++KLwvpJS68Ot8sbfe5TPuANGE8a/7E0AifZ//Of7tlbX5arlcZYsszW128H3NHSDi/U9EvP+J6HiEXQL0UwQDJy0l9S1cXIdhvAqhnxJduLjviFDjXJnLCsHhkQtIdMrxb8L3IVDJmwEqJyfA8yxuMEfcOIQXmLqCC6GCCZEz/TSF2n3M//Jz7wvv5eA3'
def _sel():
  bm=zlib.decompress(base64.b64decode(SEL_Z)); return [(q<<2)|1 for q in range(1<<16) if (bm[q>>3]>>(q&7))&1]
SEL=_sel(); SEL_SHA='150659fc4312d162c842c12db3defee46bb330f77158ac35bafb9930f52414da'
assert len(SEL)==4096 and hashlib.sha256(','.join(map(str,SEL)).encode()).hexdigest()==SEL_SHA
SELS=set(SEL); NSEL=len(SEL); NA_SEL=NSEL*256; N12=53096854
G_SEL=2051404269120
MSG_LO='-0.00248080694019579838628654752606102351082974101390701943184390'
SBLOOP=7; KEP_SEL=20
CLS_MASK=62<<24; CLS_VAL=12<<24; SELJ=5; SELT=3; M0RAND=16; F7R='0.1196761'; F7R_HI='0.1196898'; F7C_MEAN='0.1196829'; MSG_CLS='-0.00492549504273984734134170002911627899912270570748276387324537'; CLS_TRY=4096
def kept(cv): return (cv[0]&CLS_MASK)==CLS_VAL
def g_draw(sh,pf):
  # [G16: body of g_draw not reproduced (466 bytes, SHA-256 81af90582cf2...), Section G8 item 13]
  raise NotImplementedError





def f7c(pf,q,cv0): w7=(pf['KK7c']-cv0+q)&M; return (s0((w7+pf['D7c'])&M)-s0(w7))&M==SPC['F7d']
def cls_cv0(w): return (w&~CLS_MASK&M)|CLS_VAL
def cls_rates(seed,n=1<<15,m=16):
  # [G16: body of cls_rates not reproduced (406 bytes, SHA-256 7f7a3d459a0b...), Section G8 item 13]
  raise NotImplementedError
def cls_msg(seed,n=1<<6):
  # [G16: body of cls_msg not reproduced (924 bytes, SHA-256 720187f5d1cc...), Section G8 item 13]
  raise NotImplementedError
def sel_a0s(sbs): return [W9+(sb<<8)+l for sb in sbs for l in range(256)]
def sel_rates(seed,n=1<<15):
  # [G16: body of sel_rates not reproduced (1128 bytes, SHA-256 a7d088befa87...), Section G8 item 13]
  raise NotImplementedError
CENSUS1={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_1': {'minimum': 2954059, 'maximum': 2977218, 'rotations': 8192, 'sum': 24295225932}}
CENSUS2={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_2': {'minimum': 5914676, 'maximum': 5951451, 'rotations': 8192, 'sum': 48590451864}}
CENSUS3={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_3': {'minimum': 8874207, 'maximum': 8926022, 'rotations': 8192, 'sum': 72885677796}}
CENSUS4={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_4': {'minimum': 11839772, 'maximum': 11897512, 'rotations': 8192, 'sum': 97180903728}}
CENSUS5={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_5': {'minimum': 14803783, 'maximum': 14871391, 'rotations': 8192, 'sum': 121476129660}}
CENSUS6={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_6': {'minimum': 17767500, 'maximum': 17837057, 'rotations': 8192, 'sum': 145771355592}}
CENSUS7={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_7': {'minimum': 20730062, 'maximum': 20811431, 'rotations': 8192, 'sum': 170066581524}}
CENSUS8={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_8': {'minimum': 23694709, 'maximum': 23773042, 'rotations': 8192, 'sum': 194361807456}}
CENSUS9={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_9': {'minimum': 26656700, 'maximum': 26745958, 'rotations': 8192, 'sum': 218657033388}}
CENSUS10={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_10': {'minimum': 29617909, 'maximum': 29708804, 'rotations': 8192, 'sum': 242952259320}}
CENSUS11={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_11': {'minimum': 32581626, 'maximum': 32676574, 'rotations': 8192, 'sum': 267247485252}}
CENSUS12={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_12': {'minimum': 35546342, 'maximum': 35641736, 'rotations': 8192, 'sum': 291542711184}}
CENSUS13={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_13': {'minimum': 38510323, 'maximum': 38610389, 'rotations': 8192, 'sum': 315837937116}}
CENSUS14={'complete': True, 'reference_control_passed': True, 'reference_15': {'minimum': 44436632, 'maximum': 44543396, 'rotations': 8192, 'sum': 364428388980}, 'candidate_14': {'minimum': 41471916, 'maximum': 41577489, 'rotations': 8192, 'sum': 340133163048}}
CENSUS15=None  # [G16: value not reproduced (252 bytes, SHA-256 98da236122f3...), the parent's census record, Section G8 item 13]
E8174={1: 2974571, 2: 5948804, 3: 8926022, 4: 11897512, 5: 14871088, 6: 17837057, 7: 20811431, 8: 23771164, 9: 26738970, 10: 29706161, 11: 32675862, 12: 35641736, 13: 38608078, 14: 41568453, 15: 44535017}
rows15=[44436632,44543396,str(D(364428388980)/8192)]
def column_parameters(ncol,census=None,E_SEL=None):
  # [G16: body of column_parameters not reproduced (1621 bytes, SHA-256 c1b53d1307c9...), Section G8 item 13]
  raise NotImplementedError

Q3P1='-96.0791'
def ledger(show=True,E_SEL=None,q3_log2=Q3P1,eps_log2=20,succ='0.39',A_C=2**60,A_S=2**60,DEV=2**60,mem=None,kep=None,bs=True,c1=True,sel=True,cls=True,ncol=NCOL,census=None):
    # [G16: body of ledger not reproduced (5033 bytes, SHA-256 9055cf2fb9e4...), Section G8 item 13]
    raise NotImplementedError
def selftest():
  # [G16: body of selftest not reproduced (2804 bytes, SHA-256 9c8be9109fae...), Section G8 item 13]
  raise NotImplementedError
def main():
  # [G16: body of main not reproduced (685 bytes, SHA-256 867f04b066d9...), Section G8 item 13]
  raise NotImplementedError
if __name__=='__main__': main()
if __name__=='__main__': main()
```
<!-- END DB38_U10_C3L1_SOURCE -->
## Appendix Y. Evidence boundary and declared organizer experiments
[G16-SQ2: body not reproduced in this filing (parent l.1136-1161, 4239 bytes, SHA-256 117748e6121d...)]
## Appendix Z. Retired historical schedule
[G16-SQ2: body not reproduced in this filing (parent l.1163-1163, 202 bytes, SHA-256 cf119b74f738...)]
## Appendix AA. Independent re-execution of the retained-entry census (2026-11-20)
[G16-SQ2: body not reproduced in this filing (parent l.1165-1182, 1750 bytes, SHA-256 b2eb62da0dd9...)]
## Appendix AB. Unique-pool H8 rebase onto public leader 1753d8ed [G16: body not reproduced to keep the judge evidence within its size budget]
[G16-SQ2: body not reproduced in this filing (parent l.1184-1184, 391 bytes, SHA-256 8a8057be5ea0...)]
## Appendix AC. Real early-stopping step 3b [G16: body not reproduced; earlier ledger step]
[G16-SQ2: body not reproduced in this filing (parent l.1186-1186, 452 bytes, SHA-256 eaf6a93c00ab...)]
## Appendix AD. GoForceX PR-1560 epoch/cap correction [G16: body not reproduced; earlier ledger step]
[G16-SQ2: body not reproduced in this filing (parent l.1188-1188, 392 bytes, SHA-256 711c84bc6290...)]
## Appendix AE. GoForceX 6c6ee7a2 exhaustive-density F7 bounds [G16: body not reproduced; earlier ledger step]
[G16-SQ2: body not reproduced in this filing (parent l.1190-1190, 460 bytes, SHA-256 e0ad42357ded...)]
## Appendix AF. S217 frozen unique-pool H8 extension [G16: body not reproduced; earlier ledger step]
[G16-SQ2: body not reproduced in this filing (parent l.1192-1192, 483 bytes, SHA-256 8d093ac2c6df...)]
## Appendix AG. Fixed-alignment GoForceX stack (9cdbd3c1) [G16: body not reproduced; earlier ledger step]
[G16-SQ2: body not reproduced in this filing (parent l.1194-1194, 540 bytes, SHA-256 5514cfbfa315...)]
## Appendix AH. Current numerical tightenings (H8 six-decimal charge and H1W walk mean) [G16: body not reproduced to keep the judge evidence within its size budget]
[G16-SQ2: body not reproduced in this filing (parent l.1196-1196, 326 bytes, SHA-256 94f2a543aa25...)]
## Appendices ZS-ZT. Retired lineage
[G16-SQ2: body not reproduced in this filing (parent l.1198-1198, 128 bytes, SHA-256 c43844328305...)]
## Appendix ZV. `u10t4`, `MASK64`, `split16` Recovery, `cls_k5` Panels, and All-Phases `1,080 KiB` Schedule
[G16: the F7 and profile receipts of this appendix are the parent's, measured on its window SEL with the generator named in Section G4; they are superseded for G16 by Section G4.]
### ZV.1 `u10t4` (`2 B/row`, byte-split), `MASK256` (`READC1 = 5`), `split16` Recovery (`REC_OPS = 71`), and `GBS = 221`
1. **`u10t4` Bucket (`2` bytes/row):** Packs byte `A = (u >> 28) | (res << 4) | ((u & 3) << 6)` and byte `B = (u >> 2) & 0xff` with `EMPTYT = 3` (`A = 0x30`), totaling `524,288 x 2 + 32 = 1,048,608 B` (`1.00 MiB + 32 B pad`).
2. **`MASK256` Simultaneous Filter (`READC1 = 5`):** Loads the exact product, replicated to 256 bits, from `MASK256_LUT[(nphi_t4 << 4) | key]` (`256 x 32 B = 8,192 B`). Exhaustive construction verifies every entry equals `RES_REP64[key] * C1_MASK16[nphi_t4]`. Testing `(ror256(MASK256, A) & 1) != 0` (count `A <= 255`) simultaneously tests residue matching (`res + off - w in {0, 1, 4, 5}`), rejects `EMPTYT = 3`, and keeps only `3/16` `(u_top4 + nphi_t4) & 0xf in {0, 1, 15}` (`0` mismatches over all `16,384` exhaustive lane/constant combinations).
3. **1-Pass 16-Lane `uint16_t` `split16` Recovery (`REC_OPS = 71`, `REC_OPS_MAX = 252` in `vmax`):** Evaluates all `16` candidates `l in 0..15` simultaneously in one 256-bit register (`16 x uint16_t` lanes): `u14 = u10 | (l << 10)`, `z14 = (Ylo + u14) & 0x3fff`, `u[18..24] = (z14 ^ sc18 ^ (l << 3)) & 0x7f`, `u[14..16] = ((z14 >> 11) ^ u[18..24] ^ (u_top4 >> 1)) & 7`, `u[25] = ((z14 >> 7) ^ u[14..16] ^ l) & 1`, `u[17] = ((z14 >> 10) ^ u_top4 ^ (l >> 3)) & 1`, `u[26..27] = ((z14 >> 8) ^ (u[14..16] >> 1) ^ (l >> 1)) & 3`, and verifies `s0_hi == z_hi`. `13` rows out of `500,109` (at each of the three starts of Appendix ZV.4) have a retained word with a second lane that passes `s0_hi == z_hi` (the parent's counter `multi_preimage`) [G16: the census of Section G9 shows that few of these second lanes are genuine preimages (`P(u') == Y`: 8 of the 56 covered words with a second lane hit); the parent's reading that these rows yield several valid `u` is superseded by Section G9]; `recover_10_top4_v16` yields every matching `u` (`0` missed claws, `0` mismatches in `selftest` and all `500,109` production entries).
4. **Tightened Front End (`GBS = 221`) & LUT Budget:** Removing `10` unneeded bit-plane loads and `3` dead gates yields `70` scalar setup + `151` core ops = `221` constant ops (D6; `0` mismatches across `64` batches, `gbs_worst() == 221`). The inherited uniform LUT budget remains `19,904 B`; the exact MASK256 product LUT adds `8,192 B`, and SCTAB remains `1,024 B`. All three fit inside the 250-page D8 arena mapping.
### ZV.2 Exact `u10t4` `cls_k5` Ledger (`x13_u10.py`) - the D3 revision's ledger, superseded in D6 by Section 5 and Appendix A
`N_E = 2^32 = 4,294,967,296`, `K = 11,244,845,084,040`, `N_CV = 48,296,241,884,538,171,555,840`, `build = 73,037,716,327`, `per_a0 = 1.738574886293...`, `wbar = 59,756.809374033...`, `vmax = 70,465,294,087`, `V_CV = 2,886,032,072,108,597,344,605,782,062`, `V_MAX = 2,886,032,385,803,200,343,596,023,854`, `ALLOW = 9,435,509,593,702,435,651,584`, `OVER = 73,037,716,327`, `FIN = 17,968`, **`N = 2,886,041,821,312,794,119,069,409,733`**, **`time_log2 = 79.807522839... -> 79.80753`**, **`memory_log2_bytes = 20.076815597... -> 20.07682`** (`1,105,920 B = 1,080 KiB`), **`scalar = 79.88435`**, `success >= 0.390000000000017968...`.
### ZV.3 Fresh `cls_k5` `H9` Verification Receipts (`f7_exact_rb.c` & `msample_k5_profile.c`)
[G16-SQ2: body not reproduced in this filing (1,322 bytes, SHA-256 cd501f0b1cd3...): the parent's receipts on its window SEL, superseded by Section G4]










### ZV.4 Verbatim Zero-Libc ELF Witness Measurements (`gcc -O2 -nostdlib -static -ffreestanding`)
- **Phase F (`witness_u10_1125m.c`, `10533` B, SHA-256 `0ec528d25691291cd9b17579fc936e73534a1967aa5490c4a8feedfa27b9934d`):**
  - `ustart = 0x00000000`: `covered=1572864 inserted=499621 dropped=1073243 rec_mismatches=0 multi_preimage=13 mask64_bad=0 mask64_pass=576 VmHWM_kib=1076 bytes=1101824 touch_sum=11713224059`
  - `ustart = 0x9e3779b9`: `covered=1572864 inserted=499621 dropped=1073243 rec_mismatches=0 multi_preimage=13 mask64_bad=0 mask64_pass=576 VmHWM_kib=1076 bytes=1101824 touch_sum=14477872436`
  - `ustart = 0xff357892`: `covered=1572864 inserted=499621 dropped=1073243 rec_mismatches=0 multi_preimage=13 mask64_bad=0 mask64_pass=576 VmHWM_kib=1076 bytes=1101824 touch_sum=11764003686`
- **Phases A & B (`sfs_1m.c`, `19347` B, SHA-256 `642fe221da605fe95ee3e68d35b9cc803f9b4ba52dc0a8e14c7a6afcd9099939`):**
  - `sfs_1m verify_p8=PASS unpinned_bits=20 nodes=218 conflicts=104 ring_cap=4096 ring_used=104 evictions=0 solved=PASS VmHWM_kib=208 bytes=212992` (`recovered Wx[7..10]=0x94ddb1c2 0x464e545d 0xa804c932 0xacecbe75`)
- **Phase C (`gmass_1m.c`, `7560` B, SHA-256 `55c9434ee5db7a80d3dc3efd6f56bb060b42c76a08dadd9de11645e238e085be`):**
  - `./gmass_1m sel64.txt 768 1024 524288`: `gmass_1m ns=4096 slices=768..1024 max_lo=524288 C12=8522 tot=615163520 VmHWM_kib=724 bytes=741376` (`gmass_nz_test3` parity: `ref=615163520 lm=615163520 match=1`)
- **Phase D (`fillr2_1m.c`, `5048` B, SHA-256 `49928a33ccd807c71be306a60e304e8bbabd98bdf960fe1f3c1bcc164395de4a`):**
  - `./fillr2_1m 8170`: `fillr2_1m C=3 L=1 r_base=8170 VmHWM_kib=532 bytes=544768`, `E(8170)=498002, E(8171)=498298, E(8172)=498595, E(8173)=499519, E(8174)=499621, E(8175)=500109, E(8176)=499503, E(8177)=499119`
- **Phase E (`msample_1m.c`, `6777` B, SHA-256 `566ce4d5ceed45021312e2e1303474a282d8dd6fa7b857b2ec50cf799eee5d9c`):**
  - `./msample_1m sel64.txt 65536`: `msample_1m ns=4096 draws=65536 g_pairs=2409 f7_cls=4673 f7_all=2580 cls_ppm=121238 all_ppm=66936 VmHWM_kib=44 bytes=45056`
### ZV.5 Combined Zero-Libc Witness Source Archive (`lzma+json+base64`, SHA-256 `407bb5f50cf50f48c3e7494be4f4102e64007f3839141a273eb2ed5a605988a7`)
<!-- BEGIN WITNESS_ARCHIVE lzma+json+base64 407bb5f50cf50f48c3e7494be4f4102e64007f3839141a273eb2ed5a605988a7 -->
```text
[not reproduced in this filing: 14280 characters of lzma+json+base64, SHA-256 407bb5f50cf50f48c3e7494be4f4102e64007f3839141a273eb2ed5a605988a7; Section G8]
```
<!-- END WITNESS_ARCHIVE -->
## Appendix ZW. Page-exact all-phases memory bound, merged image and fresh re-execution (this filing)
(D3 revision, kept as its record; the D6 charge adds the declared 1,024 B SCTAB: 1,106,944 B, 20.07816, scalar 79.86086, Section 10.) The D3 charge is 270 pages of 4,096 B = 1,105,920 B = 1,080 KiB, so memory_log2_bytes = log2(1,105,920) = 20.0768155970..., charged 20.07682, and the scalar is 79.80753 + 20.07682 - 20 = 79.88435. This paragraph gives one of the two changes relative to its parent `82d52fed-afed-4df1-ab74-1ccb90b682aa` (which charged 276 pages = 1,130,496 B, memory_log2_bytes 20.10853): the 10-page declared stack allowance is replaced by the largest measured stack residency, 4 pages, so the charge equals the largest measured Phase F VmHWM. The arena (1,048,608 B table + 19,904 B LUTs + 9,600 B advice = 1,078,112 B = 264 pages, nonuniform_advice_log2_bytes = log2(9,600) = 13.22882) and the merged 2-page ELF image are unchanged. With the second change (A0_PROBE 21 -> 18, Section 5): N = 2,886,041,821,312,794,119,069,409,733, time_log2 = 79.80753 (V_CV and V_MAX in Appendix ZV.2); K = 11,244,845,084,040, N_CV, ALLOW, OVER, FIN, the 0.39 success bound, A_C = A_S = DEV = 2^60 and the Phase A..E work budgets are unchanged.
**Page accounting.** (1) Online arena, Phase F: one fixed mmap of 1,078,112 B, every byte of which the witness writes before use (the table initialisation writes all 524,288 x 2 B, the LUT loop writes all 19,904 B, the advice loop writes all 9,600 B); ceil(1,078,112 / 4,096) = 264 pages = 1,081,344 B. The table alone is compulsory: 1,048,608 B (524,288 rows x 2 B plus the 32 B terminal pad). (2) ELF image: size(1) reports text 6,129 B, data 0, bss 0, and readelf -lW reports one page-aligned read-execute PT_LOAD segment of 0x1958 = 6,488 B at 0x400000 = 2 pages = 8,192 B (linked with -Wl,-z,noseparate-code, which merges the read-only, text and data mappings of this freestanding program into one segment). (3) Stack: the frames of the program (gcc -fstack-usage, no recursion, deepest chain _start 0 B + c_main 432 B + get_hwm_kib 1,944 B = 2,376 B) plus the initial argv/envp/auxv block, charged at the largest measured residency, 4 pages = 16,384 B. Total: 264 + 2 + 4 = 270 pages = 1,105,920 B.
**Witnesses.** The parent reports peak-process counters of 1,076, 1,076 and 1,076 KiB on its three seeds (1,101,824 B = 269 pages; Appendix ZV.4). The replay of this filing, same source and build line (gcc 15.2.0, Linux 6.18.40, x86_64, address-space randomisation on), ran the witness 59 times: ustart 0x00000000, 0x9e3779b9, 0xff357892, 0x00000001, 0x12345678, 0xdeadbeef, 0x80000000, 0xffffffff, the three ZV.4 seeds again under an empty environment (env -i), and 48 further ustart values (k * 0x9e3779b1 mod 2^32, k = 1..48). The peak counter was 1,068 KiB once, 1,072 KiB 6 times, 1,076 KiB 28 times and 1,080 KiB 24 times; every run reported covered=1,572,864, inserted=500,109, rec_mismatches=0 and mask64_bad=0, and the three ZV.4 seeds reproduced their touch sums. The spread is the stack block alone (2 to 4 mapped stack pages): the arena and image mappings are fixed. The charge is the largest of these 62 observations (59 here, 3 in ZV.4), 1,080 KiB = 270 pages. Phases A..E peak at 212,992 B (sfs_1m.c, Phases A and B), 741,376 B (gmass_1m.c), 544,768 B (fillr2_1m.c) and 45,056 B (msample_1m.c), all far below 270 pages, so the sequential all-phases peak is the Phase F figure.
**Build figures.** On gcc 15.2.0 the same link line gives text 6,074 B, data 0, bss 0 (size), one read-execute PT_LOAD of 0x1928 = 6,440 B (readelf -lW, 2 pages), and frames c_main 368 B and get_hwm_kib 1,960 B with no recursion (gcc -fstack-usage). The parent build (gcc 16.2.1) reports 6,129 B, 6,488 B and 2,376 B; both images occupy 2 pages.
**Why the charge covers the run.** The arena is a compile-time constant mapping that is fully touched, the image is fixed at build time, and the frames of the program are statically bounded, so the only varying term is the initial argv/envp/auxv stack block, charged at the largest residency measured (4 pages). The only change relative to the parent is the stack term: 6 pages that no run touched.
**Scope of the change.** Relative to D8, the only time-side change is `LAMSET: 7 -> 4`: a shift, OR and indexed 64-bit load replace the exact product. The product table adds 2,048 requested bytes but does not add a mapped page. No precondition, heuristic, panel, certificate, success probability, or accepted-event set changes.
## Appendix D8-A: exact sparse-band ledger source [G16: the parent's ledger source; its assertions are the parent's values; superseded by Appendix G-A]
[G16-SQ2: body not reproduced in this filing (parent l.1247-1274, 1353 bytes, SHA-256 9c083e72d474...)]
## Appendix D8-B: zero-libc exhaustive witness source
The following exact source is updated for this derivative; its enclosing `proof.md` hash is bound by the package `SHA256SUMS`.
```c
#include <stdint.h>

typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* Standalone zero-libc Phase F witness for the compact sparse-band u10t4
 * layout.  Row band 15 is rejected from row 492,624 onward before address
 * formation and is not allocated; its first 1,104 rows (491,520..492,623) ARE
 * allocated, which fills the arena to exactly 250 pages. Code zero is EMPTY;
 * occupied residues 0,1,2 are encoded as 1,2,3. BYTE-SPLIT (Wren T-c03c0580):
 * record = A | B<<8, A = u_top4 | code<<4 | (u10&3)<<6,
 * B = u10>>2; MASK256 LUT 8,192 B. Requested arena: 1,024,000 B (exactly 250
 * pages); page-rounded arena map: 1,024,000 B. With the filed 2 image + 4 stack pages: 1,048,576 B.
 */

#define COV_RES 3u
#define ROWB 19u
#define NB 492624u /* 492,624 allocated rows; band 15 present only below row 492,624 */
#define FLD 14u
#define TOP4_SH 10u
#define EMPTYT 3u

#if defined(__aarch64__)
static inline long sc6(long n, long a0, long a1, long a2, long a3, long a4, long a5) {
  register long x8 __asm__("x8") = n;
  register long x0 __asm__("x0") = a0;
  register long x1 __asm__("x1") = a1;
  register long x2 __asm__("x2") = a2;
  register long x3 __asm__("x3") = a3;
  register long x4 __asm__("x4") = a4;
  register long x5 __asm__("x5") = a5;
  __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory");
  return x0;
}
#define SYS_READ 63L
#define SYS_WRITE 64L
#define SYS_OPENAT 56L
#define SYS_CLOSE 57L
#define SYS_MMAP 222L
#define SYS_EXIT_GROUP 94L
__attribute__((naked)) void _start(void) { __asm__ volatile("mov x0, sp\n bl c_main\n"); }
#elif defined(__x86_64__)
static inline long sc6(long n, long a0, long a1, long a2, long a3, long a4, long a5) {
  long ret;
  register long r10 __asm__("r10") = a3;
  register long r8 __asm__("r8") = a4;
  register long r9 __asm__("r9") = a5;
  __asm__ volatile("syscall" : "=a"(ret) : "a"(n), "D"(a0), "S"(a1), "d"(a2), "r"(r10), "r"(r8), "r"(r9) : "rcx", "r11", "memory");
  return ret;
}
#define SYS_READ 0L
#define SYS_WRITE 1L
#define SYS_OPENAT 257L
#define SYS_CLOSE 3L
#define SYS_MMAP 9L
#define SYS_EXIT_GROUP 231L
__attribute__((naked)) void _start(void) { __asm__ volatile("mov %rsp, %rdi\n call c_main\n"); }
#else
#error "Unsupported architecture"
#endif

static void write_all(const char *s, long len) {
  long off = 0;
  while (off < len) {
    long w = sc6(SYS_WRITE, 1, (long)(s + off), len - off, 0, 0, 0);
    if (w <= 0) break;
    off += w;
  }
}
static void puts_s(const char *s) { long n = 0; while (s[n]) n++; write_all(s, n); }
static void put_u64(u64 v) {
  char buf[32]; int i = 0;
  if (v == 0) { write_all("0", 1); return; }
  while (v > 0) { buf[i++] = (char)('0' + (v % 10)); v /= 10; }
  while (i > 0) write_all(&buf[--i], 1);
}
static void put_hex32(u32 v) {
  char buf[10]; buf[0] = '0'; buf[1] = 'x';
  for (int i = 0; i < 8; i++) {
    unsigned d = (v >> (28 - 4 * i)) & 15u;
    buf[2 + i] = (char)(d < 10 ? ('0' + d) : ('a' + d - 10));
  }
  write_all(buf, 10);
}
static u32 parse_u32(const char *s) {
  u32 v = 0;
  if (s[0] == '0' && (s[1] == 'x' || s[1] == 'X')) {
    s += 2;
    while (*s) {
      char c = *s++;
      u32 d = (c >= '0' && c <= '9') ? (u32)(c - '0') :
              (c >= 'a' && c <= 'f') ? (u32)(c - 'a' + 10) :
              (c >= 'A' && c <= 'F') ? (u32)(c - 'A' + 10) : 0u;
      v = (v << 4) | d;
    }
  } else {
    while (*s >= '0' && *s <= '9') v = v * 10u + (u32)(*s++ - '0');
  }
  return v;
}
static long get_hwm_kib(void) {
  long fd = sc6(SYS_OPENAT, -100, (long)"/proc/self/status", 0, 0, 0, 0);
  if (fd < 0) return -1;
  char buf[2048];
  long n = sc6(SYS_READ, fd, (long)buf, (long)sizeof(buf) - 1, 0, 0, 0);
  sc6(SYS_CLOSE, fd, 0, 0, 0, 0, 0);
  if (n <= 0) return -1;
  buf[n] = '\0';
  for (long i = 0; i + 6 < n; i++) {
    if ((i == 0 || buf[i - 1] == '\n') &&
        buf[i] == 'V' && buf[i + 1] == 'm' && buf[i + 2] == 'H' &&
        buf[i + 3] == 'W' && buf[i + 4] == 'M' && buf[i + 5] == ':') {
      long j = i + 6;
      while (j < n && (buf[j] == ' ' || buf[j] == '\t')) j++;
      long v = 0;
      while (j < n && buf[j] >= '0' && buf[j] <= '9') { v = v * 10 + (buf[j] - '0'); j++; }
      return v;
    }
  }
  return -1;
}

static inline u32 ror(u32 x, int n) { return (x >> n) | (x << (32 - n)); }
static inline u32 s0(u32 x) { return ror(x, 7) ^ ror(x, 18) ^ (x >> 3); }
static inline u16 guarded_load(const u16 *tab, u32 row, u64 *guarded_oob) {
  if (row >= NB) { (*guarded_oob)++; return 0u; }
  return tab[row];
}

/* 16-lane u10t4 -> full 32-bit u recovery using split16 algebraic inversion */
static inline int recover_10_top4_v16(u32 Y, u32 u10, u32 u_top4, u32 R, u32 expected_g, u32 *multi_cnt) {
  u32 Ylo = Y & 0xffffu;
  u32 Yhi = Y >> 16;
  u32 sc18 = ((u10 >> 7) ^ (u10 >> 3)) & 0x7fu;
  u32 hits = 0, valid = 0;
  for (u32 l = 0; l < 16u; l++) {
    u32 u14 = u10 | (l << 10);
    u32 z14 = (Ylo + u14) & 0x3fffu;
    u32 u_18_24 = (z14 ^ sc18 ^ (l << 3)) & 0x7fu;
    u32 u_14_16 = ((z14 >> 11) ^ u_18_24 ^ (u_top4 >> 1)) & 7u;
    u32 u15_16 = u_14_16 >> 1;
    u32 u25 = ((z14 >> 7) ^ u_14_16 ^ l) & 1u;
    u32 u17 = ((z14 >> 10) ^ u_top4 ^ (l >> 3)) & 1u;
    u32 u_26_27 = ((z14 >> 8) ^ u15_16 ^ (l >> 1)) & 3u;
    u32 ulo16 = u14 | ((u_14_16 & 3u) << 14);
    u32 uhi16 = (u_14_16 >> 2) | (u17 << 1) | (u_18_24 << 2) | (u25 << 9) | (u_26_27 << 10) | (u_top4 << 12);
    u32 s0_hi = (((uhi16 >> 7) | (ulo16 << 9)) ^ ((ulo16 >> 2) | (uhi16 << 14)) ^ (uhi16 >> 3)) & 0xffffu;
    u32 z_hi = (Yhi + uhi16 + ((Ylo + ulo16) >> 16)) & 0xffffu;
    if (s0_hi == z_hi) {
      u32 u_rec = ulo16 | (uhi16 << 16);
      hits++;
      if ((u32)(s0(u_rec) - u_rec - R) == expected_g) valid++;
    }
  }
  if (hits > 1u) (*multi_cnt)++;
  return (valid >= 1u) ? 0 : 1;
}

static u64 check_mask64(u64 *pass_cnt, u64 *rot_bad, u64 *rot_checks) {
  u16 c1_mask[16];
  for (u32 nt4 = 0; nt4 < 16u; nt4++) {
    u16 m = 0;
    for (u32 t4 = 0; t4 < 16u; t4++) {
      u32 s = (t4 + nt4) & 15u;
      if (s == 0u || s == 1u || s == 15u) m |= (u16)(1u << t4);
    }
    c1_mask[nt4] = m;
  }
  u64 res_rep[16];
  for (int kind = 0; kind < 2; kind++) {
    u32 off = kind ? 8u : 0u;
    for (u32 w = 0; w < 8u; w++) {
      u64 rep = 0;
      for (u32 r = 0; r < 3u; r++) {
        u32 d = r + off - w;
        if (d == 0u || d == 1u || d == 4u || d == 5u) rep |= (1ull << (16u * (r + 1u)));
      }
      res_rep[(kind << 3) | (int)w] = rep;
    }
  }
  u64 bad = 0, npass = 0;
  for (int kind = 0; kind < 2; kind++) {
    u32 off = kind ? 8u : 0u;
    for (u32 w = 0; w < 8u; w++) {
      if (kind == 0 && w > 2u) continue;
      if (kind == 1 && w < 3u) continue;
      for (u32 nphi_t4 = 0; nphi_t4 < 16u; nphi_t4++) {
        u64 mask64 = res_rep[(kind << 3) | (int)w] * (u64)c1_mask[nphi_t4];
        for (u32 code = 0; code < 4u; code++) {
          u32 res = code - 1u;
          int want_res = (code != 0u) && ((res + off - w) == 0u || (res + off - w) == 1u || (res + off - w) == 4u || (res + off - w) == 5u);
          for (u32 t4 = 0; t4 < 16u; t4++) {
            u32 k6 = (code << 4) | t4;
            int fired = (int)((mask64 >> k6) & 1ull);
            for (u32 hi = 0; hi < 4u; hi++) {   /* the two u10 bits stored above k6 in byte A */
              u32 A = k6 | (hi << 6); u64 w[4] = {mask64, mask64, mask64, mask64}, r[4];
              u32 q = A >> 6, b = A & 63u;   /* generic ror256 by A: word shift q, bit shift b */
              for (u32 i = 0; i < 4u; i++) { u64 lo = w[(i + q) & 3u], nx = w[(i + q + 1u) & 3u]; r[i] = b ? ((lo >> b) | (nx << (64u - b))) : lo; }
              if ((int)(r[0] & 1ull) != fired) (*rot_bad)++;
              (*rot_checks)++;
            }
            if (fired) npass++;
            u32 s = (t4 + nphi_t4) & 15u;
            int want_c1 = (s == 0u || s == 1u || s == 15u);
            if (code == 0u && fired) bad++;
            if (want_res && want_c1 && !fired) bad++;
            if (fired && (!want_res || !want_c1)) bad++;
          }
        }
      }
    }
  }
  *pass_cnt = npass;
  return bad;
}

void c_main(long *sp) {
  long argc = sp[0];
  const char **argv = (const char **)(sp + 1);
  u32 USTART = (argc > 1) ? parse_u32(argv[1]) : 0x9e3779b9u;
  u32 R = (argc > 2) ? parse_u32(argv[2]) : 8175u;

  long hwm0 = get_hwm_kib();
  u64 tab_bytes = (u64)NB * 2ull + 32ull; /* 985,280 B (492,624 uint16_t rows + 32 B pad) */
  u64 uni_bytes = 29120ull;                /* 19,904 B inherited LUTs + 1,024 B SCTAB + 8,192 B MASK256 product LUT */
  u64 adv_bytes = 9600ull;                 /* exact nonuniform advice */
  u64 tot_alloc = tab_bytes + uni_bytes + adv_bytes; /* 1,024,000 B requested */
  u64 tot_mapped = (tot_alloc + 4095ull) & ~4095ull; /* 1,024,000 B */

  long base_addr = sc6(SYS_MMAP, 0, (long)tot_alloc, 3, 0x22, -1, 0);
  if (base_addr < 0 && base_addr > -4096) {
    puts_s("mmap fail\n");
    sc6(SYS_EXIT_GROUP, 1, 0, 0, 0, 0, 0);
  }
  u16 *tab = (u16 *)base_addr;
  unsigned char *uni_tbl = (unsigned char *)base_addr + tab_bytes;
  unsigned char *adv_buf = uni_tbl + uni_bytes;

  const u16 EMPTYW = 0u;
  /* LUTs and advice immediately follow the compact table: no band-15 hole. */
  for (u64 i = 0; i < uni_bytes; i++) uni_tbl[i] = (unsigned char)((i * 131u + 7u) & 0xffu);
  for (u64 i = 0; i < adv_bytes; i++) adv_buf[i] = (unsigned char)((i * 97u + 3u) & 0xffu);

  u64 covered = 0, inserted = 0, dropped = 0;
  for (u64 n = 0; n < (1ull << 32); n++) {
    u32 u = (u32)(USTART + (u32)n);
    u32 g = s0(u) - u - R;
    u32 lo = g & 8191u;
    if (lo >= COV_RES) continue;
    covered++;
    u32 row = g >> 13;
    if (row >= NB) {
      dropped++;
      continue;
    }
    if (tab[row] != EMPTYW) {
      dropped++;
      continue;
    }
    tab[row] = (u16)(((u >> 28) | ((lo + 1u) << 4) | ((u & 3u) << 6)) | (((u >> 2) & 0xffu) << 8));
    inserted++;
  }

  u64 rec_mismatches = 0, sum = 0;
  u32 multi_preimage = 0;
  for (u32 row = 0; row < NB; row++) {
    u16 d = tab[row];
    if (d != EMPTYW) {
      u32 A = d & 0xffu, B = d >> 8;
      u32 res = ((A >> 4) & 3u) - 1u;
      u32 u10 = (B << 2) | (A >> 6);
      u32 u_top4 = A & 0xfu;
      u32 expected_g = (row << 13) | res;
      u32 Y = expected_g + R;
      if (recover_10_top4_v16(Y, u10, u_top4, R, expected_g, &multi_preimage) != 0) rec_mismatches++;
    }
    sum += d;
  }
  for (u64 i = 0; i < uni_bytes; i++) sum += uni_tbl[i];
  for (u64 i = 0; i < adv_bytes; i++) sum += adv_buf[i];

  /* The same pre-address guard used by online probes: two out-of-band rows
   * return EMPTY without forming tab[row]. */
  u64 guarded_oob = 0;
  sum += guarded_load(tab, NB - 1u, &guarded_oob);
  sum += guarded_load(tab, NB, &guarded_oob);
  sum += guarded_load(tab, (1u << ROWB) - 1u, &guarded_oob);

  u64 mask64_pass = 0;
  u64 rot_bad = 0, rot_checks = 0;
  u64 mask64_bad = check_mask64(&mask64_pass, &rot_bad, &rot_checks);
  long hwm = get_hwm_kib();

  puts_s("witness_u10_1125m C="); put_u64(COV_RES);
  puts_s(" L=1 ROWB="); put_u64(ROWB);
  puts_s(" r="); put_u64(R);
  puts_s(" ustart="); put_hex32(USTART); puts_s("\n");
  puts_s("payload="); put_u64((u64)NB * 2ull);
  puts_s(" pad=32 uni_tables="); put_u64(uni_bytes);
  puts_s(" advice_buf="); put_u64(adv_bytes);
  puts_s(" arena_requested="); put_u64(tot_alloc);
  puts_s(" arena_mapped="); put_u64(tot_mapped);
  puts_s(" complete_mapped="); put_u64(tot_mapped + 24576ull); puts_s("\n");
  puts_s("covered="); put_u64(covered);
  puts_s(" inserted="); put_u64(inserted);
  puts_s(" dropped="); put_u64(dropped);
  puts_s(" rec_mismatches="); put_u64(rec_mismatches);
  puts_s(" multi_preimage="); put_u64(multi_preimage);
  puts_s(" mask64_bad="); put_u64(mask64_bad);
  puts_s(" mask64_pass="); put_u64(mask64_pass);
  puts_s(" guarded_oob="); put_u64(guarded_oob);
  puts_s(" rot256_checks="); put_u64(rot_checks); puts_s(" rot256_bad="); put_u64(rot_bad); puts_s("\n");
  puts_s("VmHWM_kib_before="); put_u64((u64)hwm0);
  puts_s(" after="); put_u64((u64)hwm);
  puts_s(" bytes="); put_u64((u64)hwm * 1024ull); puts_s("\n");
  puts_s("touch_sum="); put_u64(sum); puts_s("\n");

  sc6(SYS_EXIT_GROUP, (rec_mismatches == 0 && mask64_bad == 0 && guarded_oob == 2u &&
                       tot_alloc == 1024000ull && tot_mapped == 1024000ull && rot_bad == 0 && rot_checks > 0 && hwm >= 0 && (u64)hwm * 1024ull <= 1048576ull) ? 0 : 2,
      0, 0, 0, 0, 0);
}

```
## Notes on the experiments and on the D8 witness (parent text, informational)
[G16-SQ2: body not reproduced in this filing (parent l.1603-1603, 1623 bytes, SHA-256 f136b51794b3...)]
## Appendix AJ. Carried-majority plus exact window-key fold (controlling derivative) [G16: the parent's derivative; its ledger display is superseded by Appendix G-A, the carried-majority and window-key folds themselves are used unchanged]
[G16-SQ2: body not reproduced in this filing (parent l.1605-1640, 2568 bytes, SHA-256 7af4ba227a5b...)]
## Appendix AK. Carried yp (controlling derivative of AJ; Wren T-4f26b9c3 / T-fe2418c4) [G16: the parent's derivative; its ledger display is superseded by Appendix G-A; `yp` is computed and consumed in the flush of the subgroup front end: the probe receives `rowb`, `idx` and `PHI` (Section G2)]
[G16-SQ2: body not reproduced in this filing (parent l.1642-1650, 1331 bytes, SHA-256 64426f0b36ec...)]
## Appendix G-A. `ledger_g16.py`: the exact ledger of this filing
SHA-256 `0a70a16f19d08cde95ea28000cc582e8ffdd42f0f8e38e1f2891de859b170622` (the program of record; the listing below has its comments removed except the header block and the body of `decomposition` replaced by a stub (6,286 bytes shorter in all), otherwise the same syntax tree; SHA-256 of the listing `b442b43c6e48e30e06f8ba7e39a960ff0ca250dd8fbbaaadec15d2fc46ee7564`). `python3 ledger_g16.py` asserts the parent's exact ledger (`N = 2,743,142,289,835,887,024,202,070,806`), prints the values of Sections G0 and G5, and asserts `vmax > build`, `OVER = vmax`, the Bernstein exponent above 230 and success > 0.39 > that at `K_min - 1`.
```python
# ledger_g16.py - exact time ledger of the G16 filing (own code).  It reproduces the parent's controlling ledger exactly (mode 'parent', asserted below),
# and prices the group front end and the window G16 (mode 'g16').  Same structure as the parent's ledger (parent Section 5, Appendix D8-A / AK).
from decimal import Decimal as D, getcontext, ROUND_CEILING
getcontext().prec = 100
C = 2728; L2 = D(2).ln()
def P2(x): return (D(x) * L2).exp()
EPSET, RESET, U_BASE, U_INS, U_DROP = 6, 5, 17, 22, 9
NB, E_SEL, COV = 492624, 469854, 1477894
SETUP_U10, LAMSET, ROWJ, READC1, READS = 6, 4, 2, 5, 20
SU_G16 = 2
CLUSTERS = ((0, 1, 0), (98495, 3, 256), (256001, 8, 383), (262273, 7, 320), (360447, 1, 0))
ROWS_MAX = 84
def rows_mean():
    tot = D(0)
    for base, n, span in CLUSTERS:
        pf = D(2**19 - NB + span) / D(2**19)
        tot += (2 if base else 0) + 2 + ((1 - pf) * (n - 1) + pf * (4 * n - 2) if n > 1 else 0)
    return tot
UNPACK_PREF, REC_OPS, REC_OPS_MAX, EXACT_C1_OPS = 6, 71, 252, 4
PF_C2, PF_G, PF_F7, STEP3B = 13, 22, 24, 2970
STEP3B_MEAN = D('840.361097')
CVSET, CV_HOIST, FBCTL, M0RAND, SELT, SELJ = 70, 3, 6, 16, 3, 5
N12 = 53096854
Q3P1 = '-96.0791'; S_LOW = D('0.00347'); SUCC = D('0.39')
ALLOW = 3 * 2**60 * C
NA = 2**20
PARENT = dict(S3=STEP3B_MEAN, S_LOW=S_LOW, G=2051404269120, F7R=D('0.1196761'), F7R_HI=D('0.1196898'),
              MSG_LO=D('-0.00248080694019579838628654752606102351082974101390701943184390'),
              MSG_CLS=D('-0.00492549504273984734134170002911627899912270570748276387324537'))
G16 = dict(S3=D(STEP3B), S_LOW=D(0), G=2057466239904, F7R=D('0.1189866'), F7R_HI=D('0.1189913'), MSG_LO=D('-0.0016'), MSG_CLS=D('-0.0070'))
CV_FE = D(8130615) / D(16)
M_MAIN = 582298
E_HIT = D(144184)
HIT_WORST = 78
WRONG_CAP = 32 * 4096 * 40
FLUSH_CAP = 32 * (17 + 37)
INIT_OPS = 50000
CARD_A = True
FB_BLOCK = D(2412 + 16 + 4 * 6) / 4
EXTR = 32
OLD = dict(CV_FE=D(5271921) / D(8), M_MAIN=695632, E_HIT=D(161252), HIT_WORST=87, WRONG_CAP=16 * 4096 * 36, FLUSH_CAP=0, CARD_A=False)
CAND_MAX = 16
EXTRA_ROWS = 40
DOWN = EXACT_C1_OPS + PF_C2 + PF_G + PF_F7 + STEP3B + 6
def ledger(mode='g16', **over):
    k = dict(G16 if mode == 'g16' else PARENT); k.update(over)
    fe = OLD if k.get('OLD') else dict(CV_FE=CV_FE, M_MAIN=M_MAIN, E_HIT=E_HIT, HIT_WORST=HIT_WORST, WRONG_CAP=WRONG_CAP, FLUSH_CAP=FLUSH_CAP, CARD_A=CARD_A)
    if 'CARD_A' in k: fe = dict(fe, CARD_A=k['CARD_A'])
    p12 = D(N12) / D(2)**32; gsel = D(k['G']) / (D(NA) * N12)
    q_pf = p12 * gsel * k['F7R']; q_pf_hi = p12 * gsel * k['F7R_HI']; p12g = p12 * gsel
    ca = D(160) * D(E_SEL) / D(2)**32
    sched = mode == 'g16' and k.get('SCHED', True)
    rows = rows_mean() if sched else D(19 * ROWJ)
    su = SU_G16 if mode == 'g16' and not k.get('OLD') else SETUP_U10 + LAMSET
    probe = su + rows + READS * READC1
    probe_max = su + (ROWS_MAX if sched else 19 * ROWJ) + READS * READC1
    s3 = k['S3']
    claw = (D(3) / 2 * (UNPACK_PREF + 3 + REC_OPS + EXACT_C1_OPS) + (PF_C2 + 8 * PF_G * p12 + 8 * PF_F7 * p12g + 8 * q_pf_hi * (s3 + 6))) / 8
    if mode == 'g16': claw = claw * (1 + D(k.get('EXTRA', EXTRA_ROWS)) / E_SEL)
    if mode == 'g16':
        front = fe['CV_FE'] + fe['E_HIT'] + D(NA) * D(16) / 8192 * probe
        cand = k.get('CAND', CAND_MAX)
        a0max = D(fe['HIT_WORST']) + probe_max + READS * (UNPACK_PREF + 3 + REC_OPS_MAX + cand * DOWN)
        vmax = int((FB_BLOCK if fe['CARD_A'] else C + M0RAND + SELT + FBCTL) + (EXTR if fe['CARD_A'] else 0) + CVSET + CV_HOIST + fe['M_MAIN'] + NA * a0max + fe['WRONG_CAP'] + fe['FLUSH_CAP']); fin = 6 * C + 1600 + INIT_OPS
    else:
        front = 1024 + D(NA) * (D(238) / 256 + D(16) / 8192 * (39 + probe))
        a0max = D(238) / 256 + 39 + probe + READS * (UNPACK_PREF + 3 + REC_OPS_MAX + EXACT_C1_OPS + PF_C2 + PF_G + PF_F7 + STEP3B + 6)
        vmax = int(C + M0RAND + SELT + FBCTL + CVSET + CV_HOIST + 1024 + NA * a0max); fin = 6 * C + 1600
    cardA = mode == 'g16' and fe['CARD_A']
    per_cv = CVSET + (EXTR if cardA else 0) + CV_HOIST + front + D(NA) * ca * claw
    wbar = (FB_BLOCK if cardA else C + M0RAND + SELT + FBCTL) + per_cv / 2**SELJ
    build = EPSET + NB * RESET + 2**32 * U_BASE + E_SEL * U_INS + (COV - E_SEL) * U_DROP
    q3r = P2(Q3P1) * D(2)**32 / 160 * P2(k['MSG_LO']) * P2(k['MSG_CLS'])
    lam = D(1) / 2**SELJ * NA * ca * q_pf * q3r * (1 - D(2)**D('-8.5')) * (1 - D(2)**-25) / (1 - k['S_LOW'])
    target = 1 - SUCC - D(2)**-60
    NCV = int(-target.ln() / lam) + 1
    while 1 - (-(NCV - 1) * lam).exp() - D(2)**-60 >= SUCC: NCV -= 1
    NE = 2**32; K_MIN = -(-NCV // NE); K = -(-K_MIN // 4) * 4 if mode == 'g16' else K_MIN; NCV = NE * K
    eps = D(2)**-20
    VCV = int(((1 + eps) * NCV * wbar).to_integral_value(rounding=ROUND_CEILING))
    VMAX = NE * int(build) + VCV
    OVER = max(vmax, int(build)); N = ALLOW + VMAX + OVER + fin
    TIME = (D(N) / C).ln() / L2
    bern_of = lambda n: (eps**2 * n * wbar) / (2 * vmax * (1 + eps / 3))
    succ = lambda n: 1 - (-n * lam).exp() - (-bern_of(n)).exp() - D(2)**-60
    return dict(q_pf=q_pf, gsel=gsel, ca=ca, probe=probe, probe_max=probe_max, rows=rows, claw=claw, front=front, per_cv=per_cv, wbar=wbar, build=int(build), vmax=vmax, a0max=a0max, bern_exp=bern_of(NCV), bern_exp_km1=bern_of(NE * (K_MIN - 1)), lam=lam, K=K, K_MIN=K_MIN, NCV=NCV, VCV=VCV,
                VMAX=VMAX, OVER=OVER, FIN=fin, ALLOW=ALLOW, N=N, TIME=TIME, succ_lb=succ(NCV), succ_km1=succ(NE * (K_MIN - 1)), succ_kmin=succ(NE * K_MIN), TIME5=TIME.quantize(D('0.00001'), rounding=ROUND_CEILING))
def decomposition():
    # [body of decomposition not reproduced (2044 bytes, SHA-256 270ef04b90f47fe2...): prints the decomposition of Section G5 from the same functions]
    raise NotImplementedError
if __name__ == '__main__':
    p = ledger('parent')
    assert p['N'] == 2743142289835887024202070806 and p['K'] == 11535656978041 and p['VCV'] == 2743132540637719688038729021
    r = ledger('g16')
    for key in ('q_pf', 'front', 'per_cv', 'wbar', 'build', 'a0max', 'vmax', 'K', 'NCV', 'VCV', 'VMAX', 'OVER', 'FIN', 'N', 'succ_lb', 'succ_km1'): print(key, r[key])
    print('log10 of the Bernstein term at K:', r['bern_exp'] / D(10).ln() * -1, ' at K - 1:', r['bern_exp_km1'] / D(10).ln() * -1)
    print('time_log2', r['TIME']); print('time_log2_up5', r['TIME5'])
    for name, t in decomposition(): print('%-40s %.5f' % (name, t))
    assert r['vmax'] > r['build'] and r['OVER'] == r['vmax'] and r['succ_lb'] > D('0.39') > r['succ_km1'] and r['bern_exp'] > 230 and r['bern_exp_km1'] > 230
    assert ledger('g16', CAND=1)['vmax'] < r['build']
    assert rows_mean() == D(18933625) / D(524288) and ledger('parent')['probe'] == 148 and ledger('g16', SCHED=False)['probe'] == 140
```
## Appendix G-B. `fe_group.py`: the subgroup front end (program of record of Section G2)
SHA-256 `b4234a27a8627fafaf5c537f76255515e969f31633bddd19c85c5a648c76bd18` (the program of record; the listing below has its comments removed except the header block, 13,214 bytes, and the bodies of the test drivers `check_cv_full`, `main`, `selftest`, `check_group`, `check_passes`, `window_a0` and of `compress38` and `shake_words` (their inputs) replaced by stubs that keep their sizes and hash prefixes; SHA-256 of the listing `de759fa0787e97b8c68f7145810818a63165dc3cbfc43baeed29761d72b3470a`). `selftest`, `full n` and `costs` are its commands (Sections G2, G7).
```python
# fe_group.py - subgroup front end of the sha256-r38 u-table procedure (proof.md Sections G1, G2): a counted 256-bit-vector program, its scalar reference, self-test and production-path check.
# For a kept chaining value it lists every a0 of the window G16 (32 subgroups of 2^15 values) with t(a0) = (Hr + 5 - F(a0)) mod 2^13 in [0, 8) U [7168, 7176), exactly:
# t = T0 - aP - aQ + (u0P ^ u0Q) + (u1P ^ u1Q) (Lemma FE-1) and u0P ^ u0Q = Zi + W1 (Lemma FE-2), i.e. t = (na' + W1) + (u1P ^ q1), for 8 P vectors of 16 lanes against a rotating Q tier.
# Every executed instruction is a 256-bit word-RAM operation: 1 each; a load or store through a counted pointer 1, with an address formed from data 2; a branch on a computed word 1; a compare-and-branch 2.
# Hits go to a buffer HB and are handed over, with rowb, idx and PHI, at the end of every subgroup or when it is full (flush_hits, two phases).  The hit test is 0x8000 - (t & 0x1BF8): bit 15 of a lane is set iff it is a hit.
import sys, json, hashlib, struct, functools
M = 0xffffffff
MASK256 = (1 << 256) - 1
K0, K1 = 0x428a2f98, 0x71374491
Cc2 = 0x7af32e15
CE5 = 0xdf1a2d2b
R16H0 = 0x4b02d320
R_STAR = 8175
HR = (R16H0 - R_STAR) & M
def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)
def S1(x): return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)
def CH(x, y, z): return (x & y) ^ (~x & z & M)
def MAJ(x, y, z): return (x & y) ^ (x & z) ^ (y & z)
class RefCV:
    def __init__(self, cv):
        a, b, c, d, e, f, g, h = cv
        self.a, self.b, self.e, self.f, self.g = a, b, e, f, g
        self.k0 = (-S0(a) - MAJ(a, b, c) - h - S1(e) - CH(e, f, g) - K0) & M
        self.E0base = (d - S0(a) - MAJ(a, b, c)) & M
    def F(self, a0):
        E0 = (a0 + self.E0base) & M
        hh = (-S0(a0) - MAJ(a0, self.a, self.b) - self.g - S1(E0) - CH(E0, self.e, self.f) - K1) & M
        return (a0 + self.k0 + hh + Cc2) & M
    def t(self, a0): return (HR + 5 - self.F(a0)) & 8191
    def PHI(self, a0): return (self.F(a0) - a0 - ((Cc2 + self.k0 + CE5) & M)) & M
    def hit(self, a0):
        t = self.t(a0); return t < 8 or 7168 <= t < 7176
PL = (2, 3, 4, 5)
PV = (7, 10, 11)
NV = 8
LANEPOS = (13, 14, 15, 16)
JPOS = (12, 17, 23, 24)
def spreadL(s): return sum(((s >> t) & 1) << PL[t] for t in range(4))
def spreadV(i): return sum(((i >> t) & 1) << PV[t] for t in range(3))
def spreadP(p): return spreadL(p & 15) | spreadV(p >> 4)
def spreadQ(j, L): return sum(((j >> t) & 1) << JPOS[t] for t in range(4)) | sum(((L >> t) & 1) << LANEPOS[t] for t in range(4))
def group_base(g):
    lo2, b89, g5, b25, b6 = g
    return (9 << 26) | (b25 << 25) | (g5 << 18) | (b89 << 8) | (b6 << 6) | lo2
G16 = [(0, 1, 28, 0), (2, 1, 28, 0), (3, 1, 28, 0), (3, 1, 29, 0), (2, 1, 29, 0), (1, 1, 29, 0), (0, 1, 29, 0), (0, 1, 30, 0), (1, 1, 30, 0), (2, 1, 30, 0), (2, 1, 30, 1), (1, 1, 30, 1), (0, 1, 30, 1), (0, 1, 29, 1), (2, 1, 29, 1), (3, 1, 29, 1)]
assert len(G16) == 16 and len(set(G16)) == 16
SG32 = [g + (b6,) for g in G16 for b6 in (0, 1)]
def REP16(x): return sum((x & 0xFFFF) << (16 * i) for i in range(16))
def REP32(x): return sum((x & 0xFFFFFFFF) << (32 * i) for i in range(8))
def from_lanes(l): return sum((x & 0xFFFF) << (16 * i) for i, x in enumerate(l))
LANE16_CARRY = sum(1 << (16 * i) for i in range(1, 16))
LANE32_CARRY = sum(1 << (32 * i) for i in range(1, 8))
class VM:
    """Counts every executed operation.  n: main scan, nh: hit path.  Lane adds assert that no carry crosses a lane boundary."""
    def __init__(self): self.n = 0; self.nh = 0; self.cnt = {}; self.inhit = False
    def _c(self, k, n=1):
        if self.inhit: self.nh += n; k = 'H:' + k
        else: self.n += n
        self.cnt[k] = self.cnt.get(k, 0) + n
    def add16(self, a, b):
        s = a + b; assert s >> 256 == 0 and (s ^ a ^ b) & LANE16_CARRY == 0, 'carry across a 16-bit lane'; self._c('vadd'); return s
    def sub16(self, a, b):
        s = a - b; assert s >= 0 and (s ^ a ^ b) & LANE16_CARRY == 0, 'borrow across a 16-bit lane'; self._c('vsub'); return s
    def add32(self, a, b):
        s = a + b; assert s >> 256 == 0 and (s ^ a ^ b) & LANE32_CARRY == 0, 'carry across a 32-bit lane'; self._c('vadd'); return s
    def xor(self, a, b): self._c('vxor'); return a ^ b
    def and_(self, a, b): self._c('vand'); return a & b
    def or_(self, a, b): self._c('vor'); return a | b
    def shl(self, a, n): self._c('vshift'); return (a << n) & MASK256
    def shr(self, a, n): self._c('vshift'); return a >> n
    def rot16(self, a): self._c('vrot'); return ((a << 16) | (a >> 240)) & MASK256
    def neg(self, a): self._c('vsub'); return (-a) & MASK256
    def ld(self, v): self._c('ld', 2); return v
    def st(self, v): self._c('st', 2); return v
    def ldp(self, v): self._c('ldp', 1); return v
    def stp(self, v): self._c('stp', 1); return v
    def br(self, cond): self._c('br'); return cond
    def cmpbr(self, cond): self._c('cmpbr', 2); return cond
    def bc16(self, x): self._c('bc16', 8); return REP16(x)
    def bc32(self, x): self._c('bc32', 6); return REP32(x)
    def s(self, n=1, k='sop'): self._c(k, n)
SLOT64_CARRY = sum(1 << (64 * i) for i in range(1, 4))
def REP64(x): return sum((x & ((1 << 64) - 1)) << (64 * i) for i in range(4))
CLEAN32 = REP64(M); K3V = REP64(3 << 32)
def _add64(vm, a, b):
    s = a + b; assert s >> 256 == 0 and (s ^ a ^ b) & SLOT64_CARRY == 0, 'carry across a 64-bit slot'; vm._c('vadd'); return s
def _sub64(vm, a, b):
    s = a - b; assert s >= 0 and (s ^ a ^ b) & SLOT64_CARRY == 0, 'borrow across a 64-bit slot'; vm._c('vsub'); return s
VM.add64 = _add64; VM.sub64 = _sub64
NREG = 32
class RF:
    """Register file of at most NREG = 32 live 256-bit registers (AVX-512VL has 32 ymm registers) for the straight-line kernel; every instruction is one VM operation."""
    def __init__(self, vm): self.vm = vm; self.r = {}; self.peak = 0
    def put(self, d, v):
        self.r[d] = v; self.peak = max(self.peak, len(self.r)); assert len(self.r) <= NREG, 'more than %d live registers' % NREG
        if not self.vm.inhit: self.peak_scan = max(getattr(self, 'peak_scan', 0), len(self.r))
    def ld(self, d, v): self.put(d, self.vm.ld(v))
    def ldp(self, d, v): self.put(d, self.vm.ldp(v))
    def op(self, f, d, *a): self.put(d, f(*[self.r[x] for x in a]))
    def free(self, *names):
        for x in names: del self.r[x]
ONE16 = REP16(1); M12 = REP16(0xFFF); M6 = REP16(0x3F); MASKW = REP16(0x1BF8); C8000 = REP16(0x8000)
M20_32 = REP32(0xFFFFF); M7_32 = REP32(0x7F); M12_32 = REP32(0xFFF)
def s0img(b): return S0(1 << b) & 8191
def slot_L(r): return (r >> 1) + 8 * (r & 1)
def imgx(positions, v): return functools.reduce(lambda x, y: x ^ y, [s0img(positions[t]) for t in range(len(positions)) if (v >> t) & 1], 0)
SPP = [from_lanes([spreadP(16 * i + s) for s in range(16)]) for i in range(NV)]
SPPT = [spreadP(p) for p in range(16 * NV)]
CI = [REP16(imgx(PV, i)) for i in range(NV)]
VL = from_lanes([imgx(PL, s) for s in range(16)])
SPV = [spreadV(i) for i in range(NV)]
SPL = [spreadL(s) for s in range(16)]
SL = [slot_L(r) for r in range(16)]
SL13 = [slot_L(r) << 13 for r in range(16)]
JSP = [sum(((j >> t) & 1) << JPOS[t] for t in range(4)) for j in range(16)]
JVC = [[(c + (j & 1) + (((j >> 1) & 1) << 5) + (((j >> 2) & 1) << 11) + (((j >> 3) & 1) << 12)) for c in range(2)] for j in range(16)]
JIMG = [imgx(JPOS, j) for j in range(16)]
ULO = from_lanes([imgx(LANEPOS, slot_L(r)) for r in range(16)])
SLOV = [sum((((m + 8 * h) << 1) & 0xFFFFFFFF) << (32 * m) for m in range(8)) for h in range(2)]
MASK59 = 0x3E0; MREST = 0x1C1F
INIT_OPS = 50000
TABLE_BYTES = 256 + 256 + 32 + 32 + 64 + 64 + 64 + 64 + 32 + 32 + 12 * 32
BGT_BYTES = 128
HB_BYTES = 128 * 8
PK_BYTES = 128 * 8
CVS_OPS = 94
def cv_scalars(vm, cv):
    a, b, c, d, e, f, g, h = cv
    ref = RefCV(cv)
    vm.s(CVS_OPS, 'cvscalar')
    E0b = ref.E0base; KF = (ref.k0 + Cc2 - g - K1) & M; pp = a & b
    return dict(ref=ref, a=a, b=b, e=e, f=f, E0base=E0b, elo=E0b & 0xFFF, mjc=pp & 0xFFF, abx=(a ^ b) & 0xFFF, f12=f & 0xFFF, ef12=(e ^ f) & 0xFFF,
                T0=(HR + 5 + 0x400 - KF) & 8191, ab12=(pp >> 12) & 1, abx12=((a ^ b) >> 12) & 1, f12b=(f >> 12) & 1, ef12b=((e ^ f) >> 12) & 1,
                e12=(E0b >> 12) & 1, ef=(e ^ f) & M, NAB=~(a ^ b) & M, Hrp1=(HR - ((KF - pp) & M) + 1029) & M, PHI0=(-(g + K1 + pp + CE5)) & M)
def build_P(vm, sc, sg, U0g):
    Bg = group_base(sg); BgLow = Bg & 0xFFF; rf = RF(vm)
    for nm, val in (('ELO', sc['elo']), ('MJC', sc['mjc']), ('ABX', sc['abx']), ('F12', sc['f12']), ('EF12', sc['ef12']), ('T0', sc['T0'])): rf.put(nm, vm.bc16(val))
    vm.s(13, 'pscalar')
    S0B = S0(BgLow) & 8191; K59 = (S0B ^ U0g) & MASK59; Brest = S0B & MREST
    for nm, val in (('BGV', BgLow), ('NBG', 8192 - BgLow), ('K59', K59)): rf.put(nm, vm.bc16(val))
    rf.ldp('M12', M12); rf.ldp('ONE', ONE16); rf.ldp('M6', M6)
    NaP = []; U1P = []; CVc = []; passes = [[], []]; cnt0 = cnt1 = 0
    for i in range(NV):
        vm.s(3, 'loop')
        rf.ldp('spp', SPP[i])
        rf.op(vm.add16, 'lw', 'spp', 'BGV')
        rf.op(vm.sub16, 'nl', 'NBG', 'spp'); rf.free('spp')
        rf.op(vm.add16, 'na', 'T0', 'nl'); rf.free('nl')
        rf.op(vm.add16, 'tt', 'lw', 'ELO')
        rf.op(vm.and_, 'mj', 'ABX', 'lw'); rf.free('lw'); rf.op(vm.add16, 'mj', 'MJC', 'mj'); rf.op(vm.add16, 'na', 'na', 'mj'); rf.free('mj')
        rf.op(vm.and_, 'e', 'tt', 'M12')
        rf.op(lambda a: vm.shr(a, 12), 'cv', 'tt'); rf.free('tt'); rf.op(vm.and_, 'cv', 'cv', 'ONE')
        cvv = rf.r['cv']
        vm.cmpbr(cvv != 0); vm.cmpbr(cvv != ONE16); vm.s(2, 'loop')
        if cvv != 0: passes[1].append(i); cnt1 += 1
        if cvv != ONE16: passes[0].append(i); cnt0 += 1
        CVc.append(vm.stp(cvv)); rf.free('cv')
        rf.op(vm.and_, 'ch', 'e', 'EF12'); rf.op(vm.xor, 'ch', 'ch', 'F12'); rf.op(vm.add16, 'na', 'na', 'ch'); rf.free('ch')
        rf.ldp('ci', CI[i]); rf.op(vm.xor, 'ci', 'ci', 'K59'); rf.op(vm.add16, 'na', 'na', 'ci'); rf.free('ci')
        NaP.append(vm.stp(rf.r['na'])); rf.free('na')
        rf.op(lambda a: vm.shr(a, 6), 'a', 'e'); rf.op(vm.and_, 'a', 'a', 'M6'); rf.op(lambda a: vm.shr(a, 11), 'b', 'e'); rf.op(vm.and_, 'b', 'b', 'ONE')
        rf.op(vm.xor, 'a', 'a', 'b'); rf.free('b'); rf.op(vm.and_, 'c', 'e', 'M6'); rf.free('e'); rf.op(lambda a: vm.shl(a, 7), 'c', 'c'); rf.op(vm.xor, 'a', 'a', 'c'); rf.free('c')
        U1P.append(vm.stp(rf.r['a'])); rf.free('a')
    rf.put('vb', vm.bc16(Brest)); rf.ldp('vl', VL); rf.op(vm.xor, 'vb', 'vb', 'vl'); VSB = vm.stp(rf.r['vb'])
    vm.s(16, 'loop')
    s1 = NV - cnt1; ov = cnt0 - s1
    assert passes[0] == list(range(cnt0)) and passes[1] == list(range(s1, NV)) and ov in (0, 1)
    mstar = s1 if ov == 1 else None
    return dict(NaP=NaP, U1P=U1P, VSB=VSB, CVc=CVc, passes=passes, mstar=mstar, peak=rf.peak)
def build_Q(vm, sc, g):
    Bg = group_base(g); Hg = Bg & ~0xFFF & M; rf = RF(vm)
    vm.s(14, 'qscalar')
    H12 = ((Hg + (sc['E0base'] & ~0xFFF)) & M) >> 12; U0g = S0(Hg) & 8191; U0r = U0g & MREST
    QNB = [[None, None] for _ in range(2)]
    for c in range(2):
        for j0 in range(2):
            vm.s(10, 'qscalar')
            aq = j0 ^ sc['ab12'] ^ (sc['abx12'] & j0) ^ sc['f12b'] ^ (sc['ef12b'] & (sc['e12'] ^ c ^ j0))
            QNB[c][j0] = 'QN%d%d' % (c, j0); rf.put(QNB[c][j0], vm.bc16(4096 * aq))
    for nm, val in (('M20', M20_32), ('M7', M7_32), ('M12', M12_32), ('ULO', ULO), ('SL0', SLOV[0]), ('SL1', SLOV[1])): rf.ldp(nm, val)
    Q0 = []; Q1 = [[None, None] for _ in range(16)]
    for j in range(16):
        vm.s(3, 'loop'); vm.ldp(JIMG[j]); vm.s(1, 'qscalar'); rf.put('t', vm.bc16(U0r ^ JIMG[j])); rf.op(vm.xor, 't', 't', 'ULO'); Q0.append(vm.stp(rf.r['t'])); rf.free('t')
        for c in range(2):
            vm.ldp(JVC[j][c]); vm.s(2, 'qscalar')
            Vb = (H12 + JVC[j][c]) & 0xFFFFF
            rf.put('bv', vm.bc32(Vb))
            for h in range(2):
                rf.op(vm.add32, 'V', 'bv', 'SL%d' % h); rf.op(vm.and_, 'V', 'V', 'M20')
                rf.op(vm.and_, 'x', 'V', 'M7'); rf.op(lambda a: vm.shl(a, 6), 'x', 'x'); rf.op(vm.and_, 'y', 'V', 'M12'); rf.op(lambda a: vm.shl(a, 1), 'y', 'y')
                rf.op(lambda a: vm.shr(a, 13), 'z', 'V'); rf.op(vm.and_, 'z', 'z', 'M7'); rf.free('V')
                rf.op(vm.xor, 'x', 'x', 'y'); rf.op(vm.xor, 'h%d' % h, 'x', 'z'); rf.free('x', 'y', 'z')
            rf.free('bv'); rf.op(lambda a: vm.shl(a, 16), 'h1', 'h1'); rf.op(vm.or_, 'h0', 'h0', 'h1'); rf.op(vm.xor, 'h0', 'h0', QNB[c][j & 1]); Q1[j][c] = vm.stp(rf.r['h0']); rf.free('h0', 'h1')
    return dict(Q0=Q0, Q1=Q1, U0g=U0g, peak=rf.peak)
ISEL = from_lanes(range(16))
def lane_index(vm, rf):
    """l holds one set bit at 16 s + 15; returns s in 12 operations (l >> 15 and l - that: 0x7FFF in lane s; AND ISEL; four folds onto the low half; AND 0xFFFF)."""
    rf.op(lambda a: vm.shr(a, 15), 't', 'l'); rf.op(vm.sub16, 'l', 'l', 't'); rf.free('t'); rf.op(vm.and_, 'l', 'l', 'ISEL')
    for sh in (128, 64, 32, 16): rf.op(lambda a, sh=sh: vm.shr(a, sh), 't', 'l'); rf.op(vm.or_, 'l', 'l', 't'); rf.free('t')
    vm.s(1, 'hit'); return rf.r['l'] & 0xFFFF
def a0_to_yp(vm, sc, a0):
    """F0 = (a0 & NAB) - S0(a0) - S1(e0) - ch0, yp = Hrp1 - F0 and PHI = F0 + PHI0 - a0 (mod 2^32), the parent's extraction: e0 1, ch0 2 (the scalar e ^ f is held), and 1, S0 8, S1 8, 3 subtractions, yp 1, PHI 2 = 26."""
    vm.s(26, 'a0probe')
    e0 = (a0 + sc['E0base']) & M; ch0 = (sc['f'] ^ (e0 & sc['ef'])) & M
    F0 = ((a0 & sc['NAB']) - S0(a0) - S1(e0) - ch0) & M
    return (sc['Hrp1'] - F0) & M, (F0 + sc['PHI0'] - a0) & M
HB_CAP = 128
SPILL_OPS = 60
KU = 8
BLOCKS = (6, 4, 2, 1)
PASS_SETUP = 8
EV_TRUE, EV_TRUE_MIXED, EV_FALSE, FIRE_OVH = 33, 41, 26, 2 * max(BLOCKS) + 2
FL_FIXED, FL_VEC, FL_REC = 17, 49, 9
def flush_cost(n): return FL_FIXED + FL_VEC * (-(-n // 4)) + FL_REC * n
def sigma64(rf, vm, d, x, a, b, c):
    """Sigma of the 32-bit value in every 64-bit slot of register x (clean): y = x | x << 32, three right shifts of y, two xors, and with the mask: 8 operations; result in d."""
    rf.op(lambda v: vm.shl(v, 32), 'y', x); rf.op(vm.or_, 'y', 'y', x)
    rf.op(lambda v: vm.shr(v, a), d, 'y'); rf.op(lambda v: vm.shr(v, b), 'u', 'y'); rf.op(vm.xor, d, d, 'u'); rf.op(lambda v: vm.shr(v, c), 'u', 'y'); rf.op(vm.xor, d, d, 'u'); rf.free('y', 'u')
    rf.op(vm.and_, d, d, 'M32')
def flush_hits(vm, sc, hb, out):
    """Hand the hit buffer to the probe in two phases.  Phase 1: for four records at once, in the four 64-bit slots of one word (SWAR), F0, yp, PHI and the probe setup (rowb, idx), packed and stored in PK.
    Phase 2: the probe loop loads a0 and the packed word of each record (scalars; no vector register is live).  A flush forced by a full buffer spills the live vectors first (SPILL_OPS)."""
    vm.s(4, 'loop'); rf = RF(vm); pk = []
    for nm, val in (('M19', REP64((1 << 19) - 1)), ('C11', REP64(11)), ('M15', REP64(15)), ('K60', REP64(0x60000000 + (1 << 32))), ('MF0', REP64(0xF0))): rf.ldp(nm, val)
    for nm, val in (('M32', CLEAN32), ('E0B', REP64(sc['E0base'])), ('EF', REP64(sc['ef'])), ('F', REP64(sc['f'])), ('NAB', REP64(sc['NAB'])), ('K3', K3V),
                    ('HR1', REP64(sc['Hrp1'] + (1 << 32))), ('PH0', REP64(sc['PHI0'] + (1 << 32)))): rf.ldp(nm, val)
    for v0 in range(0, len(hb), 4):
        chunk = hb[v0:v0 + 4]; vm.s(3, 'loop')
        rf.ldp('A0', sum(a0 << (64 * i) for i, a0 in enumerate(chunk)))
        rf.op(vm.add64, 'E0', 'A0', 'E0B'); rf.op(vm.and_, 'E0', 'E0', 'M32')
        rf.op(vm.and_, 'CH', 'E0', 'EF'); rf.op(vm.xor, 'CH', 'CH', 'F')
        sigma64(rf, vm, 'S0', 'A0', 2, 13, 22); sigma64(rf, vm, 'S1', 'E0', 6, 11, 25); rf.free('E0')
        rf.op(vm.and_, 'X', 'A0', 'NAB'); rf.op(vm.add64, 'X', 'X', 'K3')
        rf.op(vm.sub64, 'X', 'X', 'S0'); rf.free('S0'); rf.op(vm.sub64, 'X', 'X', 'S1'); rf.free('S1'); rf.op(vm.sub64, 'X', 'X', 'CH'); rf.free('CH')
        rf.op(vm.and_, 'X', 'X', 'M32')
        rf.op(vm.sub64, 'YP', 'HR1', 'X'); rf.op(vm.and_, 'YP', 'YP', 'M32')
        rf.op(vm.add64, 'PH', 'X', 'PH0'); rf.free('X'); rf.op(vm.sub64, 'PH', 'PH', 'A0'); rf.op(vm.and_, 'PH', 'PH', 'M32')
        rf.op(lambda v: vm.shr(v, 13), 'R', 'YP'); rf.op(vm.and_, 'R', 'R', 'M19')
        rf.op(vm.add64, 'KY', 'YP', 'C11'); rf.op(vm.and_, 'KY', 'KY', 'M15'); rf.free('YP')
        rf.op(vm.sub64, 'NT', 'K60', 'PH'); rf.op(vm.and_, 'NT', 'NT', 'M32'); rf.op(lambda v: vm.shr(v, 24), 'NT', 'NT'); rf.op(vm.and_, 'NT', 'NT', 'MF0')
        rf.op(vm.or_, 'ID', 'NT', 'KY'); rf.free('NT', 'KY'); rf.op(lambda v: vm.shl(v, 19), 'ID', 'ID')
        rf.op(lambda v: vm.shl(v, 27), 'PH', 'PH'); rf.op(vm.or_, 'PK', 'R', 'ID'); rf.op(vm.or_, 'PK', 'PK', 'PH'); rf.free('R', 'ID', 'PH', 'A0')
        pk.append(vm.stp(rf.r['PK'])); rf.free('PK')
    vm.kpeak_flush = max(getattr(vm, 'kpeak_flush', 0), rf.peak)
    for n_, a0 in enumerate(hb):
        vm.cmpbr(True); vm.s(1, 'hit'); vm.ldp(a0); word = (pk[n_ // 4] >> (64 * (n_ % 4))) & ((1 << 64) - 1); vm.ldp(word); vm.s(4, 'hit')
        got = (word & ((1 << 19) - 1), (word >> 19) & 0xFF, word >> 27); assert got == probe_setup_ref(sc, a0), 'flush result differs from the scalar definition'
        out.append((a0,) + got)
def indep_setup(ref, a):
    """The same triple by the independent route of RefCV (F of the parent's definition)."""
    yp = (HR + 1029 - ref.F(a)) & M; ph = ref.PHI(a)
    return yp >> 13, ((((0x60000000 - ph) & M) >> 28) << 4) | ((yp + 11) & 15), ph
def probe_setup_ref(sc, a0):
    """The scalar definition (not counted) of what the probe takes over: rowb = yp >> 13, key = (yp + 11) & 15, nphi_t4 = ((0x60000000 - PHI) mod 2^32) >> 28, idx = (nphi_t4 << 4) | key, PHI."""
    yp, phi = a0_to_yp_ref(sc, a0)
    return yp >> 13, ((((0x60000000 - phi) & M) >> 28) << 4) | ((yp + 11) & 15), phi
def a0_to_yp_ref(sc, a0):
    """The scalar definition (not counted): F0 = (a0 & NAB) - S0(a0) - S1(e0) - ch0, yp = Hrp1 - F0, PHI = F0 + PHI0 - a0 (mod 2^32)."""
    e0 = (a0 + sc['E0base']) & M; ch0 = (sc['f'] ^ (e0 & sc['ef'])) & M
    F0 = ((a0 & sc['NAB']) - S0(a0) - S1(e0) - ch0) & M
    return (sc['Hrp1'] - F0) & M, (F0 + sc['PHI0'] - a0) & M
def scan_group(vm, sc, g, P, Q, out, st=None):
    """One subgroup for one chaining value; appends (a0, rowb, idx, PHI) of every hit to out (via the hit buffer).  P = the P side of the subgroup, Q = the Q side of its Hg.  st: event counters."""
    Bg = group_base(g); st = st if st is not None else {}
    rf = RF(vm); rf.ldp('MASKW', MASKW); rf.ldp('C8000', C8000); rf.ldp('ISEL', ISEL)
    NaP, U1P, VSB, CVc, mstar = P['NaP'], P['U1P'], P['VSB'], P['CVc'], P['mstar']
    hb = []
    def bump(key, val=1): st[key] = st.get(key, 0) + val
    def flush():
        was = vm.inhit; vm.inhit = True; n0 = vm.nh; n = len(hb)
        flush_hits(vm, sc, hb, out)
        assert vm.nh - n0 == flush_cost(n), 'flush cost differs from the closed form'
        st.setdefault('flush_sizes', []).append(n)
        hb.clear(); vm.inhit = was
    for c in range(2):
        vm.s(PASS_SETUP, 'loop')
        L = P['passes'][c]; pos = 0
        for r in partition(len(L)):
            blk = L[pos:pos + r]; pos += r; vm.s(4, 'loop')
            rf.ldp('vsb', VSB)
            for v, i in enumerate(blk): rf.ldp('u1_%d' % v, U1P[i]); rf.ldp('na%d' % v, NaP[i])
            vm.s(3 * r, 'loop')
            for j in range(16):
                vm.s(4, 'loop')
                rf.ldp('q0', Q['Q0'][j]); rf.ldp('q1', Q['Q1'][j][c])
                for k in range(16):
                    if k % KU == 0: vm.s(3, 'loop')
                    rf.op(vm.xor, 'w1', 'vsb', 'q0')
                    for v in range(r):
                        rf.op(vm.add16, 't', 'na%d' % v, 'w1'); rf.op(vm.xor, 'x', 'u1_%d' % v, 'q1'); rf.op(vm.add16, 't', 't', 'x')
                        rf.op(vm.and_, 't', 't', 'MASKW'); rf.op(vm.sub16, 'n%d' % v, 'C8000', 't')
                        rf.free('x', 't')
                    rf.free('w1')
                    if r > 1:
                        rf.op(vm.or_, 'a', 'n0', 'n1')
                        for v in range(2, r): rf.op(vm.or_, 'a', 'a', 'n%d' % v)
                    else: rf.put('a', rf.r['n0'])
                    rf.op(vm.and_, 'a', 'a', 'C8000')
                    fired = vm.br(rf.r['a'] != 0); rf.free('a')
                    if fired:
                        vm.inhit = True; f0 = vm.nh; evsum = 0; ovfsum = 0; bump('fires'); vm.s(2, 'hit')
                        for v, i in enumerate(blk):
                            rf.op(vm.and_, 'm', 'n%d' % v, 'C8000'); rf.free('n%d' % v)
                            if not vm.br(rf.r['m'] != 0): rf.free('m'); continue
                            while True:
                                e0 = vm.nh; ovf = 0
                                rf.op(vm.neg, 'l', 'm'); rf.op(vm.and_, 'l', 'l', 'm'); rf.op(vm.xor, 'm', 'm', 'l')
                                s = lane_index(vm, rf); rf.free('l')
                                is_mixed = vm.cmpbr(i == mstar)
                                ok = True
                                if is_mixed: vm.s(8, 'hit'); ok = ((CVc[i] >> (16 * s)) & 1) == c
                                bump('lanes')
                                if ok:
                                    vm.s(11, 'hit')
                                    a0 = Bg | SPV[i] | SPL[s] | JSP[j] | SL13[(s - k) % 16]
                                    vm.stp(a0); vm.s(1, 'hit'); hb.append(a0)
                                    bump('true'); bump('true_mixed', int(is_mixed))
                                    if vm.cmpbr(len(hb) >= HB_CAP):
                                        o0 = vm.nh; bump('overflows'); vm.s(SPILL_OPS, 'hit'); flush(); ovf = vm.nh - o0
                                else: bump('false')
                                more = vm.br(rf.r['m'] != 0)
                                ev = vm.nh - e0 - ovf; evsum += ev; ovfsum += ovf
                                kind = ('true_mixed' if is_mixed else 'true') if ok else 'false'
                                assert ev <= {'true': EV_TRUE, 'true_mixed': EV_TRUE_MIXED, 'false': EV_FALSE}[kind]
                                st['ev_max_' + kind] = max(st.get('ev_max_' + kind, 0), ev)
                                if more: continue
                                break
                            rf.free('m')
                        ovh = vm.nh - f0 - evsum - ovfsum; assert ovh <= FIRE_OVH
                        st['fire_ovh_max'] = max(st.get('fire_ovh_max', 0), ovh)
                        vm.inhit = False
                    rf.op(vm.rot16, 'q0', 'q0'); rf.op(vm.rot16, 'q1', 'q1')
                rf.free(*[x for x in list(rf.r) if x.startswith('n') and not x.startswith('na')])
            rf.free(*[x for x in list(rf.r) if x.startswith(('u1_', 'na', 'q0', 'q1', 'vsb'))])
    vm.cmpbr(len(hb) != 0); vm.s(1, 'loop')
    if hb: flush()
    vm.kpeak = max(getattr(vm, 'kpeak', 0), rf.peak); vm.kpeak_scan = max(getattr(vm, 'kpeak_scan', 0), getattr(rf, 'peak_scan', 0))
    return out
def scan_cv(vm, cv, groups=SG32, st=None):
    """Front end for one kept chaining value: all hits (a0, rowb, idx, PHI) of the subgroups, in order.  The Q side is rebuilt when Hg changes, the P side for every subgroup."""
    sc = cv_scalars(vm, cv); out = []; Q = None; HgQ = None
    for g in groups:
        Hg = group_base(g) & ~0xFFF & M; vm.s(12, 'loop')
        if Hg != HgQ: Q = build_Q(vm, sc, g); HgQ = Hg
        P = build_P(vm, sc, g, Q['U0g'])
        scan_group(vm, sc, g, P, Q, out, st)
    return out, sc
def partition(n):
    out = []
    for r in BLOCKS:
        while n >= r: out.append(r); n -= r
    return out
def block_cost(r):
    per_k = 6 * r + 2
    per_j = 4 + 2 + 16 * per_k + 32 + 3 * (16 // KU)
    return 4 + 1 + 2 * r + 3 * r + 16 * per_j
PB_OPS = 411
QB_OPS = 1388
GROUP_FIXED = 12 + 2 * PASS_SETUP + 3 + 3
def passes_of(BgLow, elo):
    cl = [[1 if (BgLow + SPPT[16 * i + s] + elo) >= 4096 else 0 for s in range(16)] for i in range(NV)]
    p1 = [i for i in range(NV) if any(cl[i])]; p0 = [i for i in range(NV) if not all(cl[i])]
    return p0, p1
def kernel_cost(p0, p1):
    return sum(block_cost(r) for p in (p0, p1) for r in partition(len(p)))
def build_ops(groups):
    q = 0; ql = None
    for g in groups:
        Hg = group_base(g) & ~0xFFF & M
        if Hg != ql: q += 1; ql = Hg
    return len(groups) * PB_OPS + q * QB_OPS
def main_ops(sc, groups=SG32):
    tot = CVS_OPS + build_ops(groups)
    for g in groups: tot += GROUP_FIXED + kernel_cost(*passes_of(group_base(g) & 0xFFF, sc['elo']))
    return tot
import bisect
from fractions import Fraction
HIT_LANE = EV_TRUE + FIRE_OVH
MIXED_EXTRA = 8
FALSE_HIT = EV_FALSE + FIRE_OVH
def threshold_p(BgLow, elo):
    return bisect.bisect_left([BgLow + x for x in SPPT], 4096 - elo)
def passes_from_threshold(pstar):
    p1 = list(range(pstar // 16, NV)) if pstar < 16 * NV else []
    p0 = list(range(0, (pstar - 1) // 16 + 1)) if pstar > 0 else []
    return p0, p1, (0 < pstar < 16 * NV and pstar % 16 != 0)
def kernel_by_elo(BgLow):
    res = []
    for elo in range(4096):
        p0, p1, mixed = passes_from_threshold(threshold_p(BgLow, elo)); res.append((kernel_cost(p0, p1), mixed, len(p0) + len(p1)))
    return res
def expected_costs(groups=SG32):
    """Exact per-chaining-value expectations (Fraction) of the main scan and of the hit path, and the maximum main scan."""
    E_main = Fraction(CVS_OPS + build_ops(groups)); M_main = CVS_OPS + build_ops(groups); E_mixed_groups = Fraction(0); cache = {}
    for g in groups:
        BgLow = group_base(g) & 0xFFF
        if BgLow not in cache: cache[BgLow] = kernel_by_elo(BgLow)
        tab = cache[BgLow]
        E_main += GROUP_FIXED + Fraction(sum(k for k, m, n in tab), 4096); M_main += GROUP_FIXED + max(k for k, m, n in tab)
        E_mixed_groups += Fraction(sum(1 for k, m, n in tab if m), 4096)
    hits = Fraction(len(groups) * 32768, 512)
    ngroups = len(groups)
    E_hit = (hits * HIT_LANE + E_mixed_groups * (MIXED_EXTRA * 8 + FALSE_HIT * 8) + hits * (SPILL_OPS + 1) / HB_CAP
             + hits * (FL_REC + Fraction(FL_VEC, 4)) + FL_FIXED * (ngroups + hits / HB_CAP) + Fraction(3 * FL_VEC, 4) * ngroups)
    return dict(E_main=E_main, M_main=M_main, hits=hits, E_hit=E_hit, E_mixed_groups=E_mixed_groups)
def window_a0(g):
    # [body of window_a0 not reproduced (126 bytes, SHA-256 b49ddb696038469e...): test driver of the program of record, see Section G7]
    raise NotImplementedError
def check_group(cv, g, vm=None):
    # [body of check_group not reproduced (1144 bytes, SHA-256 fd61e20deb26c569...): test driver of the program of record, see Section G7]
    raise NotImplementedError
def check_cv_full(cv, groups=SG32):
    # [body of check_cv_full not reproduced (1094 bytes, SHA-256 800756be338d5f61...): test driver of the program of record, see Section G7]
    raise NotImplementedError
def shake_words(label, n):
    # [body of shake_words not reproduced (98 bytes, SHA-256 999ab81d65bd1376...): test driver of the program of record, see Section G7]
    raise NotImplementedError
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
def s0f(x): return ror(x, 7) ^ ror(x, 18) ^ (x >> 3)
def s1f(x): return ror(x, 17) ^ ror(x, 19) ^ (x >> 10)
def compress38(cv, w16):
    # [body of compress38 not reproduced (1000 bytes, SHA-256 cf0c3fbb5ec3c289...): test driver of the program of record, see Section G7]
    raise NotImplementedError
def check_passes():
    # [body of check_passes not reproduced (478 bytes, SHA-256 014ac415f8b1fe93...): test driver of the program of record, see Section G7]
    raise NotImplementedError
def selftest(ncv=2, ngroups=2, seed='fe_group|selftest'):
    # [body of selftest not reproduced (898 bytes, SHA-256 4e452781bb88f068...): test driver of the program of record, see Section G7]
    raise NotImplementedError
def main():
    # [body of main not reproduced (788 bytes, SHA-256 f49f51b3393f1318...): test driver of the program of record, see Section G7]
    raise NotImplementedError
if __name__ == '__main__': main()
```
## Appendix G-C. Development programs of Sections G3, G4, G5 and G9 (own code, compiled with `gcc -O3 -march=native -fopenmp` unless stated)
Inputs: `groups16.txt` holds the descriptors of G16 as the integers `lo2 + 4 b89 + 16 g5 + 512 b25`, one per line: `471 485 983 997 470 484 982 468 996 486 980 455 452 998 454 469`; `sel_q.txt` holds the 4,096 bit indices `q` of the parent's bitmap constant `SEL_Z` (Appendix X13: zlib after base64; sub-block `4 q + 1`, i.e. `a0 = W9 + (((q << 2) | 1) << 8) + l`), whose list hashes to the parent's `SEL_SHA` `150659fc4312d162c842c12db3defee46bb330f77158ac35bafb9930f52414da`. The programs include `consts3.h` written by `gen_consts.py`. The Rao-Blackwell estimator of `F7R` used for the cross-checks of Sections G4 and G7 (`f7rb_sm.c`, 5031 bytes, SHA-256 `5fb4480a960fc8726dfec452802476d96235c2953740b1639cfe326049104c9c`; modes: 0 the parent's window file, 1 the group file; it needs a 512 MiB bitmap, so no charged number depends on it) is not reproduced here, to keep the judge evidence within its size budget.
### `gen_consts.py` (SHA-256 `1f73aea11f861617764e74526e9bd568dd0acc0ef920948fb184206e2e7327c8`, 3,948 bytes)
Writes consts3.h (the constants of the P8 pair) used by the C programs below. The source is not reproduced (it computes the constants of the P8 pair of Part II Section 2 and prints them as C macros, resp. sums the census outputs and asserts the totals stated in Section G9).
### `gslice.c` (SHA-256 `e51868606ff263e0019e69e7946c3d6f4c705512bd14f100c7c3c136136386f7`)
Exact G count in slices of E5; `gcc -O3 -march=native -fopenmp` on the host, `gcc -O3 -march=native -static` (no OpenMP) for the bounded-memory single-thread run (listing without comments, 647 bytes removed, same preprocessed text).
```c


#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#endif
#include "consts3.h"
static inline uint32_t ror(uint32_t x,int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t s0f(uint32_t x){return ror(x,7)^ror(x,18)^(x>>3);}
static inline int c2(uint32_t E5){uint32_t w9=KW9-E5; return (uint32_t)(s0f(w9+D9)-s0f(w9))==D9s;}
static uint32_t spreadP(uint32_t p){ uint32_t r=0; static const int pos[8]={2,3,4,5,6,7,10,11}; for(int j=0;j<8;j++) r|=((p>>j)&1u)<<pos[j]; return r;}
static uint32_t spreadQ(uint32_t q){ uint32_t r=0; static const int pos[8]={12,13,14,15,16,17,23,24}; for(int j=0;j<8;j++) r|=((q>>j)&1u)<<pos[j]; return r;}
static const int G16[16][4]={{0,1,30,0},{0,1,29,0},{0,1,30,1},{0,1,29,1},{0,1,28,0},{1,1,30,0},{1,1,30,1},{1,1,29,0},{2,1,29,0},{2,1,29,1},{2,1,30,0},{2,1,30,1},{2,1,28,0},{3,1,29,0},{3,1,29,1},{3,1,28,0}};
static uint32_t SELQ[4096]; static int mode_g16=1;
static uint32_t a0_of(uint32_t idx){
  if(mode_g16){ const int*g=G16[idx>>16]; uint32_t base=(9u<<26)|((uint32_t)g[3]<<25)|((uint32_t)g[2]<<18)|((uint32_t)g[1]<<8)|(uint32_t)g[0];
    return base|spreadP((idx>>8)&255)|spreadQ(idx&255); }
  return (9u<<26)+(((SELQ[idx>>8]<<2)|1u)<<8)+(idx&255); }
#ifdef _OPENMP
#define PAR _Pragma("omp parallel for schedule(static) reduction(+:gs[:16])")
#else
#define PAR
#endif
static void peak(void){ FILE*f=fopen("/proc/self/status","r"); char l[256]; while(f&&fgets(l,256,f)) if(!strncmp(l,"VmHWM",5)) fputs(l,stdout); if(f) fclose(f); }
int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage\n");return 1;}
  mode_g16=!strcmp(argv[1],"g16"); long s0=atol(argv[2]), s1=atol(argv[3]);
  if(!mode_g16){ FILE*f=fopen("sel_q.txt","r"); for(int i=0;i<4096;i++){ if(fscanf(f,"%u",&SELQ[i])!=1) return 1; } fclose(f); }
  const uint32_t SL=1u<<16; static uint32_t arr[1<<16]; uint64_t gs[16]={0}; uint64_t members=0;
  for(long s=s0;s<s1;s++){
    size_t n=0; uint32_t lo=0xA0000000u+(uint32_t)s*SL;
    for(uint32_t i=0;i<SL;i++){ uint32_t E5=lo+i; if(c2(E5)){ uint32_t a1=E5-cE5; arr[n++]=(a1&mX)-(cB&E5); } }
    members+=n;
    PAR
    for(int idx=0;idx<(1<<20);idx++){
      uint32_t bs=cW8f-a0_of(idx); uint32_t c=0;
      for(size_t j=0;j<n;j++){ uint32_t w8=bs+arr[j]; c+=((uint32_t)(s0f(w8+D8)-s0f(w8))==T8); }
      gs[mode_g16?(idx>>16):0]+=c;
    }
  }
  uint64_t tot=0; for(int g=0;g<16;g++) tot+=gs[g];
  printf("slices %ld..%ld members %llu  G total %llu\n",s0,s1,(unsigned long long)members,(unsigned long long)tot);
  if(mode_g16){ printf("per-group:"); for(int g=0;g<16;g++) printf(" %llu",(unsigned long long)gs[g]); printf("\n"); }
  peak(); return 0; }
```
### `f7direct_sm.c` (SHA-256 `5f98622db093a02c7b78f19006911acedf6f1b1a361a224c485a9e8769bef549`)
Bounded-memory direct estimator of F7R (splitmix64); modes g16, sel (listing without comments, 620 bytes removed, same preprocessed text).
```c


#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#ifdef _OPENMP
#include <omp.h>
#define TNUM() omp_get_thread_num()
#else
#define TNUM() 0
#endif
#include "consts3.h"
static inline uint32_t ror(uint32_t x,int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t s0f(uint32_t x){return ror(x,7)^ror(x,18)^(x>>3);}
static inline uint32_t CHf(uint32_t x,uint32_t y,uint32_t z){return (x&y)^(~x&z);}
static inline uint32_t MAJf(uint32_t x,uint32_t y,uint32_t z){return (x&y)^(x&z)^(y&z);}
typedef struct {uint64_t s;} rng; static inline uint64_t rn(rng*r){uint64_t z=(r->s+=0x9e3779b97f4a7c15ull); z=(z^(z>>30))*0xbf58476d1ce4e5b9ull; z=(z^(z>>27))*0x94d049bb133111ebull; return z^(z>>31);}
static uint32_t spreadP(uint32_t p){ uint32_t r=0; static const int pos[8]={2,3,4,5,6,7,10,11}; for(int j=0;j<8;j++) r|=((p>>j)&1u)<<pos[j]; return r;}
static uint32_t spreadQ(uint32_t q){ uint32_t r=0; static const int pos[8]={12,13,14,15,16,17,23,24}; for(int j=0;j<8;j++) r|=((q>>j)&1u)<<pos[j]; return r;}
static const int G16[16][4]={{0,1,30,0},{0,1,29,0},{0,1,30,1},{0,1,29,1},{0,1,28,0},{1,1,30,0},{1,1,30,1},{1,1,29,0},{2,1,29,0},{2,1,29,1},{2,1,30,0},{2,1,30,1},{2,1,28,0},{3,1,29,0},{3,1,29,1},{3,1,28,0}};
static uint32_t SELQ[4096];
int main(int argc,char**argv){
  int g16=!strcmp(argv[1],"g16"); long ND=atol(argv[2]); int MM=atoi(argv[3]); uint64_t seed=strtoull(argv[4],0,10);
  if(!g16){ FILE*f=fopen("sel_q.txt","r"); for(int i=0;i<4096;i++) if(fscanf(f,"%u",&SELQ[i])!=1) return 1; fclose(f); }
  static const uint32_t TB[8]={0x0c,0x0d,0x4c,0x4d,0x8c,0x8d,0xcc,0xcd};
  double S=0,S2=0; long cnt=0;
  #pragma omp parallel reduction(+:S,S2,cnt)
  { rng g={ (seed*0x9e3779b97f4a7c15ull)^((uint64_t)(TNUM()+1)*0xbf58476d1ce4e5b9ull)|1 }; for(int i=0;i<20;i++) rn(&g);
    #pragma omp for schedule(static)
    for(long it=0;it<ND;it++){
      uint32_t a0,a1,E5,Q;
      for(;;){
        E5=0xA0000000u|(uint32_t)(rn(&g)&0x1fffffffu); uint32_t w9=KW9-E5; if((uint32_t)(s0f(w9+D9)-s0f(w9))!=D9s) continue;
        uint64_t r=rn(&g);
        if(g16){ const int*gg=G16[r&15]; uint32_t base=(9u<<26)|((uint32_t)gg[3]<<25)|((uint32_t)gg[2]<<18)|((uint32_t)gg[1]<<8)|(uint32_t)gg[0]; a0=base|spreadP((uint32_t)(r>>8)&255)|spreadQ((uint32_t)(r>>16)&255); }
        else a0=(9u<<26)+(((SELQ[r%4096]<<2)|1u)<<8)+(uint32_t)((r>>12)&255);
        a1=E5-cE5; uint32_t maj1=mA|(a1&mB),E40=a0-maj1,chx=cA^(cB&E5),w8=(cW8-E40)-chx;
        if((uint32_t)(s0f(w8+D8)-s0f(w8))!=T8) continue;
        uint32_t E4=E40+cE4; Q=MAJf(A2,a1,a0)-CHf(E6,E5,E4); break; }
      int c=0; for(int m=0;m<MM;m++){ uint64_t r=rn(&g); uint32_t cv0=(TB[r&7]<<24)|(uint32_t)((r>>8)&0xFFFFFF); uint32_t w7=KK7c0-cv0+Q; c+=((uint32_t)(s0f(w7+D7c)-s0f(w7))==F7d); }
      double p=(double)c/MM; S+=p; S2+=p*p; cnt++;
    }
  }
  double mean=S/cnt, var=(S2/cnt-mean*mean), se=sqrt(var/cnt);
  printf("mode %s draws %ld M %d seed %llu  mean %.9f se %.9f  99lo %.9f 99hi %.9f\n",argv[1],cnt,MM,(unsigned long long)seed,mean,se,mean-2.3263*se,mean+2.3263*se);
  { FILE*f=fopen("/proc/self/status","r"); char l[256]; while(f&&fgets(l,256,f)) if(!strncmp(l,"VmHWM",5)) fputs(l,stdout); if(f) fclose(f); }
  return 0; }
```
### `census.c` (SHA-256 `e45801919275c799409c42aac1cc6fd11559c534a2df215e29e8d5c1b29bba95`)
Census of the extra lane hits of the recovery over all 2^32 words (Section G9): one slice of rows per process, each process enumerates all words; `gcc -O3 -static`, single thread, reports `VmHWM`; 512 slices of 1,024 rows were run (listing without comments, 816 bytes removed, same preprocessed text).
```c

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint32_t u32; typedef uint64_t u64;
#define R 8175u          
#define GUARD 492624u    
static u32 ror(u32 x, int k) { return x >> k | x << (32 - k); }
static u32 P(u32 u) { return (ror(u, 7) ^ ror(u, 18) ^ u >> 3) - u; }                      
typedef struct { u32 row, u; int h, v; } W;
static int cmp(const void *a, const void *b) {
  const W *x = a, *y = b;
  return x->row != y->row ? (x->row < y->row ? -1 : 1) : (x->u < y->u ? -1 : x->u > y->u);
}

static void lanes(u32 Y, u32 u10, u32 t4, int *h, int *v) {
  u32 yl = Y & 0xffff, yh = Y >> 16, sc = ((u10 >> 7) ^ (u10 >> 3)) & 0x7f; *h = *v = 0;
  for (u32 l = 0; l < 16; l++) {
    u32 u14 = u10 | l << 10, z = (yl + u14) & 0x3fff, a = (z ^ sc ^ l << 3) & 0x7f, b = ((z >> 11) ^ a ^ t4 >> 1) & 7;
    u32 lo = u14 | (b & 3) << 14;
    u32 hi = b >> 2 | (((z >> 10) ^ t4 ^ l >> 3) & 1) << 1 | a << 2 | (((z >> 7) ^ b ^ l) & 1) << 9 | (((z >> 8) ^ b >> 1 ^ l >> 1) & 3) << 10 | t4 << 12;
    u32 s = ((hi >> 7 | lo << 9) ^ (lo >> 2 | hi << 14) ^ hi >> 3) & 0xffff, zh = (yh + hi + ((yl + lo) >> 16)) & 0xffff;
    if (s == zh) { (*h)++; if (P(lo | hi << 16) == Y) (*v)++; }
  }
}
int main(int argc, char **argv) {
  if (argc != 3) return 2;
  u32 rlo = atoi(argv[1]), rhi = atoi(argv[2]), u = 0; size_t n = 0, cap = 1 << 15; W *w = malloc(cap * sizeof *w);
  do {                                                  
    u32 g = P(u) - R;
    if ((g & 8191) < 3 && g >> 13 >= rlo && g >> 13 < rhi) { if (n == cap) w = realloc(w, (cap *= 2) * sizeof *w); w[n++] = (W){ g >> 13, u, 0, 0 }; }
  } while (++u);
  qsort(w, n, sizeof *w, cmp);
  static const u32 S[3] = { 0, 0x9e3779b9u, 0xff357892u };      
  u64 rem = 0, rows = 0, rowsg = 0, xr = 0, xrg = 0, wh = 0, wv = 0, bad = 0, xmax = 0, vxmax = 0, t3[3] = { 0, 0, 0 }, t3g[3] = { 0, 0, 0 };
  for (size_t i = 0, j; i < n; i = j) {
    int any = 0; size_t a, k;
    for (j = i; j < n && w[j].row == w[i].row; j++) lanes(P(w[j].u), w[j].u & 1023, w[j].u >> 28, &w[j].h, &w[j].v);
    k = j - i; int g = w[i].row < GUARD; rows++; rowsg += g; rem += g ? 0 : k;
    for (a = i; a < j; a++) {
      bad += w[a].v < 1; if (w[a].h - 1 > (int)xmax) xmax = w[a].h - 1; if (w[a].v - 1 > (int)vxmax) vxmax = w[a].v - 1;
      if (w[a].h > 1) { any = 1; wh++; wv += w[a].v > 1; }
    }
    if (any) { xr++; xrg += g; printf("ROW %u %zu :", w[i].row, k); for (a = i; a < j; a++) printf(" %08x/%d/%d", w[a].u, w[a].h - 1, w[a].v - 1); printf("\n"); }
    for (int s = 0; s < 3; s++) {                        
      size_t b = i; for (a = i + 1; a < j; a++) if (w[a].u - S[s] < w[b].u - S[s]) b = a;
      if (w[b].h > 1) { t3[s]++; t3g[s] += g; }
    }
  }
  printf("SLICE %u %u cov=%zu removed=%llu rows=%llu rows_kept=%llu xrows=%llu xrows_kept=%llu words_h=%llu words_v=%llu bad=%llu maxx=%llu maxv=%llu t3=%llu,%llu,%llu t3g=%llu,%llu,%llu\n", rlo, rhi, n,
         (unsigned long long)rem, (unsigned long long)rows, (unsigned long long)rowsg, (unsigned long long)xr, (unsigned long long)xrg, (unsigned long long)wh, (unsigned long long)wv,
         (unsigned long long)bad, (unsigned long long)xmax, (unsigned long long)vxmax, (unsigned long long)t3[0], (unsigned long long)t3[1], (unsigned long long)t3[2], (unsigned long long)t3g[0], (unsigned long long)t3g[1], (unsigned long long)t3g[2]);
  { FILE *f = fopen("/proc/self/status", "r"); char l[256]; unsigned long kb = 0;                
    while (f && fgets(l, sizeof l, f)) if (sscanf(l, "VmHWM: %lu kB", &kb) == 1) break;
    printf("VMHWM_KIB %lu\n", kb); }
  return 0;
}
```
### `rows_schedule.py` (SHA-256 `6ac0c6520d39d08d7dc35539a13091e37378650031391b1d51972144e83c3dbf`)
Exhaustive check of the row schedule of Section G5 (Python 3, standard library, one process, 7 seconds): for each of the 2^19 values of `rowb` it executes the schedule with an operation counter, asserts that it reads exactly the rows that the parent reads and skips exactly the rows `>= NB`, and asserts that the counted mean equals the closed form of Section G5 and that the maximum is at most 84; its output is `rowb values 524288, mismatches 0, total ops 18933625, mean 18933625/524288 = 36.113023758, max 76` (listing without comments, 815 bytes removed, same syntax tree).
```python
# rows_schedule.py: row schedule and sparse-band guard of the probe (own code, Appendix G-C of the G16 filing).
# For every value of rowb (the 19-bit row of yp) it executes the schedule below with an operation counter and checks that
# it reads exactly the rows that the parent's per-read computation reads: the rows (rowb + T20[j]) & RMASK that are below NB.
from fractions import Fraction
R16H = [int(t, 16) for t in ('4b02d320 7b1ab320 7b22b320 7b3ab320 c802f320 c80ad320 c80af320 c812d320 c822f320 c82ad320 c82af320 c832d320 '
                             'cb12f320 cb1ad320 cb1af320 cb22d320 cb32f320 cb3ad320 cb3af320 fb02b320').split()]
RMASK, NB = (1 << 19) - 1, 492624
T20 = [(h - R16H[0]) >> 13 for h in R16H]
CL = [(0, 1), (1, 3), (4, 8), (12, 7), (19, 1)]
def schedule(rowb):
    ops, reads = 0, []
    for first, n in CL:
        base = T20[first]; span = T20[first + n - 1] - base
        if base: rc = (rowb + base) & RMASK; ops += 2
        else: rc = rowb
        ops += 2
        if n == 1:
            reads.append((first, rc if rc < NB else None)); continue
        if rc < NB - span:
            for i in range(n):
                ops += 1 if i else 0
                reads.append((first + i, rc + T20[first + i] - base))
        else:
            for i in range(n):
                row = rc if i == 0 else (rowb + T20[first + i]) & RMASK
                ops += 2 + (2 if i else 0)
                reads.append((first + i, row if row < NB else None))
    return ops, reads
def expected():
    tot = Fraction(0)
    for first, n in CL:
        base = T20[first]; span = T20[first + n - 1] - base
        pf = Fraction((1 << 19) - NB + span, 1 << 19)
        tot += (2 if base else 0) + 2 + ((1 - pf) * (n - 1) + pf * (4 * n - 2) if n > 1 else 0)
    return tot
total = mx = bad = 0
for rowb in range(1 << 19):
    ops, reads = schedule(rowb)
    ref = [(j, ((rowb + T20[j]) & RMASK) if ((rowb + T20[j]) & RMASK) < NB else None) for j in range(20)]
    bad += reads != ref; total += ops; mx = max(mx, ops)
assert bad == 0 and Fraction(total, 1 << 19) == expected() and mx <= 84
print('rowb values %d, mismatches %d, total ops %d, mean %s = %.9f, max %d' % (1 << 19, bad, total, Fraction(total, 1 << 19), total / (1 << 19), mx))
print('parent: 38 operations for the 19 row computations, none for the guard; closed form %s = %.9f' % (expected(), float(expected())))
```
### `merge_census.py` (SHA-256 `48bb86388cd40fb2800a88a260f1ba26b61cf9bf2e33a1a1c4773f12464b2f18`, 1,486 bytes)
Sums the 512 slice outputs of `census.c`, prints the totals and the rows of Section G9 and asserts the census of the parent (covered, removed, retained, guarded, mismatch counts and `multi_preimage = 13, 13, 13`). The source is not reproduced (it computes the constants of the P8 pair of Part II Section 2 and prints them as C macros, resp. sums the census outputs and asserts the totals stated in Section G9).
### `msample4_sm.c` (SHA-256 `da0e2e5940f3c6b7ad762aa3002287e4e654324b97b8dbae31605054b6e2e37e`)
Bounded-memory exact sampler of the good-pair law and of the message-profile counts (splitmix64): `E5` by rejection from 29 random bits and the test `C2`, nothing stored; modes 0 window G16 and all cv0, 1 W9 and all cv0, 2 window G16 and class with ONE class draw per good pair (the online law, Section G4); built `gcc -O2 -static` without OpenMP it reports `VmHWM`; this program produced the panels of H8 and H9 (listing without comments, 1,185 bytes removed, same preprocessed text).
```c


#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#endif
#include "consts3.h"
static inline uint32_t ror(uint32_t x,int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0f(uint32_t x){return ror(x,2)^ror(x,13)^ror(x,22);}
static inline uint32_t S1f(uint32_t x){return ror(x,6)^ror(x,11)^ror(x,25);}
static inline uint32_t s0(uint32_t x){return ror(x,7)^ror(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror(x,17)^ror(x,19)^(x>>10);}
static inline uint32_t CHf(uint32_t x,uint32_t y,uint32_t z){return (x&y)^(~x&z);}
static inline uint32_t MAJf(uint32_t x,uint32_t y,uint32_t z){return (x&y)^(x&z)^(y&z);}
#ifdef _OPENMP
#define omp_get_thread_num_safe() omp_get_thread_num()
#else
#define omp_get_thread_num_safe() 0
#endif
typedef struct {uint64_t s;} rng; static inline uint64_t rn(rng*r){uint64_t z=(r->s+=0x9e3779b97f4a7c15ull); z=(z^(z>>30))*0xbf58476d1ce4e5b9ull; z=(z^(z>>27))*0x94d049bb133111ebull; return z^(z>>31);}
static void variantW(const uint32_t cv[8],uint32_t a0,uint32_t a1,const uint32_t*SA,const uint32_t*SE,uint32_t W[38]){
  uint32_t A[20],E[20]; for(int i=0;i<4;i++){A[3-i]=cv[i];E[3-i]=cv[4+i];}
  A[4]=a0; A[5]=a1; for(int i=2;i<16;i++) A[i+4]=SA[i];
  for(int i=0;i<6;i++){int j=i+4; E[j]=A[j]+A[j-4]-S0f(A[j-1])-MAJf(A[j-1],A[j-2],A[j-3]);}
  for(int i=6;i<16;i++) E[i+4]=SE[i];
  for(int i=0;i<16;i++){int j=i+4; W[i]=E[j]-A[j-4]-E[j-4]-S1f(E[j-1])-CHf(E[j-1],E[j-2],E[j-3])-KTAB[i];}
  for(int i=16;i<38;i++) W[i]=s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16];
}
static uint32_t e16x(const uint32_t cv[8],const uint32_t W[38]){
  uint32_t A[21],E[21]; for(int i=0;i<4;i++){A[3-i]=cv[i];E[3-i]=cv[4+i];}
  for(int i=0;i<17;i++){int j=i+4; E[j]=A[j-4]+E[j-4]+S1f(E[j-1])+CHf(E[j-1],E[j-2],E[j-3])+KTAB[i]+W[i]; A[j]=E[j]-A[j-4]+S0f(A[j-1])+MAJf(A[j-1],A[j-2],A[j-3]);}
  return E[20]; }
static uint32_t spreadP(uint32_t p){ uint32_t r=0; static const int pos[8]={2,3,4,5,6,7,10,11}; for(int j=0;j<8;j++) r|=((p>>j)&1u)<<pos[j]; return r;}
static uint32_t spreadQ(uint32_t q){ uint32_t r=0; static const int pos[8]={12,13,14,15,16,17,23,24}; for(int j=0;j<8;j++) r|=((q>>j)&1u)<<pos[j]; return r;}
static inline int c2(uint32_t E5){uint32_t w9=KW9-E5; return (uint32_t)(s0(w9+D9)-s0(w9))==D9s;}
int main(int argc,char**argv){
  long NP=atol(argv[1]); uint64_t seed=strtoull(argv[2],0,10); int mode=atoi(argv[3]);
  uint32_t gbase[64]; int ng=0;
  if(mode==0||mode==2){ FILE*f=fopen(argv[4],"r"); int gi; while(fscanf(f,"%d",&gi)==1){ int lo2=gi&3,b89=(gi>>2)&3,g5=(gi>>4)&31,b25=(gi>>9)&1; gbase[ng++]=(9u<<26)|((uint32_t)b25<<25)|((uint32_t)g5<<18)|((uint32_t)b89<<8)|(uint32_t)lo2; } fclose(f); }
  int cls=(mode>=2); int win=(mode==0||mode==2);
  long tot[7]={0};
  #pragma omp parallel
  { rng g={ (seed*0x9e3779b97f4a7c15ull)^((uint64_t)((omp_get_thread_num_safe()+1))*0xbf58476d1ce4e5b9ull)|1 }; for(int i=0;i<20;i++) rn(&g);
    long loc[7]={0};
    #pragma omp for schedule(static)
    for(long it=0;it<NP;it++){
      uint32_t a0,a1,E5,cv[8],Q;
      for(;;){
        for(;;){ E5=0xA0000000u|(uint32_t)(rn(&g)&0x1fffffffu); if(c2(E5)) break; }
        if(win){ uint64_t r=rn(&g); a0=gbase[r%ng]|spreadP((uint32_t)(r>>8)&255)|spreadQ((uint32_t)(r>>16)&255); }
        else a0=(9u<<26)+(uint32_t)(rn(&g)&((1u<<26)-1));
        a1=E5-cE5; uint32_t maj1=mA|(a1&mB),E40=a0-maj1,chx=cA^(cB&E5),w8=(cW8-E40)-chx;
        if((uint32_t)(s0(w8+D8)-s0(w8))!=T8) continue;
        uint32_t E4=E40+cE4; Q=MAJf(A2,a1,a0)-CHf(E6,E5,E4);
        int ok=0; loc[6]++;
        for(int tr=0;tr<(cls?1:100000);tr++){ for(int i=0;i<7;i++) cv[i]=(uint32_t)rn(&g);
          if(cls) cv[0]=(cv[0]&~(62u<<24))|(12u<<24);
          uint32_t w7=KK7c0-cv[0]+Q; if((uint32_t)(s0(w7+D7c)-s0(w7))==F7d){ok=1;break;} }
        if(ok) break; }
      uint32_t t=R16HT[rn(&g)%20]+OFFT[rn(&g)%8];
      uint32_t a=cv[0],b=cv[1],c=cv[2],d=cv[3],e=cv[4],ff=cv[5],gg=cv[6];
      uint32_t E0=a0+d-S0f(a)-MAJf(a,b,c); uint32_t h=-S0f(a0)-MAJf(a0,a,b)-gg-S1f(E0)-CHf(E0,e,ff)-KTAB[1];
      uint32_t k0p=-S0f(a)-MAJf(a,b,c)-S1f(e)-CHf(e,ff,gg)-KTAB[0]; uint32_t u=a1+h;
      cv[7]=CC2+a0+k0p+h+(s0(u)-u)-t;
      uint32_t Wx[38],Wy[38]; variantW(cv,a0,a1,SAXA,SEXA,Wx); variantW(cv,a0,a1,SAYA,SEYA,Wy);
      loc[0]++;
      if(it<4096 && e16x(cv,Wx)!=t) loc[4]++;
      int x23=(Wx[23]^Wy[23])==TXOR23, m25=(uint32_t)(Wy[25]-Wx[25])==TMODA[25], prof=1;
      for(int k=16;k<38;k++) if((uint32_t)(Wy[k]-Wx[k])!=TMODA[k]){prof=0;break;}
      loc[1]+=x23; loc[2]+=m25; loc[3]+=prof; loc[5]+=(m25&&prof);
    }
    #pragma omp critical
    for(int k=0;k<7;k++) tot[k]+=loc[k];
  }
  printf("mode %d seed %llu pairs %ld e16_check_fail %ld dW23xor %ld dW25 %ld profile %ld gpairs %ld\n",mode,(unsigned long long)seed,tot[0],tot[4],tot[1],tot[2],tot[3],tot[6]);
  { FILE*f=fopen("/proc/self/status","r"); char l[256]; while(f&&fgets(l,256,f)) if(!strncmp(l,"VmHWM",5)) fputs(l,stdout); if(f) fclose(f); }
  return 0;
}
```
### Per-seed counts of the profile panels of Section G4 (`msample4_sm.c`, 25,000,000 pairs per side and seed)
H8, lines `seed count(G16) count(W9) running-total(G16) running-total(W9)` (mode 0 and mode 1); the 68 rows sum to 258,257 (G16) and 256,840 (W9), the running totals of the last row:
```text
101 3817 3851 3817 3851
102 3792 3758 7609 7609
103 3765 3731 11374 11340
104 3772 3691 15146 15031
105 3707 3843 18853 18874
106 3726 3810 22579 22684
107 3716 3742 26295 26426
108 3852 3841 30147 30267
109 3817 3776 33964 34043
110 3697 3787 37661 37830
111 3812 3784 41473 41614
112 3790 3771 45263 45385
113 3784 3763 49047 49148
114 3749 3760 52796 52908
115 3728 3852 56524 56760
116 3768 3835 60292 60595
117 3814 3834 64106 64429
118 3732 3946 67838 68375
119 3820 3866 71658 72241
120 3813 3831 75471 76072
121 3854 3751 79325 79823
122 3882 3718 83207 83541
123 3835 3789 87042 87330
124 3775 3781 90817 91111
125 3794 3818 94611 94929
126 3814 3712 98425 98641
127 3734 3722 102159 102363
128 3867 3763 106026 106126
129 3821 3838 109847 109964
130 3730 3801 113577 113765
131 3870 3860 117447 117625
132 3857 3638 121304 121263
133 3803 3789 125107 125052
134 3817 3649 128924 128701
135 3744 3789 132668 132490
136 3836 3842 136504 136332
137 3676 3743 140180 140075
138 3655 3708 143835 143783
139 3888 3736 147723 147519
140 3832 3835 151555 151354
141 3720 3734 155275 155088
142 3717 3714 158992 158802
143 3854 3755 162846 162557
144 3851 3879 166697 166436
145 3785 3614 170482 170050
146 3848 3743 174330 173793
147 3810 3815 178140 177608
148 3776 3882 181916 181490
149 3789 3713 185705 185203
150 3767 3762 189472 188965
151 3851 3747 193323 192712
152 3840 3788 197163 196500
153 3826 3801 200989 200301
154 3828 3781 204817 204082
155 3870 3753 208687 207835
156 3867 3784 212554 211619
157 3854 3731 216408 215350
158 3811 3663 220219 219013
159 3858 3675 224077 222688
160 3854 3686 227931 226374
161 3761 3750 231692 230124
162 3712 3859 235404 233983
163 3771 3748 239175 237731
164 3828 3830 243003 241561
165 3888 3852 246891 245413
166 3798 3817 250689 249230
167 3827 3724 254516 252954
168 3741 3886 258257 256840
```
H9, lines `seed count(all cv0) count(class cls_k5) running-total(all cv0) running-total(class)` (mode 0 and mode 2, both on G16); the 100 rows sum to 380,035 (all cv0) and 380,234 (class), the running totals of the last row:
```text
201 3838 3790 3838 3790
202 3899 3872 7737 7662
203 3799 3772 11536 11434
204 3711 3869 15247 15303
205 3727 3874 18974 19177
206 3872 3682 22846 22859
207 3746 3828 26592 26687
208 3710 3766 30302 30453
209 3803 3876 34105 34329
210 3775 3967 37880 38296
211 3816 3765 41696 42061
212 3790 3841 45486 45902
213 3777 3665 49263 49567
214 3819 3868 53082 53435
215 3736 3892 56818 57327
216 3840 3829 60658 61156
217 3692 3866 64350 65022
218 3758 3886 68108 68908
219 3753 3821 71861 72729
220 3859 3806 75720 76535
221 3877 3897 79597 80432
222 3781 3848 83378 84280
223 3846 3759 87224 88039
224 3784 3817 91008 91856
225 3804 3783 94812 95639
226 3829 3876 98641 99515
227 3824 3765 102465 103280
228 3823 3874 106288 107154
229 3687 3813 109975 110967
230 3788 3690 113763 114657
231 3754 3824 117517 118481
232 3699 3832 121216 122313
233 3854 3878 125070 126191
234 3743 3784 128813 129975
235 3888 3844 132701 133819
236 3694 3822 136395 137641
237 3766 3849 140161 141490
238 3852 3837 144013 145327
239 3845 3906 147858 149233
240 3834 3786 151692 153019
241 3928 3736 155620 156755
242 3913 3788 159533 160543
243 3798 3893 163331 164436
244 3698 3945 167029 168381
245 3797 3821 170826 172202
246 3806 3851 174632 176053
247 3806 3771 178438 179824
248 3776 3886 182214 183710
249 3787 3767 186001 187477
250 3786 3777 189787 191254
251 3833 3800 193620 195054
252 3828 3754 197448 198808
253 3752 3760 201200 202568
254 3768 3788 204968 206356
255 3758 3759 208726 210115
256 3808 3744 212534 213859
257 3790 3867 216324 217726
258 3837 3773 220161 221499
259 3850 3808 224011 225307
260 3849 3811 227860 229118
261 3946 3828 231806 232946
262 3766 3741 235572 236687
263 3919 3774 239491 240461
264 3791 3814 243282 244275
265 3756 3842 247038 248117
266 3701 3797 250739 251914
267 3826 3812 254565 255726
268 3813 3764 258378 259490
269 3767 3831 262145 263321
270 3920 3745 266065 267066
271 3814 3812 269879 270878
272 3789 3825 273668 274703
273 3822 3726 277490 278429
274 3811 3763 281301 282192
275 3923 3814 285224 286006
276 3755 3747 288979 289753
277 3817 3760 292796 293513
278 3751 3697 296547 297210
279 3754 3810 300301 301020
280 3709 3674 304010 304694
281 3705 3812 307715 308506
282 3779 3731 311494 312237
283 3856 3820 315350 316057
284 3877 3929 319227 319986
285 3803 3808 323030 323794
286 3798 3742 326828 327536
287 3738 3807 330566 331343
288 3790 3829 334356 335172
289 3758 3772 338114 338944
290 3932 3771 342046 342715
291 3765 3759 345811 346474
292 3870 3742 349681 350216
293 3786 3773 353467 353989
294 3737 3685 357204 357674
295 3836 3753 361040 361427
296 3827 3716 364867 365143
297 3749 3713 368616 368856
298 3754 3770 372370 372626
299 3885 3795 376255 376421
300 3780 3813 380035 380234
```
## Appendix G-D. Registered support of H3-P1, H2-P1, H2b and H7, reproduced verbatim from the parent's archive (sections `support-8`, `support-9` and `historical-13`)
The three sections below are the parent's own text and the parent's evidence; this filing adds no measurement to them. They were decoded from the parent's Appendix V (base85 of an xz archive; the decoded bytes, 247,022 B, have SHA-256 `e39d6ff5...9731`, the hash recorded by the parent), in which each section is an entry with its own `source_sha256`, listed below and checked when this proof was built. Each is reproduced byte for byte inside its fence; the heading numbers inside the fences are the parent's numbering of its own sections. They cite further records of the parent (its Appendices H, P, Q and R.1: registrations, run records and per-seed values; the lineage's C tool `traillab`), which are not reproduced (Section G8).
### `support-8` (3728 characters, SHA-256 `c9d1a7854948c5dc7a381dacbcac7be8c6bfad971f823add809b02059421267b`): H3-P1, group independence within a chaining value
```text
## 8. H3-P1: group independence within a chaining value

**Statement (the form of the accepted 44870635, H5-group-independence, applied to good pairs).** Good pairs of one chaining value that share no endpoint (neither a0 nor u) are independent trials of the accepted event, each with the probability q3r of H2-P1; good pairs sharing an endpoint form a group, of which one is counted. Consequence used: E[J(J-1)] <= 2^-7.5 E[J].
**Derivation of the consequence.** With K good pairs per chaining value (E[K] = 2^20 x 1.659 x q_pf(SEL, class) = 2^6.57 per kept chaining value here; 3eec1f5a: 2^5.73; 2^10.54 without the window; 2^15.92 in the lineage's scan) and independent trials of probability q3r, E[J(J-1) | K] = K(K-1) q3r^2 and E[J | K] = K q3r, so E[J(J-1)] / E[J] = q3r E[K(K-1)] / E[K]. K varies with the chaining value only through F7 (C1, C2, G do not read cv); with the measured per-chaining-value spread of the good-pair count (Appendix H: E[K^2]/E[K]^2 = 1.246), E[J(J-1)]/E[J] <= q3r E[K] x 1.246 = 2^-64.6 (and for any spread within the class: the per-chaining-value F7 rate f is at most 1, so E[K(K-1)]/E[K] <= E[K] / E[f] and E[J(J-1)]/E[J] <= 2^-61.8), below 2^-7.5 by a factor 2^54; groups (pairs sharing an endpoint) only lower J. In the u-table scan two claws of one chaining value can share a0 (distinct u) or u (distinct a0); both are endpoint groups of the statement.
**Support (Appendix H, the lineage's C port of the counted claw, 24 seed-drawn chaining values, 2^22 scan words each).** Good pairs sharing an endpoint: 0 of 2124. Across chaining values (dispersion chi-square of the per-value counts against the pooled binomial rate, 23 degrees of freedom): C2|C1 (chi-square 27.3, p = 0.24) and G|C1C2 (chi-square 22.5, p = 0.49) are binomial; F7|C1C2G is overdispersed (chi-square 564.0, p = 1.6e-104), as F7 reads the chaining value, and that spread is the factor 1.246 above; C1 is mildly overdispersed (chi-square 45.9, p = 0.003) because, in the lineage's scan order, claws of nearby scan words share u's high bits. **Measured on components of the accepted event (registered, Appendix H.2).** Part B of the 10-17 registration, run on 10-21: the forced-bit events B_t = ((E_t^x & m_t) == v_t) of rows 17..21, computed on the real compressions of both members of every good pair of one chaining value and of 100 good pairs of each of 200 chaining values. **The registered verdict was DEPENDENCE DETECTED (max |z| 3.77)**, and the population deviated from the registration: ONE had 17,576 good pairs, not the registered 20,000, because the chaining value has no more. The 3.77 and 3.63 come from the registered test (ii), z = (n1 - n2)/sqrt(n1 + n2), which compares raw counts and assumes equal sizes; with N1 = 17,576 and N2 = 20,000 it measures the size difference (E19: 2,244/17,576 = 0.1277 against 2,504/20,000 = 0.1252, rates that agree). The rate comparison, z = (n1/N1 - n2/N2)/sqrt(p(1-p)(1/N1 + 1/N2)), is **post hoc** (not registered): |z| at most 1.57. The registered tests (i) (each count against N p_t: largest |z| 2.43 for ONE, 1.58 for MANY) and (iii) (dispersion of E19, E20, E21 across the 200 chaining values: chi-square 205.2, 190.2, 193.3 on 199 dof, two-sided p 0.734, 0.680, 0.798) show no dependence. We read the registered detection as an artefact of test (ii) under unequal sizes, and report it as registered. The consequence used by H3-P1 holds with a margin of 2^57 (above), so even a large within-chaining-value correlation of these components would not change the bound. Not testable at any sample size and the premise: independence of the rows 17..37 event between good pairs of one chaining value (distinct (W0, W1); acceptance is a function of the pair's W0..W15).
```
### `support-9` (4562 characters, SHA-256 `567430b788225a01cb444f97a95e1043a13fd9b38ad672563cc5962462e1f553`): H2-P1, the q3 of the P1 good pairs
```text
## 9. The q3 of the P1 good pairs (H2-P1)

**The base q3_model = 2^-96.0133** (the A0-variant family on P8, 9aaf71a2): the sum of two one-sided 99% lower bounds, each computed by the rule registered before its run, on real step-0..37 compressions with disjoint seeds: (i) the level of the printed-cell accepted event: 128 fresh seeds (7001..7128) of 2^28 samples, per-seed value L_s = prefix log2 + log2(exact/2^28), mean -96.3123, sd 0.5563, registered bound mean - t(0.99, 127) sd / sqrt(128) = -96.42816; (ii) the ratio of the relaxed accepted event (the printed row-18 relation E18 = E17 not imposed) to that event: 400 seeds (10001..10400), G = log2(sum Xk / sum X0) = 0.50537, jackknife SE 0.03867, registered bound G - 2.34 SE = 0.41488. Sum -96.01328, rounded down to -96.0133; by the union bound the sum holds with confidence at least 98%. Registrations, method and every per-seed value: Appendix Q (per-seed values) and Appendix R.1 (the two runs as recorded in 9aaf71a2).

**The P1 family, measured (registered, paired).** The same tool (`traillab`, the lineage's own C) with the late words W8, W9 drawn from a list of P1 good pairs (a0 uniform in W9 = [9 x 2^26, 10 x 2^26) conditioned on G, a1 uniform over the 53,096,854 values with C1 and C2, W9 = cW9 - a1 and W8 set together) instead of the A0-variant list, on the same seeds as the level run (i): a seed's prefix lineage does not depend on the late words, so each seed gives a paired difference Delta_s = L_s(P1) - L_s(A0). Registered statistic: D = mean Delta_s, D_LB = D - t(0.99, n-1) sd / sqrt(n).

| run (registration) | a0 window | seeds | D (bit) | sd(Delta) | D_LB (99%) | EXACT P1 / A0 |
|---|---|---|---:|---:|---:|---:|
| **R9 (PREREG_P1_Q3_R9, 2026-10-21; declared)** | [9 x 2^26, 10 x 2^26) = W9, this package | 36 (7001..7036) | -0.0121 | 0.1321 | **-0.0658** | 367,978 / 372,469 |
| A25 (PREREG_P1_Q3, 2026-10-17; partial, reported) | [0, 2^25) | 76 (7001..7076) | +0.0022 | 0.1347 | -0.0345 | 780,313 / 782,236 |

Every diagnostic is 0 in every seed of both runs. The package charges q3_P1 = q3_model + min(0, D_LB(R9)) = -96.0133 + (-0.0658) = **-96.0791**, so q3r = 2^-96.0791 x 2^32 / 160 = 2^-71.4010; the confidence of the product of the three registered bounds is at least 97% (union bound). Both families run the same step-3b predicate on S's words W10..W15 and differ only in the law of W0..W9. **The good pairs of the u-table have the measured law:** a0 is every value of W9 (each with the same expected claw count; with the window, every value of SEL, premise H8), a1 is uniform and independent of the claw event (Section 6), and the post-filters condition (a0, a1) exactly as the list does; the chaining value is uniform (H1). The one difference is that a good pair's u = W1 is a retained table word: coverage is an exactly uniform thinning (Lemma S) and retention is the arc law of H7, which is the premise that the acceptance does not depend on how many covered words share the bucket of the pair's u.

**Two inherited transfer premises, stated explicitly (part of H2-P1).** (a) *Relaxation transfer.* q3_model is the printed-cell level (-96.42816) plus the gain of the relaxed accepted event (E18 = E17 not imposed, +0.41488), and that gain was measured on the A0-variant family (ratio run F2, Appendix R.1). The paired R9 difference D_LB was measured on the printed-cell event, with E18 = E17 imposed (the 10-17 Part A event, unchanged for R9). Charging q3_model + D_LB therefore assumes that the relaxation gain is the same for the P1 family. The 10-17 registration states this as an assumption (Appendix P, Section 1 of PREREG_P1_Q3); the lineage's filings carried it in the same form. The stated support is that the gain comes from the prefix lineages of rows 17..21 and the tail rows 22..37, which the two families share, and that on the printed event the families differ by only D = -0.0121 (sd 0.1321, 36 seeds). It is not measured on the P1 family. If the gain were entirely absent for P1, time_log2 would rise by about 0.37. (b) *List law.* The R9 list draws a1 uniform over the 53,096,854 C1 and C2 values and then a0 uniform in W9 conditioned on G by rejection, so its a1 marginal is uniform on C1 and C2. In the u-table's good pairs, (a0, a1) is uniform on the joint set (a0 in W9, a1 in C1 and C2, G), which weights a1 by its G count n(a1), the number of a0 of W9 passing G for that a1. Premise: q3 does not depend on this re-weighting of a1. The G count enters only through W8 = cW8 - E40 - chx, a word whose difference is fixed by T8 in both laws.
```
### `historical-13` (8411 characters, SHA-256 `e893ae3545e589e63c254b60313f15ab316e8a9408a5fcd44fdf75f6a45f0669`): the parent's Section 13, the full-scale development record of the u-table, with the H7 panel: the forced-bit events of rows 17 to 21 split by the retention of the bucket
````text
## 13. Full-scale development record of the u-table

**Provenance.** This section and Appendix D are the development record of the parent filings 34d8a843, 1ce88685 and 55328d60 (mpjunior92), reproduced unchanged; the measurements were made by that author, with the tag-only test, the scalar or plain front end and the earlier lane format [u:32][field:6][spare:4]. This filing relies on them for the table law (E_LO, E_HI, P balanced mod 2^13), the claw and probe rates, the stage rates (in particular C1 = 0.124995 over 778,357,004 claws) and the memory of the online port (the bucket is still one 256-bit word and the table the same 251,658,240 bytes). Its own checks of the combined test are in Section 3.6 and Section 12. Own C of that author, gcc 13.3 -O3 on a 4-vCPU Linux machine; the constants are generated mechanically from `utab38.py` (no transcription). Not executed by the procedure; they measure its table law and its full-scale behaviour.

- `pbal.c` (all 2^32 words): **P mod 2^13 class sizes: min 524,288, max 524,288** (every residue has exactly 2^19 preimages).
- `fillr2.c` (all 2^32 words for each residue of r mod 8, counted in eight slices of 2^26 windows; every one of the 8192 values of r evaluated; peak resident set 66,916 KiB per process): **retained entries over all r: min 44,436,632, max 44,543,396, mean 44,485,887.327 (5.6566731 per bucket; min 5.6504100)**. Bucket populations of P over the aligned 8-windows (r = 0, all 2^29 windows): 0: 170,225; 1: 1,371,786; 2: 5,556,846; 3: 14,984,836; 4: 30,290,332; 5: 48,918,563; 6: 65,681,868; 7: 75,456,084; 8: 75,636,913; 9: 67,273,527; 10: 53,694,267; 11: 38,863,425; 12: 25,710,985 (Poisson(8) x 2^29: 180,100; 1,440,801; 5,763,204; 15,368,544; 30,737,088; 49,179,341; 65,572,455; 74,939,949; 74,939,949; 66,613,288; 53,290,630; 38,756,822; 25,837,881; P is slightly less dispersed than Poisson, which raises the retained count above the Poisson value 8 x 2^29 x E[min(X,6)]/E[X] = 5.6500 per bucket).
- `utab.c` (the packed 32-byte table of Section 3.1, the epoch build over all 2^32 words, then 2^26 a0 of W9 for each chaining value, every claw's E16 = F + P(u) checked in S160 at the scan's head and offset, operations counted with the charges of Section 4):

```text
epoch r=663 ustart=ff5baf92 entries=44486246 dropped=18428314 per-bucket=5.656719
cv 0: probes/a0=0.030517 buckets/probe=31.2007 fired/probe=25.4504 claws=111218584 claws/a0=1.657286 bad=0 ref=111218584 c1=13890777 c12=1373597 c12g=22522 all4=1878
cv 1: probes/a0=0.030512 buckets/probe=31.2130 fired/probe=25.4558 claws=111210310 claws/a0=1.657163 bad=0 ref=111210310 c1=13917832 c12=1375844 c12g=22336 all4=1719
cv 2: probes/a0=0.030514 buckets/probe=31.2052 fired/probe=25.4494 claws=111205388 claws/a0=1.657089 bad=0 ref=111205388 c1=13902865 c12=1374425 c12g=22226 all4=2301
maxrss_kib=247332 table_bytes=251658240
epoch r=2093 ustart=a026297d entries=44475137 dropped=18439423 per-bucket=5.655306
cv 0: ops/a0=78.818552 (lane walk on fired reads only; on every read: 81.967389) probes/a0=0.030512 buckets/probe=31.1977 fired/probe=25.4644 claws/a0=1.656662 bad=0 c1=13886233 c12=1374061 c12g=22456 all4=2040
cv 1: ops/a0=78.760512 (on every read: 81.912121) probes/a0=0.030514 buckets/probe=31.1996 fired/probe=25.4616 claws/a0=1.656690 bad=0 c1=13902142 c12=1375273 c12g=22268 all4=605
cv 2: ops/a0=78.864541 (on every read: 82.017365) probes/a0=0.030522 buckets/probe=31.2108 fired/probe=25.4722 claws/a0=1.657092 bad=0 c1=13905183 c12=1373327 c12g=22353 all4=2495
cv 3: ops/a0=78.803355 (on every read: 81.954230) probes/a0=0.030518 buckets/probe=31.1988 fired/probe=25.4628 claws/a0=1.656441 bad=0 c1=13885935 c12=1374723 c12g=22150 all4=1653
maxrss_kib=247336 table_bytes=251658240
```

The measured claws per a0 equal 160 x E / 2^32 for the table's own E (1.657286 at E = 44,486,246: 160 x 44,486,246 / 2^32 = 1.657216; 1.656662 at E = 44,475,137: 1.656803); probes per a0 0.030517 against 250/8192 = 0.030518 and reads per probe 31.20 against 31.2. The counted operations per a0 with the lane walk on every read average 81.963 over the four chaining values against the ledger's 82.105 (the port's counter omits the V add of step 2, 0.122 per a0, which the ledger charges; the ledger's claw term uses the largest E over r; single chaining values scatter by about 0.05 around the mean, from the probe count and from the step-3b term, whose good-pair rate is overdispersed through F7). `ref` counts every lane of every probed bucket that matches a target by direct comparison of G; it checks the lane test, not completeness across buckets (completeness is Lemma C, and the organizer trials and `selftest` check it against an independent search over all retained entries). The port evaluates the six lanes of a bucket one by one with the scalar predicate of Lemma B'; the packed 256-bit test itself is executed by `utab38.py` (`probe_exhaustive`, trial 5 of `utab-online-r38`). Pooled over the seven chaining values: 778,357,004 claws, 0 bad; C1 97,290,967 (0.124995), C1C2 9,621,250, C1C2G 156,311, all four 12,691.

**The bitsliced front end over a full chaining value (`fullbs.py` for the plain circuit, `fullbs_rm.py` for the binding register program; development drivers that import `bs_mask`, `bs_mask_rm` and `Ffun` from utab38.py).** Seed `full|0`, all 2^26 a0 of W9 in 262,144 batches: probing a0 2,048,074 (rate 0.030519) for both, mismatched lanes against the scalar predicate **0** for both; the largest charge of a batch is 2,327 gate charges (plain circuit at 4 per gate), 814 operations (fc7e3d7 register program; charged 846), 370 operations (55328d60 / bcdbe8b5 direct-t register program) and 218 operations (this filing's CV-hoisted constant-time direct-t register program; charged 218). Peak resident sets under 30 MB.

**H7 measured on acceptance components (`h7.c`, Appendix D: `utab.c` plus a one-bit overflow mark per bucket, kept in a spare lane bit, and, for every claw, the real trace of member x through step 21).** Two further epochs (r = 138 and r = 5651), three chaining values each, 2^26 a0 per chaining value: 667,218,763 claws (0 bad) and 9,185 good pairs. For every claw the forced-bit events B_t = ((E_t^x & m_t) == v_t) of rows 17..21 (the value cells of E17..E21, rates 2^-7, 2^-7, 2^-3, 2^-5, 2^-4, the events of the registered Part B, Appendix H.2) are counted, split by whether the claw's bucket had at most six covered words (every covered word retained: retention probability 1) or more than six (retention below 1, the arc law acting):

```text
                         n             E17       E18       E19        E20       E21
claws, population <= 6   179,561,482   1,402,272 1,404,217 22,448,093 5,607,695 11,226,649
claws, population  > 6   487,657,281   3,811,338 3,808,966 60,956,690 15,237,408 30,479,422
good pairs, pop <= 6     2,457         24        20        336        71        157
good pairs, pop  > 6     6,728         48        61        882        199       451
```

z against the expected rate, claws: E17 -0.47 / +0.78, E18 +1.18 / -0.44, E19 +0.66 / -0.06, E20 -1.54 / -0.49, E21 +1.25 / +0.16 (population <= 6 / > 6); between the two groups (two-proportion z): -0.80, +1.24, +0.59, -1.07, +0.99. Good pairs, between the groups: +1.27, -0.42, +0.71, -0.17, -0.53 (against the expected rate at most |z| = 1.76). Retention (the bucket's population, which sets the retention probability of its words) shows no association with these acceptance components at the 10^-4 level for claws (relative standard error of the E19 rate 2 x 10^-4) and none detectable for good pairs; the rates are also those of the lineage's Part B on uniformly drawn good pairs. This tests H7 on the shallow rows 17..21 only; the deep event is not measurable. The historical instrument's measured peaks were 247,400 and 247,140 KiB. This filing keeps those observations as historical evidence but uses the universally equivalent five-partition execution of Appendix T for the counted H7 memory cell. Its fresh fixed-seed runs do not reproduce this historical panel; the unknown historical inputs are unchanged in the universal rescheduling argument. A first build that kept the population in a separate 7.9 MB array peaked at 255,080 KiB. It was replaced by this build, which produces byte-identical counts on the same seeds; the first build is not a phase of the procedure and produced no data the procedure reads.
````

## W13. Hit decoder without the SPL load (T15)
`PL = (2, 3, 4, 5)` is contiguous, so `SPL[s] = 4 s`. `ISEL` holds `4 s` in lane `s`, `lane_index` returns `s4 = SPL[s]` in its 12 operations and the decoder of Section G2 ORs `s4` instead of loading `SPL[s]` (2): 11 -> 9 per true hit; a mixed lane's class test shifts by `s4 << 2` (8 -> 9); `SL13` is read at byte offset `(s4 - kk4) & 60` of its 4-byte table, `kk4 = 4 kk` formed in place of `kk` (2 and 2, unchanged). Lane-event bounds 33/41/26 -> 31/40/27 and `MIXED_EXTRA` 8 -> 9 supersede Section G2 and Appendix G-B; the worst hit (78), tables, memory, main scan, `vmax` and `K` are unchanged. `expected_costs` of the changed program: `E_hit` -4,036 per kept chaining value, so W10's 135,644 becomes **131,608**. **Checks** (own driver of Section G7 items 1-2, paired on both listings): 1,500 chaining values (64 edge cases), all 2^20 values and each of the 32 subgroups: hits and records equal `RefCV`, identical lists (3,071,512 hits), hit path -2 per true hit + 1 per mixed lane exactly.
**Ledger** (W11's with `E_HIT = 131608`): `time_log2` = 78.9434784300368341608..., upward **78.94348** (-0.00475).

## W14. One more table page: band 15 kept to row 494,672 (T16)
`NB = 494,672`: `time_log2` 78.93924 (-0.00425); superseded by W15.

## W15. A second table page: band 15 kept to row 496,720 (T17)
Arena 252 pages: `NB = 496,720`. `census.c` (R* = 8175; rows 492,624..496,719): 6,135 + 6,091 words, 1,968 + 1,967 rows, no mismatch, no second lane hit: `E_SEL` 473,789, `COV` 1,490,120, H11 40 rows; D8-B witness exit 0, `rec_mismatches = 0`. W18 supersedes.
**Ledger** (`NB, E_SEL, COV = 496720, 473789, 1490120`): probe 104.0534, build 73,036,497,975, `time_log2` 78.93501 (superseded by W16).
## W16. Fourteen kept top bytes (T19)
Kept: `b = cv0 >> 24` in {0a,0b,0c,0d,4b,4c,4d,8a,8b,8c,8d,cb,cc,cd} (W11's classes without 4a, ca). Test `y = ((b & 127) + 118) & 127`, kept iff `(y & 60) == 0` and `y != 64`; `SELT = 8` (C + 18), fraction 14/256. `fb-swar-r38` (`fe_lemma.py`, SHA-256 `2306482a444a2084c3469186aa03ddb9ef7a7b747bed136df54ff53b3fa7d84a`) runs it on the four slots, 2,423 operations per batch (was 2,412), each lane checked against the scalar test. Supersedes W11's test and G2b's count.
**Rates** (`f7direct_sm.c` g16, 1e7 draws, seed 7300000 + b): 0a .113144055, 0b .118016631, 0c .120783778, 0d .116814264, 4b .117173344, 4c .120592578, 4d .117773534, 8a .113164789, 8b .118015506, 8c .120777841, 8d .116825303, cb .117153825, cc .120602191, cd .117762009, each with its class's H9 point (W11): `F7R_eff` 0.117678155 (W11's 16 bytes by this rule: 0.116895416; filed 0.116889940).
**Ledger** (W15's, `KEEP = 14/256`, `SELT = 8`): `time_log2` 78.9327312456790..., upward 78.93274 (-0.00228; W18 supersedes).
## W17. One stack page (T19)
`RLIMIT_STACK = 4,096 B`: the D8-B witness at `NB = 496,720` gives output identical to 8,192 B on 56 of 56 starts, `rec_mismatches = 0` (J-67e2b517). The freed page carries W18's table page.
## W18. A third table page: band 15 kept to row 498,768 (T20)
Arena 1,036,288 B (253 pages): `NB = 498,768`, guard rejects rows >= 498,768. `census.c` slice 496,720..498,767: 6,171 words, 1,947 rows, no mismatch, no second lane hit (control slice 494,672..496,719 reproduces W15's 6,091 / 1,967): `E_SEL` **475,736**, `COV` **1,496,291**. D8-B witness at `NB = 498,768`, `RLIMIT_STACK = 4,096 B`: inserted 475,736, `rec_mismatches = 0`, arena 1,027,072 B, 8 of 8 named starts exit 0 with output identical to 8,192 B (J-685ddec1). Envelope 253 + 2 + 1 = 256 pages + register file 1,008 B = 1,049,584 B: `memory_log2_bytes` **20.00139** (term 0.00139).
**Ledger** (W16's with `NB, E_SEL, COV = 498768, 475736, 1496291`): probe 104.1276, build 73,036,589,065, `K` = 5,411,649,959,112, `N` = 1,569,316,383,778,835,297,912,569,960, `time_log2` = 78.9285668707056108688..., upward **78.92857**; scalar 78.92857 + 0.00139 = **78.92996**. These supersede the time, N, K, NB, E_SEL, COV and memory stated elsewhere.
## Answer to the experiments review of 7a2726b1
`plausible` needs relevant supporting evidence (JUDGE_LANES.md:79-80); missing organizer execution is not contrary evidence (:62-65). No new run.
- **F-EXP-001.** No collision is claimed (G8 item 8); 0.39 is G5's closed form under the declared heuristics; the organizer runs check its components (L398-L401). H2-P1, H2b, H3-P1, H7: Appendix G-D (L2678-L2744); H8, H9: the panels (L412-L413, L2503-L2677).
- **F-EXP-002.** No charged number comes from an organizer trial. Panel seeds were consecutive, fixed before the runs, none skipped (L417); W1 charges each whole panel's point, no chosen seed.
- **F-EXP-003.** Each participant number has program, seeds, size and result (L406-L416), sources (Appendix G-C) and raw H2-W21/H3B records with an aggregator (Appendix SW); H7, H11 exhaustive (G9, W15); H4a-H4c, H-dev-memory-replay: L26-L30, L432. Provenance: premise H10.
- **F-EXP-004.** Probe, claws, build and hit path are priced by the counted programs and closed forms of G2, G5 and G9 (H5', H1); H6: the D8-B witness (W15).
- **F-EXP-005.** Agreed: no frequency is inferred from organizer trial counts.
