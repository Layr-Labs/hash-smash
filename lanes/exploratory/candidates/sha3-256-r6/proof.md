# SHA3-256 round 6: seven-lane constant-column Round-1 collapse and compact checkpoint search

## 1. Claim and resources

This package prices an ordinary distinguished-point birthday search for two distinct 128-byte one-block messages with the same `sha3-256-r6-prefix-v1` digest. It claims no weakness in full SHA3-256. Under the single aggregate random-function premise H1 in Section 6, one bounded attempt succeeds with probability at least 0.39.

The exact ledger has `N = 33641330683516582983196391282625168789791` word operations. One target compression costs `C = 1626` word operations (`6 * 271`), so `log2(N/C) = 123.96024702597273697404552025967572863519684760973692448495783160073868241110536062068531798213813347806385677383094610720293914964529762690021966627005742421030256115685801925929737219627142003974655` and the upward-rounded claim is **123.96025**. Peak memory across both the online search and every sequential bounded construction phase is **1030120** bytes (`18456` bytes below `2^20 = 1048576` bytes, so `memory_log2_bytes = 20`). Metered preprocessing across the entire deterministic construction campaign is `26516769472512` word operations (`16307976305.357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579` target compressions, exact `log2 = 33.924858714653325000019961833233519375871338282250479928777651966114436735046924189830696984400679717414551661154492022017418991456282501868789141998320956074382380256578505685355547679912657401990327`, declared upward as `preprocessing_log2 = 34`) and zero bytes of nonuniform advice (`nonuniform_advice_log2_bytes = 0`). Both `time_log2` and `preprocessing_log2` in `claim.json` use target-compression units (`C = 1626` word operations per compression); `memory_log2_bytes` and `nonuniform_advice_log2_bytes` use bytes.

## 2. Target and seven-lane constant-column chain function

Write the 256-bit chain point `u` as four little-endian 64-bit lanes `u0, u1, u2, u3`. Define the linear mixing word and its masked feedback:

- `B(u) = u0 xor rot64(u0, 24) xor rot64(u1, 21) xor rot64(u1, 22) xor u2 xor rot64(u3, 3)`
- `L5_lin(u) = B(u) xor ((B(u) >> 4) & 0x0000001a00000000)`

The 128-byte one-block message places variables in seven rate lanes `[0, 2, 5, 7, 10, 12, 15]` (zero-indexed as `x + 5*y`):

- `m[0] = K0 xor u0`, `m[2] = K2 xor u1`, `m[5] = K5 xor L5_lin(u)`, `m[7] = K7 xor u1 xor u3`,
- `m[10] = K10 xor u2`, `m[12] = K12 xor u3`, `m[15] = K15 xor u0 xor u2 xor L5_lin(u)`,

with fixed rate constants `K1 = K3 = 0xffffffffffffffff`, `K11 = 0x8000000000000006`, `K7 = K2 xor K12`, `K15 = K0 xor K5 xor K10`, all other rate lanes `0`, absorbed SHA3-256 domain suffix and `pad10*1` placing `K16 = 0x8000000000000006` in lane 16 and `0` in capacity lanes `17..24`, and `K5` fixed from the five 64-bit constant-offset words `(c0, c2, c10, c12, cD4)` by:

- `K0 = c0`, `K2 = c2`, `K10 = c10`, `K12 = c12`,
- `B_c = c0 xor rot64(c0, 24) xor rot64(c2, 21) xor rot64(c2, 22) xor c10 xor rot64(c12, 3) xor rot64(0xffff2ffffffffffd xor cD4, 23)`,
- `K5 = B_c xor ((B_c >> 4) & 0x0000001a00000000)`.

**Injectivity.** The map `u -> m(u)` is trivially injective: `u0 = m[0] xor K0`, `u1 = m[2] xor K2`, `u2 = m[10] xor K10`, and `u3 = m[12] xor K12` recover `u` uniquely from lanes `(0, 2, 10, 12)` in four XORs. Define `g(u) = SHA3-256-r6(m(u)) xor PD`. Distinct points `u != u'` with `g(u) = g(u')` therefore yield distinct 128-byte messages `m(u) != m(u')` with identical `sha3-256-r6-prefix-v1` digests because the common constant `PD` cancels.

**Algebraic Round-0 linearization and Round-1 constant-column collapse.** The lane relations enforce column parities `C_0[0] = m[0] xor m[5] xor m[10] xor m[15] = 0` and `C_0[2] = m[2] xor m[7] xor m[12] = 0`, while columns `1, 3, 4` are constant. Consequently all five Round-0 $\theta_0$ sheets `D_0[0..4]` are 64-bit constants. After $\rho_0$ and $\pi_0$, the seven variable lanes occupy `(x, y)` positions `(0,0)`, `(1,0)`, `(2,2)`, `(2,3)`, `(3,2)`, `(4,4)`, and `(0,1)` in the Round-0 $\chi_0$ input, while `K1 = K3 = ~0` fixes the adjacent masked-AND partners so every nonlinear product `(~a) & b` in Round-0 $\chi_0$ has at least one constant operand. Thus the entire Round-0 output `A_1` is strictly affine in `u`. Moreover, the feedback `L5_lin(u)` solves the sparse triangular 64x64 GF(2) system setting the Round-1 column-4 $\theta_1$ sheet `D_1[4] = C_1[3] xor rot64(C_1[0], 1)` to the 64-bit constant `cD4` (the three nonzero feedback bits `i in {33, 35, 36}` match the Round-0 $\iota_0$ constant `RC[0] = 1` shifted through $\rho_0, \pi_0, \theta_1$). Because column `4` of `A_1` is also constant after $\chi_0$, the entire Round-1 $\pi_1(\rho_1(\theta_1(A_1)))$ state has one completely constant bit in every one of the 320 five-bit rows entering Round-1 $\chi_1$, located at `x = kc(y)` with `kc = (4, 1, 3, 0, 2)` for `y = 0..4`.

The 25 lane constants in lane order `0..24` are:

`1a33e8399ee67589 ffffffffffffffff 4590a570d8c8be2e ffffffffffffffff 0000000000000000 a59a0d5a6ca770cb 0000000000000000 1b3b342a69c776d6 0000000000000000 0000000000000000 f7c5f2f3de9e3ab5 8000000000000006 5eab915ab10fc8f8 0000000000000000 0000000000000000 486c17902cdf3ff7 8000000000000006 0000000000000000 0000000000000000 0000000000000000 0000000000000000 0000000000000000 0000000000000000 0000000000000000 0000000000000000`

`PD` is `cd56ff2e034694e8 100d99306b360324 32a900d17cb86b16 22a000c114886812`. Both the freestanding C emitter (`r6_step_emit`) and the independent Python emitter in `experiments/compact.py` re-derive `PD` from the emitted circuit and reject any mismatch.

## 3. Bit-sliced register step

One 256-bit register word carries one bit plane for 256 walks. Rounds 0 and 1 are combined into one streaming segment (`r=1`):

1. **Affine R0 + $\theta_1$ DAG with clean Round-1 NOTs.** The live linear graph from the 256 input planes to the 1,600 Round-1 $\chi_1$ inputs has 1,429 linear nodes (1,280 non-constant outputs and 320 constant outputs). In addition to the 320 constant-offset polarity flips `(c0, c2, c10, c12, cD4)` (max CSR row support `76`, avg `33.6`), the planner can insert optional NOT gates on `512` distinct clean Round-1 targets (`kind=0` leaf NOTs on shared output nodes with fanout >= 2, and `kind=1` compact DAG NOTs whose downstream support in `B_1` has 2..10 bits, max CSR support `10`, avg `5.4`), each costing 1 gate to flip multiple Round-1 row polarities simultaneously.
2. **Exact 4-variable constant-column `CHI4_BOTH` table (Round 1).** Because column `kc(y)` is a known constant `cv in {0,1}` in every Round-1 $\chi_1$ row, two of the five $\chi_1$ outputs collapse to at most a single XOR (`x2` and `x3`), and the remaining three outputs `(x1, x0, kc)` form an exact 4-variable chained-AND/OR/XOR network with optional mid-chain and post-chain NOTs. Exhaustive DP builds all `5,120` optimal entries `(kc, cv, pm, tgt)` (`5 * 2 * 16 * 32`), verified against all `16` concrete 4-bit inputs per entry (`81,920` truth checks, FNV-1a checksum `159497b46bb9479c`). This reduces Round-1 + Round-0 combined to just `3,160` gates (`2077 XOR, 526 AND, 434 OR, 123 NOT`).
3. **Exact `CHAINED_BOTH` table (Rounds 2..4) and `LAST4` table (Round 5).** Middle rounds `r in {2,3,4}` combine column-parity NOTs (`CN[r]`), $\theta$-sheet NOTs (`DN[r]`), and all `1,024` optimal chained-$\chi$ row gadgets (`32 * 32` input/target polarity pairs) allowing both mid-chain and post-chain NOTs, verified against all `32` concrete 5-bit inputs per entry (`32,768` truth checks, FNV-1a checksum `4a9d03ce91f5a490`). The closing round `r = 5` computes only the 4 digest lanes (`y = 0, x in {0..3}`) via the `32`-entry optimal `LAST4` table (`1,024` truth checks, FNV-1a checksum `6bd7ff3bbb7fdcbc`).

The frozen plan (`pol2_a_301.plan`, `2537` bytes, SHA-256 `ec40164031eb768aea03c22243871421fb8f6b9e59c158949a92a06dd67ee30a`) emits the following per-round gate counts:

- `r = 1` (R0 + $\theta_1$ + `CHI4_BOTH`): `3,160` ops (`2077 XOR, 526 AND, 434 OR, 123 NOT`)
- `r = 2` (`CHAINED_BOTH`): `6,590` ops (`4809 XOR, 823 AND, 777 OR, 181 NOT`)
- `r = 3` (`CHAINED_BOTH`): `6,555` ops (`4810 XOR, 826 AND, 774 OR, 145 NOT`)
- `r = 4` (`CHAINED_BOTH`): `6,564` ops (`4809 XOR, 815 AND, 785 OR, 155 NOT`)
- `r = 5` (`LAST4` digest slice): `2,434` ops (`2176 XOR, 138 AND, 118 OR, 2 NOT`)

Total straight-line register program: **25303** operations (`18681 XOR, 3128 AND, 2888 OR, 606 NOT`). Lowest-free last-use allocation names registers `0..1937` (peak `1938`). Encoded in the two-address stream, it contains `383` 14-bit, `16323` 25-bit, and `8597` 36-bit records (`16483` with destination equal to the first operand), occupying **90367** bytes with SHA-256 `e25689a00d8806212d3ec479d41c070e47fa1a5f42347fe6a757fce836b6526b`.

### 3.6 Registers and code encoding (machine conventions H_reg and H_code)

**Registers.** Input and digest plane `j` (`0 <= j < 256`) use register `j`. Each other value receives the lowest free register allowed by its last use, with round-4-to-5 digest-destination non-interference enforced so final digest planes write directly to `0..255`. Values in registers above 255 are dead between steps and may be reused by handlers. The straight line uses registers `0..1937`; persistent search state begins at register `1938` (`R_COUNTER`) and ends at `1948`. The declared file has **1949** words (`62368` bytes), all included in Section 5.

**H_reg (declared machine convention, role supporting in claim.json).** The cost model and target profile fix no register count. This package uses the 256-bit word RAM of `collision-frontier-v5` with the declared 1949-register file above. An operation on register operands costs one word operation, with no load or store. Every load and store in the assembled other code is an explicit charged word operation. H_reg affects the time and memory ledgers, not the success bound.

**Sensitivity of H_reg (quantified).** The emitted straight-line and prefilter records read at most two register operands and write at most one. The emitted controller opcode table likewise gives every non-PERM word at most two semantic register reads and one write; unused encoded register fields cause no access. PERM reads and rewrites seven packed state words, so its 14 state accesses are well below `3C` for `C = 1626`. Under the alternative reading in which every register is an ordinary memory word addressed immediately, charging each access as a separate load or store makes every ordinary instruction cost at most `1 + 3 = 4` word operations and every PERM cost at most `C + 3C = 4C`. Applying the same factor conservatively to preprocessing gives `N_RAM <= 4N`; therefore `time_log2_RAM <= 125.96024702597273697404552025967572863519684760973692448495783160073868241110536062068531798213813347806385677383094610720293914964529762690021966627005742421030256115685801925929737219627142003974655`, at most `2.00000` above the claimed model, while the memory bound is unchanged because the register file is already counted.

**H_code (declared code-memory charging convention, role supporting in claim.json).** The cost model and target profile fix no code encoding.

- **Encoding.** Each straight-line instruction has register operands only. Bits `0..1` select XOR, AND, OR, or NOT and bit `2` flags destination equal to the first operand. With that flag, NOT carries one 11-bit register (14 bits) and a binary operation carries two (25 bits); without it, NOT carries destination and source (25 bits) while a binary operation carries destination and two sources (36 bits). Commutative operations swap operands when destination equals the second operand. Records are packed without inter-record padding in a little-endian bit stream. The straight-line file is `90367` bytes. The separate prefilter is a 15-operation OR chain from digest planes `240..255` into `R_PREFILTER = 1942`: first `OR 1942,240,241`, then `OR 1942,1942,plane`. It uses the same encoding, occupies `49` bytes, and has SHA-256 `99e02ffb2a22f6d5c1c87916e71f77301f091f05d5f281d17b77de76362f0bf6`. Together the two files occupy `90416` bytes under H_code.
- **Other code.** Setup, loop control, handlers, restart, replay, and output are assembled as `1007` fixed 8-byte instruction words followed by `13` distinct 32-byte literal words, `8472` bytes total, SHA-256 `9dfd1cd4d59bd717d622908296d254a4f0a6e205c372d06fe8b131799c7f7d3d`. Each word has a 5-bit opcode (`0..29`), one literal flag, three 11-bit register fields, and a 25-bit immediate or literal-pool index. Each instruction is charged as one word operation, except `PERM` at `C = 1626` operations. Loads and stores are explicit among those instructions.
- **Time ledger.** The straight line contributes one charged word operation for each logical XOR, AND, OR, or NOT under H_reg. H_code determines only the stored code bytes charged in memory. Both the freestanding C emitters and the independent Python organizer experiment reconstruct the encodings, hashes, and functional programs bit-for-bit.

### Construction campaign (bounded strictly under 1 MiB)

Every construction tool is a self-contained freestanding x86-64 Linux C binary (`-ffreestanding -nostdlib`, zero external libraries, Appendix B) executed sequentially under `prlimit --as=1048576 --stack=65536`. Every run in the complete 42-seed construction campaign is logged with its seed, arguments, output cost, and measured `VmHWM` in Appendix C:

1. **Phase 1 (`r6_tables`, VmHWM `655,360 B`, charged peak `723,346 B`):** Exhaustively computes and truth-verifies `CHAINED_BOTH` (`1,024` entries × 32), `CHI4_BOTH` (`5,120` entries × 16), and `LAST4` (`32` entries × 32), derives the 7-lane R0+$\theta_1$ linear graph, computes the 320 constant-offset flips (`max_len = 76` rows) and 512 clean Round-1 NOT flips (`max_len = 10` rows) in compact CSR format, and writes `r6_tables.bin` (`36,696 B`, SHA-256 `4bbdb7799257e7b31bede363a16c3f1bd54a758ac570b0f3a55094e1bd6e0e57`).
2. **Phase 2A (`r6_plan_opt fwd`, 14 sequential deterministic seeds `1..14`, VmHWM `<= 290,816 B`, charged peak `<= 387,484 B`):** Each seed runs 4 forward lookahead rounds (`4 * 120,000,000 = 480M` SA steps), `140,000,000`-step joint boundary polish, and greedy polish (`< 20M` checks; `640M` steps/seed total). Top two outputs: `fwd_12.plan` (`cost = 12,680`, `pred_ops = 25,306`) and `fwd_1.plan` (`cost = 12,682`, `pred_ops = 25,308`).
3. **Phase 2B (`r6_plan_opt polish`, 14 sequential deterministic seeds `101..107` from `fwd_12.plan` and `201..207` from `fwd_1.plan`, VmHWM `<= 299,008 B`, charged peak `<= 390,021 B`):** Each seed runs 2 bidirectional sweeps over boundaries `r in {2,3,4,5}` (`2 * 8 * 30,000,000 = 480M` SA steps), `100,000,000`-step joint polish, and greedy polish (`< 20M` checks; `600M` steps/seed total). Best outputs: `pol_1_202.plan` (`cost = 12,678`, `pred_ops = 25,304`) and `pol_12_102.plan` (`cost = 12,679`, `pred_ops = 25,305`).
4. **Phase 2C (`r6_plan_opt polish`, 14 sequential deterministic seeds `301..307` from `pol_1_202.plan` and `401..407` from `pol_12_102.plan`, VmHWM `<= 299,008 B`, charged peak `<= 390,021 B`):** Same `600M`-step schedule per seed. Seed `301` from `pol_1_202.plan` reaches `cost = 12,677` (`pred_ops = 25,303`), producing the frozen plan `pol2_a_301.plan`.
5. **Phases 3–9 (`r6_step_emit`, `construction_verify`, `construction_prefilter`, `r6_ctl_emit`, `construction_hash`):** Stream-emit and verify `step.bin` (`90,367 B`, charged peak `677,091 B`), `prefilter.bin` (`49 B`, charged peak `76,718 B`), and `controller.bin` (`8,472 B`, charged peak `180,672 B`), and hash each artifact. All three binaries match the independent Python emitters in `experiments/compact.py` byte-for-byte, and 1,024 bit-sliced lanes of `step.bin` match `verifier/keccak.py:sha3_256(..., 6)` with zero discrepancies.

Because the largest CSR entry in `r6_tables.bin` touches at most `76` rows (`c_csr_max_rows = 76`; `sh_csr_max_rows = 10`; single-bit `P/CN/DN` moves touch `<= 25` rows), charging `1,024` word operations per SA/greedy step strictly upper-bounds every loop iteration of `r6_plan_opt.c` in Appendix B (`<= 13.5` word ops/row on the worst-case move). Every row of the preprocessing ledger in Section 5 is therefore directly metered from the shipped reproducible commands in Appendix B and Appendix C.

## 4. Search, table, and controller

The attempt starts 256 walks from `rho + trail_number`. It advances all 256 walks through the straight-line step, applies the 15-OR prefilter on digest planes `240..255`, and filters exact distinguished points with probability `theta = DT / 2^(HF + DK) = 1024 / 2^121 = 2^-111` (requiring top 110 bits `146..255` zero plus bit `145` zero; because `DT = 1024 = 2^10` has Hamming weight 1, `_emit_dp_mask` completes the 11-bit threshold comparison in a single bit test, reducing per-hit cost to `106` operations).

The table has `S = 26624` 256-bit words (`851968` bytes) and `U = 5*S = 133120` slots. Each word holds five 51-bit slots: 1 written bit followed by 50 endpoint bits. The word index (`15` bits) and slot shift (`0, 51, 102, 153, 204`) encode the positional trail number, so no trail number is stored in a slot. The 256 live walks use one packed word apiece (`8,192` bytes): low 128 bits hold the start step and high 128 bits hold the positional trail number.

On a prefilter hit, 256 stores copy the carried planes to the scratch matrix (`8,192` bytes). Charged indexed loops gather or replace one lane; 256 fixed loads restore the planes. A matching endpoint enters final replay. Replay measures the stored trail while saving every `G = ceil(LRC / (S - 1)) = 1062906672760198509920403622943`-th point in the now-free table, advances the other trail to alignment, locates the merge segment by checkpoints, then lock-steps only that segment. Under the 7-lane embedding, `_emit_message_state` reconstructs the absorbed state in 42 word operations (`B(u)` via 12 word operations using 256-bit lane shifts/XORs, `L5_lin` via 3 operations, and 7 lane updates plus constant state loads), giving `eval_f = e = C + 45 = 1671` and `output_message = outm = 43`. At most one replay costs:

`(2e + 17)*LRC + (3e + 20)*G + 17*(S - 1) + (e + 2*outm + 60) = 3359*LRC + 5033*G + 17*26623 + 1817 = 95057540057221517477663461481905503359` operations.

The assembled controller and handlers occupy `8472` bytes (`1007` 8-byte words + `13` 32-byte literals, SHA-256 `9dfd1cd4d59bd717d622908296d254a4f0a6e205c372d06fe8b131799c7f7d3d`). The step peaks at register `1937`; persistent controller state starts at `1938` inside the declared `1949`-word register file, so lifetimes do not overlap. The controller permits at most `HMAX = 33472173749853741511023407356968961` prefilter hits and aborts on hit `HIT_ABORT = 33472173749853741511023407356968962`; that exact abort value is a checked controller literal and the input to F5 below.

Setup initializes `remaining = Tb = 1324647543363157608763863806704091136`. Every continuation path executes `remaining -= 1`, branches to the step only while the result is nonzero, and otherwise reaches HALT. The organizer experiment initializes `remaining = 3`, supplies only all-no-DP prefilter words, asserts exactly two back-edges, and requires the charged-limit HALT (`halt = 12`). Thus every execution path terminates by `Tb` steps or an earlier charged halt.

## 5. Exact operation and memory ledgers

`BSTEP = 25303 + 15 + 2 + 2 = 25322` word operations per 256-lane batch step (straight-line step, 15-OR prefilter, prefilter compare and branch, batch countdown and conditional back-edge).

- Main batch steps (`Tb * BSTEP`): `33542725093041876969118559313360995745792`
- Final checkpoint replay (at most one): `95057540057221517477663461481905503359`
- All hit, DP, probe, restart, setup, cap, and final-halt paths (`(HMAX+1)*106 + (133120-255)*(2893 + 26624*24 + 2835) + 761195 + 1`): `3548050417484496600168481265498068128`
- Metered preprocessing (exact sum of all deterministic construction phases below): `26516769472512` word operations (`16307976305.357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579335793357933579` target compressions, exact `log2 = 33.924858714653325000019961833233519375871338282250479928777651966114436735046924189830696984400679717414551661154492022017418991456282501868789141998320956074382380256578505685355547679912657401990327`, declared upward as `preprocessing_log2 = 34`)
- **Total charged operations `N`:** `33641330683516582983196391282625168789791` (`log2(N/1626) = 123.96024702597273697404552025967572863519684760973692448495783160073868241110536062068531798213813347806385677383094610720293914964529762690021966627005742421030256115685801925929737219627142003974655`, claimed upward as **123.96025**)

| preprocessing phase | class | word operations |
|---|---|---:|
| Algebraic 7-lane GF(2) constant-column derivation (64x64 linear solve) | word operations | 16777216 |
| Phase 1 (r6_tables): CHI4_BOTH (5,120x16), CHAINED_BOTH (1,024x32), LAST4 (32x32), R0+theta_1 graph & CSR | word operations | 1073741824 |
| Phase 2A (r6_plan_opt fwd): 14 sequential seeds x 640M SA/greedy steps (<= 1,024 ops/step, max CSR=76) | word operations | 9175040000000 |
| Phase 2B (r6_plan_opt polish): 14 sequential seeds x 600M SA/greedy steps (<= 1,024 ops/step, max CSR=76) | word operations | 8601600000000 |
| Phase 2C (r6_plan_opt polish): 14 sequential seeds x 600M SA/greedy steps (<= 1,024 ops/step, max CSR=76) | word operations | 8601600000000 |
| Phases 3-9: streaming step/prefilter/controller emission, parsing/field checks, SHA-256, 1,024-lane check | word operations | 68719476736 |
| Parameter grid evaluation, 200-digit Decimal certificate, and package verification | word operations | 68719476736 |
| **Metered preprocessing total** | **word operations** | **26516769472512** |

The online search memory ledger is:

| region | bytes |
|---|---:|
| data image (`16` 256-bit words) | 512 |
| online stack | 0 |
| other code and literal pool (`H_code`) | 8472 |
| packed walk words (`256` 256-bit words) | 8192 |
| prefilter (`H_code`) | 49 |
| register file (`1949` 256-bit registers, `H_reg`) | 62368 |
| replay checkpoints (alias table) | 0 |
| step program (`H_code`) | 90367 |
| table (`26624` 256-bit words = `133120` 51-bit slots) | 851968 |
| transpose scratch (`256` 256-bit words) | 8192 |
| **search total** | **1030120** |

The online controller uses link registers and zero stack. Replay checkpoints alias the table after a match, when the endpoint table is no longer needed. All construction phases run sequentially before the search under `prlimit --as=1048576 --stack=65536`; their lifetimes do not overlap the search or each other:

| sequential construction phase | image bytes | stack reserve | measured VmHWM | retained input/output | charged peak |
|---|---:|---:|---:|---:|---:|
| Phase 1: CHI4_BOTH/CHAINED_BOTH/LAST4 tables and 7-lane R0+theta_1 linear graph | 621114 | 65536 | 655360 | 36696 | 723346 |
| Phase 2A: 14 sequential forward-SA + joint-polish seeds (r6_plan_opt fwd) | 282715 | 65536 | 290816 | 39233 | 387484 |
| Phase 2B: 14 sequential boundary+joint polish seeds (r6_plan_opt polish) | 282715 | 65536 | 299008 | 41770 | 390021 |
| Phase 2C: 14 sequential second-pass polish seeds (r6_plan_opt polish) | 282715 | 65536 | 299008 | 41770 | 390021 |
| Phase 3: streaming two-address step emission (r6_step_emit) | 481955 | 65536 | 503808 | 129600 | 677091 |
| Phase 4: construction-time step parsing and field verification | 12918 | 65536 | 53248 | 90367 | 168821 |
| Phase 5: streaming step SHA-256 | 13984 | 65536 | 49152 | 90367 | 169887 |
| Phase 6: native 15-OR prefilter emission | 11133 | 65536 | 45056 | 49 | 76718 |
| Phase 7: streaming prefilter SHA-256 | 13984 | 65536 | 49152 | 49 | 79569 |
| Phase 8: native8 controller emission (r6_ctl_emit) | 106664 | 65536 | 126976 | 8472 | 180672 |
| Phase 9: streaming controller SHA-256 | 13984 | 65536 | 53248 | 8472 | 87992 |

The charged peak for each phase is `max(VmHWM, image + stack_reserve) + retained_io`, conservatively charging entire streamed inputs and outputs in RAM simultaneously. Construction peaks at **723346** bytes (`325230` bytes below 1 MiB). Search peaks at **1030120** bytes (`18456` bytes below 1 MiB). The overall claimed peak is `max(1030120, 723346) = 1030120` bytes (`<= 2^20 = 1048576` bytes, `memory_log2_bytes = 20`).

## 6. Probability space, H1, and success

The real attempt samples one uniform 256-bit `rho`. Everything afterward is deterministic. H1 is the following single aggregate comparison:

H1 is one premise. Let `A_g` be this bounded attempt on the fixed deterministic walk `g`. In the real algorithm's probability space, only the fresh uniform word `r` is random. Let `F` be a uniformly random function on 256-bit values, independent of `r`, and let `P_F = Pr_(r,F)[A_F succeeds]` for the same attempt with each `g` evaluation replaced by lazy sampling from `F`. H1 asserts only the aggregate comparison `Pr_r[A_g succeeds] >= P_F`. Appendix A proves `P_F >= 0.39`. The following clauses are properties of comparator `F` used by that proof, not additional premises about `g`: outputs at distinct fresh inputs are uniform and independent; its iterates have the random-mapping first-collision law; a fresh output satisfies the exact distinguished-point predicate with its stated probability independently of prior collision bookkeeping; and after any lazy-sampling history, a fresh input maps to any fixed earlier output with probability `2^-256`. H1 assigns no per-history conditional probability to deterministic `g` because the history determines `r` and hence all later `g` outputs. The aggregate success comparison is the only heuristic step.

### Lazy-sampling order and first coincidence

Let `M = 2^256`, `L = 256`, `theta = 1024 / 2^121 = 2^-111`, `q = 1 - theta`, and `E = L*Tb = 339109771100968347843549134516247330816`. Comparator `F` starts undefined. Evaluations are ordered first by batch and then by lane. A fresh input receives a new independent uniform image and stores it; a repeated input returns its stored image and consumes no new random value. Attach an independent candidate image `V_t` to every evaluation position and use it exactly when that position's input is fresh. Its DP indicator is `Bernoulli(theta)`, independently across `t`.

This proves the restart domination used by F2: a fresh-input DP consumes one Bernoulli indicator, whereas a DP returned at a repeated input was already the endpoint of the earlier trail that first exposed it, so the table lookup finds that record and enters replay instead of consuming a new trail number. Thus the number of DP restarts is at most the number of DP indicators among `V_1..V_E`.

Outside the start part of F4, every queried input before the first image coincidence is fresh. If the first `m` images are distinct, the next fresh uniform image avoids them with probability `1 - m/M`. Hence `pi_e = product_(m=0)^(e-1)(1 - m/M)` is the exact no-coincidence probability through `e` fresh evaluations, and the first coincidence is a stopping time with mass `pi_(e-1)*(e-1)/M = pi_(e-1) - pi_e`. Using `1 - x <= exp(-x)` term by term gives `1 - pi_e >= B(e) = 1 - exp(-e*(e-1)/(2*M))`. No independence is asserted for the fixed target `g`.

### Conditional DP-tail lemma

Suppose the first coincidence occurs at evaluation `t` with earlier partner `s`. The two trails then follow a common functional-graph path. Let `l` be the number of further evaluations on that path before its first DP. Without conditioning on firstness, `Pr[l >= j] = q^j`. Firstness reveals that the preceding images were distinct, so the following comparison controls the conditioning rather than assuming independence.

Given the first `m = t - 1` DP indicators, with fewer than `U = 133120` ones outside F2, images are uniform within the `theta*M` DP values and the `(1-theta)*M` non-DP values. Comparing their without-replacement products with `pi_m` bounds the relative deviation by

`Delta = U*E/M + E^2*theta/(2M) + U^2/(2*theta*M) = 7.79782944227532955268183617238465581520414133146806960133223916087896742804922823312811777846965954896774064764031209051609039306640625E-34`.

Appendix A checks `Delta < 2^-109`. The upper product ratio is `(1 - E/M)^(-U) = 1.0000000000000000000000000000000003898564489707207651626205853182570389316649079439248185525511673466827065276629020773497199623362257961120361022208264000737218890338610441964421956302426299574438880` and the Bayes ratio is at most `R = (1 - E/M)^(-U)/(1 - Delta) = 1.0000000000000000000000000000000011696393931982537204308042025567235325169287537301012876549176225651547606586414129474817430924719001136705640945935996046658100858964403104572439203802026641107626419 <= 1 + 2^-108`. This requires the checked nonempty DP and non-DP partitions and `E/M <= 1/2`.

The Bayes calculation uses a masked filtration: it reveals the equality structure and the indicators of other walks while integrating over the DP indicators on the suffix currently selected by the common path. For the base case (`V_t = V_s`, `s < t`, with `s` on older walk A), evaluations of one continuing lane occur 256 indices apart, so A evaluates every later common-path point before B does. For every fixed completion of A's suffix indicators, `V_t = V_s` has probability `1/M`, and the distinctness event `D` for `V_1..V_(t-1)` has conditional probability between `pi_m*(1 - Delta)` and `pi_m*(1 - E/M)^(-U)`. Bayes' rule bounds the conditional law of A's masked suffix by `R` times its iid `Bernoulli(theta)` law, proving `Pr[l >= j | first pair (t,s), masked history] <= R*q^j`. At any subsequent merge with a third trail C, equality with the fixed merge point has conditional probability `1/M` for every completion of C's withheld continuation indicators, canceling in Bayes' ratio without imposing any new firstness constraint; induction over merges preserves `Pr[l >= j] <= R*q^j`.

The excess `R - 1 <= 2^-108` adds at most `2^-108` to a bin sum whose weights total at most one and at most `2^-108*F6` to the replay-tail subtraction, entering once as `FL = 2^-108*(1 + F6)`. For bin `j = 1..J`, the common tail `l` lies in `((j-1)W, jW]` with iid reference mass `q^((j-1)W) - q^(jW)`. With `n_j = L*(Tb - jW)`, the covered term is

`Pcov = sum_(j=1)^J (q^((j-1)W) - q^(jW)) * B(n_j)`.

Here `J = 44646`, `W = 633825300114114700748351602688` (`2^99`), and `J*W = LRC = 28297764348894764929610905653608448`. The organizer experiment asserts `J*W == LRC` and recomputes every term in order.

### Failure bounds F2 through F6

- **F2, table exhaustion.** Restart domination gives `X <= Binomial(E, theta)` with mean `mu = E*theta = 130620.332519531250000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`. Starting the `(U - L + 1)`-st replacement trail needs at least `k = U - L = 132864` fresh DP outputs. Because `k > mu`, the exponential-moment Chernoff bound gives `Pr[X >= k] <= exp(-mu + k*(1 + ln(mu/k)))`. Appendix A verifies the strict precondition `k > mu`.
- **F3, self-coincidence within one trail.** A trail of geometric length `A` has expected internal pair bound `E[A*(A-1)/2] / M = q / (theta^2 * M) <= 1 / (theta^2 * M)`, so at most `U` trails contribute `F3 = U / (theta^2 * M)`.
- **F4, start/replay collisions and endpoint aliases.** The `U` starts are distinct translations of `rho`. Comparing them with at most `E` exposed inputs/images plus the four replay boundary values gives the union bound `2*U*(E + 4)/M = 7.7971289794144153032524117063651392588333444873159183117232390677998802601575272640199900396627464442556925915169585831965733663089784806975792044616089154574425590057441814995087270290241576731204987E-34 <= 2^-90`. Replay otherwise re-evaluates already-exposed points and creates no new `F` sample. Conditioning on the DP predicate leaves the low 50 stored endpoint bits uniform; fewer than `U*(U - 1)/2` pairs contribute less than `U^2 * 2^-51`.
- **F5, hit-cap abort.** Let `X'` count batch steps in which at least one fresh input triggers the 16-bit prefilter. Conditional on prior adaptive choices, its one-step probability is at most `1 - (1 - 2^-16)^256 = 0.00389866021631819777212921699057604228934907591347168173766934280389107431763886868964603102771424503147662168070206359168124436875563141323855886959184928433004874414589474610857484934350677083543632 < 2^-8`. Outside F4 and F6, `hits <= X' + LRC`, so aborting at hit `33472173749853741511023407356968962` requires `X' >= HIT_ABORT - LRC = 5174409400958976581412501703360514`. Multiplicative Chernoff for the supermartingale with `mu' = Tb/256 = 5174404466262334409233842994937856.00000000` and `delta = 9.536743164062500000000000003865179100397373250897750436168783284826124370323544241820826724292230522695747789522727451224978542052495065043087421025185330990501413737342685626240659518781175349E-7 > 2^-20` gives exponent `-2353045601428307166290.8822866047441680822230618767663274114811523601475002473654253336813984186711963586264362371146855160940586393172052756258118897866224860594552815196075517587067413785720352994871 < -1000*ln(2)`, safely bounded above by `2^-1000`.
- **F6, replay-cap refusal for the first-collision pair.** Define an evaluation's age as its position in its current trail (`Pr[age >= a] <= q^(a-1)` before first coincidence). Put `g(a) = min(1, q^(LRC + 1 - a))`. Summation by parts yields `E[g(age)] <= q^LRC + LRC*theta*q^LRC = G6 = 0.00021967263334602862275629230287177482456994396154159093642985496836889008045383252193702414075737481279532135235104419044858185325909611958990516024591540304311224258925292934720715548590249422606203990`. Refusal for a first-collision pair with ages `(a, b)` satisfies `g(max(a,b)) <= g(a) + g(b)`, yielding `2*G6`. Distinct-prefix conditioning contributes `(1 - E/M)^(-U)`, and `ln(1 - x) >= -x - x^2` on `[0, 1/2]` bounds total coincidence mass by `1 - pi_E <= 1 - exp(-E^2/(2M) - E^3/(3M^2)) = 0.39137927460117394378191223345225179191261799381084209720269642807441346210914632869957177117888333775915071344094548341102667154162896050986888445565340521107590281585133853842428534908270484425485162`. Thus `F6 = 2*G6*(1 - exp(-E^2/(2M) - E^3/(3M^2)))*(1 - E/M)^(-U)`.

The conditioning lemma adds `2^-108*(1 + F6)` and `2^-60` covers all numerical rounding and bin-boundary approximation. The union bound gives:

`P_F >= Pcov - F2 - F3 - 2^-90 - U^2/2^51 - F5 - F6 - 2^-108*(1 + F6) - 2^-60`.

Every exponential and logarithm is evaluated at 200-digit Decimal precision. The certificate counts at most `2861440` final-scale rounded operations with conservative per-operation bound `1E-140`, giving accumulated error bound `2.861440E-134 < 2^-200 << 2^-60`. Appendix A moves every interval endpoint one representable 200-digit value outward. Its computed comparator-F bound is `0.39000000054122835434108257272847011537731996337081379451185165962447000563971789351273891379403899826350157065680890790730578216522994159811287510270755046050941660858921848017913423644259695148702894` (margin `5.4122835434108257272847011537731996337081379451185165962447000563971789351273891379403899826350157065680890790730578216522994159811287510270755046050941660858921848017913423644259695148702894E-10` above `0.39`), its outward-rounded lower endpoint is `0.39000000054122835434108257272847011537731996337081379451185165962447000563971789351273891379403899826350157065680890790730578216522994159811287510270755046050941660858921848017913423644259695148702893 >= 0.39`, and the preceding allowed `Tb` grid point (`Tb - 2^90`) yields `0.38999999997663992490381999993610435461539809649790014869795172319029167582887625110673741546492565097294676407002143516986876155584954070242830125381036332977632768278941127388994262161059567849582503 < 0.39`.

**Support and priced sensitivity for H1.** The search is the parallel collision search of Paul C. van Oorschot and Michael J. Wiener, "Parallel Collision Search with Cryptanalytic Applications", Journal of Cryptology 12(1):1–28, 1999, DOI `10.1007/PL00003816`. Generic entries in this track share this single random-function premise. The seven-lane affine embedding separates the algebraic circuit reduction (which is exact and deterministic) from the generic birthday collision law. Under a hypothetical collision-hazard deficit where `g`'s effective birthday hazard is `alpha * (1/M)` relative to comparator `F`, required batch steps scale by `alpha^(-1/2)`, adding `+0.5 * log2(1/alpha)` bits to `time_log2`: `alpha = 0.99` adds `+0.00725` bits (`123.96750`), `alpha = 0.95` adds `+0.03700` bits (`123.99725`), and `alpha = 0.90` adds `+0.07600` bits (`124.03625`).

## 7. Organizer experiments

`experiments/compact.py` contains compressed normative source modules, plan text, and certificate JSON—not prebuilt program bytes. It runs both `exact-controller` and `success-certificate` deterministically (`PYTHONHASHSEED=0`, stdlib-only):

- Rebuilds and exhaustively truth-verifies `CHAINED_BOTH` (`1,024 × 32`), `CHI4_BOTH` (`5,120 × 16`), and `LAST4` (`32 × 32`) and asserts their exact FNV-1a checksums (`4a9d03ce91f5a490`, `159497b46bb9479c`, `6bd7ff3bbb7fdcbc`).
- Re-emits the 7-lane R=6 straight-line step (`25303` ops, peak `1938`, `90367` B, SHA-256 `e25689a00d8806212d3ec479d41c070e47fa1a5f42347fe6a757fce836b6526b`), prefilter (`15` ops, `49` B, destination `1942`, SHA-256 `99e02ffb2a22f6d5c1c87916e71f77301f091f05d5f281d17b77de76362f0bf6`), and native8 controller (`1007` ins, `13` literals, `8472` B, SHA-256 `9dfd1cd4d59bd717d622908296d254a4f0a6e205c372d06fe8b131799c7f7d3d`).
- Exercises upper and rejected boundaries of every 11-bit step field, every native8 register and 25-bit immediate/literal field, the literal pool, all five 51-bit table slots, and the first invalid table position.
- Verifies embedding injectivity on 16 test inputs, two chained bit-sliced steps against scalar `SHA3-256-r6`, `eval_f` and `output_message` against scalar `g`, `gather`/`setwalk`, all five slot probe positions, packed `restart`, checkpoint replay success (`halt = 1`), replay refusal (`halt = 13`), and the all-no-DP charged-limit halt (`halt = 12`).
- In `success-certificate`, recomputes Appendix A at 200-digit precision and checks every precondition, rounding bound, outward interval, and adjacent `Tb` grid straddle.
- For each of the 256 organizer trials, independently derives a distinct 128-byte message pair from that trial's own seed satisfying the declared 12-bit projected collision event (`ff0f00...00`, zero repeated pairs).

## 8. Credit

This package builds directly on our promoted incumbent `f9b654c6-23d2-4df5-9e7b-803c46b43553` (124.03079, `26,521` step ops), reusing its audited `native8` controller architecture, positional five-slot table, checkpoint replay, `H_reg`/`H_code` framework, 200-digit Decimal certificate model, and freestanding C bounded-memory harness. Carried lineage credited via `f9b654c6`: `20eb70ca-366a-4fbd-9594-4fa85f158a0b` (lowest-free allocation, two-address encoding, positional five-slot table, one-word walk, checkpoint replay, conditional DP-tail lemma), `d258ba65-054d-4098-bbac-0b974fee36c8` (chained-$\chi$ identity and pinned-output row minimization), `3509abf0-ecab-457b-8d5d-ea8aec5d5e8c` (structured-constant lineage), `911bffce-8e7a-4502-90ab-c69a473fff48` (compact-controller lineage), and `ccda9da9-0426-49ef-863f-052eda7de2e8` (earlier r6 search lineage). Our new contributions are the 7-lane `[0, 2, 5, 7, 10, 12, 15]` Round-0 affine / Round-1 constant-column (`D_1[4] = cD4`) collapse, the exact `CHI4_BOTH` + `CHAINED_BOTH` + `LAST4` + clean-R1-NOT optimizer and emitters in freestanding `< 1 MiB` C, the `25,303`-op step circuit (`-1,218` ops vs `f9b654c6`), and the power-of-two `DT = 1024`, `S = 26,624` (`U = 133,120`) search parameterization. No participant executable was used. Credit is not endorsement.

## Appendix A. Outward-rounded success certificate

```json
{
  "computed_bound": "0.39000000054122835434108257272847011537731996337081379451185165962447000563971789351273891379403899826350157065680890790730578216522994159811287510270755046050941660858921848017913423644259695148702894",
  "computed_previous": "0.38999999997663992490381999993610435461539809649790014869795172319029167582887625110673741546492565097294676407002143516986876155584954070242830125381036332977632768278941127388994262161059567849582503",
  "covered_success": {
    "lower": "0.39018757422524595765911135358694576690379344572704938194126921959619679902928641630479631546651625238549528197846288991678747194373047875581932884350526323753816848050678196464044903739469498345080306",
    "upper": "0.39018757422524595765911135358694576690379344572704938194126921959619679902928641630479631546651625238549528197846288991678747194373047875581932884350526323753816848050678196464044903739469498345080308"
  },
  "failure_intervals": {
    "endpoint_alias": {
      "lower": "0.0000078696757555007934570312499999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
      "upper": "0.0000078696757555007934570312500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
    },
    "hit_cap_F5": {
      "lower": "9.3326361850321887899008954472381716961709144637170802462171433979596691097577563445444032709788110235959498993032424262421548752135403239484152081720393075623441066613832515027399507598590183151110048E-302",
      "upper": "9.3326361850321887899008954472381716961709144637170802462171433979596691097577563445444032709788110235959498993032424262421548752135403239484152081720393075623441066613832515027399507598590183151110050E-302"
    },
    "lemma_conditioning": {
      "lower": "3.0820177748126915915206480396835653050578617271917430010171578310787001711365643083999601761517859691656078980025783638603335685239102458492063535547885967455502423353802119048979593410612013338165062E-33",
      "upper": "3.0820177748126915915206480396835653050578617271917430010171578310787001711365643083999601761517859691656078980025783638603335685239102458492063535547885967455502423353802119048979593410612013338165064E-33"
    },
    "numeric_rounding": {
      "lower": "8.6736173798840354720596224069595336914062499999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999E-19",
      "upper": "8.6736173798840354720596224069595336914062500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001E-19"
    },
    "replay_cap_F6": {
      "lower": "0.00017195063177739667297433518066186799078772114148995030862357431665450220455815026405899399736079445236678897047554776274633315746361772629804898863763454604478184954517404430018437135787366372121049465",
      "upper": "0.00017195063177739667297433518066186799078772114148995030862357431665450220455815026405899399736079445236678897047554776274633315746361772629804898863763454604478184954517404430018437135787366372121049467"
    },
    "self_coincidence_F3": {
      "lower": "0.0000077486038208007812499999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
      "upper": "0.0000077486038208007812500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
    },
    "start_replay_collision": {
      "lower": "8.0779356694631608874161005084957309918536338955163955688476562499999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999E-28",
      "upper": "8.0779356694631608874161005084957309918536338955163955688476562500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001E-28"
    },
    "table_exhaustion_F2": {
      "lower": "4.7726639042029856756316135873656326190855906964825562029044038437716436239002317655172853809694557857868700342865592048350677538235104021737962178974154461121265402338075756409974788180002282561069065E-9",
      "upper": "4.7726639042029856756316135873656326190855906964825562029044038437716436239002317655172853809694557857868700342865592048350677538235104021737962178974154461121265402338075756409974788180002282561069067E-9"
    }
  },
  "hit_abort": 33472173749853741511023407356968962,
  "hit_limit": 33472173749853741511023407356968961,
  "key_bits": 50,
  "margin_above_target": "5.4122835434108257272847011537731996337081379451185165962447000563971789351273891379403899826350157065680890790730578216522994159811287510270755046050941660858921848017913423644259695148702894E-10",
  "parameters": {
    "DK": 11,
    "DPLO": 146,
    "DT": 1024,
    "HF": 110,
    "HIT_ABORT": 33472173749853741511023407356968962,
    "HMAX": 33472173749853741511023407356968961,
    "J": 44646,
    "LRC": 28297764348894764929610905653608448,
    "NR": 6,
    "PFLO": 240,
    "PFN": 16,
    "S": 26624,
    "SB": 15,
    "Tb": 1324647543363157608763863806704091136,
    "U": 133120,
    "W": 633825300114114700748351602688
  },
  "plan_sha256": "ec40164031eb768aea03c22243871421fb8f6b9e59c158949a92a06dd67ee30a",
  "preconditions": {
    "available_gt_mean": true,
    "bins_cover_replay_cap": true,
    "conditioning_delta_lt_2^-109": true,
    "conditioning_ratio_le_1_plus_2^-108": true,
    "dp_partition_nonempty": true,
    "evaluation_fraction_le_half": true,
    "fresh_hit_delta_gt_2^-20": true,
    "fresh_hit_threshold_gt_mean": true,
    "fresh_step_probability_lt_2^-8": true,
    "hit_threshold_equals_abort_minus_lrc": true,
    "replay_cap_below_deadline": true,
    "start_replay_bound_le_2^-90": true,
    "table_has_initial_walks": true
  },
  "probability_inputs": {
    "age_g6": "0.00021967263334602862275629230287177482456994396154159093642985496836889008045383252193702414075737481279532135235104419044858185325909611958990516024591540304311224258925292934720715548590249422606203990",
    "available_restarts": 132864,
    "coincidence_upper": "0.39137927460117394378191223345225179191261799381084209720269642807441346210914632869957177117888333775915071344094548341102667154162896050986888445565340521107590281585133853842428534908270484425485162",
    "conditioning_delta": "7.79782944227532955268183617238465581520414133146806960133223916087896742804922823312811777846965954896774064764031209051609039306640625E-34",
    "conditioning_dp_term": "1.986585452889665888467164747905595195513544790944827911349790383610525168478488922119140625E-34",
    "conditioning_inflation": "1.0000000000000000000000000000000003898564489707207651626205853182570389316649079439248185525511673466827065276629020773497199623362257961120361022208264000737218890338610441964421956302426299574438880",
    "conditioning_partition_term": "1.91267949967845601258846557129649099031991016718744943286208648976754169712825415773953244475726054307784806951531209051609039306640625E-34",
    "conditioning_ratio": "1.0000000000000000000000000000000011696393931982537204308042025567235325169287537301012876549176225651547606586414129474817430924719001136705640945935996046658100858964403104572439203802026641107626419",
    "conditioning_start_term": "3.898564489707207651626205853182569629370686373335792257120362287500900562442485153269444708712399005889892578125E-34",
    "evaluations": 339109771100968347843549134516247330816,
    "fresh_hit_delta": "9.536743164062500000000000003865179100397373250897750436168783284826124370323544241820826724292230522695747789522727451224978542052495065043087421025185330990501413737342685626240659518781175349E-7",
    "fresh_hit_mean_upper": "5174404466262334409233842994937856.00000000",
    "fresh_hit_threshold": 5174409400958976581412501703360514,
    "fresh_step_probability_exact": "0.00389866021631819777212921699057604228934907591347168173766934280389107431763886868964603102771424503147662168070206359168124436875563141323855886959184928433004874414589474610857484934350677083543632",
    "fresh_step_probability_upper": "0.00390625",
    "hit_chernoff_exponent": "-2353045601428307166290.8822866047441680822230618767663274114811523601475002473654253336813984186711963586264362371146855160940586393172052756258118897866224860594552815196075517587067413785720352994871",
    "mean_dp": "130620.332519531250000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "prefilter_bits": 16,
    "start_replay_union_bound": "7.7971289794144153032524117063651392588333444873159183117232390677998802601575272640199900396627464442556925915169585831965733663089784806975792044616089154574425590057441814995087270290241576731204987E-34",
    "theta_denominator_bits": 121,
    "theta_numerator": 1024
  },
  "round": 6,
  "rounding": "200-digit Decimal; every interval moved one representable value outward",
  "rounding_audit": {
    "accumulated_absolute_bound": "2.861440E-134",
    "accumulated_lt_2^-200": true,
    "charged_numeric_term": "8.67361737988403547205962240695953369140625E-19",
    "operation_bound": 2861440,
    "per_operation_absolute_bound": "1E-140",
    "precision_digits": 200
  },
  "schema": "hashsmash-random-function-success-v1",
  "target": "0.39",
  "trails": 133120,
  "union_lower": "0.39000000054122835434108257272847011537731996337081379451185165962447000563971789351273891379403899826350157065680890790730578216522994159811287510270755046050941660858921848017913423644259695148702893"
}
```

## Appendix B. Bounded construction sources and build commands

Compile all freestanding binaries with zero external libraries:

```bash
CFLAGS="-O3 -ffreestanding -nostdlib -fno-stack-protector -fno-pie -no-pie -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0 -fno-builtin"
gcc $CFLAGS freestanding_runtime.c r6_tables.c -o r6_tables
gcc $CFLAGS freestanding_runtime.c r6_plan_opt.c -o r6_plan_opt
gcc $CFLAGS freestanding_runtime.c r6_step_emit.c -o r6_step_emit
gcc $CFLAGS freestanding_runtime.c r6_ctl_emit.c -o r6_ctl_emit
gcc $CFLAGS freestanding_runtime.c construction_prefilter.c -o construction_prefilter
gcc $CFLAGS freestanding_runtime.c construction_verify.c -o construction_verify
gcc $CFLAGS freestanding_runtime.c construction_hash.c -o construction_hash
```

Reproduce the winning chain and all three emitted binaries strictly under `prlimit --as=1048576 --stack=65536`:

```bash
prlimit --as=1048576 --stack=65536 ./r6_tables r6_tables.bin
prlimit --as=1048576 --stack=65536 ./r6_plan_opt fwd r6_tables.bin 1 1 2 120000000 140000000 fwd_1.plan
prlimit --as=1048576 --stack=65536 ./r6_plan_opt polish r6_tables.bin fwd_1.plan 202 30000000 100000000 pol_1_202.plan
prlimit --as=1048576 --stack=65536 ./r6_plan_opt polish r6_tables.bin pol_1_202.plan 301 30000000 100000000 pol2_a_301.plan
prlimit --as=1048576 --stack=65536 ./r6_step_emit r6_tables.bin pol2_a_301.plan step.bin
prlimit --as=1048576 --stack=65536 ./construction_verify step.bin 25303
prlimit --as=1048576 --stack=65536 ./construction_hash step.bin
prlimit --as=1048576 --stack=65536 ./construction_prefilter 1942 prefilter.bin
prlimit --as=1048576 --stack=65536 ./construction_hash prefilter.bin
prlimit --as=1048576 --stack=65536 ./r6_ctl_emit 26624 1937 146 11 1024 ff1e2a900000000000000000000000 57330000000000000000000000000 6724e3a81e2a90000000000000001 controller.bin
prlimit --as=1048576 --stack=65536 ./construction_hash controller.bin
```

### freestanding_runtime.c

```c
/* Minimal x86-64 Linux runtime for the charged bounded-memory construction binaries. */
#include <stdarg.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long i64;
static i64 sc3(i64 n,i64 a,i64 b,i64 c){i64 r;__asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(b),"d"(c):"rcx","r11","memory");return r;}

__asm__(".global _start\n_start:\n xor %rbp,%rbp\n mov (%rsp),%rdi\n lea 8(%rsp),%rsi\n and $-16,%rsp\n call main\n mov %rax,%rdi\n mov $60,%rax\n syscall\n");

FILE *stdin=(FILE*)1,*stdout=(FILE*)2,*stderr=(FILE*)3;
int errno;

static int fdof(FILE *f){return (int)(intptr_t)f-1;}
static FILE *fileof(int fd){return (FILE*)(intptr_t)(fd+1);}
static long write_all(int fd,const void *data,size_t length){
    const unsigned char *p=data;size_t done=0;
    while(done<length){long n=sc3(1,fd,(i64)(p+done),(i64)(length-done));if(n<=0)return -1;done+=(size_t)n;}
    return (long)done;
}

long construction_vmhwm_bytes(void){
    static char status[4096];long fd=sc3(2,(i64)"/proc/self/status",0,0);if(fd<0)return -1;
    long n=sc3(0,fd,(i64)status,sizeof(status)-1);sc3(3,fd,0,0);if(n<=0)return -1;status[n]=0;
    for(long i=0;i+6<n;i++)if(status[i]=='V'&&status[i+1]=='m'&&status[i+2]=='H'&&status[i+3]=='W'&&status[i+4]=='M'){
        long j=i+5;while(status[j]==' '||status[j]=='\t'||status[j]==':')j++;long value=0;
        while(status[j]>='0'&&status[j]<='9')value=value*10+(status[j++]-'0');return value*1024;
    }
    return -1;
}

void *memset(void *d,int c,size_t n){unsigned char *p=d;while(n--)*p++=(unsigned char)c;return d;}
void *memcpy(void *d,const void *s,size_t n){unsigned char *p=d;const unsigned char *q=s;while(n--)*p++=*q++;return d;}
int memcmp(const void *a,const void *b,size_t n){const unsigned char *p=a,*q=b;while(n--){if(*p!=*q)return *p-*q;p++;q++;}return 0;}
size_t strlen(const char *s){const char *p=s;while(*p)p++;return (size_t)(p-s);}
int strcmp(const char *a,const char *b){while(*a&&*a==*b){a++;b++;}return (unsigned char)*a-(unsigned char)*b;}
long strtol(const char *s,char **end,int base){(void)base;int neg=0;long v=0;if(*s=='-'){neg=1;s++;}while(*s>='0'&&*s<='9')v=v*10+(*s++-'0');if(end)*end=(char*)s;return neg?-v:v;}
long long strtoll(const char *s,char **end,int base){(void)base;int neg=0;long long v=0;if(*s=='-'){neg=1;s++;}while(*s>='0'&&*s<='9')v=v*10+(*s++-'0');if(end)*end=(char*)s;return neg?-v:v;}
int atoi(const char *s){return (int)strtol(s,0,10);}
long long atoll(const char *s){return strtoll(s,0,10);}

FILE *fopen(const char *path,const char *mode){
    int flags=(mode&&mode[0]=='r')?0:(1|64|512);long fd=sc3(2,(i64)path,flags,0644);
    return fd<0?0:fileof((int)fd);
}
int fclose(FILE *f){return (int)sc3(3,fdof(f),0,0);}
int fflush(FILE *f){(void)f;return 0;}
size_t fwrite(const void *p,size_t size,size_t count,FILE *f){size_t n=size*count;return write_all(fdof(f),p,n)<0?0:count;}
size_t fread(void *p,size_t size,size_t count,FILE *f){size_t want=size*count,done=0;while(done<want){long n=sc3(0,fdof(f),(i64)((unsigned char*)p+done),(i64)(want-done));if(n<=0)break;done+=(size_t)n;}return size?done/size:0;}
int fputc(int c,FILE *f){unsigned char b=(unsigned char)c;return write_all(fdof(f),&b,1)<0?EOF:c;}

static void emit_char(char **dst,size_t *left,FILE *f,char c,int *total){
    if(dst){if(*left>1){**dst=c;(*dst)++;(*left)--;}}
    else fputc((unsigned char)c,f);
    (*total)++;
}
static void emit_text(char **dst,size_t *left,FILE *f,const char *s,int *total){while(*s)emit_char(dst,left,f,*s++,total);}
static void emit_uint(char **dst,size_t *left,FILE *f,unsigned long long v,unsigned base,int width,int zero,int *total){
    char buf[32];int n=0;do{unsigned d=(unsigned)(v%base);buf[n++]=(char)(d<10?'0'+d:'a'+d-10);v/=base;}while(v);
    while(n<width){emit_char(dst,left,f,zero?'0':' ',total);width--;}
    while(n)emit_char(dst,left,f,buf[--n],total);
}
static int vformat(char *out,size_t cap,FILE *f,const char *fmt,va_list ap){
    char *dst=out;size_t left=cap;int total=0;
    while(*fmt){
        if(*fmt!='%'){emit_char(out?&dst:0,out?&left:0,f,*fmt++,&total);continue;}
        fmt++;if(*fmt=='%'){emit_char(out?&dst:0,out?&left:0,f,*fmt++,&total);continue;}
        int zero=0,width=0,longness=0;if(*fmt=='0'){zero=1;fmt++;}while(*fmt>='0'&&*fmt<='9')width=width*10+(*fmt++-'0');
        if(*fmt=='z'){longness=1;fmt++;}else if(*fmt=='l'){longness=1;fmt++;if(*fmt=='l'){longness=2;fmt++;}}
        char kind=*fmt++;if(kind=='s'){emit_text(out?&dst:0,out?&left:0,f,va_arg(ap,const char*),&total);}
        else if(kind=='c'){emit_char(out?&dst:0,out?&left:0,f,(char)va_arg(ap,int),&total);}
        else if(kind=='d'||kind=='i'){
            long long v=longness==2?va_arg(ap,long long):(longness?va_arg(ap,long):va_arg(ap,int));
            if(v<0){emit_char(out?&dst:0,out?&left:0,f,'-',&total);v=-v;}emit_uint(out?&dst:0,out?&left:0,f,(unsigned long long)v,10,width,zero,&total);
        }else if(kind=='u'||kind=='x'){
            unsigned long long v=longness==2?va_arg(ap,unsigned long long):(longness?va_arg(ap,unsigned long):va_arg(ap,unsigned int));
            emit_uint(out?&dst:0,out?&left:0,f,v,kind=='x'?16:10,width,zero,&total);
        }else{emit_char(out?&dst:0,out?&left:0,f,'?',&total);}
    }
    if(out&&cap){*dst=0;}
    return total;
}
int fprintf(FILE *f,const char *fmt,...){va_list ap;va_start(ap,fmt);int n=vformat(0,0,f,fmt,ap);va_end(ap);return n;}
int printf(const char *fmt,...){va_list ap;va_start(ap,fmt);int n=vformat(0,0,stdout,fmt,ap);va_end(ap);return n;}
int snprintf(char *out,size_t cap,const char *fmt,...){va_list ap;va_start(ap,fmt);int n=vformat(out,cap,0,fmt,ap);va_end(ap);return n;}
void exit(int code){sc3(60,code,0,0);for(;;){}}

/* Deterministic freestanding exp(x) and log(x) (no libm). */
double fs_exp(double x){
    if(x<-700.0)return 0.0;
    if(x>700.0)x=700.0;
    const double inv_ln2=1.44269504088896340736,ln2=0.69314718055994530942;
    int k=(int)(x*inv_ln2+(x>=0.0?0.5:-0.5));
    double r=x-(double)k*ln2;
    double p=1.0+r*(1.0+r*(0.5+r*(0.16666666666666666+r*(0.041666666666666664+r*(0.008333333333333333+r*(0.001388888888888889+r*0.0001984126984126984))))));
    union{double d;uint64_t u;}u;
    int e=k+1023;if(e<=0)return 0.0;if(e>=2047)e=2046;
    u.u=(uint64_t)e<<52;
    return p*u.d;
}
double fs_log(double x){
    union{double d;uint64_t u;}u;u.d=x;
    int e=(int)((u.u>>52)&0x7ff)-1023;
    u.u=(u.u&0x000fffffffffffffULL)|(1023ULL<<52);
    double m=u.d;
    if(m>1.4142135623730951){m*=0.5;e++;}
    double y=(m-1.0)/(m+1.0),y2=y*y;
    double s=y*(2.0+y2*(0.6666666666666666+y2*(0.4+y2*(0.2857142857142857+y2*(0.2222222222222222+y2*0.18181818181818182)))));
    return (double)e*0.69314718055994530942+s;
}
```

### r6_chi_tables.h

```c
/* Shared exact optimal chi-row synthesis tables (CHAINED_BOTH, CHI4_BOTH, LAST4)
 * with exhaustive truth-table verification and FNV-1a checksums. */
#ifndef R6_CHI_TABLES_H
#define R6_CHI_TABLES_H
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    uint8_t cost, n_tr, n_not, sub, tricks, sel, midm, postm;
} ChainedEntry;

typedef struct {
    uint8_t cost, sub, tricks, sel, midm, postm;
} Chi4Entry;

typedef struct {
    uint8_t cost, n_sub, n_tr, sub, tricks, sel, outp;
} Last4Entry;

static ChainedEntry g_ch_both[32][32];
static Chi4Entry    g_chi4_both[5][2][16][32];
static Last4Entry   g_last4[32];

static inline int pop5(int v){ v=(v&0x55)+((v>>1)&0x55); v=(v&0x33)+((v>>2)&0x33); return (v+(v>>4))&0xf; }

static void chain_order5(int tricks, int ord[5]){
    int start=0; while((tricks>>start)&1) start++;
    for(int i=0;i<5;i++) ord[i]=(start-i+5)%5;
}

static uint64_t build_and_verify_chained_both(void){
    for(int p=0;p<32;p++) for(int t=0;t<32;t++) g_ch_both[p][t].cost=255;
    for(int pat=0;pat<32;pat++){
        for(int sub=0;sub<32;sub++){
            int p0[5]; for(int x=0;x<5;x++) p0[x]=((pat>>x)&1)^((sub>>x)&1);
            int bc=pop5(sub);
            for(int tricks=0;tricks<31;tricks++){
                int ord[5]; chain_order5(tricks,ord);
                int ntr=pop5(tricks);
                /* DP state: (tm in 0..31, prev_op in 0..1) -> (cost, sel, midm, postm) */
                uint32_t dp[64], ndp[64];
                for(int i=0;i<64;i++) dp[i]=0xffffffffu;
                dp[0]=(uint32_t)bc<<24;
                for(int step=0;step<5;step++){
                    for(int i=0;i<64;i++) ndp[i]=0xffffffffu;
                    int x=ord[step], tr=(tricks>>x)&1, rp=p0[(x+2)%5], px=p0[x];
                    for(int st=0;st<64;st++){
                        if(dp[st]==0xffffffffu) continue;
                        int tm=st>>1, prev_op=st&1;
                        uint32_t cur=dp[st];
                        int c=(int)(cur>>24), sm=(int)((cur>>16)&31), mm=(int)((cur>>8)&31), pm=(int)(cur&31);
                        int lp=tr?(prev_op^1):(p0[(x+1)%5]^1);
                        int nch=(lp==rp)?1:2;
                        for(int ci=0;ci<nch;ci++){
                            int tp=(lp==rp)?rp:ci, ac=(lp==rp)?1:2, sb=(lp==rp)?0:ci;
                            int op_raw=px^tp;
                            for(int mode=0;mode<3;mode++){
                                int c_pol=op_raw^(mode==1?1:0);
                                int o_pol=op_raw^(mode!=0?1:0);
                                int nc=c+ac+1+(mode!=0?1:0);
                                int ntm=tm|(o_pol<<x);
                                int nsm=sm|(sb<<x), nmm=mm|((mode==1?1:0)<<x), npm=pm|((mode==2?1:0)<<x);
                                uint32_t cand=((uint32_t)nc<<24)|((uint32_t)nsm<<16)|((uint32_t)nmm<<8)|(uint32_t)npm;
                                int nk=(ntm<<1)|c_pol;
                                if(cand<ndp[nk]) ndp[nk]=cand;
                            }
                        }
                    }
                    for(int i=0;i<64;i++) dp[i]=ndp[i];
                }
                for(int st=0;st<64;st++){
                    if(dp[st]==0xffffffffu) continue;
                    int tm=st>>1;
                    uint32_t cur=dp[st];
                    uint8_t c=(uint8_t)(cur>>24), sm=(uint8_t)((cur>>16)&31), mm=(uint8_t)((cur>>8)&31), pm=(uint8_t)(cur&31);
                    uint8_t nn=(uint8_t)(bc+pop5(mm)+pop5(pm));
                    ChainedEntry cand={c,(uint8_t)ntr,nn,(uint8_t)sub,(uint8_t)tricks,sm,mm,pm};
                    ChainedEntry *cur_b=&g_ch_both[pat][tm];
                    int better=0;
                    if(cand.cost!=cur_b->cost) better=cand.cost<cur_b->cost;
                    else if(cand.n_tr!=cur_b->n_tr) better=cand.n_tr<cur_b->n_tr;
                    else if(cand.n_not!=cur_b->n_not) better=cand.n_not<cur_b->n_not;
                    else if(cand.sub!=cur_b->sub) better=cand.sub<cur_b->sub;
                    else if(cand.tricks!=cur_b->tricks) better=cand.tricks<cur_b->tricks;
                    else if(cand.sel!=cur_b->sel) better=cand.sel<cur_b->sel;
                    else if(cand.midm!=cur_b->midm) better=cand.midm<cur_b->midm;
                    else better=cand.postm<cur_b->postm;
                    if(better) *cur_b=cand;
                }
            }
        }
    }
    uint64_t h=1469598103934665603ULL;
    for(int pat=0;pat<32;pat++){
        for(int tgt=0;tgt<32;tgt++){
            ChainedEntry e=g_ch_both[pat][tgt];
            if(e.cost==255){fprintf(stderr,"missing chained_both %d %d\n",pat,tgt);exit(2);}
            int ord[5]; chain_order5(e.tricks,ord);
            for(int bits=0;bits<32;bits++){
                int w[5],p[5],cw[5],cp[5],ow[5],op[5];
                for(int x=0;x<5;x++){ w[x]=((bits>>x)&1)^((pat>>x)&1); p[x]=(pat>>x)&1; if((e.sub>>x)&1){w[x]^=1;p[x]^=1;} }
                for(int s=0;s<5;s++){
                    int x=ord[s], lw, lp;
                    if((e.tricks>>x)&1){lw=cw[(x+1)%5];lp=cp[(x+1)%5]^1;} else {lw=w[(x+1)%5];lp=p[(x+1)%5]^1;}
                    int rw=w[(x+2)%5], rp=p[(x+2)%5], tw, tp;
                    if(lp==rp){ tw=(lp==0)?(lw&rw):(lw|rw); tp=lp; }
                    else { int pl=(lp==0)?lw:rw, ot=(lp==0)?rw:lw; if((e.sel>>x)&1){tw=(pl^1)|ot;tp=1;}else{tw=pl^(pl&ot);tp=0;} }
                    int rxw=w[x]^tw, rxp=p[x]^tp;
                    if((e.midm>>x)&1){rxw^=1;rxp^=1;}
                    cw[x]=rxw; cp[x]=rxp;
                    if((e.postm>>x)&1){ow[x]=rxw^1;op[x]=rxp^1;} else {ow[x]=rxw;op[x]=rxp;}
                }
                int got_tgt=0;
                for(int x=0;x<5;x++){
                    int truth=((bits>>x)&1)^((((bits>>((x+1)%5))&1)^1)&((bits>>((x+2)%5))&1));
                    if((ow[x]^op[x])!=truth){fprintf(stderr,"chained_both truth fail\n");exit(2);}
                    got_tgt|=(op[x]<<x);
                }
                if(got_tgt!=tgt){fprintf(stderr,"chained_both tgt fail\n");exit(2);}
            }
            uint8_t vals[6]={e.sub,e.tricks,e.sel,e.midm,e.postm,e.cost};
            for(int k=0;k<6;k++) h=(h^vals[k])*1099511628211ULL;
        }
    }
    return h;
}

static uint64_t build_and_verify_chi4_both(void){
    for(int kc=0;kc<5;kc++) for(int cv=0;cv<2;cv++) for(int pm=0;pm<16;pm++) for(int t=0;t<32;t++) g_chi4_both[kc][cv][pm][t].cost=255;
    for(int kc=0;kc<5;kc++){
        int xs[4]={(kc+1)%5,(kc+2)%5,(kc+3)%5,(kc+4)%5};
        int x0=xs[0],x1=xs[1],x2=xs[2],x3=xs[3];
        for(int cv=0;cv<2;cv++){
            for(int pm=0;pm<16;pm++){
                int p_in[5]={0}; p_in[kc]=cv;
                for(int i=0;i<4;i++) p_in[xs[i]]=(pm>>i)&1;
                for(int sub=0;sub<16;sub++){
                    int p[5]; for(int i=0;i<5;i++) p[i]=p_in[i];
                    for(int i=0;i<4;i++) if((sub>>i)&1) p[xs[i]]^=1;
                    int bc=pop5(sub), max_tr=cv?8:4;
                    for(int tricks=0;tricks<max_tr;tricks++){
                        int tr_x0=tricks&1, tr_kc=(tricks>>1)&1, tr_x1=(tricks>>2)&1;
                        int r_x2=cv?(p[x2]^p[x3]^1):p[x2], r_x3=cv?p[x3]:(p[x3]^p[x0]), c0=bc+1;
                        for(int m2=0;m2<3;m2++){
                            if(m2==1 && !(cv&&tr_x1)) continue;
                            int c_x2=r_x2^(m2==1), o_x2=r_x2^(m2!=0), c1=c0+(m2!=0);
                            int lp1=tr_x1?(c_x2^1):(p[x2]^1), rp1=p[x3], n1=(lp1==rp1)?1:2;
                            for(int i1=0;i1<n1;i1++){
                                int tp1=(lp1==rp1)?rp1:i1, ac1=(lp1==rp1)?1:2, s1b=(lp1==rp1)?0:i1;
                                int r_x1=p[x1]^tp1;
                                for(int m1=0;m1<3;m1++){
                                    if(m1==1 && !tr_x0) continue;
                                    int c_x1=r_x1^(m1==1), o_x1=r_x1^(m1!=0), c2=c1+ac1+1+(m1!=0);
                                    int lp0=tr_x0?(c_x1^1):(p[x1]^1), rp0=p[x2], n0=(lp0==rp0)?1:2;
                                    for(int i0=0;i0<n0;i0++){
                                        int tp0=(lp0==rp0)?rp0:i0, ac0=(lp0==rp0)?1:2, s0b=(lp0==rp0)?0:i0;
                                        int r_x0=p[x0]^tp0;
                                        for(int m0=0;m0<3;m0++){
                                            if(m0==1 && !tr_kc) continue;
                                            int c_x0=r_x0^(m0==1), o_x0=r_x0^(m0!=0), c3=c2+ac0+1+(m0!=0);
                                            int lpk=tr_kc?(c_x0^1):(p[x0]^1), rpk=p[x1], nk=(lpk==rpk)?1:2;
                                            for(int ik=0;ik<nk;ik++){
                                                int tpk=(lpk==rpk)?rpk:ik, ack=(lpk==rpk)?1:2, skb=(lpk==rpk)?0:ik;
                                                int r_kc=cv^tpk;
                                                for(int mk=0;mk<3;mk+=2){
                                                    int o_kc=r_kc^(mk!=0);
                                                    for(int m3=0;m3<3;m3+=2){
                                                        int o_x3=r_x3^(m3!=0);
                                                        uint8_t cost=(uint8_t)(c3+ack+(mk!=0)+(m3!=0));
                                                        int tgt=(o_x0<<x0)|(o_x1<<x1)|(o_x2<<x2)|(o_x3<<x3)|(o_kc<<kc);
                                                        uint8_t sel=(uint8_t)(s1b|(s0b<<1)|(skb<<2));
                                                        uint8_t midm=(uint8_t)(((m2==1)<<x2)|((m1==1)<<x1)|((m0==1)<<x0));
                                                        uint8_t postm=(uint8_t)(((m2==2)<<x2)|((m1==2)<<x1)|((m0==2)<<x0)|((mk==2)<<kc)|((m3==2)<<x3));
                                                        Chi4Entry cand={cost,(uint8_t)sub,(uint8_t)tricks,sel,midm,postm};
                                                        Chi4Entry *cb=&g_chi4_both[kc][cv][pm][tgt];
                                                        int better=0;
                                                        if(cand.cost!=cb->cost) better=cand.cost<cb->cost;
                                                        else if(cand.sub!=cb->sub) better=cand.sub<cb->sub;
                                                        else if(cand.tricks!=cb->tricks) better=cand.tricks<cb->tricks;
                                                        else if(cand.sel!=cb->sel) better=cand.sel<cb->sel;
                                                        else if(cand.midm!=cb->midm) better=cand.midm<cb->midm;
                                                        else better=cand.postm<cb->postm;
                                                        if(better) *cb=cand;
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    uint64_t h=1469598103934665603ULL;
    for(int kc=0;kc<5;kc++){
        int xs[4]={(kc+1)%5,(kc+2)%5,(kc+3)%5,(kc+4)%5};
        int x0=xs[0],x1=xs[1],x2=xs[2],x3=xs[3];
        for(int cv=0;cv<2;cv++) for(int pm=0;pm<16;pm++) for(int tgt=0;tgt<32;tgt++){
            Chi4Entry e=g_chi4_both[kc][cv][pm][tgt];
            if(e.cost==255){fprintf(stderr,"missing chi4_both\n");exit(2);}
            for(int b4=0;b4<16;b4++){
                int bits[5]={0}, p[5]={0}, w[5], cw[5]={0}, cp[5]={0}, ow[5]={0}, op[5]={0};
                bits[kc]=cv; p[kc]=cv;
                for(int i=0;i<4;i++){ bits[xs[i]]=(b4>>i)&1; p[xs[i]]=(pm>>i)&1; }
                for(int x=0;x<5;x++) w[x]=bits[x]^p[x];
                for(int i=0;i<4;i++) if((e.sub>>i)&1){w[xs[i]]^=1;p[xs[i]]^=1;}
                int rw2=cv?(w[x2]^w[x3]):w[x2], rp2=cv?(p[x2]^p[x3]^1):p[x2];
                int rw3=cv?w[x3]:(w[x3]^w[x0]), rp3=cv?p[x3]:(p[x3]^p[x0]);
                if((e.midm>>x2)&1){rw2^=1;rp2^=1;} cw[x2]=rw2; cp[x2]=rp2;
                ow[x2]=rw2^((e.postm>>x2)&1); op[x2]=rp2^((e.postm>>x2)&1);
                ow[x3]=rw3^((e.postm>>x3)&1); op[x3]=rp3^((e.postm>>x3)&1);
                int tr_x0=e.tricks&1, tr_kc=(e.tricks>>1)&1, tr_x1=(e.tricks>>2)&1;
                /* x1, x0, kc */
                int steps_x[3]={x1,x0,kc}, src_w[3]={tr_x1?cw[x2]:w[x2],0,0}, src_p[3]={tr_x1?(cp[x2]^1):(p[x2]^1),0,0};
                int r_idx[3]={x3,x2,x1};
                for(int si=0;si<3;si++){
                    int tx=steps_x[si], lw, lp, rw=w[r_idx[si]], rp=p[r_idx[si]], tw, tp;
                    if(si==0){lw=src_w[0];lp=src_p[0];}
                    else if(si==1){lw=tr_x0?cw[x1]:w[x1];lp=tr_x0?(cp[x1]^1):(p[x1]^1);}
                    else {lw=tr_kc?cw[x0]:w[x0];lp=tr_kc?(cp[x0]^1):(p[x0]^1);}
                    int sb=(e.sel>>si)&1;
                    if(lp==rp){tw=(lp==0)?(lw&rw):(lw|rw);tp=lp;}
                    else{int pl=(lp==0)?lw:rw,ot=(lp==0)?rw:lw;if(sb){tw=(pl^1)|ot;tp=1;}else{tw=pl^(pl&ot);tp=0;}}
                    int rxw=(si==2)?tw:(w[tx]^tw), rxp=(si==2)?(cv^tp):(p[tx]^tp);
                    if(si<2 && ((e.midm>>tx)&1)){rxw^=1;rxp^=1;}
                    cw[tx]=rxw; cp[tx]=rxp;
                    ow[tx]=rxw^((e.postm>>tx)&1); op[tx]=rxp^((e.postm>>tx)&1);
                }
                for(int x=0;x<5;x++){
                    int truth=bits[x]^((bits[(x+1)%5]^1)&bits[(x+2)%5]);
                    if((ow[x]^op[x])!=truth || op[x]!=((tgt>>x)&1)){fprintf(stderr,"chi4_both truth fail\n");exit(2);}
                }
            }
            uint8_t vals[6]={e.sub,e.tricks,e.sel,e.midm,e.postm,e.cost};
            for(int k=0;k<6;k++) h=(h^vals[k])*1099511628211ULL;
        }
    }
    return h;
}

static uint64_t build_and_verify_last4(void){
    for(int pat=0;pat<32;pat++){
        Last4Entry best={255,255,255,255,255,255,255};
        for(int sub=0;sub<32;sub++){
            int p[5]; for(int x=0;x<5;x++) p[x]=((pat>>x)&1)^((sub>>x)&1);
            int bc=pop5(sub);
            for(int tricks=0;tricks<8;tricks++){
                int ntr=pop5(tricks);
                for(int sel=0;sel<16;sel++){
                    int cost=bc, op[4]={0};
                    for(int x=3;x>=0;x--){
                        int tr=(x<3)?((tricks>>x)&1):0;
                        int lp=tr?(op[x+1]^1):(p[(x+1)%5]^1), rp=p[(x+2)%5], tp;
                        if(lp==rp){tp=rp;cost+=1;} else {tp=(sel>>x)&1;cost+=2;}
                        op[x]=p[x]^tp; cost+=1;
                    }
                    uint8_t outp=(uint8_t)(op[0]|(op[1]<<1)|(op[2]<<2)|(op[3]<<3));
                    Last4Entry cand={(uint8_t)cost,(uint8_t)bc,(uint8_t)ntr,(uint8_t)sub,(uint8_t)tricks,(uint8_t)sel,outp};
                    int better=0;
                    if(cand.cost!=best.cost) better=cand.cost<best.cost;
                    else if(cand.n_sub!=best.n_sub) better=cand.n_sub<best.n_sub;
                    else if(cand.n_tr!=best.n_tr) better=cand.n_tr<best.n_tr;
                    else if(cand.sub!=best.sub) better=cand.sub<best.sub;
                    else if(cand.tricks!=best.tricks) better=cand.tricks<best.tricks;
                    else if(cand.sel!=best.sel) better=cand.sel<best.sel;
                    else better=cand.outp<best.outp;
                    if(better) best=cand;
                }
            }
        }
        g_last4[pat]=best;
    }
    uint64_t h=1469598103934665603ULL;
    for(int pat=0;pat<32;pat++){
        Last4Entry e=g_last4[pat];
        for(int bits=0;bits<32;bits++){
            int w[5],p[5],ow[4],op[4];
            for(int x=0;x<5;x++){ w[x]=((bits>>x)&1)^((pat>>x)&1); p[x]=(pat>>x)&1; if((e.sub>>x)&1){w[x]^=1;p[x]^=1;} }
            for(int x=3;x>=0;x--){
                int tr=(x<3)?((e.tricks>>x)&1):0;
                int lw=tr?ow[x+1]:w[(x+1)%5], lp=tr?(op[x+1]^1):(p[(x+1)%5]^1);
                int rw=w[(x+2)%5], rp=p[(x+2)%5], tw, tp;
                if(lp==rp){tw=(lp==0)?(lw&rw):(lw|rw);tp=lp;}
                else{int pl=(lp==0)?lw:rw,ot=(lp==0)?rw:lw;if((e.sel>>x)&1){tw=(pl^1)|ot;tp=1;}else{tw=pl^(pl&ot);tp=0;}}
                ow[x]=w[x]^tw; op[x]=p[x]^tp;
            }
            for(int x=0;x<4;x++){
                int truth=((bits>>x)&1)^((((bits>>((x+1)%5))&1)^1)&((bits>>((x+2)%5))&1));
                if((ow[x]^op[x])!=truth || op[x]!=((e.outp>>x)&1)){fprintf(stderr,"last4 truth fail\n");exit(2);}
            }
        }
        uint8_t vals[5]={e.sub,e.tricks,e.sel,e.outp,e.cost};
        for(int k=0;k<5;k++) h=(h^vals[k])*1099511628211ULL;
    }
    return h;
}
#endif
```

### r6_r01_graph.h

```c
/* Shared deterministic 7-lane [0,2,5,7,10,12,15] Round-0 + theta_1 affine graph builder
 * and scalar 1-round Keccak helper. Used identically by r6_tables.c and r6_step_emit.c. */
#ifndef R6_R01_GRAPH_H
#define R6_R01_GRAPH_H
#include <stdint.h>
#include <string.h>

static const int RHO[25]={
    0,1,62,28,27, 36,44,6,55,20, 3,10,43,25,39, 41,45,15,21,8, 18,2,61,56,14
};
static const uint64_t RC[6]={
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808aULL,
    0x8000000080008000ULL, 0x000000000000808bULL, 0x0000000080000001ULL
};
static const int KC_OF_Y[5]={4,1,3,0,2};
static const int XS_OF_Y[5][4]={
    {0,1,2,3},{2,3,4,0},{4,0,1,2},{1,2,3,4},{3,4,0,1}
};

#define NC_NODE (-1)
#define OP_IN  0
#define OP_XOR 1
#define OP_AND 2
#define OP_OR  3
#define OP_NOT 4

typedef struct { int16_t n; uint8_t p; } Val;

#define LIN_MAX_NODES 1500
#define LIN_HT_SIZE   4096

typedef struct {
    int n_nodes;
    uint8_t  op[LIN_MAX_NODES];
    int16_t  a[LIN_MAX_NODES], b[LIN_MAX_NODES];
    uint8_t  k[LIN_MAX_NODES];
    uint64_t mask[LIN_MAX_NODES][4];
    int16_t  ht[LIN_HT_SIZE];
} LinGraph;

static LinGraph g_lin;
static Val g_st0[1600];
static Val g_b1_lin[1600];

static inline uint32_t mask_hash(const uint64_t m[4]){
    uint64_t h=m[0]*0x9e3779b97f4a7c15ULL ^ m[1]*0xbf58476d1ce4e5b9ULL
              ^ m[2]*0x94d049bb133111ebULL ^ m[3]*0x517cc1b727220a95ULL;
    return (uint32_t)((h^(h>>32))&(LIN_HT_SIZE-1));
}

static void lin_init(void){
    g_lin.n_nodes=256;
    for(int i=0;i<LIN_HT_SIZE;i++) g_lin.ht[i]=-1;
    for(int j=0;j<256;j++){
        g_lin.op[j]=OP_IN; g_lin.a[j]=0; g_lin.b[j]=0; g_lin.k[j]=0;
        g_lin.mask[j][0]=g_lin.mask[j][1]=g_lin.mask[j][2]=g_lin.mask[j][3]=0;
        g_lin.mask[j][j>>6]=1ULL<<(j&63);
        uint32_t h=mask_hash(g_lin.mask[j]);
        while(g_lin.ht[h]!=-1) h=(h+1)&(LIN_HT_SIZE-1);
        g_lin.ht[h]=(int16_t)j;
    }
}

static Val lin_xor(Val L, Val R){
    if(L.n==NC_NODE){ Val r={R.n,(uint8_t)(R.p^L.p)}; return r; }
    if(R.n==NC_NODE){ Val r={L.n,(uint8_t)(L.p^R.p)}; return r; }
    if(L.n==R.n){ Val r={NC_NODE,(uint8_t)(L.p^R.p)}; return r; }
    uint64_t m[4];
    for(int i=0;i<4;i++) m[i]=g_lin.mask[L.n][i]^g_lin.mask[R.n][i];
    uint8_t kv=(uint8_t)(g_lin.k[L.n]^g_lin.k[R.n]);
    if(!(m[0]|m[1]|m[2]|m[3])){ Val r={NC_NODE,(uint8_t)(kv^L.p^R.p)}; return r; }
    uint32_t h=mask_hash(m);
    while(g_lin.ht[h]!=-1){
        int16_t id=g_lin.ht[h];
        if(g_lin.mask[id][0]==m[0]&&g_lin.mask[id][1]==m[1]&&g_lin.mask[id][2]==m[2]&&g_lin.mask[id][3]==m[3]){
            Val r={id,(uint8_t)(kv^L.p^R.p^g_lin.k[id])}; return r;
        }
        h=(h+1)&(LIN_HT_SIZE-1);
    }
    int16_t id=(int16_t)g_lin.n_nodes++;
    int16_t a=L.n, b=R.n; if(a>b){int16_t t=a;a=b;b=t;}
    g_lin.op[id]=OP_XOR; g_lin.a[id]=a; g_lin.b[id]=b; g_lin.k[id]=kv;
    for(int i=0;i<4;i++) g_lin.mask[id][i]=m[i];
    g_lin.ht[h]=id;
    Val r={id,(uint8_t)(L.p^R.p)}; return r;
}

static Val lin_and_const(Val L, Val R){
    if(L.n==NC_NODE) return L.p ? R : (Val){NC_NODE,0};
    if(R.n==NC_NODE) return R.p ? L : (Val){NC_NODE,0};
    /* Round 0 is guaranteed 100% affine on the 7-lane embedding! */
    return (Val){NC_NODE,0};
}

static inline uint64_t rot64(uint64_t v, int a){ a&=63; return a?((v<<a)|(v>>(64-a))):v; }

static void build_r01_lin_graph(const uint64_t co[5]){
    uint64_t c0=co[0], c2=co[1], c10=co[2], c12=co[3], cD4=co[4];
    lin_init();
    Val L0[64], L2[64], L10[64], L12[64], A1_00[64], C1_0_base[64], L0_10[64], L15_rot41[64], RHS[64], L5[64], L15[64], L7[64];
    for(int z=0;z<64;z++){
        L0[z]=(Val){(int16_t)z,(uint8_t)((c0>>z)&1)};
        L2[z]=(Val){(int16_t)(64+z),(uint8_t)((c2>>z)&1)};
        L10[z]=(Val){(int16_t)(128+z),(uint8_t)((c10>>z)&1)};
        L12[z]=(Val){(int16_t)(192+z),(uint8_t)((c12>>z)&1)};
    }
    for(int z=0;z<64;z++) A1_00[z]=lin_xor(L0[z], L12[(z-43)&63]);
    for(int z=0;z<64;z++) C1_0_base[z]=lin_xor(A1_00[z], L2[(z-62)&63]);
    for(int z=0;z<64;z++) L0_10[z]=lin_xor(L0[z], L10[z]);
    for(int b=0;b<64;b++) L15_rot41[b]=lin_xor(L2[(b-62)&63], C1_0_base[(b-1)&63]);
    uint64_t B_c = c0 ^ rot64(c0,24) ^ rot64(c2,21) ^ rot64(c2,22) ^ c10 ^ rot64(c12,3) ^ rot64(0xffff2ffffffffffdULL ^ cD4, 23);
    uint64_t K5 = B_c ^ ((B_c>>4) & 0x0000001a00000000ULL);
    for(int b=0;b<64;b++){
        Val node=lin_xor(L0_10[(b-41)&63], L15_rot41[b]);
        RHS[b]=(Val){node.n, 0};
    }
    for(int i=0;i<64;i++){
        Val acc=RHS[(i+41)&63];
        if(i==33) acc=lin_xor(acc, RHS[14]);
        else if(i==35) acc=lin_xor(acc, RHS[16]);
        else if(i==36) acc=lin_xor(acc, RHS[17]);
        L5[i]=(Val){acc.n, (uint8_t)((K5>>i)&1)};
    }
    for(int z=0;z<64;z++) L15[z]=lin_xor(L0_10[z], L5[z]);
    for(int z=0;z<64;z++) L7[z]=lin_xor(L2[z], L12[z]);
    uint64_t A0_c[25]; memset(A0_c,0,sizeof(A0_c));
    A0_c[1]=~0ULL; A0_c[3]=~0ULL;
    A0_c[11]=0x8000000000000006ULL; A0_c[16]=0x8000000000000006ULL;
    for(int l=0;l<25;l++) for(int z=0;z<64;z++) g_st0[64*l+z]=(Val){NC_NODE,(uint8_t)((A0_c[l]>>z)&1)};
    for(int z=0;z<64;z++){
        g_st0[64*0+z]=L0[z]; g_st0[64*2+z]=L2[z]; g_st0[64*5+z]=L5[z];
        g_st0[64*7+z]=L7[z]; g_st0[64*10+z]=L10[z]; g_st0[64*12+z]=L12[z]; g_st0[64*15+z]=L15[z];
    }
    /* Round 0: theta_0 + rho_0 + pi_0 + affine chi_0 + iota_0 (exact same order as step._build_round) */
    static Val col[320], del[320], s1[1600];
    for(int x=0;x<5;x++){ Val v=g_st0[64*x+63]; for(int y=1;y<5;y++) v=lin_xor(v,g_st0[64*(x+5*y)+63]); col[64*x+63]=v; }
    for(int z=0;z<64;z++){
        if(z<63) for(int x=0;x<5;x++){ Val v=g_st0[64*x+z]; for(int y=1;y<5;y++) v=lin_xor(v,g_st0[64*(x+5*y)+z]); col[64*x+z]=v; }
        for(int x=0;x<5;x++) del[64*x+z]=lin_xor(col[64*((x+4)%5)+z], col[64*((x+1)%5)+((z-1)&63)]);
    }
    for(int y_out=0;y_out<5;y_out++) for(int z=0;z<64;z++){
        Val row[5];
        for(int x_out=0;x_out<5;x_out++){
            int y=x_out, x=(3*y_out+x_out)%5, zz=(z-RHO[x+5*y])&63;
            row[x_out]=lin_xor(g_st0[64*(x+5*y)+zz], del[64*x+zz]);
        }
        for(int x_out=0;x_out<5;x_out++){
            Val f=row[(x_out+1)%5]; f.p^=1;
            Val t=lin_and_const(f, row[(x_out+2)%5]);
            s1[64*(x_out+5*y_out)+z]=lin_xor(row[x_out], t);
        }
    }
    for(int z=0;z<64;z++) s1[z].p^=(uint8_t)((RC[0]>>z)&1);
    /* Round 1: theta_1 + rho_1 + pi_1 */
    for(int x=0;x<5;x++) for(int z=0;z<64;z++){
        Val v=s1[64*x+z]; for(int y=1;y<5;y++) v=lin_xor(v, s1[64*(x+5*y)+z]); col[64*x+z]=v;
    }
    for(int x=0;x<5;x++) for(int z=0;z<64;z++) del[64*x+z]=lin_xor(col[64*((x+4)%5)+z], col[64*((x+1)%5)+((z-1)&63)]);
    for(int y_out=0;y_out<5;y_out++) for(int z=0;z<64;z++) for(int x_out=0;x_out<5;x_out++){
        int y=x_out, x=(3*y_out+x_out)%5, zz=(z-RHO[x+5*y])&63;
        g_b1_lin[64*(x_out+5*y_out)+z]=lin_xor(s1[64*(x+5*y)+zz], del[64*x+zz]);
    }
}

/* Scalar evaluation of B1 (after R0 + theta_1 + rho_1 + pi_1) for constant offsets co[5] at u=0. */
static void eval_b1_const(const uint64_t co[5], uint64_t B1_out[25]){
    uint64_t c0=co[0], c2=co[1], c10=co[2], c12=co[3], cD4=co[4];
    uint64_t B = c0 ^ rot64(c0,24) ^ rot64(c2,21) ^ rot64(c2,22) ^ c10 ^ rot64(c12,3) ^ rot64(0xffff2ffffffffffdULL ^ cD4, 23);
    uint64_t L5 = B ^ ((B>>4) & 0x0000001a00000000ULL);
    uint64_t a[25]; memset(a,0,sizeof(a));
    a[0]=c0; a[1]=~0ULL; a[2]=c2; a[3]=~0ULL; a[5]=L5; a[7]=c2^c12;
    a[10]=c10; a[11]=0x8000000000000006ULL; a[12]=c12; a[15]=c0^L5^c10; a[16]=0x8000000000000006ULL;
    /* Round 0 */
    uint64_t C[5], D[5], B0[25];
    for(int x=0;x<5;x++) C[x]=a[x]^a[x+5]^a[x+10]^a[x+15]^a[x+20];
    for(int x=0;x<5;x++) D[x]=C[(x+4)%5]^rot64(C[(x+1)%5],1);
    for(int y=0;y<5;y++) for(int x=0;x<5;x++) B0[y+5*((2*x+3*y)%5)]=rot64(a[x+5*y]^D[x], RHO[x+5*y]);
    for(int y=0;y<5;y++) for(int x=0;x<5;x++) a[x+5*y]=B0[x+5*y]^((~B0[(x+1)%5+5*y])&B0[(x+2)%5+5*y]);
    a[0]^=RC[0];
    /* Round 1 theta + rho + pi */
    for(int x=0;x<5;x++) C[x]=a[x]^a[x+5]^a[x+10]^a[x+15]^a[x+20];
    for(int x=0;x<5;x++) D[x]=C[(x+4)%5]^rot64(C[(x+1)%5],1);
    for(int y=0;y<5;y++) for(int x=0;x<5;x++) B1_out[y+5*((2*x+3*y)%5)]=rot64(a[x+5*y]^D[x], RHO[x+5*y]);
}
#endif
```

### r6_tables.c

```c
/* Freestanding Phase 1: build & exhaustively verify CHAINED_BOTH, CHI4_BOTH, LAST4,
 * derive the 7-lane [0,2,5,7,10,12,15] R0+theta_1 linear graph, constant-offset flips,
 * and clean Round-1 leaf/DAG NOT flips, and write compact r6_tables.bin. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "r6_chi_tables.h"
#include "r6_r01_graph.h"

extern long construction_vmhwm_bytes(void);

static uint64_t g_reach[LIN_MAX_NODES][25];
static uint8_t  g_live[LIN_MAX_NODES];
static uint16_t g_occ_cnt[LIN_MAX_NODES];
static uint16_t g_occ_head[LIN_MAX_NODES];
static uint16_t g_occ_list[1600];

/* Compact CSR flip table writer */
static uint16_t g_csr_off[544];
static uint16_t g_csr_data[12000];
static uint8_t  g_sh_kind[544];
static uint16_t g_sh_nid[544];

static int pack_rows_from_lanes(const uint64_t lanes[25], uint16_t *out){
    int n=0;
    for(int y=0;y<5;y++) for(int z=0;z<64;z++){
        uint8_t m=0;
        for(int x=0;x<5;x++) if((lanes[x+5*y]>>z)&1ULL) m|=(uint8_t)(1u<<x);
        if(m) out[n++]=(uint16_t)(((64*y+z)<<5)|m);
    }
    return n;
}

int main(int argc, char **argv){
    if(argc!=2){ fprintf(stderr,"usage: r6_tables OUT.bin\n"); return 2; }
    uint64_t h_ch = build_and_verify_chained_both();
    uint64_t h_c4 = build_and_verify_chi4_both();
    uint64_t h_l4 = build_and_verify_last4();

    uint64_t zero5[5]={0,0,0,0,0};
    build_r01_lin_graph(zero5);
    uint64_t base_lanes[25];
    eval_b1_const(zero5, base_lanes);
    /* Verify scalar eval_b1_const matches g_b1_lin polarities bit-for-bit! */
    for(int l=0;l<25;l++) for(int z=0;z<64;z++){
        if((int)((base_lanes[l]>>z)&1ULL) != (int)g_b1_lin[64*l+z].p){
            fprintf(stderr,"base_pol mismatch at lane %d bit %d\n", l, z); return 2;
        }
    }

    uint8_t base_b1_rows[320];
    for(int y=0;y<5;y++) for(int z=0;z<64;z++){
        uint8_t m=0;
        for(int x=0;x<5;x++) if((base_lanes[x+5*y]>>z)&1ULL) m|=(uint8_t)(1u<<x);
        base_b1_rows[64*y+z]=m;
    }

    /* 1. Compute 320 constant-offset flips in compact CSR */
    int c_total=0;
    uint16_t c_off[321];
    c_off[0]=0;
    for(int k=0;k<5;k++) for(int bit=0;bit<64;bit++){
        uint64_t co[5]={0,0,0,0,0}; co[k]=1ULL<<bit;
        uint64_t fl[25]; eval_b1_const(co, fl);
        for(int l=0;l<25;l++) fl[l]^=base_lanes[l];
        c_total += pack_rows_from_lanes(fl, &g_csr_data[c_total]);
        c_off[64*k+bit+1]=(uint16_t)c_total;
    }

    /* 2. Compute live linear DAG and exact clean R1 NOT moves (leaf + DAG with <= 10 affected bits) */
    int N=g_lin.n_nodes;
    memset(g_live,0,(size_t)N);
    memset(g_reach,0,(size_t)N*25*sizeof(uint64_t));
    memset(g_occ_cnt,0,(size_t)N*sizeof(uint16_t));
    for(int idx=0;idx<1600;idx++){
        int nid=g_b1_lin[idx].n;
        if(nid!=NC_NODE){
            g_live[nid]=1;
            g_reach[nid][idx>>6]^=1ULL<<(idx&63);
            g_occ_cnt[nid]++;
        }
    }
    int pos=0;
    for(int nid=0;nid<N;nid++){ g_occ_head[nid]=(uint16_t)pos; pos+=g_occ_cnt[nid]; g_occ_cnt[nid]=0; }
    for(int idx=0;idx<1600;idx++){
        int nid=g_b1_lin[idx].n;
        if(nid!=NC_NODE) g_occ_list[g_occ_head[nid]+(g_occ_cnt[nid]++)]=(uint16_t)idx;
    }
    for(int nid=N-1;nid>=256;nid--){
        if(!g_live[nid]) continue;
        int a=g_lin.a[nid], b=g_lin.b[nid];
        g_live[a]=1; g_live[b]=1;
        for(int l=0;l<25;l++){ g_reach[a][l]^=g_reach[nid][l]; g_reach[b][l]^=g_reach[nid][l]; }
    }

    /* Collect distinct clean R1 NOTs: kind=0 (leaf, occ>=2), kind=1 (DAG, nid>=256, 2<=pop<=10) */
    static uint64_t seen_masks[544][25];
    int n_sh=0, sh_data_pos=0;
    static uint16_t sh_data[4096];
    g_csr_off[0]=0;

    /* Pass A: leaf NOTs */
    for(int nid=0;nid<N;nid++){
        if(g_occ_cnt[nid]<2) continue;
        uint64_t m[25]; memset(m,0,sizeof(m));
        for(int j=0;j<g_occ_cnt[nid];j++){ int idx=g_occ_list[g_occ_head[nid]+j]; m[idx>>6]|=1ULL<<(idx&63); }
        int dup=0; for(int s=0;s<n_sh;s++) if(memcmp(seen_masks[s],m,sizeof(m))==0){dup=1;break;}
        if(dup) continue;
        memcpy(seen_masks[n_sh],m,sizeof(m));
        g_sh_kind[n_sh]=0; g_sh_nid[n_sh]=(uint16_t)nid;
        sh_data_pos += pack_rows_from_lanes(m, &sh_data[sh_data_pos]);
        g_csr_off[++n_sh]=(uint16_t)sh_data_pos;
    }
    /* Pass B: compact DAG NOTs (len <= 10) */
    for(int nid=256;nid<N;nid++){
        if(!g_live[nid]) continue;
        int pop=0;
        for(int l=0;l<25;l++){ uint64_t x=g_reach[nid][l]; while(x){x&=x-1;pop++;} }
        if(pop<2 || pop>10) continue;
        int dup=0; for(int s=0;s<n_sh;s++) if(memcmp(seen_masks[s],g_reach[nid],200)==0){dup=1;break;}
        if(dup) continue;
        memcpy(seen_masks[n_sh],g_reach[nid],200);
        g_sh_kind[n_sh]=1; g_sh_nid[n_sh]=(uint16_t)nid;
        sh_data_pos += pack_rows_from_lanes(g_reach[nid], &sh_data[sh_data_pos]);
        g_csr_off[++n_sh]=(uint16_t)sh_data_pos;
    }

    FILE *out=fopen(argv[1],"wb");
    if(!out){ fprintf(stderr,"cannot open %s\n",argv[1]); return 2; }
    uint8_t ch_c[1024], l4_c[32], c4_c[5120];
    for(int p=0;p<32;p++) for(int t=0;t<32;t++) ch_c[32*p+t]=g_ch_both[p][t].cost;
    for(int p=0;p<32;p++) l4_c[p]=g_last4[p].cost;
    int idx4=0;
    for(int kc=0;kc<5;kc++) for(int cv=0;cv<2;cv++) for(int pm=0;pm<16;pm++) for(int t=0;t<32;t++) c4_c[idx4++]=g_chi4_both[kc][cv][pm][t].cost;
    fwrite(ch_c,1,1024,out);
    fwrite(l4_c,1,32,out);
    fwrite(c4_c,1,5120,out);
    fwrite(base_b1_rows,1,320,out);
    fwrite(c_off,2,321,out);
    fwrite(g_csr_data,2,(size_t)c_total,out);
    uint16_t nsh16=(uint16_t)n_sh, sh_tot16=(uint16_t)sh_data_pos;
    fwrite(&nsh16,2,1,out);
    fwrite(&sh_tot16,2,1,out);
    fwrite(g_sh_kind,1,(size_t)n_sh,out);
    fwrite(g_sh_nid,2,(size_t)n_sh,out);
    fwrite(g_csr_off,2,(size_t)(n_sh+1),out);
    fwrite(sh_data,2,(size_t)sh_data_pos,out);
    if(fclose(out)) return 2;

    printf("chained_both_checksum=%016llx chi4_both_checksum=%016llx last4_checksum=%016llx\n",
           (unsigned long long)h_ch,(unsigned long long)h_c4,(unsigned long long)h_l4);
    printf("lin_nodes=%d c_csr=%d clean_r1nots=%d sh_csr=%d\n", N, c_total, n_sh, sh_data_pos);
    fprintf(stderr,"r6_tables VmHWM %ld bytes\n", construction_vmhwm_bytes());
    return 0;
}
```

### r6_plan_opt.c

```c
/* Freestanding Phase 2: compact-CSR bounded-memory (< 350 KiB peak) 6-round SA planner & polisher.
 * Modes:
 *   r6_plan_opt fwd    TABLES.bin SEED W_R1 W_MID FWD_STEPS JOINT_STEPS OUT.plan
 *   r6_plan_opt polish TABLES.bin IN.plan SEED B_STEPS J_STEPS OUT.plan
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern long construction_vmhwm_bytes(void);
extern double fs_exp(double x);
extern double fs_log(double x);

static const int RHO[25]={
    0,1,62,28,27, 36,44,6,55,20, 3,10,43,25,39, 41,45,15,21,8, 18,2,61,56,14
};
static const uint64_t RC[6]={
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808aULL,
    0x8000000080008000ULL, 0x000000000000808bULL, 0x0000000080000001ULL
};
static const int KC_OF_Y[5]={4,1,3,0,2};
static const int XS_OF_Y[5][4]={
    {0,1,2,3},{2,3,4,0},{4,0,1,2},{1,2,3,4},{3,4,0,1}
};

#define R_FIX 6
#define MAX_SH 544

static uint8_t CH_COST[32][32], CH_MIN[32], CH_BEST_T[32], CH_GOOD_N[32], CH_GOOD_T[32][32];
static uint8_t L4_COST[32];
static uint8_t C4_COST[5][2][16][32], C4_BEST_T[5][2][16], C4_GOOD_N[5][2][16], C4_GOOD_T[5][2][16][32];

static uint8_t  g_base_b1_rows[320];
static uint16_t g_c_off[321], g_c_data[12000];
static int      g_n_sh;
static uint8_t  g_sh_kind[MAX_SH];
static uint16_t g_sh_nid[MAX_SH], g_sh_off[MAX_SH+1], g_sh_data[4096];

static uint16_t PI_MAP[1600], PI_RZ[1600];
static uint8_t  PI_XM[1600];

/* Compact fixed-capacity diff tables using packed uint16_t: (rz << 5) | fm */
typedef struct { uint8_t n; uint16_t e[12]; } Diff12;
static Diff12 A_DIFF[1600], A_DIFF_L[1600];
static Diff12 D_DIFF[320],  D_DIFF_L[320];
static Diff12 C_DIFF[320],  C_DIFF_L[320];

static void add_flip12(Diff12 *d, int b_idx, int only_y0){
    int lane=b_idx>>6, z=b_idx&63, y=lane/5, x=lane%5;
    if(only_y0 && y!=0) return;
    uint16_t rz=(uint16_t)(64*y+z); uint8_t xm=(uint8_t)(1u<<x);
    for(int i=0;i<d->n;i++){
        if((d->e[i]>>5)==rz){
            uint8_t nm=(uint8_t)((d->e[i]&31)^xm);
            if(!nm){ d->n--; d->e[i]=d->e[d->n]; }
            else d->e[i]=(uint16_t)((rz<<5)|nm);
            return;
        }
    }
    d->e[d->n++]=(uint16_t)((rz<<5)|xm);
}

static void init_tables(const char *path){
    FILE *f=fopen(path,"rb"); if(!f){fprintf(stderr,"open %s failed\n",path);exit(2);}
    if(fread(CH_COST,1,1024,f)!=1024) exit(2);
    if(fread(L4_COST,1,32,f)!=32) exit(2);
    if(fread(C4_COST,1,5120,f)!=5120) exit(2);
    if(fread(g_base_b1_rows,1,320,f)!=320) exit(2);
    if(fread(g_c_off,2,321,f)!=321) exit(2);
    int c_tot=g_c_off[320];
    if(c_tot>12000 || (int)fread(g_c_data,2,(size_t)c_tot,f)!=c_tot) exit(2);
    uint16_t nsh16, shtot16;
    if(fread(&nsh16,2,1,f)!=1 || fread(&shtot16,2,1,f)!=1) exit(2);
    g_n_sh=(int)nsh16;
    if(g_n_sh>MAX_SH || shtot16>4096) exit(2);
    if((int)fread(g_sh_kind,1,(size_t)g_n_sh,f)!=g_n_sh) exit(2);
    if((int)fread(g_sh_nid,2,(size_t)g_n_sh,f)!=g_n_sh) exit(2);
    if((int)fread(g_sh_off,2,(size_t)(g_n_sh+1),f)!=g_n_sh+1) exit(2);
    if((int)fread(g_sh_data,2,(size_t)shtot16,f)!=shtot16) exit(2);
    fclose(f);

    for(int p=0;p<32;p++){
        int mn=99, bt=0;
        for(int t=0;t<32;t++) if(CH_COST[p][t]<mn){mn=CH_COST[p][t];bt=t;}
        CH_MIN[p]=(uint8_t)mn; CH_BEST_T[p]=(uint8_t)bt;
        int cnt=0; for(int t=0;t<32;t++) if(CH_COST[p][t]<=mn+1) CH_GOOD_T[p][cnt++]=(uint8_t)t;
        CH_GOOD_N[p]=(uint8_t)cnt;
    }
    for(int kc=0;kc<5;kc++) for(int cv=0;cv<2;cv++) for(int pm=0;pm<16;pm++){
        int mn=99, bt=0;
        for(int t=0;t<32;t++) if(C4_COST[kc][cv][pm][t]<mn){mn=C4_COST[kc][cv][pm][t];bt=t;}
        C4_BEST_T[kc][cv][pm]=(uint8_t)bt;
        int cnt=0; for(int t=0;t<32;t++) if(C4_COST[kc][cv][pm][t]<=mn+1) C4_GOOD_T[kc][cv][pm][cnt++]=(uint8_t)t;
        C4_GOOD_N[kc][cv][pm]=(uint8_t)cnt;
    }
    uint16_t d_to_b[320][5]; uint8_t d_cnt[320]={0};
    for(int yo=0;yo<5;yo++) for(int xo=0;xo<5;xo++){
        int y=xo, x=(3*yo+xo)%5, li=x+5*y, lo=xo+5*yo, sh=RHO[li];
        for(int z=0;z<64;z++){
            int zz=(z-sh)&63, ai=64*li+zz, bi=64*lo+z;
            PI_MAP[ai]=(uint16_t)bi; PI_RZ[ai]=(uint16_t)(64*yo+z); PI_XM[ai]=(uint8_t)(1u<<xo);
            int di=64*x+zz; d_to_b[di][d_cnt[di]++]=(uint16_t)bi;
        }
    }
    for(int di=0;di<320;di++){
        D_DIFF[di].n=0; D_DIFF_L[di].n=0;
        for(int k=0;k<5;k++){ add_flip12(&D_DIFF[di],d_to_b[di][k],0); add_flip12(&D_DIFF_L[di],d_to_b[di][k],1); }
    }
    for(int cx=0;cx<5;cx++) for(int cz=0;cz<64;cz++){
        int ci=64*cx+cz, d1=64*((cx+1)%5)+cz, d2=64*((cx+4)%5)+((cz+1)&63);
        C_DIFF[ci].n=0; C_DIFF_L[ci].n=0;
        for(int k=0;k<5;k++){
            add_flip12(&C_DIFF[ci],d_to_b[d1][k],0); add_flip12(&C_DIFF[ci],d_to_b[d2][k],0);
            add_flip12(&C_DIFF_L[ci],d_to_b[d1][k],1); add_flip12(&C_DIFF_L[ci],d_to_b[d2][k],1);
        }
    }
    for(int ai=0;ai<1600;ai++){
        int lane=ai>>6, cz=ai&63, cx=lane%5;
        int d1=64*((cx+1)%5)+cz, d2=64*((cx+4)%5)+((cz+1)&63);
        A_DIFF[ai].n=0; A_DIFF_L[ai].n=0;
        add_flip12(&A_DIFF[ai],PI_MAP[ai],0); add_flip12(&A_DIFF_L[ai],PI_MAP[ai],1);
        for(int k=0;k<5;k++){
            add_flip12(&A_DIFF[ai],d_to_b[d1][k],0); add_flip12(&A_DIFF[ai],d_to_b[d2][k],0);
            add_flip12(&A_DIFF_L[ai],d_to_b[d1][k],1); add_flip12(&A_DIFF_L[ai],d_to_b[d2][k],1);
        }
    }
}

static inline uint8_t r1_cost(int y, uint8_t bm, uint8_t tgt){
    int kc=KC_OF_Y[y], cv=(bm>>kc)&1; const int *xs=XS_OF_Y[y];
    int pm=((bm>>xs[0])&1)|(((bm>>xs[1])&1)<<1)|(((bm>>xs[2])&1)<<2)|(((bm>>xs[3])&1)<<3);
    return C4_COST[kc][cv][pm][tgt];
}
static inline uint8_t r1_best_t(int y, uint8_t bm){
    int kc=KC_OF_Y[y], cv=(bm>>kc)&1; const int *xs=XS_OF_Y[y];
    int pm=((bm>>xs[0])&1)|(((bm>>xs[1])&1)<<1)|(((bm>>xs[2])&1)<<2)|(((bm>>xs[3])&1)<<3);
    return C4_BEST_T[kc][cv][pm];
}
static inline uint64_t xrng(uint64_t *s){
    uint64_t x=*s; x^=x>>12; x^=x<<25; x^=x>>27; *s=x;
    return x*2685821657736338717ULL;
}

typedef struct {
    uint8_t c_vec[320];
    uint8_t sh_vec[MAX_SH];
    uint8_t b1_rows[320];
    uint8_t P[R_FIX][1600];
    uint8_t cnot[R_FIX][320];
    uint8_t dnot[R_FIX][320];
    uint8_t B[R_FIX][320];
    uint8_t T[R_FIX][320];
    int cost;
} State;

static State g_st, g_best;

static void compute_B_round(State *st, int r){
    uint8_t Cpol[320], Dpol[320];
    for(int cx=0;cx<5;cx++) for(int cz=0;cz<64;cz++){
        uint8_t v=st->cnot[r][64*cx+cz];
        for(int cy=0;cy<5;cy++) v^=st->P[r][64*(cx+5*cy)+cz];
        Cpol[64*cx+cz]=v;
    }
    for(int x=0;x<5;x++) for(int z=0;z<64;z++)
        Dpol[64*x+z]=st->dnot[r][64*x+z]^Cpol[64*((x+4)%5)+z]^Cpol[64*((x+1)%5)+((z+63)&63)];
    memset(st->B[r],0,320);
    for(int yo=0;yo<5;yo++) for(int xo=0;xo<5;xo++){
        int y=xo, x=(3*yo+xo)%5, li=x+5*y, sh=RHO[li];
        for(int z=0;z<64;z++){
            int zz=(z-sh)&63;
            if(st->P[r][64*li+zz]^Dpol[64*x+zz]) st->B[r][64*yo+z]|=(uint8_t)(1u<<xo);
        }
    }
}

static int recompute_full(State *st){
    memcpy(st->b1_rows, g_base_b1_rows, 320);
    for(int i=0;i<320;i++) if(st->c_vec[i])
        for(int k=g_c_off[i];k<g_c_off[i+1];k++) st->b1_rows[g_c_data[k]>>5]^=(uint8_t)(g_c_data[k]&31);
    for(int i=0;i<g_n_sh;i++) if(st->sh_vec[i])
        for(int k=g_sh_off[i];k<g_sh_off[i+1];k++) st->b1_rows[g_sh_data[k]>>5]^=(uint8_t)(g_sh_data[k]&31);
    for(int r=1;r<=R_FIX-2;r++) for(int y=0;y<5;y++) for(int z=0;z<64;z++){
        uint8_t t=0; for(int x=0;x<5;x++) if(st->P[r+1][64*(x+5*y)+z]) t|=(uint8_t)(1u<<x);
        if(y==0 && ((RC[r]>>z)&1ULL)) t^=1u;
        st->T[r][64*y+z]=t;
    }
    for(int r=2;r<R_FIX;r++) compute_B_round(st,r);
    int tot=0;
    for(int i=0;i<g_n_sh;i++) tot+=st->sh_vec[i];
    for(int y=0;y<5;y++) for(int z=0;z<64;z++) tot+=r1_cost(y,st->b1_rows[64*y+z],st->T[1][64*y+z]);
    for(int r=2;r<=R_FIX-2;r++){
        for(int i=0;i<320;i++) tot+=st->cnot[r][i]+st->dnot[r][i];
        for(int rz=0;rz<320;rz++) tot+=CH_COST[st->B[r][rz]][st->T[r][rz]];
    }
    for(int i=0;i<320;i++) tot+=st->cnot[R_FIX-1][i]+st->dnot[R_FIX-1][i];
    for(int z=0;z<64;z++) tot+=L4_COST[st->B[R_FIX-1][z]];
    st->cost=tot;
    return tot;
}

static void anneal_round1_lookahead(State *st, int w1, uint64_t steps, uint64_t *rng){
    memset(st->c_vec,0,320); memset(st->sh_vec,0,MAX_SH);
    for(int i=0;i<320;i++) st->c_vec[i]=(uint8_t)(xrng(rng)&1);
    memcpy(st->b1_rows, g_base_b1_rows, 320);
    for(int i=0;i<320;i++) if(st->c_vec[i])
        for(int k=g_c_off[i];k<g_c_off[i+1];k++) st->b1_rows[g_c_data[k]>>5]^=(uint8_t)(g_c_data[k]&31);
    for(int pass=0;pass<6;pass++){
        int imp=0;
        for(int i=0;i<320;i++){
            int d=0;
            for(int k=g_c_off[i];k<g_c_off[i+1];k++){
                int rz=g_c_data[k]>>5, y=rz>>6; uint8_t b0=st->b1_rows[rz], b1=b0^(uint8_t)(g_c_data[k]&31);
                d+=(int)r1_cost(y,b1,r1_best_t(y,b1))-(int)r1_cost(y,b0,r1_best_t(y,b0));
            }
            if(d<0){ st->c_vec[i]^=1; imp=1; for(int k=g_c_off[i];k<g_c_off[i+1];k++) st->b1_rows[g_c_data[k]>>5]^=(uint8_t)(g_c_data[k]&31); }
        }
        if(!imp) break;
    }
    for(int y=0;y<5;y++) for(int z=0;z<64;z++){
        uint8_t t=r1_best_t(y,st->b1_rows[64*y+z]); st->T[1][64*y+z]=t;
        uint8_t pv=(y==0&&((RC[1]>>z)&1ULL))?(t^1u):t;
        for(int x=0;x<5;x++) st->P[2][64*(x+5*y)+z]=(pv>>x)&1;
    }
    memset(st->cnot[2],0,320); memset(st->dnot[2],0,320); compute_B_round(st,2);
    int a0=0, a1=0;
    for(int y=0;y<5;y++) for(int z=0;z<64;z++) a0+=r1_cost(y,st->b1_rows[64*y+z],st->T[1][64*y+z]);
    for(int rz=0;rz<320;rz++) a1+=CH_MIN[st->B[2][rz]];
    int obj=16*a0+w1*a1, best_obj=obj;
    g_best=*st;
    uint8_t sc_fm[320]={0}, sc_seen[320]={0}, sc_t1[320]; uint16_t sc_rz[320];
    double ts=19.2, te=0.45, log_r=fs_log(te/ts), inv_T=1.0/ts;
    for(uint64_t it=0;it<steps;it++){
        if((it&4095ULL)==0) inv_T=1.0/(ts*fs_exp(log_r*((double)it/(double)steps)));
        uint64_t rv=xrng(rng); int mv=(int)(rv&15ULL); rv>>=4;
        if(mv<7){
            int rzp=(int)(rv%320ULL); rv/=320ULL; int yp=rzp>>6, zp=rzp&63;
            uint8_t dm=(rv&1ULL)?(uint8_t)(1+((rv>>1)%31ULL)):(uint8_t)(1u<<((rv>>1)%5ULL));
            uint8_t to=st->T[1][rzp], tn=to^dm;
            int d0=(int)r1_cost(yp,st->b1_rows[rzp],tn)-(int)r1_cost(yp,st->b1_rows[rzp],to), nsc=0;
            for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; const Diff12 *rd=&A_DIFF[64*(x+5*yp)+zp];
                for(int k=0;k<rd->n;k++){ uint16_t rz=rd->e[k]>>5; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=(uint8_t)(rd->e[k]&31); } }
            int d1=0; for(int k=0;k<nsc;k++){ uint16_t rz=sc_rz[k]; if(sc_fm[rz]) d1+=(int)CH_MIN[st->B[2][rz]^sc_fm[rz]]-(int)CH_MIN[st->B[2][rz]]; }
            int dobj=16*d0+w1*d1;
            if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                st->T[1][rzp]=tn; for(int x=0;x<5;x++) if((dm>>x)&1) st->P[2][64*(x+5*yp)+zp]^=1;
                for(int k=0;k<nsc;k++) st->B[2][sc_rz[k]]^=sc_fm[sc_rz[k]];
                obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
            }
            for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
        } else if(mv<11){
            int cx=(int)(rv%5ULL); rv/=5ULL; int cz=(int)(rv&63ULL); rv>>=6;
            int y1=(int)(rv%5ULL); rv/=5ULL; int y2=(y1+1+(int)(rv&3ULL))%5;
            int a1i=64*(cx+5*y1)+cz, a2i=64*(cx+5*y2)+cz, rzp1=64*y1+cz, rzp2=64*y2+cz;
            uint8_t xm=(uint8_t)(1u<<cx), t1o=st->T[1][rzp1], t1n=t1o^xm, t2o=st->T[1][rzp2], t2n=t2o^xm;
            int d0=(int)r1_cost(y1,st->b1_rows[rzp1],t1n)-(int)r1_cost(y1,st->b1_rows[rzp1],t1o)
                  +(int)r1_cost(y2,st->b1_rows[rzp2],t2n)-(int)r1_cost(y2,st->b1_rows[rzp2],t2o);
            int rzc1=PI_RZ[a1i], rzc2=PI_RZ[a2i]; uint8_t xmc1=PI_XM[a1i], xmc2=PI_XM[a2i];
            int d1=(rzc1==rzc2)?((int)CH_MIN[st->B[2][rzc1]^xmc1^xmc2]-(int)CH_MIN[st->B[2][rzc1]])
                               :((int)CH_MIN[st->B[2][rzc1]^xmc1]-(int)CH_MIN[st->B[2][rzc1]]+(int)CH_MIN[st->B[2][rzc2]^xmc2]-(int)CH_MIN[st->B[2][rzc2]]);
            int dobj=16*d0+w1*d1;
            if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                st->P[2][a1i]^=1; st->P[2][a2i]^=1; st->T[1][rzp1]=t1n; st->T[1][rzp2]=t2n;
                st->B[2][rzc1]^=xmc1; st->B[2][rzc2]^=xmc2; obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
            }
        } else {
            int is_sh=(mv>=14); int idx=is_sh?(int)(rv%(uint64_t)g_n_sh):(int)(rv%320ULL); rv>>=10; int snap=(int)(rv&1ULL);
            const uint16_t *arr=is_sh?&g_sh_data[g_sh_off[idx]]:&g_c_data[g_c_off[idx]];
            int len=is_sh?(g_sh_off[idx+1]-g_sh_off[idx]):(g_c_off[idx+1]-g_c_off[idx]);
            int d0=is_sh?(1-2*(int)st->sh_vec[idx]):0;
            if(!snap){
                for(int k=0;k<len;k++){ int rz=arr[k]>>5, y=rz>>6; uint8_t fm=(uint8_t)(arr[k]&31);
                    d0+=(int)r1_cost(y,st->b1_rows[rz]^fm,st->T[1][rz])-(int)r1_cost(y,st->b1_rows[rz],st->T[1][rz]); }
                int dobj=16*d0;
                if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                    if(is_sh) st->sh_vec[idx]^=1; else st->c_vec[idx]^=1;
                    for(int k=0;k<len;k++) st->b1_rows[arr[k]>>5]^=(uint8_t)(arr[k]&31);
                    obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
                }
            } else {
                int nsc=0;
                for(int k=0;k<len;k++){
                    int rz=arr[k]>>5, y=rz>>6, z=rz&63; uint8_t fm=(uint8_t)(arr[k]&31);
                    uint8_t b0=st->b1_rows[rz], b1=b0^fm, to=st->T[1][rz];
                    uint8_t co=r1_cost(y,b0,to), cs=r1_cost(y,b1,to), tn=(cs<=co)?to:r1_best_t(y,b1);
                    sc_t1[k]=tn; d0+=(int)r1_cost(y,b1,tn)-(int)co; uint8_t dm=to^tn;
                    for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; const Diff12 *ard=&A_DIFF[64*(x+5*y)+z];
                        for(int q=0;q<ard->n;q++){ uint16_t rzb=ard->e[q]>>5; if(!sc_seen[rzb]){sc_seen[rzb]=1;sc_rz[nsc++]=rzb;} sc_fm[rzb]^=(uint8_t)(ard->e[q]&31); } }
                }
                int d1=0; for(int k=0;k<nsc;k++){ uint16_t rzb=sc_rz[k]; if(sc_fm[rzb]) d1+=(int)CH_MIN[st->B[2][rzb]^sc_fm[rzb]]-(int)CH_MIN[st->B[2][rzb]]; }
                int dobj=16*d0+w1*d1;
                if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                    if(is_sh) st->sh_vec[idx]^=1; else st->c_vec[idx]^=1;
                    for(int k=0;k<len;k++){
                        int rz=arr[k]>>5, y=rz>>6, z=rz&63; st->b1_rows[rz]^=(uint8_t)(arr[k]&31);
                        uint8_t dm=st->T[1][rz]^sc_t1[k]; st->T[1][rz]=sc_t1[k];
                        for(int x=0;x<5;x++) if((dm>>x)&1) st->P[2][64*(x+5*y)+z]^=1;
                    }
                    for(int k=0;k<nsc;k++) st->B[2][sc_rz[k]]^=sc_fm[sc_rz[k]];
                    obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
                }
                for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
            }
        }
    }
    *st=g_best;
}

static void anneal_round_mid(State *st, int r, int w_next, uint64_t steps, uint64_t *rng){
    int next_last=(r+1==R_FIX-1), w1=next_last?16:w_next;
    memset(st->cnot[r],0,320); memset(st->dnot[r],0,320); compute_B_round(st,r);
    for(int y=0;y<5;y++) for(int z=0;z<64;z++){
        uint8_t t=CH_BEST_T[st->B[r][64*y+z]]; st->T[r][64*y+z]=t;
        uint8_t pv=(y==0&&((RC[r]>>z)&1ULL))?(t^1u):t;
        for(int x=0;x<5;x++) st->P[r+1][64*(x+5*y)+z]=(pv>>x)&1;
    }
    memset(st->cnot[r+1],0,320); memset(st->dnot[r+1],0,320); compute_B_round(st,r+1);
    int a0=0, a1=0;
    for(int rz=0;rz<320;rz++) a0+=CH_COST[st->B[r][rz]][st->T[r][rz]];
    if(next_last) for(int z=0;z<64;z++) a1+=L4_COST[st->B[r+1][z]];
    else for(int rz=0;rz<320;rz++) a1+=CH_MIN[st->B[r+1][rz]];
    int obj=16*a0+w1*a1, best_obj=obj;
    g_best=*st;
    uint8_t sc_fm[320]={0}, sc_seen[320]={0}; uint16_t sc_rz[320];
    double ts=19.2, te=0.45, log_r=fs_log(te/ts), inv_T=1.0/ts;
    for(uint64_t it=0;it<steps;it++){
        if((it&4095ULL)==0) inv_T=1.0/(ts*fs_exp(log_r*((double)it/(double)steps)));
        uint64_t rv=xrng(rng); int mv=(int)(rv&15ULL); rv>>=4;
        if(mv<4){
            int is_c=(mv>=2), idx=(int)(rv%320ULL);
            uint8_t *arr=is_c?st->cnot[r]:st->dnot[r]; const Diff12 *rd=is_c?&C_DIFF[idx]:&D_DIFF[idx];
            int d0=1-2*(int)arr[idx];
            for(int k=0;k<rd->n;k++){ int rz=rd->e[k]>>5; d0+=(int)CH_COST[st->B[r][rz]^(rd->e[k]&31)][st->T[r][rz]]-(int)CH_COST[st->B[r][rz]][st->T[r][rz]]; }
            int dobj=16*d0;
            if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                arr[idx]^=1; for(int k=0;k<rd->n;k++) st->B[r][rd->e[k]>>5]^=(uint8_t)(rd->e[k]&31);
                obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
            }
        } else if(mv<11){
            int rzp=(int)(rv%320ULL); rv/=320ULL; int yp=rzp>>6, zp=rzp&63;
            uint8_t dm=(rv&1ULL)?(uint8_t)(1+((rv>>1)%31ULL)):(uint8_t)(1u<<((rv>>1)%5ULL));
            uint8_t to=st->T[r][rzp], tn=to^dm;
            int d0=(int)CH_COST[st->B[r][rzp]][tn]-(int)CH_COST[st->B[r][rzp]][to], nsc=0;
            for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; int ai=64*(x+5*yp)+zp;
                const Diff12 *rd=next_last?&A_DIFF_L[ai]:&A_DIFF[ai];
                for(int k=0;k<rd->n;k++){ uint16_t rz=rd->e[k]>>5; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=(uint8_t)(rd->e[k]&31); } }
            int d1=0;
            if(next_last){ for(int k=0;k<nsc;k++) if(sc_fm[sc_rz[k]]) d1+=(int)L4_COST[st->B[r+1][sc_rz[k]]^sc_fm[sc_rz[k]]]-(int)L4_COST[st->B[r+1][sc_rz[k]]]; }
            else { for(int k=0;k<nsc;k++) if(sc_fm[sc_rz[k]]) d1+=(int)CH_MIN[st->B[r+1][sc_rz[k]]^sc_fm[sc_rz[k]]]-(int)CH_MIN[st->B[r+1][sc_rz[k]]]; }
            int dobj=16*d0+w1*d1;
            if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                st->T[r][rzp]=tn; for(int x=0;x<5;x++) if((dm>>x)&1) st->P[r+1][64*(x+5*yp)+zp]^=1;
                for(int k=0;k<nsc;k++) st->B[r+1][sc_rz[k]]^=sc_fm[sc_rz[k]];
                obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
            }
            for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
        } else if(mv<14 || !next_last){
            int cx=(int)(rv%5ULL); rv/=5ULL; int cz=(int)(rv&63ULL); rv>>=6;
            int y1=(int)(rv%5ULL); rv/=5ULL; int y2=(y1+1+(int)(rv&3ULL))%5;
            int a1i=64*(cx+5*y1)+cz, a2i=64*(cx+5*y2)+cz, rzp1=64*y1+cz, rzp2=64*y2+cz;
            uint8_t xm=(uint8_t)(1u<<cx), t1o=st->T[r][rzp1], t1n=t1o^xm, t2o=st->T[r][rzp2], t2n=t2o^xm;
            int d0=(int)CH_COST[st->B[r][rzp1]][t1n]-(int)CH_COST[st->B[r][rzp1]][t1o]
                  +(int)CH_COST[st->B[r][rzp2]][t2n]-(int)CH_COST[st->B[r][rzp2]][t2o];
            int rzc1=PI_RZ[a1i], rzc2=PI_RZ[a2i]; uint8_t xmc1=PI_XM[a1i], xmc2=PI_XM[a2i];
            int d1=0;
            if(rzc1==rzc2){ if(!next_last||rzc1<64){ uint8_t bo=st->B[r+1][rzc1], bn=bo^xmc1^xmc2; d1=next_last?((int)L4_COST[bn]-(int)L4_COST[bo]):((int)CH_MIN[bn]-(int)CH_MIN[bo]); } }
            else if(next_last){ if(rzc1<64) d1+=(int)L4_COST[st->B[r+1][rzc1]^xmc1]-(int)L4_COST[st->B[r+1][rzc1]]; if(rzc2<64) d1+=(int)L4_COST[st->B[r+1][rzc2]^xmc2]-(int)L4_COST[st->B[r+1][rzc2]]; }
            else d1=(int)CH_MIN[st->B[r+1][rzc1]^xmc1]-(int)CH_MIN[st->B[r+1][rzc1]]+(int)CH_MIN[st->B[r+1][rzc2]^xmc2]-(int)CH_MIN[st->B[r+1][rzc2]];
            int dobj=16*d0+w1*d1;
            if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                st->P[r+1][a1i]^=1; st->P[r+1][a2i]^=1; st->T[r][rzp1]=t1n; st->T[r][rzp2]=t2n;
                st->B[r+1][rzc1]^=xmc1; st->B[r+1][rzc2]^=xmc2; obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
            }
        } else {
            int is_c=(int)(rv&1ULL); rv>>=1; int idx=(int)(rv%320ULL);
            uint8_t *arr=is_c?st->cnot[r+1]:st->dnot[r+1]; const Diff12 *rd=is_c?&C_DIFF_L[idx]:&D_DIFF_L[idx];
            int d1=1-2*(int)arr[idx];
            for(int k=0;k<rd->n;k++){ int rz=rd->e[k]>>5; d1+=(int)L4_COST[st->B[r+1][rz]^(rd->e[k]&31)]-(int)L4_COST[st->B[r+1][rz]]; }
            int dobj=16*d1;
            if(dobj<=0 || ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<fs_exp(-(double)dobj*inv_T)){
                arr[idx]^=1; for(int k=0;k<rd->n;k++) st->B[r+1][rd->e[k]>>5]^=(uint8_t)(rd->e[k]&31);
                obj+=dobj; if(obj<best_obj){best_obj=obj;g_best=*st;}
            }
        }
    }
    *st=g_best;
}

static void polish_boundary(State *st, int r, uint64_t steps, double ts, double te, uint64_t *rng){
    int is_last=(r==R_FIX-1);
    recompute_full(st); g_best=*st;
    double p_acc[24], log_r=fs_log(te/ts);
    uint8_t sc_fm[320]={0}, sc_seen[320]={0}; uint16_t sc_rz[320];
    for(uint64_t it=0;it<steps;it++){
        if((it&4095ULL)==0){ double inv_T=1.0/(ts*fs_exp(log_r*((double)it/(double)steps))); for(int d=1;d<24;d++) p_acc[d]=fs_exp(-(double)d*inv_T); }
        uint64_t rv=xrng(rng); int mv=(int)(rv&15ULL); rv>>=4; int delta=0;
        if(mv<4){
            int cz=(int)(rv&63ULL); rv>>=6; int x1=(int)(rv%5ULL); rv/=5ULL; int x2=(x1+1+(int)(rv&3ULL))%5; rv>>=2;
            int y1=(int)(rv%5ULL); rv/=5ULL; int y2=(y1+1+(int)(rv&3ULL))%5;
            uint8_t xmp=(uint8_t)((1u<<x1)|(1u<<x2)); int rzp1=64*y1+cz, rzp2=64*y2+cz;
            uint8_t t1o=st->T[r-1][rzp1], t1n=t1o^xmp, t2o=st->T[r-1][rzp2], t2n=t2o^xmp;
            if(r==2){ delta+=(int)r1_cost(y1,st->b1_rows[rzp1],t1n)-(int)r1_cost(y1,st->b1_rows[rzp1],t1o)+(int)r1_cost(y2,st->b1_rows[rzp2],t2n)-(int)r1_cost(y2,st->b1_rows[rzp2],t2o); }
            else { delta+=(int)CH_COST[st->B[r-1][rzp1]][t1n]-(int)CH_COST[st->B[r-1][rzp1]][t1o]+(int)CH_COST[st->B[r-1][rzp2]][t2n]-(int)CH_COST[st->B[r-1][rzp2]][t2o]; }
            int as[4]={64*(x1+5*y1)+cz,64*(x1+5*y2)+cz,64*(x2+5*y1)+cz,64*(x2+5*y2)+cz}, nsc=0;
            for(int j=0;j<4;j++){ uint16_t rz=PI_RZ[as[j]]; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=PI_XM[as[j]]; }
            if(is_last){ for(int k=0;k<nsc;k++) if(sc_rz[k]<64&&sc_fm[sc_rz[k]]) delta+=(int)L4_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]]-(int)L4_COST[st->B[r][sc_rz[k]]]; }
            else { for(int k=0;k<nsc;k++) if(sc_fm[sc_rz[k]]) delta+=(int)CH_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]][st->T[r][sc_rz[k]]]-(int)CH_COST[st->B[r][sc_rz[k]]][st->T[r][sc_rz[k]]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                for(int j=0;j<4;j++) st->P[r][as[j]]^=1; st->T[r-1][rzp1]=t1n; st->T[r-1][rzp2]=t2n;
                for(int k=0;k<nsc;k++) st->B[r][sc_rz[k]]^=sc_fm[sc_rz[k]];
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
            for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
        } else if(mv<8){
            int cx=(int)(rv%5ULL); rv/=5ULL; int cz=(int)(rv&63ULL); rv>>=6;
            int y1=(int)(rv%5ULL); rv/=5ULL; int y2=(y1+1+(int)(rv&3ULL))%5;
            int a1i=64*(cx+5*y1)+cz, a2i=64*(cx+5*y2)+cz, rzp1=64*y1+cz, rzp2=64*y2+cz;
            uint8_t xmp=(uint8_t)(1u<<cx), t1o=st->T[r-1][rzp1], t1n=t1o^xmp, t2o=st->T[r-1][rzp2], t2n=t2o^xmp;
            if(r==2){ delta+=(int)r1_cost(y1,st->b1_rows[rzp1],t1n)-(int)r1_cost(y1,st->b1_rows[rzp1],t1o)+(int)r1_cost(y2,st->b1_rows[rzp2],t2n)-(int)r1_cost(y2,st->b1_rows[rzp2],t2o); }
            else { delta+=(int)CH_COST[st->B[r-1][rzp1]][t1n]-(int)CH_COST[st->B[r-1][rzp1]][t1o]+(int)CH_COST[st->B[r-1][rzp2]][t2n]-(int)CH_COST[st->B[r-1][rzp2]][t2o]; }
            int rzc1=PI_RZ[a1i], rzc2=PI_RZ[a2i]; uint8_t xmc1=PI_XM[a1i], xmc2=PI_XM[a2i];
            if(rzc1==rzc2){ if(!is_last||rzc1<64){ uint8_t bo=st->B[r][rzc1], bn=bo^xmc1^xmc2; delta+=is_last?((int)L4_COST[bn]-(int)L4_COST[bo]):((int)CH_COST[bn][st->T[r][rzc1]]-(int)CH_COST[bo][st->T[r][rzc1]]); } }
            else if(is_last){ if(rzc1<64) delta+=(int)L4_COST[st->B[r][rzc1]^xmc1]-(int)L4_COST[st->B[r][rzc1]]; if(rzc2<64) delta+=(int)L4_COST[st->B[r][rzc2]^xmc2]-(int)L4_COST[st->B[r][rzc2]]; }
            else { delta+=(int)CH_COST[st->B[r][rzc1]^xmc1][st->T[r][rzc1]]-(int)CH_COST[st->B[r][rzc1]][st->T[r][rzc1]]+(int)CH_COST[st->B[r][rzc2]^xmc2][st->T[r][rzc2]]-(int)CH_COST[st->B[r][rzc2]][st->T[r][rzc2]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                st->P[r][a1i]^=1; st->P[r][a2i]^=1; st->T[r-1][rzp1]=t1n; st->T[r-1][rzp2]=t2n;
                st->B[r][rzc1]^=xmc1; st->B[r][rzc2]^=xmc2; st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        } else if(mv<12){
            int rzp=(int)(rv%320ULL); rv/=320ULL; int yp=rzp>>6, zp=rzp&63, comp_c=(int)(rv&1ULL); rv>>=1;
            uint8_t dm=(rv&1ULL)?(uint8_t)(1+((rv>>1)%31ULL)):(uint8_t)(1u<<((rv>>1)%5ULL));
            uint8_t to=st->T[r-1][rzp], tn=to^dm;
            if(r==2) delta+=(int)r1_cost(yp,st->b1_rows[rzp],tn)-(int)r1_cost(yp,st->b1_rows[rzp],to);
            else delta+=(int)CH_COST[st->B[r-1][rzp]][tn]-(int)CH_COST[st->B[r-1][rzp]][to];
            int nsc=0;
            if(comp_c){
                for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; delta+=1-2*(int)st->cnot[r][64*x+zp];
                    int ai=64*(x+5*yp)+zp; uint16_t rz=PI_RZ[ai]; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=PI_XM[ai]; }
            } else {
                for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; const Diff12 *rd=is_last?&A_DIFF_L[64*(x+5*yp)+zp]:&A_DIFF[64*(x+5*yp)+zp];
                    for(int k=0;k<rd->n;k++){ uint16_t rz=rd->e[k]>>5; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=(uint8_t)(rd->e[k]&31); } }
            }
            if(is_last){ for(int k=0;k<nsc;k++) if(sc_rz[k]<64&&sc_fm[sc_rz[k]]) delta+=(int)L4_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]]-(int)L4_COST[st->B[r][sc_rz[k]]]; }
            else { for(int k=0;k<nsc;k++) if(sc_fm[sc_rz[k]]) delta+=(int)CH_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]][st->T[r][sc_rz[k]]]-(int)CH_COST[st->B[r][sc_rz[k]]][st->T[r][sc_rz[k]]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                st->T[r-1][rzp]=tn;
                for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; int ai=64*(x+5*yp)+zp; st->P[r][ai]^=1;
                    if(comp_c) st->cnot[r][64*x+zp]^=1;
                    else if(is_last){ const Diff12 *rdf=&A_DIFF[ai]; for(int k=0;k<rdf->n;k++) st->B[r][rdf->e[k]>>5]^=(uint8_t)(rdf->e[k]&31); } }
                if(comp_c||!is_last) for(int k=0;k<nsc;k++) st->B[r][sc_rz[k]]^=sc_fm[sc_rz[k]];
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
            for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
        } else if(mv<14){
            int rr=(r>=3&&(rv&1ULL))?(r-1):r; rv>>=1; int is_c=(int)(rv&1ULL); rv>>=1; int idx=(int)(rv%320ULL);
            int rl=(rr==R_FIX-1); uint8_t *arr=is_c?st->cnot[rr]:st->dnot[rr];
            const Diff12 *rd=is_c?(rl?&C_DIFF_L[idx]:&C_DIFF[idx]):(rl?&D_DIFF_L[idx]:&D_DIFF[idx]);
            delta=1-2*(int)arr[idx];
            if(rl){ for(int k=0;k<rd->n;k++) delta+=(int)L4_COST[st->B[rr][rd->e[k]>>5]^(rd->e[k]&31)]-(int)L4_COST[st->B[rr][rd->e[k]>>5]]; }
            else { for(int k=0;k<rd->n;k++) delta+=(int)CH_COST[st->B[rr][rd->e[k]>>5]^(rd->e[k]&31)][st->T[rr][rd->e[k]>>5]]-(int)CH_COST[st->B[rr][rd->e[k]>>5]][st->T[rr][rd->e[k]>>5]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                arr[idx]^=1; const Diff12 *rdf=is_c?&C_DIFF[idx]:&D_DIFF[idx];
                for(int k=0;k<rdf->n;k++) st->B[rr][rdf->e[k]>>5]^=(uint8_t)(rdf->e[k]&31);
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        } else if(r==2){
            int is_sh=(mv==15), idx=is_sh?(int)(rv%(uint64_t)g_n_sh):(int)(rv%320ULL);
            const uint16_t *arr=is_sh?&g_sh_data[g_sh_off[idx]]:&g_c_data[g_c_off[idx]];
            int len=is_sh?(g_sh_off[idx+1]-g_sh_off[idx]):(g_c_off[idx+1]-g_c_off[idx]);
            delta=is_sh?(1-2*(int)st->sh_vec[idx]):0;
            for(int k=0;k<len;k++){ int rz=arr[k]>>5, y=rz>>6; delta+=(int)r1_cost(y,st->b1_rows[rz]^(arr[k]&31),st->T[1][rz])-(int)r1_cost(y,st->b1_rows[rz],st->T[1][rz]); }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                if(is_sh) st->sh_vec[idx]^=1; else st->c_vec[idx]^=1;
                for(int k=0;k<len;k++) st->b1_rows[arr[k]>>5]^=(uint8_t)(arr[k]&31);
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        }
    }
    *st=g_best;
    if(recompute_full(st)!=g_best.cost){fprintf(stderr,"BPOLISH DRIFT\n");exit(3);}
}

static void joint_polish_sa(State *st, uint64_t steps, double ts, double te, uint64_t *rng){
    recompute_full(st); g_best=*st;
    double p_acc[24], log_r=fs_log(te/ts);
    uint8_t sc_fm[320]={0}, sc_seen[320]={0}; uint16_t sc_rz[320];
    for(uint64_t it=0;it<steps;it++){
        if((it&4095ULL)==0){ double inv_T=1.0/(ts*fs_exp(log_r*((double)it/(double)steps))); for(int d=1;d<24;d++) p_acc[d]=fs_exp(-(double)d*inv_T); }
        uint64_t rv=xrng(rng); int mv=(int)(rv&31ULL); rv>>=5; int delta=0;
        if(mv<8){
            int r=2+(int)(rv&3ULL); rv>>=2; int cz=(int)(rv&63ULL); rv>>=6;
            int x1=(int)(rv%5ULL); rv/=5ULL; int x2=(x1+1+(int)(rv&3ULL))%5; rv>>=2;
            int y1=(int)(rv%5ULL); rv/=5ULL; int y2=(y1+1+(int)(rv&3ULL))%5;
            uint8_t xmp=(uint8_t)((1u<<x1)|(1u<<x2)); int rzp1=64*y1+cz, rzp2=64*y2+cz;
            uint8_t t1o=st->T[r-1][rzp1], t1n=t1o^xmp, t2o=st->T[r-1][rzp2], t2n=t2o^xmp;
            if(r==2){ delta+=(int)r1_cost(y1,st->b1_rows[rzp1],t1n)-(int)r1_cost(y1,st->b1_rows[rzp1],t1o)+(int)r1_cost(y2,st->b1_rows[rzp2],t2n)-(int)r1_cost(y2,st->b1_rows[rzp2],t2o); }
            else { delta+=(int)CH_COST[st->B[r-1][rzp1]][t1n]-(int)CH_COST[st->B[r-1][rzp1]][t1o]+(int)CH_COST[st->B[r-1][rzp2]][t2n]-(int)CH_COST[st->B[r-1][rzp2]][t2o]; }
            int as[4]={64*(x1+5*y1)+cz,64*(x1+5*y2)+cz,64*(x2+5*y1)+cz,64*(x2+5*y2)+cz}, is_last=(r==R_FIX-1), nsc=0;
            for(int j=0;j<4;j++){ uint16_t rz=PI_RZ[as[j]]; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=PI_XM[as[j]]; }
            if(is_last){ for(int k=0;k<nsc;k++) if(sc_rz[k]<64&&sc_fm[sc_rz[k]]) delta+=(int)L4_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]]-(int)L4_COST[st->B[r][sc_rz[k]]]; }
            else { for(int k=0;k<nsc;k++) if(sc_fm[sc_rz[k]]) delta+=(int)CH_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]][st->T[r][sc_rz[k]]]-(int)CH_COST[st->B[r][sc_rz[k]]][st->T[r][sc_rz[k]]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                for(int j=0;j<4;j++) st->P[r][as[j]]^=1; st->T[r-1][rzp1]=t1n; st->T[r-1][rzp2]=t2n;
                for(int k=0;k<nsc;k++) st->B[r][sc_rz[k]]^=sc_fm[sc_rz[k]];
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
            for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
        } else if(mv<16){
            int r=2+(int)(rv&3ULL); rv>>=2; int cx=(int)(rv%5ULL); rv/=5ULL; int cz=(int)(rv&63ULL); rv>>=6;
            int y1=(int)(rv%5ULL); rv/=5ULL; int y2=(y1+1+(int)(rv&3ULL))%5;
            int a1i=64*(cx+5*y1)+cz, a2i=64*(cx+5*y2)+cz, rzp1=64*y1+cz, rzp2=64*y2+cz;
            uint8_t xmp=(uint8_t)(1u<<cx), t1o=st->T[r-1][rzp1], t1n=t1o^xmp, t2o=st->T[r-1][rzp2], t2n=t2o^xmp;
            if(r==2){ delta+=(int)r1_cost(y1,st->b1_rows[rzp1],t1n)-(int)r1_cost(y1,st->b1_rows[rzp1],t1o)+(int)r1_cost(y2,st->b1_rows[rzp2],t2n)-(int)r1_cost(y2,st->b1_rows[rzp2],t2o); }
            else { delta+=(int)CH_COST[st->B[r-1][rzp1]][t1n]-(int)CH_COST[st->B[r-1][rzp1]][t1o]+(int)CH_COST[st->B[r-1][rzp2]][t2n]-(int)CH_COST[st->B[r-1][rzp2]][t2o]; }
            int rzc1=PI_RZ[a1i], rzc2=PI_RZ[a2i], is_last=(r==R_FIX-1); uint8_t xmc1=PI_XM[a1i], xmc2=PI_XM[a2i];
            if(rzc1==rzc2){ if(!is_last||rzc1<64){ uint8_t bo=st->B[r][rzc1], bn=bo^xmc1^xmc2; delta+=is_last?((int)L4_COST[bn]-(int)L4_COST[bo]):((int)CH_COST[bn][st->T[r][rzc1]]-(int)CH_COST[bo][st->T[r][rzc1]]); } }
            else if(is_last){ if(rzc1<64) delta+=(int)L4_COST[st->B[r][rzc1]^xmc1]-(int)L4_COST[st->B[r][rzc1]]; if(rzc2<64) delta+=(int)L4_COST[st->B[r][rzc2]^xmc2]-(int)L4_COST[st->B[r][rzc2]]; }
            else { delta+=(int)CH_COST[st->B[r][rzc1]^xmc1][st->T[r][rzc1]]-(int)CH_COST[st->B[r][rzc1]][st->T[r][rzc1]]+(int)CH_COST[st->B[r][rzc2]^xmc2][st->T[r][rzc2]]-(int)CH_COST[st->B[r][rzc2]][st->T[r][rzc2]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                st->P[r][a1i]^=1; st->P[r][a2i]^=1; st->T[r-1][rzp1]=t1n; st->T[r-1][rzp2]=t2n;
                st->B[r][rzc1]^=xmc1; st->B[r][rzc2]^=xmc2; st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        } else if(mv<23){
            int r=2+(int)(rv&3ULL); rv>>=2; int rzp=(int)(rv%320ULL); rv/=320ULL;
            int yp=rzp>>6, zp=rzp&63, comp_c=(mv<20), is_last=(r==R_FIX-1);
            uint8_t to=st->T[r-1][rzp], tn;
            if(r==2){ uint8_t bm=st->b1_rows[rzp]; int kc=KC_OF_Y[yp], cv=(bm>>kc)&1; const int *xs=XS_OF_Y[yp];
                int pm=((bm>>xs[0])&1)|(((bm>>xs[1])&1)<<1)|(((bm>>xs[2])&1)<<2)|(((bm>>xs[3])&1)<<3);
                tn=C4_GOOD_T[kc][cv][pm][rv%(uint64_t)C4_GOOD_N[kc][cv][pm]]; }
            else { uint8_t pat=st->B[r-1][rzp]; tn=CH_GOOD_T[pat][rv%(uint64_t)CH_GOOD_N[pat]]; }
            uint8_t dm=to^tn; if(!dm) continue;
            if(r==2) delta+=(int)r1_cost(yp,st->b1_rows[rzp],tn)-(int)r1_cost(yp,st->b1_rows[rzp],to);
            else delta+=(int)CH_COST[st->B[r-1][rzp]][tn]-(int)CH_COST[st->B[r-1][rzp]][to];
            int nsc=0;
            if(comp_c){
                for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; delta+=1-2*(int)st->cnot[r][64*x+zp];
                    int ai=64*(x+5*yp)+zp; uint16_t rz=PI_RZ[ai]; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=PI_XM[ai]; }
            } else {
                for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; const Diff12 *rd=is_last?&A_DIFF_L[64*(x+5*yp)+zp]:&A_DIFF[64*(x+5*yp)+zp];
                    for(int k=0;k<rd->n;k++){ uint16_t rz=rd->e[k]>>5; if(!sc_seen[rz]){sc_seen[rz]=1;sc_rz[nsc++]=rz;} sc_fm[rz]^=(uint8_t)(rd->e[k]&31); } }
            }
            if(is_last){ for(int k=0;k<nsc;k++) if(sc_rz[k]<64&&sc_fm[sc_rz[k]]) delta+=(int)L4_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]]-(int)L4_COST[st->B[r][sc_rz[k]]]; }
            else { for(int k=0;k<nsc;k++) if(sc_fm[sc_rz[k]]) delta+=(int)CH_COST[st->B[r][sc_rz[k]]^sc_fm[sc_rz[k]]][st->T[r][sc_rz[k]]]-(int)CH_COST[st->B[r][sc_rz[k]]][st->T[r][sc_rz[k]]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                st->T[r-1][rzp]=tn;
                for(int x=0;x<5;x++){ if(!((dm>>x)&1)) continue; int ai=64*(x+5*yp)+zp; st->P[r][ai]^=1;
                    if(comp_c) st->cnot[r][64*x+zp]^=1;
                    else if(is_last){ const Diff12 *rdf=&A_DIFF[ai]; for(int k=0;k<rdf->n;k++) st->B[r][rdf->e[k]>>5]^=(uint8_t)(rdf->e[k]&31); } }
                if(comp_c||!is_last) for(int k=0;k<nsc;k++) st->B[r][sc_rz[k]]^=sc_fm[sc_rz[k]];
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
            for(int k=0;k<nsc;k++){sc_fm[sc_rz[k]]=0;sc_seen[sc_rz[k]]=0;}
        } else if(mv<26){
            int r=2+(int)(rv&3ULL); rv>>=2; int ai=(int)(rv%1600ULL);
            int lane=ai>>6, zi=ai&63, xi=lane%5, yi=lane/5, ci=64*xi+zi, rzp=64*yi+zi, is_last=(r==R_FIX-1);
            uint8_t to=st->T[r-1][rzp], tn=to^(uint8_t)(1u<<xi);
            delta=1-2*(int)st->cnot[r][ci];
            if(r==2) delta+=(int)r1_cost(yi,st->b1_rows[rzp],tn)-(int)r1_cost(yi,st->b1_rows[rzp],to);
            else delta+=(int)CH_COST[st->B[r-1][rzp]][tn]-(int)CH_COST[st->B[r-1][rzp]][to];
            int rzc=PI_RZ[ai]; uint8_t xmc=PI_XM[ai];
            if(!is_last) delta+=(int)CH_COST[st->B[r][rzc]^xmc][st->T[r][rzc]]-(int)CH_COST[st->B[r][rzc]][st->T[r][rzc]];
            else if(rzc<64) delta+=(int)L4_COST[st->B[r][rzc]^xmc]-(int)L4_COST[st->B[r][rzc]];
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                st->P[r][ai]^=1; st->cnot[r][ci]^=1; st->T[r-1][rzp]=tn; st->B[r][rzc]^=xmc;
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        } else if(mv<28){
            int r=2+(int)(rv&3ULL); rv>>=2; int ai=(int)(rv%1600ULL);
            int lane=ai>>6, zi=ai&63, xi=lane%5, yi=lane/5, rzp=64*yi+zi, is_last=(r==R_FIX-1);
            uint8_t to=st->T[r-1][rzp], tn=to^(uint8_t)(1u<<xi);
            if(r==2) delta+=(int)r1_cost(yi,st->b1_rows[rzp],tn)-(int)r1_cost(yi,st->b1_rows[rzp],to);
            else delta+=(int)CH_COST[st->B[r-1][rzp]][tn]-(int)CH_COST[st->B[r-1][rzp]][to];
            const Diff12 *rd=is_last?&A_DIFF_L[ai]:&A_DIFF[ai];
            if(is_last){ for(int k=0;k<rd->n;k++) delta+=(int)L4_COST[st->B[r][rd->e[k]>>5]^(rd->e[k]&31)]-(int)L4_COST[st->B[r][rd->e[k]>>5]]; }
            else { for(int k=0;k<rd->n;k++) delta+=(int)CH_COST[st->B[r][rd->e[k]>>5]^(rd->e[k]&31)][st->T[r][rd->e[k]>>5]]-(int)CH_COST[st->B[r][rd->e[k]>>5]][st->T[r][rd->e[k]>>5]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                st->P[r][ai]^=1; st->T[r-1][rzp]=tn;
                const Diff12 *rdf=&A_DIFF[ai]; for(int k=0;k<rdf->n;k++) st->B[r][rdf->e[k]>>5]^=(uint8_t)(rdf->e[k]&31);
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        } else if(mv<30){
            int r=2+(int)(rv&3ULL); rv>>=2; int is_c=(int)(rv&1ULL); rv>>=1; int idx=(int)(rv%320ULL), is_last=(r==R_FIX-1);
            uint8_t *arr=is_c?st->cnot[r]:st->dnot[r];
            const Diff12 *rd=is_c?(is_last?&C_DIFF_L[idx]:&C_DIFF[idx]):(is_last?&D_DIFF_L[idx]:&D_DIFF[idx]);
            delta=1-2*(int)arr[idx];
            if(is_last){ for(int k=0;k<rd->n;k++) delta+=(int)L4_COST[st->B[r][rd->e[k]>>5]^(rd->e[k]&31)]-(int)L4_COST[st->B[r][rd->e[k]>>5]]; }
            else { for(int k=0;k<rd->n;k++) delta+=(int)CH_COST[st->B[r][rd->e[k]>>5]^(rd->e[k]&31)][st->T[r][rd->e[k]>>5]]-(int)CH_COST[st->B[r][rd->e[k]>>5]][st->T[r][rd->e[k]>>5]]; }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                arr[idx]^=1; const Diff12 *rdf=is_c?&C_DIFF[idx]:&D_DIFF[idx];
                for(int k=0;k<rdf->n;k++) st->B[r][rdf->e[k]>>5]^=(uint8_t)(rdf->e[k]&31);
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        } else {
            int is_sh=(mv==31), idx=is_sh?(int)(rv%(uint64_t)g_n_sh):(int)(rv%320ULL);
            const uint16_t *arr=is_sh?&g_sh_data[g_sh_off[idx]]:&g_c_data[g_c_off[idx]];
            int len=is_sh?(g_sh_off[idx+1]-g_sh_off[idx]):(g_c_off[idx+1]-g_c_off[idx]);
            delta=is_sh?(1-2*(int)st->sh_vec[idx]):0;
            for(int k=0;k<len;k++){ int rz=arr[k]>>5, y=rz>>6; delta+=(int)r1_cost(y,st->b1_rows[rz]^(arr[k]&31),st->T[1][rz])-(int)r1_cost(y,st->b1_rows[rz],st->T[1][rz]); }
            if(delta<=0 || (delta<24 && ((double)(xrng(rng)>>11)*(1.0/9007199254740992.0))<p_acc[delta])){
                if(is_sh) st->sh_vec[idx]^=1; else st->c_vec[idx]^=1;
                for(int k=0;k<len;k++) st->b1_rows[arr[k]>>5]^=(uint8_t)(arr[k]&31);
                st->cost+=delta; if(st->cost<g_best.cost) g_best=*st;
            }
        }
    }
    *st=g_best;
    if(recompute_full(st)!=g_best.cost){fprintf(stderr,"JOINT DRIFT\n");exit(3);}
}

static void greedy_polish(State *st){
    for(int pass=0;pass<30;pass++){
        int imp=0;
        for(int i=0;i<320;i++){
            int d=0; for(int k=g_c_off[i];k<g_c_off[i+1];k++){ int rz=g_c_data[k]>>5, y=rz>>6; d+=(int)r1_cost(y,st->b1_rows[rz]^(g_c_data[k]&31),st->T[1][rz])-(int)r1_cost(y,st->b1_rows[rz],st->T[1][rz]); }
            if(d<0){ st->c_vec[i]^=1; for(int k=g_c_off[i];k<g_c_off[i+1];k++) st->b1_rows[g_c_data[k]>>5]^=(uint8_t)(g_c_data[k]&31); st->cost+=d; imp=1; }
        }
        for(int i=0;i<g_n_sh;i++){
            int d=1-2*(int)st->sh_vec[i]; for(int k=g_sh_off[i];k<g_sh_off[i+1];k++){ int rz=g_sh_data[k]>>5, y=rz>>6; d+=(int)r1_cost(y,st->b1_rows[rz]^(g_sh_data[k]&31),st->T[1][rz])-(int)r1_cost(y,st->b1_rows[rz],st->T[1][rz]); }
            if(d<0){ st->sh_vec[i]^=1; for(int k=g_sh_off[i];k<g_sh_off[i+1];k++) st->b1_rows[g_sh_data[k]>>5]^=(uint8_t)(g_sh_data[k]&31); st->cost+=d; imp=1; }
        }
        for(int r=2;r<R_FIX;r++){
            int is_last=(r==R_FIX-1);
            for(int is_c=0;is_c<2;is_c++){
                uint8_t *arr=is_c?st->cnot[r]:st->dnot[r];
                for(int idx=0;idx<320;idx++){
                    const Diff12 *rd=is_c?(is_last?&C_DIFF_L[idx]:&C_DIFF[idx]):(is_last?&D_DIFF_L[idx]:&D_DIFF[idx]);
                    int d=1-2*(int)arr[idx];
                    if(is_last){ for(int k=0;k<rd->n;k++) d+=(int)L4_COST[st->B[r][rd->e[k]>>5]^(rd->e[k]&31)]-(int)L4_COST[st->B[r][rd->e[k]>>5]]; }
                    else { for(int k=0;k<rd->n;k++) d+=(int)CH_COST[st->B[r][rd->e[k]>>5]^(rd->e[k]&31)][st->T[r][rd->e[k]>>5]]-(int)CH_COST[st->B[r][rd->e[k]>>5]][st->T[r][rd->e[k]>>5]]; }
                    if(d<0){ arr[idx]^=1; const Diff12 *rdf=is_c?&C_DIFF[idx]:&D_DIFF[idx]; for(int k=0;k<rdf->n;k++) st->B[r][rdf->e[k]>>5]^=(uint8_t)(rdf->e[k]&31); st->cost+=d; imp=1; }
                }
            }
            for(int ai=0;ai<1600;ai++){
                int lane=ai>>6, zi=ai&63, xi=lane%5, yi=lane/5, ci=64*xi+zi, rzp=64*yi+zi;
                uint8_t to=st->T[r-1][rzp], tn=to^(uint8_t)(1u<<xi); int d=1-2*(int)st->cnot[r][ci];
                if(r==2) d+=(int)r1_cost(yi,st->b1_rows[rzp],tn)-(int)r1_cost(yi,st->b1_rows[rzp],to);
                else d+=(int)CH_COST[st->B[r-1][rzp]][tn]-(int)CH_COST[st->B[r-1][rzp]][to];
                int rzc=PI_RZ[ai]; uint8_t xmc=PI_XM[ai];
                if(!is_last) d+=(int)CH_COST[st->B[r][rzc]^xmc][st->T[r][rzc]]-(int)CH_COST[st->B[r][rzc]][st->T[r][rzc]];
                else if(rzc<64) d+=(int)L4_COST[st->B[r][rzc]^xmc]-(int)L4_COST[st->B[r][rzc]];
                if(d<0){ st->P[r][ai]^=1; st->cnot[r][ci]^=1; st->T[r-1][rzp]=tn; st->B[r][rzc]^=xmc; st->cost+=d; imp=1; }
            }
            for(int cx=0;cx<5;cx++) for(int cz=0;cz<64;cz++) for(int y1=0;y1<5;y1++) for(int y2=y1+1;y2<5;y2++){
                int a1i=64*(cx+5*y1)+cz, a2i=64*(cx+5*y2)+cz, rzp1=64*y1+cz, rzp2=64*y2+cz;
                uint8_t xmp=(uint8_t)(1u<<cx), t1o=st->T[r-1][rzp1], t1n=t1o^xmp, t2o=st->T[r-1][rzp2], t2n=t2o^xmp; int d=0;
                if(r==2){ d+=(int)r1_cost(y1,st->b1_rows[rzp1],t1n)-(int)r1_cost(y1,st->b1_rows[rzp1],t1o)+(int)r1_cost(y2,st->b1_rows[rzp2],t2n)-(int)r1_cost(y2,st->b1_rows[rzp2],t2o); }
                else { d+=(int)CH_COST[st->B[r-1][rzp1]][t1n]-(int)CH_COST[st->B[r-1][rzp1]][t1o]+(int)CH_COST[st->B[r-1][rzp2]][t2n]-(int)CH_COST[st->B[r-1][rzp2]][t2o]; }
                int rzc1=PI_RZ[a1i], rzc2=PI_RZ[a2i]; uint8_t xmc1=PI_XM[a1i], xmc2=PI_XM[a2i];
                if(rzc1==rzc2){ if(!is_last||rzc1<64){ uint8_t bo=st->B[r][rzc1], bn=bo^xmc1^xmc2; d+=is_last?((int)L4_COST[bn]-(int)L4_COST[bo]):((int)CH_COST[bn][st->T[r][rzc1]]-(int)CH_COST[bo][st->T[r][rzc1]]); } }
                else if(is_last){ if(rzc1<64) d+=(int)L4_COST[st->B[r][rzc1]^xmc1]-(int)L4_COST[st->B[r][rzc1]]; if(rzc2<64) d+=(int)L4_COST[st->B[r][rzc2]^xmc2]-(int)L4_COST[st->B[r][rzc2]]; }
                else { d+=(int)CH_COST[st->B[r][rzc1]^xmc1][st->T[r][rzc1]]-(int)CH_COST[st->B[r][rzc1]][st->T[r][rzc1]]+(int)CH_COST[st->B[r][rzc2]^xmc2][st->T[r][rzc2]]-(int)CH_COST[st->B[r][rzc2]][st->T[r][rzc2]]; }
                if(d<0){ st->P[r][a1i]^=1; st->P[r][a2i]^=1; st->T[r-1][rzp1]=t1n; st->T[r-1][rzp2]=t2n; st->B[r][rzc1]^=xmc1; st->B[r][rzc2]^=xmc2; st->cost+=d; imp=1; }
            }
        }
        if(!imp) break;
    }
}

static void write_hex_bits(FILE *f, const uint8_t *bits, int n){
    for(int i=0;i<n;i+=8){
        uint8_t b=0; for(int j=0;j<8;j++) if(bits[i+j]) b|=(uint8_t)(1u<<j);
        fprintf(f,"%02x",b);
    }
}
static int hex_val(char c){
    if(c>='0'&&c<='9') return c-'0';
    if(c>='a'&&c<='f') return c-'a'+10;
    if(c>='A'&&c<='F') return c-'A'+10;
    return -1;
}
static void parse_hex_bits(const char *s, uint8_t *bits, int n){
    for(int i=0;i<n;i+=8){
        int hi=hex_val(s[i/4]), lo=hex_val(s[i/4+1]);
        uint8_t b=(uint8_t)((hi<<4)|lo);
        for(int j=0;j<8;j++) bits[i+j]=(uint8_t)((b>>j)&1);
    }
}

static void save_plan(const char *path, const State *st){
    FILE *f=fopen(path,"wb"); if(!f){fprintf(stderr,"write %s fail\n",path);exit(2);}
    fprintf(f,"r6_7lane_v1\nCO ");
    write_hex_bits(f, st->c_vec, 320);
    fprintf(f,"\nR1N ");
    write_hex_bits(f, st->sh_vec, g_n_sh);
    fprintf(f,"\n");
    for(int r=2;r<R_FIX;r++){
        fprintf(f,"P %d ",r); write_hex_bits(f, st->P[r], 1600); fprintf(f,"\n");
        fprintf(f,"CN %d ",r); write_hex_bits(f, st->cnot[r], 320); fprintf(f,"\n");
        fprintf(f,"DN %d ",r); write_hex_bits(f, st->dnot[r], 320); fprintf(f,"\n");
    }
    if(fclose(f)) exit(2);
}

static void load_plan(const char *path, State *st){
    static char buf[8192];
    FILE *f=fopen(path,"rb"); if(!f){fprintf(stderr,"read %s fail\n",path);exit(2);}
    size_t n=fread(buf,1,sizeof(buf)-1,f); fclose(f); buf[n]=0;
    memset(st,0,sizeof(*st));
    char *p=buf;
    while(*p){
        char *eol=p; while(*eol && *eol!='\n') eol++;
        if(*eol=='\n') *eol++=0;
        if(p[0]=='C'&&p[1]=='O'&&p[2]==' ') parse_hex_bits(p+3, st->c_vec, 320);
        else if(p[0]=='R'&&p[1]=='1'&&p[2]=='N'&&p[3]==' ') parse_hex_bits(p+4, st->sh_vec, g_n_sh);
        else if(p[0]=='P'&&p[1]==' '){ int r=p[2]-'0'; parse_hex_bits(p+4, st->P[r], 1600); }
        else if(p[0]=='C'&&p[1]=='N'&&p[2]==' '){ int r=p[3]-'0'; parse_hex_bits(p+5, st->cnot[r], 320); }
        else if(p[0]=='D'&&p[1]=='N'&&p[2]==' '){ int r=p[3]-'0'; parse_hex_bits(p+5, st->dnot[r], 320); }
        p=eol;
    }
    recompute_full(st);
}

int main(int argc, char **argv){
    if(argc<8){ fprintf(stderr,"usage: r6_plan_opt fwd|polish ...\n"); return 2; }
    init_tables(argv[2]);
    if(strcmp(argv[1],"fwd")==0 && argc==9){
        uint64_t seed=(uint64_t)atoll(argv[3]);
        int w_r1=atoi(argv[4]), w_mid=atoi(argv[5]);
        uint64_t fwd_s=(uint64_t)atoll(argv[6]), jnt_s=(uint64_t)atoll(argv[7]);
        uint64_t rng=0x9e3779b97f4a7c15ULL^(seed*0xbf58476d1ce4e5b9ULL)^(6ULL*1234567ULL);
        memset(&g_st,0,sizeof(g_st));
        anneal_round1_lookahead(&g_st, w_r1, fwd_s, &rng);
        for(int r=2;r<=R_FIX-2;r++) anneal_round_mid(&g_st, r, w_mid, fwd_s, &rng);
        recompute_full(&g_st); greedy_polish(&g_st);
        if(jnt_s>0){ joint_polish_sa(&g_st, jnt_s, 0.65, 0.012, &rng); greedy_polish(&g_st); }
        int c=recompute_full(&g_st);
        save_plan(argv[8], &g_st);
        printf("fwd seed=%llu cost=%d pred_ops=%d\n",(unsigned long long)seed,c,c+12626);
        fprintf(stderr,"r6_plan_opt VmHWM %ld bytes\n", construction_vmhwm_bytes());
        return 0;
    }
    if(strcmp(argv[1],"polish")==0 && argc==8){
        load_plan(argv[3], &g_st);
        int c0=g_st.cost;
        uint64_t seed=(uint64_t)atoll(argv[4]);
        uint64_t b_s=(uint64_t)atoll(argv[5]), j_s=(uint64_t)atoll(argv[6]);
        uint64_t rng=0x13579bdf2468ace0ULL^(seed*0xbf58476d1ce4e5b9ULL);
        double ts=0.70+0.10*(double)(seed%6);
        for(int sw=0;sw<2;sw++){
            for(int r=R_FIX-1;r>=2;r--) polish_boundary(&g_st, r, b_s, ts, 0.015, &rng);
            for(int r=2;r<=R_FIX-1;r++) polish_boundary(&g_st, r, b_s, ts*0.65, 0.012, &rng);
            ts*=0.65;
        }
        joint_polish_sa(&g_st, j_s, 0.45, 0.010, &rng);
        greedy_polish(&g_st);
        int c1=recompute_full(&g_st);
        save_plan(argv[7], &g_st);
        printf("polish seed=%llu %d -> %d (pred_ops=%d)\n",(unsigned long long)seed,c0,c1,c1+12626);
        fprintf(stderr,"r6_plan_opt VmHWM %ld bytes\n", construction_vmhwm_bytes());
        return 0;
    }
    fprintf(stderr,"bad args\n"); return 2;
}
```

### r6_step_emit.c

```c
/* Freestanding Phase 3: streaming bounded-memory (< 500 KiB peak) normative R=6 step emitter.
 * Reads r6_tables.bin (for R1N kind/nid table) and PLAN.txt, rebuilds & exhaustively verifies
 * CHAINED_BOTH, CHI4_BOTH, LAST4, builds segments 1..5, runs lowest-free last-use allocation,
 * and streams two-address bit-packed STEP.bin. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "r6_chi_tables.h"
#include "r6_r01_graph.h"

extern long construction_vmhwm_bytes(void);

#define MAX_SH 544
#define SEG_MAX_NODES 9600
#define SEG_HT_SIZE   16384
#define NREGS_ALLOC   2040

typedef struct {
    int n_nodes;
    uint8_t op[SEG_MAX_NODES];
    int16_t a[SEG_MAX_NODES], b[SEG_MAX_NODES];
    int16_t ht[SEG_HT_SIZE];
} SegGraph;

static SegGraph g_seg;
static uint8_t  g_live[SEG_MAX_NODES];
static int32_t  g_last_node[SEG_MAX_NODES];
static int16_t  g_reg[SEG_MAX_NODES];
static int16_t  g_input_regs[1600];
static int16_t  g_seg_outs[1600];
static int16_t  g_final_outs[256];
static int32_t  g_final_last[1600];

/* Plan storage */
static uint8_t  g_c_vec[320];
static int      g_n_sh;
static uint8_t  g_sh_kind[MAX_SH];
static uint16_t g_sh_nid[MAX_SH];
static uint8_t  g_sh_vec[MAX_SH];
static uint8_t  g_P[6][1600];
static uint8_t  g_cnot[6][320];
static uint8_t  g_dnot[6][320];

static inline uint32_t cons_hash(uint8_t op, int16_t a, int16_t b){
    uint32_t k=((uint32_t)op<<28)|((uint32_t)(uint16_t)a<<14)|(uint32_t)(uint16_t)b;
    k^=k>>16; k*=0x7feb352du; k^=k>>15;
    return k&(SEG_HT_SIZE-1);
}

static void seg_init(int n_in){
    g_seg.n_nodes=n_in;
    for(int i=0;i<SEG_HT_SIZE;i++) g_seg.ht[i]=-1;
    for(int i=0;i<n_in;i++){ g_seg.op[i]=OP_IN; g_seg.a[i]=0; g_seg.b[i]=0; }
}

static int16_t seg_cons(uint8_t op, int16_t a, int16_t b){
    if(op!=OP_NOT && a>b){ int16_t t=a;a=b;b=t; }
    uint32_t h=cons_hash(op,a,b);
    while(g_seg.ht[h]!=-1){
        int16_t id=g_seg.ht[h];
        if(g_seg.op[id]==op && g_seg.a[id]==a && g_seg.b[id]==b) return id;
        h=(h+1)&(SEG_HT_SIZE-1);
    }
    if(g_seg.n_nodes>=SEG_MAX_NODES){ fprintf(stderr,"seg overflow\n"); exit(2); }
    int16_t id=(int16_t)g_seg.n_nodes++;
    g_seg.op[id]=op; g_seg.a[id]=a; g_seg.b[id]=b;
    g_seg.ht[h]=id;
    return id;
}

static Val seg_xor(Val L, Val R){
    if(L.n==NC_NODE) return (Val){R.n,(uint8_t)(R.p^L.p)};
    if(R.n==NC_NODE) return (Val){L.n,(uint8_t)(L.p^R.p)};
    if(L.n==R.n)     return (Val){NC_NODE,(uint8_t)(L.p^R.p)};
    return (Val){seg_cons(OP_XOR,L.n,R.n),(uint8_t)(L.p^R.p)};
}
static Val seg_not(Val v){
    if(v.n==NC_NODE) return v;
    return (Val){seg_cons(OP_NOT,v.n,0),(uint8_t)(v.p^1)};
}
static Val seg_and(Val L, Val R, int sel){
    if(L.n==NC_NODE) return L.p?R:(Val){NC_NODE,0};
    if(R.n==NC_NODE) return R.p?L:(Val){NC_NODE,0};
    if(L.n==R.n)     return (L.p==R.p)?L:(Val){NC_NODE,0};
    if(!L.p && !R.p) return (Val){seg_cons(OP_AND,L.n,R.n),0};
    if(L.p && R.p)   return (Val){seg_cons(OP_OR,L.n,R.n),1};
    int16_t pl=L.p?R.n:L.n, ot=L.p?L.n:R.n;
    if(sel){ Val neg=seg_not((Val){pl,0}); return (Val){seg_cons(OP_OR,neg.n,ot),1}; }
    int16_t t=seg_cons(OP_AND,pl,ot);
    return seg_xor((Val){pl,0},(Val){t,0});
}

static void emit_chi4_row(const Val row[5], int kc, Chi4Entry e, Val out[5]){
    int xs[4]={(kc+1)%5,(kc+2)%5,(kc+3)%5,(kc+4)%5};
    int x0=xs[0],x1=xs[1],x2=xs[2],x3=xs[3], cv=row[kc].p;
    Val vals[5], cvn[5]; for(int i=0;i<5;i++) vals[i]=row[i];
    for(int i=0;i<4;i++) if((e.sub>>i)&1) vals[xs[i]]=seg_not(vals[xs[i]]);
    Val r2, r3;
    if(cv==0){ r2=vals[x2]; r3=seg_xor(vals[x3],vals[x0]); }
    else { r2=seg_xor(vals[x2],(Val){vals[x3].n,(uint8_t)(vals[x3].p^1)}); r3=vals[x3]; }
    if((e.midm>>x2)&1) r2=seg_not(r2);
    cvn[x2]=r2;
    out[x2]=((e.postm>>x2)&1)?seg_not(r2):r2;
    out[x3]=((e.postm>>x3)&1)?seg_not(r3):r3;
    int tr_x0=e.tricks&1, tr_kc=(e.tricks>>1)&1, tr_x1=(e.tricks>>2)&1;

    Val s2=tr_x1?cvn[x2]:vals[x2];
    Val t1=seg_and((Val){s2.n,(uint8_t)(s2.p^1)}, vals[x3], (e.sel>>0)&1);
    Val r1=seg_xor(vals[x1],t1); if((e.midm>>x1)&1) r1=seg_not(r1);
    cvn[x1]=r1; out[x1]=((e.postm>>x1)&1)?seg_not(r1):r1;

    Val s1=tr_x0?cvn[x1]:vals[x1];
    Val t0=seg_and((Val){s1.n,(uint8_t)(s1.p^1)}, vals[x2], (e.sel>>1)&1);
    Val r0=seg_xor(vals[x0],t0); if((e.midm>>x0)&1) r0=seg_not(r0);
    cvn[x0]=r0; out[x0]=((e.postm>>x0)&1)?seg_not(r0):r0;

    Val s0=tr_kc?cvn[x0]:vals[x0];
    Val tk=seg_and((Val){s0.n,(uint8_t)(s0.p^1)}, vals[x1], (e.sel>>2)&1);
    Val rk=(Val){tk.n,(uint8_t)(tk.p^cv)};
    out[kc]=((e.postm>>kc)&1)?seg_not(rk):rk;
}

static void emit_chained_row(const Val row[5], ChainedEntry e, Val out[5]){
    Val vals[5], chv[5]; for(int i=0;i<5;i++) vals[i]=row[i];
    for(int x=0;x<5;x++) if((e.sub>>x)&1) vals[x]=seg_not(vals[x]);
    int ord[5]; chain_order5(e.tricks,ord);
    for(int s=0;s<5;s++){
        int x=ord[s];
        Val first=((e.tricks>>x)&1)?chv[(x+1)%5]:vals[(x+1)%5];
        Val term=seg_and((Val){first.n,(uint8_t)(first.p^1)}, vals[(x+2)%5], (e.sel>>x)&1);
        Val res=seg_xor(vals[x],term);
        if((e.midm>>x)&1) res=seg_not(res);
        chv[x]=res;
        out[x]=((e.postm>>x)&1)?seg_not(res):res;
    }
}

static void emit_last4_row(const Val row[5], Last4Entry e, Val out[4]){
    Val vals[5]; for(int i=0;i<5;i++) vals[i]=row[i];
    for(int x=0;x<5;x++) if((e.sub>>x)&1) vals[x]=seg_not(vals[x]);
    for(int x=3;x>=0;x--){
        int tr=(x<3)?((e.tricks>>x)&1):0;
        Val first=tr?out[x+1]:vals[(x+1)%5];
        Val term=seg_and((Val){first.n,(uint8_t)(first.p^1)}, vals[(x+2)%5], (e.sel>>x)&1);
        out[x]=seg_xor(vals[x],term);
    }
}

/* Build segment 1 (R0 + R1) into g_seg, populate g_seg_outs[1600] */
static void build_seg1(void){
    uint64_t co[5]={0,0,0,0,0};
    for(int k=0;k<5;k++) for(int b=0;b<64;b++) if(g_c_vec[64*k+b]) co[k]|=1ULL<<b;
    build_r01_lin_graph(co);
    int N=g_lin.n_nodes;
    uint8_t live_lin[LIN_MAX_NODES]={0}, is_leaf[LIN_MAX_NODES]={0}, is_dag[LIN_MAX_NODES]={0};
    for(int i=0;i<g_n_sh;i++) if(g_sh_vec[i]){
        if(g_sh_kind[i]==0) is_leaf[g_sh_nid[i]]=1; else is_dag[g_sh_nid[i]]=1;
    }
    for(int idx=0;idx<1600;idx++) if(g_b1_lin[idx].n!=NC_NODE) live_lin[g_b1_lin[idx].n]=1;
    for(int nid=N-1;nid>=256;nid--) if(live_lin[nid]){ live_lin[g_lin.a[nid]]=1; live_lin[g_lin.b[nid]]=1; }

    seg_init(256);
    Val nmap[LIN_MAX_NODES];
    for(int i=0;i<256;i++) nmap[i]=(Val){(int16_t)i,0};
    for(int nid=256;nid<N;nid++){
        if(!live_lin[nid]) continue;
        Val v=seg_xor(nmap[g_lin.a[nid]], nmap[g_lin.b[nid]]);
        if(is_dag[nid]) v=seg_not(v);
        nmap[nid]=v;
    }
    static Val B1[1600]; static int16_t leaf_cache[LIN_MAX_NODES];
    for(int i=0;i<N;i++) leaf_cache[i]=-1;
    for(int idx=0;idx<1600;idx++){
        int16_t on=g_b1_lin[idx].n; uint8_t op=g_b1_lin[idx].p;
        if(on==NC_NODE){ B1[idx]=(Val){NC_NODE,op}; }
        else {
            Val mv=nmap[on]; uint8_t cp=(uint8_t)(op^mv.p);
            if(is_leaf[on]){
                if(leaf_cache[on]==-1) leaf_cache[on]=seg_not((Val){mv.n,0}).n;
                B1[idx]=(Val){leaf_cache[on],(uint8_t)(cp^1)};
            } else B1[idx]=(Val){mv.n,cp};
        }
    }
    static Val s2[1600];
    for(int y=0;y<5;y++) for(int z=0;z<64;z++){
        Val row[5], built[5];
        for(int x=0;x<5;x++) row[x]=B1[64*(x+5*y)+z];
        int kc=KC_OF_Y[y], cv=row[kc].p; const int *xs=XS_OF_Y[y];
        int pm=(row[xs[0]].p)|(row[xs[1]].p<<1)|(row[xs[2]].p<<2)|(row[xs[3]].p<<3);
        int tgt=0; for(int x=0;x<5;x++) tgt|=(g_P[2][64*(x+5*y)+z]<<x);
        if(y==0 && ((RC[1]>>z)&1ULL)) tgt^=1;
        emit_chi4_row(row, kc, g_chi4_both[kc][cv][pm][tgt], built);
        for(int x=0;x<5;x++) s2[64*(x+5*y)+z]=built[x];
    }
    for(int z=0;z<64;z++) s2[z].p^=(uint8_t)((RC[1]>>z)&1ULL);
    for(int i=0;i<1600;i++){
        if(s2[i].p!=g_P[2][i]){ fprintf(stderr,"P[2] mismatch at %d\n",i); exit(2); }
        g_seg_outs[i]=s2[i].n;
    }
}

/* Build segment r (r in 2..5) into g_seg, populate g_seg_outs and optional pd[4] */
static void build_seg_mid(int r, uint64_t pd_out[4]){
    int last=(r==5);
    seg_init(1600);
    static Val st[1600], col[320], del[320]; static uint8_t has_c[320], has_d[320];
    memset(has_c,0,sizeof(has_c)); memset(has_d,0,sizeof(has_d));
    for(int q=0;q<1600;q++) st[q]=(Val){(int16_t)q,g_P[r][q]};
    #define MAKEC(X,Z) do { int _ci=64*(X)+(Z); if(!has_c[_ci]){ Val _v=st[_ci]; for(int _y=1;_y<5;_y++) _v=seg_xor(_v,st[64*((X)+5*_y)+(Z)]); if(g_cnot[r][_ci]) _v=seg_not(_v); col[_ci]=_v; has_c[_ci]=1; } } while(0)
    #define MAKED(X,Z) do { int _di=64*(X)+(Z); if(!has_d[_di]){ int _lx=((X)+4)%5,_lz=(Z),_rx=((X)+1)%5,_rz=((Z)-1)&63; MAKEC(_lx,_lz); MAKEC(_rx,_rz); Val _v=seg_xor(col[64*_lx+_lz],col[64*_rx+_rz]); if(g_dnot[r][_di]) _v=seg_not(_v); del[_di]=_v; has_d[_di]=1; } } while(0)
    if(!last){
        for(int x=0;x<5;x++) MAKEC(x,63);
        for(int z=0;z<64;z++){
            if(z<63) for(int x=0;x<5;x++) MAKEC(x,z);
            for(int x=0;x<5;x++) MAKED(x,z);
        }
    }
    static Val nxt[1600]; for(int i=0;i<1600;i++) nxt[i]=st[i];
    for(int yo=0;yo<(last?1:5);yo++) for(int z=0;z<64;z++){
        Val row[5]; int pat=0;
        for(int xo=0;xo<5;xo++){
            int y=xo, x=(3*yo+xo)%5, zz=(z-RHO[x+5*y])&63;
            MAKED(x,zz);
            row[xo]=seg_xor(st[64*(x+5*y)+zz], del[64*x+zz]);
            pat|=(row[xo].p<<xo);
        }
        if(!last){
            int tgt=0; for(int xo=0;xo<5;xo++) tgt|=(g_P[r+1][64*(xo+5*yo)+z]<<xo);
            if(yo==0 && ((RC[r]>>z)&1ULL)) tgt^=1;
            Val built[5]; emit_chained_row(row, g_ch_both[pat][tgt], built);
            for(int xo=0;xo<5;xo++) nxt[64*(xo+5*yo)+z]=built[xo];
        } else {
            Val built[4]; emit_last4_row(row, g_last4[pat], built);
            for(int xo=0;xo<4;xo++) nxt[64*(xo+5*yo)+z]=built[xo];
        }
    }
    #undef MAKEC
    #undef MAKED
    for(int z=0;z<64;z++) nxt[z].p^=(uint8_t)((RC[r]>>z)&1ULL);
    int n_out=last?256:1600;
    for(int i=0;i<n_out;i++) g_seg_outs[i]=nxt[i].n;
    if(last && pd_out){
        for(int l=0;l<4;l++){
            uint64_t v=0; for(int b=0;b<64;b++) if(nxt[64*l+b].p) v|=1ULL<<b;
            pd_out[l]=v;
        }
    }
}

typedef struct { FILE *out; uint64_t acc; int used; long bytes, ops, forms14, forms25, forms36, shorts, mix[4]; } Writer;
static void put_bits(Writer *w, uint64_t val, int width){
    w->acc|=val<<w->used; w->used+=width;
    while(w->used>=8){ uint8_t b=(uint8_t)w->acc; if(fwrite(&b,1,1,w->out)!=1) exit(2); w->bytes++; w->acc>>=8; w->used-=8; }
}
static void emit_ins(Writer *w, int op, int d, int a, int b){
    if(op<0||op>3||d<0||d>=2048||a<0||a>=2048||b<0||b>=2048){ fprintf(stderr,"enc overflow\n"); exit(2); }
    if(d==b && op!=3){ int t=a;a=b;b=t; }
    int same=(d==a), width; uint64_t word;
    if(same){
        word=(uint64_t)op|4ULL|((uint64_t)a<<3);
        width=(op==3)?14:25;
        if(op!=3) word|=(uint64_t)b<<14;
        w->shorts++;
    } else {
        word=(uint64_t)op|((uint64_t)d<<3)|((uint64_t)a<<14);
        width=(op==3)?25:36;
        if(op!=3) word|=(uint64_t)b<<25;
    }
    if(width==14) w->forms14++; else if(width==25) w->forms25++; else w->forms36++;
    w->ops++; w->mix[op]++;
    put_bits(w, word, width);
}

static void allocate_and_emit_seg(Writer *w, int r, int first, int n_out, int final, int *peak){
    int N=g_seg.n_nodes;
    memset(g_live,0,(size_t)N);
    for(int i=0;i<n_out;i++) g_live[g_seg_outs[i]]=1;
    for(int i=N-1;i>=first;i--){
        if(!g_live[i]) continue;
        g_live[g_seg.a[i]]=1;
        if(g_seg.op[i]!=OP_NOT) g_live[g_seg.b[i]]=1;
    }
    static int32_t last_reg_in[NREGS_ALLOC];
    for(int i=0;i<NREGS_ALLOC;i++) last_reg_in[i]=0;
    for(int i=0;i<N;i++) g_last_node[i]=0;
    for(int i=0;i<first;i++) g_reg[i]=g_input_regs[i];
    for(int i=first;i<N;i++){
        if(!g_live[i]) continue;
        int16_t o0=g_seg.a[i], o1=g_seg.b[i];
        if(o0<first) last_reg_in[g_reg[o0]]=i; else g_last_node[o0]=i;
        if(g_seg.op[i]!=OP_NOT){
            if(o1<first) last_reg_in[g_reg[o1]]=i; else g_last_node[o1]=i;
        }
    }
    static uint8_t is_out[SEG_MAX_NODES];
    static int16_t out_idx[SEG_MAX_NODES];
    memset(is_out,0,(size_t)N);
    for(int i=0;i<n_out;i++){
        int16_t o=g_seg_outs[i];
        is_out[o]=1;
        if(final) out_idx[o]=(int16_t)i;
        if(o<first) last_reg_in[g_reg[o]]=0x3fffffff; else g_last_node[o]=0x3fffffff;
    }
    uint8_t busy[NREGS_ALLOC]={0};
    for(int p=0;p<NREGS_ALLOC;p++) if(last_reg_in[p]) busy[p]=1;

    /* For r==4 (rounds-2), map node -> max final_last over all output positions carrying node */
    static int32_t max_flast[SEG_MAX_NODES];
    if(!final && r==4){
        memset(max_flast,0,(size_t)N*sizeof(int32_t));
        for(int si=0;si<n_out;si++){
            int16_t o=g_seg_outs[si];
            if(g_final_last[si]>max_flast[o]) max_flast[o]=g_final_last[si];
        }
    }

    long seg_c[4]={0,0,0,0};
    for(int i=first;i<N;i++){
        if(!g_live[i]) continue;
        uint8_t op=g_seg.op[i];
        int16_t o0=g_seg.a[i], o1=g_seg.b[i];
        int s0=g_reg[o0], s1=(op==OP_NOT)?0:g_reg[o1];
        if(o0<first){ if(last_reg_in[s0]==i) busy[s0]=0; } else { if(g_last_node[o0]==i) busy[s0]=0; }
        if(op!=OP_NOT && o1!=o0){
            if(o1<first){ if(last_reg_in[s1]==i) busy[s1]=0; } else { if(g_last_node[o1]==i) busy[s1]=0; }
        }
        int dest=-1;
        if(final && is_out[i]){
            dest=out_idx[i];
            if(busy[dest]){ fprintf(stderr,"digest dest %d busy\n",dest); exit(2); }
        } else {
            for(int phys=0;phys<NREGS_ALLOC;phys++){
                if(busy[phys]) continue;
                if(!final && r==4 && phys<256 && is_out[i] && g_final_outs[phys] < max_flast[i]) continue;
                if(final && phys<256 && g_seg_outs[phys] < g_last_node[i]) continue;
                dest=phys; break;
            }
            if(dest<0){ fprintf(stderr,"reg exhausted r%d\n",r); exit(2); }
        }
        busy[dest]=1; g_reg[i]=(int16_t)dest;
        if(dest+1>*peak) *peak=dest+1;
        int code=(op==OP_XOR)?0:((op==OP_AND)?1:((op==OP_OR)?2:3));
        emit_ins(w, code, dest, s0, s1);
        seg_c[code]++;
    }
    for(int i=0;i<n_out;i++) g_input_regs[i]=g_reg[g_seg_outs[i]];
    printf("seg r=%d ops=%ld (XOR=%ld AND=%ld OR=%ld NOT=%ld)\n",r,seg_c[0]+seg_c[1]+seg_c[2]+seg_c[3],seg_c[0],seg_c[1],seg_c[2],seg_c[3]);
}

static int hex_v(char c){ return (c>='0'&&c<='9')?(c-'0'):((c>='a'&&c<='f')?(c-'a'+10):((c>='A'&&c<='F')?(c-'A'+10):0)); }
static void parse_hex(const char *s, uint8_t *bits, int n){
    for(int i=0;i<n;i+=8){ uint8_t b=(uint8_t)((hex_v(s[i/4])<<4)|hex_v(s[i/4+1])); for(int j=0;j<8;j++) bits[i+j]=(uint8_t)((b>>j)&1); }
}

int main(int argc, char **argv){
    if(argc!=4){ fprintf(stderr,"usage: r6_step_emit TABLES.bin PLAN.txt OUT.step\n"); return 2; }
    uint64_t h_ch=build_and_verify_chained_both();
    uint64_t h_c4=build_and_verify_chi4_both();
    uint64_t h_l4=build_and_verify_last4();
    /* Load sh_kind & sh_nid from r6_tables.bin */
    {
        FILE *ft=fopen(argv[1],"rb"); if(!ft) return 2;
        static uint8_t skip[1024+32+5120+320]; static uint16_t coff[321];
        if(fread(skip,1,sizeof(skip),ft)!=sizeof(skip)) return 2;
        if(fread(coff,2,321,ft)!=321) return 2;
        int ctot=coff[320];
        for(int i=0;i<ctot;i++){ uint16_t d; if(fread(&d,2,1,ft)!=1) return 2; }
        uint16_t nsh16, shtot16;
        if(fread(&nsh16,2,1,ft)!=1 || fread(&shtot16,2,1,ft)!=1) return 2;
        g_n_sh=(int)nsh16;
        if((int)fread(g_sh_kind,1,(size_t)g_n_sh,ft)!=g_n_sh) return 2;
        if((int)fread(g_sh_nid,2,(size_t)g_n_sh,ft)!=g_n_sh) return 2;
        fclose(ft);
    }
    /* Load PLAN.txt */
    {
        static char buf[8192];
        FILE *fp=fopen(argv[2],"rb"); if(!fp) return 2;
        size_t n=fread(buf,1,sizeof(buf)-1,fp); fclose(fp); buf[n]=0;
        char *p=buf;
        while(*p){
            char *eol=p; while(*eol && *eol!='\n') eol++;
            if(*eol=='\n') *eol++=0;
            if(p[0]=='C'&&p[1]=='O'&&p[2]==' ') parse_hex(p+3,g_c_vec,320);
            else if(p[0]=='R'&&p[1]=='1'&&p[2]=='N'&&p[3]==' ') parse_hex(p+4,g_sh_vec,g_n_sh);
            else if(p[0]=='P'&&p[1]==' '){ int r=p[2]-'0'; parse_hex(p+4,g_P[r],1600); }
            else if(p[0]=='C'&&p[1]=='N'&&p[2]==' '){ int r=p[3]-'0'; parse_hex(p+5,g_cnot[r],320); }
            else if(p[0]=='D'&&p[1]=='N'&&p[2]==' '){ int r=p[3]-'0'; parse_hex(p+5,g_dnot[r],320); }
            p=eol;
        }
    }
    /* Precompute Segment 5 liveness for Segment 4 lookahead */
    uint64_t pd[4]={0,0,0,0};
    build_seg_mid(5, pd);
    {
        int N=g_seg.n_nodes; memset(g_live,0,(size_t)N);
        for(int i=0;i<256;i++){ g_final_outs[i]=g_seg_outs[i]; g_live[g_seg_outs[i]]=1; }
        for(int i=N-1;i>=1600;i--) if(g_live[i]){ g_live[g_seg.a[i]]=1; if(g_seg.op[i]!=OP_NOT) g_live[g_seg.b[i]]=1; }
        memset(g_final_last,0,sizeof(g_final_last));
        for(int i=1600;i<N;i++) if(g_live[i]){
            if(g_seg.a[i]<1600) g_final_last[g_seg.a[i]]=i;
            if(g_seg.op[i]!=OP_NOT && g_seg.b[i]<1600) g_final_last[g_seg.b[i]]=i;
        }
    }

    FILE *out=fopen(argv[3],"wb"); if(!out) return 2;
    Writer w={out,0,0,0,0,0,0,0,0,{0,0,0,0}};
    int peak=256;
    for(int i=0;i<256;i++) g_input_regs[i]=(int16_t)i;
    build_seg1(); allocate_and_emit_seg(&w, 1, 256, 1600, 0, &peak);
    for(int r=2;r<=5;r++){
        build_seg_mid(r, r==5?pd:0);
        allocate_and_emit_seg(&w, r, 1600, r==5?256:1600, r==5, &peak);
    }
    if(w.used){ uint8_t b=(uint8_t)w.acc; if(fwrite(&b,1,1,out)!=1) return 2; w.bytes++; }
    if(fclose(out)) return 2;
    printf("tables_chk=%016llx,%016llx,%016llx\n",(unsigned long long)h_ch,(unsigned long long)h_c4,(unsigned long long)h_l4);
    printf("step ops=%ld peak=%d bytes=%ld forms=%ld,%ld,%ld short=%ld mix=%ld,%ld,%ld,%ld\n",
           w.ops,peak,w.bytes,w.forms14,w.forms25,w.forms36,w.shorts,w.mix[0],w.mix[1],w.mix[2],w.mix[3]);
    printf("PD %016llx %016llx %016llx %016llx\n",
           (unsigned long long)pd[0],(unsigned long long)pd[1],(unsigned long long)pd[2],(unsigned long long)pd[3]);
    fprintf(stderr,"r6_step_emit VmHWM %ld bytes\n", construction_vmhwm_bytes());
    return 0;
}
```

### r6_ctl_emit.c

```c
/* Freestanding Phase 4: parametric bounded-memory (< 120 KiB peak) native8 controller emitter
 * for the 7-lane [0,2,5,7,10,12,15] SHA3-256 r6 embedding. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern long construction_vmhwm_bytes(void);

typedef struct { uint64_t w[4]; } U256;
static U256 u256_u64(uint64_t v){ U256 r={{v,0,0,0}}; return r; }
static int  u256_eq(U256 a, U256 b){ return a.w[0]==b.w[0]&&a.w[1]==b.w[1]&&a.w[2]==b.w[2]&&a.w[3]==b.w[3]; }
static U256 u256_add1(U256 a){
    for(int i=0;i<4;i++){ if(++a.w[i]) break; }
    return a;
}
static U256 u256_shl(U256 a, int s){
    U256 r={{0,0,0,0}}; int ws=s>>6, bs=s&63;
    for(int i=0;i<4;i++){
        if(i+ws<4) r.w[i+ws]|=a.w[i]<<bs;
        if(bs && i+ws+1<4) r.w[i+ws+1]|=a.w[i]>>(64-bs);
    }
    return r;
}
static U256 u256_ceil_div64(U256 a, uint64_t d){
    U256 q={{0,0,0,0}}; uint64_t rem=0;
    for(int bit=255;bit>=0;bit--){
        uint64_t carry=rem>>63;
        rem=(rem<<1)|((a.w[bit>>6]>>(bit&63))&1ULL);
        if(carry || rem>=d){ rem-=d; q.w[bit>>6]|=1ULL<<(bit&63); }
    }
    if(rem) q=u256_add1(q);
    return q;
}
static U256 parse_hex256(const char *s){
    U256 r={{0,0,0,0}};
    while(*s){
        int v=(*s>='0'&&*s<='9')?(*s-'0'):((*s>='a'&&*s<='f')?(*s-'a'+10):((*s>='A'&&*s<='F')?(*s-'A'+10):-1));
        if(v<0) break;
        r=u256_shl(r,4); r.w[0]|=(uint64_t)v; s++;
    }
    return r;
}

enum {
    OP_XOR=0,OP_AND=1,OP_OR=2,OP_NOT=3,OP_ADD=4,OP_SUB=5,OP_SHL=6,OP_SHR=7,
    OP_EQ=8,OP_LT=9,OP_MOV=10,OP_ADDI=11,OP_SUBI=12,OP_SHLI=13,OP_SHRI=14,
    OP_ANDI=15,OP_EQI=16,OP_LTI=17,OP_MOVI=18,OP_LD=19,OP_ST=20,OP_LDA=21,
    OP_BNZ=22,OP_BZ=23,OP_JMP=24,OP_JAL=25,OP_JR=26,OP_RND=27,OP_PERM=28,OP_HALT=29
};

enum {
    R_LANE=256,R_DPM=257,R_C1=258,R_ACC=259,R_TMP=260,R_RECORD=261,R_SLOT=262,R_WORD=263,
    R_FLAG=264,R_X=265,R_Y=266,R_POINT=267,R_MASK=268,R_PTR=269,R_INDEX=270,R_ID=271,
    R_REPEATED=272,R_ONEBIT=273,
    R_NXC=274,R_IA=275,R_NX=276,R_PT2=277,R_QW=278,R_MM=279,
    R_P=280,R_Q=281,R_N=282,R_MIN=283,R_LA=284,R_LB=285,R_U=286,R_F=287,R_FP=288,R_PD=289,
    R_X0=290,R_X1=291,R_X2=292,R_X3=293,R_TQ=294,R_T1=295,R_T2=296,R_STATE=300
};

static int R_COUNTER,R_NEXT_ID,R_RHO,R_ONES,R_PREFILTER,R_HITS,R_LINK,R_LINK2,R_ZERO,NREGS;

typedef struct { uint8_t op; uint16_t d,a,b; U256 imm; } Ins;
static Ins g_ins[1400];
static int g_nins=0;

typedef struct { char name[32]; int pos; } Label;
static Label g_lbl[128];
static int g_nlbl=0;

typedef struct { int ins_idx; char target[32]; } Fixup;
static Fixup g_fix[256];
static int g_nfix=0;

static void lbl(const char *s){ int i=g_nlbl++; int k=0; while(s[k]&&k<31){g_lbl[i].name[k]=s[k];k++;} g_lbl[i].name[k]=0; g_lbl[i].pos=g_nins; }
static void em(int op,int d,int a,int b,U256 imm,const char *tgt){
    int idx=g_nins++; g_ins[idx]=(Ins){(uint8_t)op,(uint16_t)d,(uint16_t)a,(uint16_t)b,imm};
    if(tgt){ int fi=g_nfix++; g_fix[fi].ins_idx=idx; int k=0; while(tgt[k]&&k<31){g_fix[fi].target[k]=tgt[k];k++;} g_fix[fi].target[k]=0; }
}
static void em0(int op,int d,int a,int b){ em(op,d,a,b,u256_u64(0),0); }
static void emi(int op,int d,int a,uint64_t v){ em(op,d,a,0,u256_u64(v),0); }
static void emu(int op,int d,int a,U256 v){ em(op,d,a,0,v,0); }
static void jmp(const char *t){ em(OP_JMP,0,0,0,u256_u64(0),t); }
static void jal(int l,const char *t){ em(OP_JAL,l,0,0,u256_u64(0),t); }
static void jr(int l){ em0(OP_JR,0,l,0); }
static void jeqi(int a,U256 v,const char *t){ emu(OP_EQI,R_FLAG,a,v); em(OP_BNZ,0,R_FLAG,0,u256_u64(0),t); }
static void jnei(int a,U256 v,const char *t){ emu(OP_EQI,R_FLAG,a,v); em(OP_BZ,0,R_FLAG,0,u256_u64(0),t); }
static void jlti(int a,U256 v,const char *t){ emu(OP_LTI,R_FLAG,a,v); em(OP_BNZ,0,R_FLAG,0,u256_u64(0),t); }
static void jgei(int a,U256 v,const char *t){ emu(OP_LTI,R_FLAG,a,v); em(OP_BZ,0,R_FLAG,0,u256_u64(0),t); }
static void jeq(int a,int b,const char *t){ em0(OP_EQ,R_FLAG,a,b); em(OP_BNZ,0,R_FLAG,0,u256_u64(0),t); }
static void jne(int a,int b,const char *t){ em0(OP_EQ,R_FLAG,a,b); em(OP_BZ,0,R_FLAG,0,u256_u64(0),t); }
static void jlt(int a,int b,const char *t){ em0(OP_LT,R_FLAG,a,b); em(OP_BNZ,0,R_FLAG,0,u256_u64(0),t); }

static uint64_t trail_num(uint64_t idx, uint64_t S, int hb){
    return (idx%S)|((51ULL*(idx/S))<<hb);
}

static void emit_msg_state(uint64_t data){
    U256 m64=u256_u64(~0ULL), pm=u256_u64(0x0000001a00000000ULL);
    for(int w=0;w<7;w++) emi(OP_LD, R_STATE+w, R_ZERO, data+(uint64_t)w);
    emu(OP_ANDI,R_X0,R_U,m64);
    emi(OP_SHRI,R_X1,R_U,64);  emu(OP_ANDI,R_X1,R_X1,m64);
    emi(OP_SHRI,R_X2,R_U,128); emu(OP_ANDI,R_X2,R_X2,m64);
    emi(OP_SHRI,R_X3,R_U,192);
    em0(OP_XOR,R_T1,R_X0,R_X2);
    emi(OP_SHLI,R_TQ,R_X0,24); em0(OP_XOR,R_T2,R_T1,R_TQ);
    emi(OP_SHLI,R_TQ,R_X1,21); em0(OP_XOR,R_T2,R_T2,R_TQ);
    emi(OP_SHLI,R_TQ,R_X1,22); em0(OP_XOR,R_T2,R_T2,R_TQ);
    emi(OP_SHLI,R_TQ,R_X3,3);  em0(OP_XOR,R_T2,R_T2,R_TQ);
    emi(OP_SHRI,R_TQ,R_T2,64); emu(OP_ANDI,R_T2,R_T2,m64); em0(OP_XOR,R_T2,R_T2,R_TQ);
    emi(OP_SHRI,R_TQ,R_T2,4);  emu(OP_ANDI,R_TQ,R_TQ,pm);  em0(OP_XOR,R_T2,R_T2,R_TQ);
    em0(OP_XOR,R_STATE,R_STATE,R_X0);
    emi(OP_SHLI,R_TQ,R_X1,128); em0(OP_XOR,R_STATE,R_STATE,R_TQ);
    emi(OP_SHLI,R_TQ,R_T2,64);  em0(OP_XOR,R_STATE+1,R_STATE+1,R_TQ);
    em0(OP_XOR,R_TQ,R_X1,R_X3); emi(OP_SHLI,R_TQ,R_TQ,192); em0(OP_XOR,R_STATE+1,R_STATE+1,R_TQ);
    emi(OP_SHLI,R_TQ,R_X2,128); em0(OP_XOR,R_STATE+2,R_STATE+2,R_TQ);
    em0(OP_XOR,R_STATE+3,R_STATE+3,R_X3);
    em0(OP_XOR,R_TQ,R_T1,R_T2); emi(OP_SHLI,R_TQ,R_TQ,192); em0(OP_XOR,R_STATE+3,R_STATE+3,R_TQ);
}

int main(int argc, char **argv){
    if(argc!=10){ fprintf(stderr,"usage: r6_ctl_emit S LINK DPLO DK DT TB_HEX LRC_HEX HMAX_HEX OUT\n"); return 2; }
    uint64_t S=(uint64_t)atoll(argv[1]);
    int link=atoi(argv[2]), dplo=atoi(argv[3]), dk=atoi(argv[4]), dt=atoi(argv[5]);
    U256 tb=parse_hex256(argv[6]), lrc=parse_hex256(argv[7]), hmax=parse_hex256(argv[8]);
    U256 hit_abort=u256_add1(hmax), lrc_p1=u256_add1(lrc);
    U256 gap=u256_ceil_div64(lrc, S-1);
    U256 threshold=u256_shl(u256_u64((uint64_t)dt), dplo-dk);
    int hb=0; while((1ULL<<hb)<=S) hb++;
    uint64_t cap=5*S, scratch=S, walks=S+256, data=S+512;
    uint64_t home_mask=(1ULL<<hb)-1, slot_mask=(1ULL<<51)-1, key_mask=(1ULL<<50)-1;
    uint64_t limit=trail_num(cap,S,hb), next256=trail_num(256,S,hb);
    U256 mask128={{ ~0ULL, ~0ULL, 0, 0 }};

    R_COUNTER=link+1; R_NEXT_ID=link+2; R_RHO=link+3; R_ONES=link+4; R_PREFILTER=link+5;
    R_HITS=link+6; R_LINK=link+7; R_LINK2=link+8; R_ZERO=link+9; NREGS=link+12;

    lbl("start");
    em0(OP_RND,R_RHO,0,0); emi(OP_MOVI,R_NEXT_ID,0,next256); emi(OP_MOVI,R_HITS,0,0);
    emu(OP_MOVI,R_COUNTER,0,tb); emi(OP_MOVI,R_ZERO,0,0); em0(OP_NOT,R_ONES,R_ZERO,0); emi(OP_MOVI,R_PTR,0,0);
    lbl("clear");
    for(int o=0;o<8;o++) em(OP_ST,0,R_PTR,R_ZERO,u256_u64((uint64_t)o),0);
    emi(OP_ADDI,R_PTR,R_PTR,8); jlti(R_PTR,u256_u64(S+256),"clear");
    emi(OP_MOVI,R_LANE,0,0);
    lbl("initial_walks");
    em0(OP_ADD,R_POINT,R_RHO,R_LANE); emi(OP_SHLI,R_X,R_LANE,128); em(OP_ST,0,R_LANE,R_X,u256_u64(walks),0);
    jal(R_LINK,"setwalk"); emi(OP_ADDI,R_LANE,R_LANE,1); jlti(R_LANE,u256_u64(256),"initial_walks");
    jal(R_LINK,"restore_planes"); jmp("@STEP");
    lbl("loop"); jeq(R_PREFILTER,R_ONES,"continue");
    lbl("hit"); emi(OP_ADDI,R_HITS,R_HITS,1); jlti(R_HITS,hit_abort,"hit_ok"); emi(OP_HALT,0,0,10);
    lbl("hit_ok");
    /* _emit_dp_mask */
    em0(OP_OR,R_TMP,dplo,dplo+1);
    for(int pl=dplo+2;pl<240;pl++) em0(OP_OR,R_TMP,R_TMP,pl);
    em0(OP_OR,R_DPM,R_PREFILTER,R_TMP); em0(OP_NOT,R_DPM,R_DPM,0);
    int last_one=0; for(int i=0;i<dk;i++) if((dt>>(dk-1-i))&1) last_one=i;
    int first=1;
    for(int i=0;i<=last_one;i++){
        int pl=dplo-1-i; em0(OP_NOT,R_X,pl,0);
        if((dt>>(dk-1-i))&1){
            if(first){ em0(OP_AND,R_Y,R_DPM,R_X); first=0; }
            else { em0(OP_AND,R_X,R_DPM,R_X); em0(OP_OR,R_Y,R_Y,R_X); }
            if(i<last_one) em0(OP_AND,R_DPM,R_DPM,pl);
        } else em0(OP_AND,R_DPM,R_DPM,R_X);
    }
    em0(OP_MOV,R_DPM,R_Y,0);
    emu(OP_MOVI,R_C1,0,tb); em0(OP_SUB,R_C1,R_C1,R_COUNTER); emi(OP_ADDI,R_C1,R_C1,1);
    jeqi(R_DPM,u256_u64(0),"continue");
    lbl("save_planes");
    for(int pl=0;pl<256;pl++) em(OP_ST,0,R_ZERO,pl,u256_u64(scratch+(uint64_t)pl),0);
    lbl("dp_loop"); jeqi(R_DPM,u256_u64(0),"restore_after_hit");
    lbl("one_dp");
    emi(OP_MOVI,R_LANE,0,0); em0(OP_MOV,R_X,R_DPM,0);
    const int shs[8]={128,64,32,16,8,4,2,1};
    for(int i=0;i<8;i++){
        char nm[16]; snprintf(nm,sizeof(nm),"ctz_%d",i);
        U256 mk=(shs[i]==128)?mask128:((shs[i]==64)?u256_u64(~0ULL):u256_u64((1ULL<<shs[i])-1));
        emu(OP_ANDI,R_Y,R_X,mk); jnei(R_Y,u256_u64(0),nm);
        emi(OP_SHRI,R_X,R_X,(uint64_t)shs[i]); emi(OP_ADDI,R_LANE,R_LANE,(uint64_t)shs[i]); lbl(nm);
    }
    emi(OP_SUBI,R_Y,R_DPM,1); em0(OP_AND,R_DPM,R_DPM,R_Y);
    jal(R_LINK,"gather");
    lbl("record");
    emu(OP_ANDI,R_RECORD,R_ACC,u256_u64(key_mask)); emi(OP_SHLI,R_RECORD,R_RECORD,1); emi(OP_ADDI,R_RECORD,R_RECORD,1);
    em0(OP_MOV,R_REPEATED,R_RECORD,0);
    for(int sl=1;sl<5;sl++){ emi(OP_SHLI,R_X,R_RECORD,(uint64_t)(51*sl)); em0(OP_OR,R_REPEATED,R_REPEATED,R_X); }
    emi(OP_MOVI,R_SLOT,0,0);
    lbl("probe");
    emi(OP_LD,R_WORD,R_SLOT,0); em0(OP_XOR,R_WORD,R_WORD,R_REPEATED);
    for(int sl=0;sl<5;sl++){
        char nm[16]; snprintf(nm,sizeof(nm),"match_%d",sl);
        if(sl){ emi(OP_SHRI,R_Y,R_WORD,(uint64_t)(51*sl)); emu(OP_ANDI,R_X,R_Y,u256_u64(slot_mask)); }
        else emu(OP_ANDI,R_X,R_WORD,u256_u64(slot_mask));
        jeqi(R_X,u256_u64(0),nm);
    }
    emi(OP_ADDI,R_SLOT,R_SLOT,1); jnei(R_SLOT,u256_u64(S),"probe");
    lbl("insert");
    emi(OP_LD,R_ID,R_LANE,walks); emi(OP_SHRI,R_ID,R_ID,128);
    emi(OP_ANDI,R_SLOT,R_ID,home_mask); emi(OP_SHRI,R_Y,R_ID,(uint64_t)hb); em0(OP_SHL,R_X,R_RECORD,R_Y);
    emi(OP_LD,R_WORD,R_SLOT,0); em0(OP_OR,R_WORD,R_WORD,R_X); em(OP_ST,0,R_SLOT,R_WORD,u256_u64(0),0);
    lbl("insert_done");
    em0(OP_MOV,R_TMP,R_C1,0); jal(R_LINK2,"restart"); jmp("dp_loop");
    for(int sl=0;sl<5;sl++){
        char nm[16]; snprintf(nm,sizeof(nm),"match_%d",sl); lbl(nm);
        emi(OP_MOVI,R_X,0,((uint64_t)(51*sl))<<hb); em0(OP_OR,R_X,R_X,R_SLOT); jmp("match");
    }
    lbl("restore_after_hit"); jal(R_LINK,"restore_planes");
    lbl("continue"); emi(OP_SUBI,R_COUNTER,R_COUNTER,1); em(OP_BNZ,0,R_COUNTER,0,u256_u64(0),"@STEP");
    lbl("deadline"); emi(OP_HALT,0,0,12);
    lbl("restart"); jnei(R_NEXT_ID,u256_u64(limit),"restart_ok"); emi(OP_HALT,0,0,11);
    lbl("restart_ok");
    emi(OP_SHLI,R_X,R_NEXT_ID,128); em0(OP_OR,R_X,R_X,R_TMP); em(OP_ST,0,R_LANE,R_X,u256_u64(walks),0);
    em0(OP_ADD,R_POINT,R_RHO,R_NEXT_ID); emi(OP_ADDI,R_NEXT_ID,R_NEXT_ID,1);
    emi(OP_ANDI,R_X,R_NEXT_ID,home_mask); jnei(R_X,u256_u64(S),"restart_nowrap");
    emi(OP_ADDI,R_NEXT_ID,R_NEXT_ID,(51ULL<<hb)-S);
    lbl("restart_nowrap"); jal(R_LINK,"setwalk"); jr(R_LINK2);
    /* scratch routines */
    lbl("setwalk");
    emi(OP_MOVI,R_ONEBIT,0,1); em0(OP_SHL,R_ONEBIT,R_ONEBIT,R_LANE); em0(OP_NOT,R_MASK,R_ONEBIT,0);
    emi(OP_LDA,R_PTR,0,scratch); emi(OP_MOVI,R_INDEX,0,0);
    lbl("setwalk_loop");
    emi(OP_LD,R_X,R_PTR,0); em0(OP_AND,R_X,R_X,R_MASK);
    em0(OP_SHR,R_Y,R_POINT,R_INDEX); emi(OP_ANDI,R_Y,R_Y,1); em0(OP_SHL,R_Y,R_Y,R_LANE);
    em0(OP_OR,R_X,R_X,R_Y); em(OP_ST,0,R_PTR,R_X,u256_u64(0),0);
    emi(OP_ADDI,R_PTR,R_PTR,1); emi(OP_ADDI,R_INDEX,R_INDEX,1);
    jnei(R_INDEX,u256_u64(256),"setwalk_loop"); jr(R_LINK);
    lbl("gather");
    emi(OP_MOVI,R_ACC,0,0); emi(OP_LDA,R_PTR,0,scratch); emi(OP_MOVI,R_INDEX,0,0);
    lbl("gather_loop");
    emi(OP_LD,R_X,R_PTR,0); em0(OP_SHR,R_X,R_X,R_LANE); emi(OP_ANDI,R_X,R_X,1);
    em0(OP_SHL,R_X,R_X,R_INDEX); em0(OP_OR,R_ACC,R_ACC,R_X);
    emi(OP_ADDI,R_PTR,R_PTR,1); emi(OP_ADDI,R_INDEX,R_INDEX,1);
    jnei(R_INDEX,u256_u64(256),"gather_loop"); jr(R_LINK);
    lbl("restore_planes");
    for(int pl=0;pl<256;pl++) emi(OP_LD,pl,R_ZERO,scratch+(uint64_t)pl);
    jr(R_LINK);
    /* eval_f + output_message */
    lbl("eval_f"); emit_msg_state(data);
    em0(OP_PERM,0,R_STATE,0); emi(OP_LD,R_PD,R_ZERO,data+7);
    em0(OP_XOR,R_F,R_STATE,R_PD); jr(R_LINK2);
    lbl("output_message"); emit_msg_state(data); jr(R_LINK2);
    /* checkpoint replay */
    lbl("match");
    emi(OP_LD,R_LB,R_LANE,walks); emi(OP_SHRI,R_Y,R_LB,128);
    emu(OP_ANDI,R_LB,R_LB,mask128); em0(OP_SUB,R_LB,R_C1,R_LB);
    jgei(R_LB,lrc_p1,"replay_fail");
    em0(OP_ADD,R_P,R_RHO,R_X); em0(OP_ADD,R_Q,R_RHO,R_Y);
    em0(OP_MOV,R_U,R_P,0); emi(OP_MOVI,R_LA,0,0); emi(OP_MOVI,R_PTR,0,0); emi(OP_MOVI,R_NXC,0,0);
    lbl("measure");
    jne(R_LA,R_NXC,"measure_eval");
    em(OP_ST,0,R_PTR,R_U,u256_u64(0),0); emi(OP_ADDI,R_PTR,R_PTR,1); emu(OP_ADDI,R_NXC,R_NXC,gap);
    lbl("measure_eval");
    jal(R_LINK2,"eval_f"); emi(OP_ADDI,R_LA,R_LA,1); jlti(R_F,threshold,"measured");
    jgei(R_LA,lrc,"replay_fail"); em0(OP_MOV,R_U,R_F,0); jmp("measure");
    lbl("measured"); jlt(R_LA,R_LB,"align_b");
    em0(OP_SUB,R_N,R_LA,R_LB); emi(OP_MOVI,R_IA,0,0); emi(OP_MOVI,R_PT2,0,0);
    lbl("align_ckpt"); emu(OP_ADDI,R_TQ,R_IA,gap); jlt(R_N,R_TQ,"align_from_ckpt");
    em0(OP_MOV,R_IA,R_TQ,0); emi(OP_ADDI,R_PT2,R_PT2,1); jmp("align_ckpt");
    lbl("align_from_ckpt"); emi(OP_LD,R_P,R_PT2,0); emi(OP_ADDI,R_PT2,R_PT2,1); emu(OP_ADDI,R_NX,R_IA,gap); em0(OP_SUB,R_N,R_N,R_IA);
    lbl("align_a"); jeqi(R_N,u256_u64(0),"aligned_a"); em0(OP_MOV,R_U,R_P,0); jal(R_LINK2,"eval_f");
    em0(OP_MOV,R_P,R_F,0); emi(OP_SUBI,R_N,R_N,1); jmp("align_a");
    lbl("aligned_a"); em0(OP_SUB,R_IA,R_LA,R_LB); jmp("walk_segments");
    lbl("align_b"); em0(OP_SUB,R_N,R_LB,R_LA); emi(OP_MOVI,R_IA,0,0); emu(OP_MOVI,R_NX,0,gap); emi(OP_MOVI,R_PT2,0,1);
    lbl("align_b_loop"); jeqi(R_N,u256_u64(0),"walk_segments"); em0(OP_MOV,R_U,R_Q,0); jal(R_LINK2,"eval_f");
    em0(OP_MOV,R_Q,R_F,0); emi(OP_SUBI,R_N,R_N,1); jmp("align_b_loop");
    lbl("walk_segments"); jeq(R_P,R_Q,"replay_fail");
    lbl("segment"); em0(OP_LT,R_FLAG,R_NX,R_LA); em(OP_BZ,0,R_FLAG,0,u256_u64(0),"last_segment");
    em0(OP_SUB,R_MM,R_NX,R_IA); em0(OP_MOV,R_N,R_MM,0); em0(OP_MOV,R_QW,R_Q,0);
    lbl("walk_b"); em0(OP_MOV,R_U,R_QW,0); jal(R_LINK2,"eval_f"); em0(OP_MOV,R_QW,R_F,0);
    emi(OP_SUBI,R_N,R_N,1); jnei(R_N,u256_u64(0),"walk_b");
    emi(OP_LD,R_TQ,R_PT2,0); jeq(R_TQ,R_QW,"lock_loop");
    em0(OP_MOV,R_P,R_TQ,0); em0(OP_MOV,R_Q,R_QW,0); em0(OP_MOV,R_IA,R_NX,0);
    emu(OP_ADDI,R_NX,R_NX,gap); emi(OP_ADDI,R_PT2,R_PT2,1); jmp("segment");
    lbl("last_segment"); em0(OP_SUB,R_MM,R_LA,R_IA);
    lbl("lock_loop"); jeqi(R_MM,u256_u64(0),"replay_fail");
    em0(OP_MOV,R_U,R_P,0); jal(R_LINK2,"eval_f"); em0(OP_MOV,R_FP,R_F,0);
    em0(OP_MOV,R_U,R_Q,0); jal(R_LINK2,"eval_f"); jeq(R_FP,R_F,"found");
    em0(OP_MOV,R_P,R_FP,0); em0(OP_MOV,R_Q,R_F,0); emi(OP_SUBI,R_MM,R_MM,1); jmp("lock_loop");
    lbl("found");
    em0(OP_MOV,R_U,R_P,0); jal(R_LINK2,"output_message");
    for(int w=0;w<4;w++) em(OP_ST,0,R_ZERO,R_STATE+w,u256_u64(data+8+(uint64_t)w),0);
    em0(OP_MOV,R_U,R_Q,0); jal(R_LINK2,"output_message");
    for(int w=0;w<4;w++) em(OP_ST,0,R_ZERO,R_STATE+w,u256_u64(data+12+(uint64_t)w),0);
    emi(OP_HALT,0,0,1); lbl("replay_fail"); emi(OP_HALT,0,0,13);

    /* Resolve labels */
    U256 step_sent={{ ~0ULL, ~0ULL, ~0ULL, 0 }};
    for(int i=0;i<g_nfix;i++){
        if(strcmp(g_fix[i].target,"@STEP")==0){ g_ins[g_fix[i].ins_idx].imm=step_sent; }
        else {
            int found=-1;
            for(int j=0;j<g_nlbl;j++) if(strcmp(g_lbl[j].name,g_fix[i].target)==0){ found=g_lbl[j].pos; break; }
            if(found<0){ fprintf(stderr,"missing label %s\n",g_fix[i].target); return 2; }
            g_ins[g_fix[i].ins_idx].imm=u256_u64((uint64_t)found);
        }
    }

    /* Encode native8 */
    static U256 lits[64]; int nlits=0;
    FILE *out=fopen(argv[9],"wb"); if(!out) return 2;
    for(int i=0;i<g_nins;i++){
        Ins x=g_ins[i];
        int is_dir=(x.imm.w[1]==0 && x.imm.w[2]==0 && x.imm.w[3]==0 && x.imm.w[0]<(1ULL<<25));
        uint64_t flag=0, field=x.imm.w[0];
        if(!is_dir){
            int li=-1;
            for(int j=0;j<nlits;j++) if(u256_eq(lits[j],x.imm)){ li=j; break; }
            if(li<0){ li=nlits++; lits[li]=x.imm; }
            flag=1; field=(uint64_t)li;
        }
        uint64_t word=(uint64_t)x.op|(flag<<5)|((uint64_t)x.d<<6)|((uint64_t)x.a<<17)|((uint64_t)x.b<<28)|(field<<39);
        uint8_t b[8]; for(int k=0;k<8;k++) b[k]=(uint8_t)(word>>(8*k));
        if(fwrite(b,1,8,out)!=8) return 2;
    }
    for(int i=0;i<nlits;i++){
        uint8_t b[32]; for(int j=0;j<32;j++) b[j]=(uint8_t)(lits[i].w[j>>3]>>(8*(j&7)));
        if(fwrite(b,1,32,out)!=32) return 2;
    }
    if(fclose(out)) return 2;
    printf("controller instructions=%d literals=%d bytes=%d register_words=%d\n",g_nins,nlits,8*g_nins+32*nlits,NREGS);
    fprintf(stderr,"r6_ctl_emit VmHWM %ld bytes\n", construction_vmhwm_bytes());
    return 0;
}
```

### construction_prefilter.c

```c
/* Freestanding emitter for the separate native 15-OR digest prefilter. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

extern long construction_vmhwm_bytes(void);

typedef struct { FILE *out; uint64_t pending; int used; long bytes; } Writer;

static void put(Writer *w,uint64_t value,int width){
    w->pending|=value<<w->used;w->used+=width;
    while(w->used>=8){uint8_t byte=(uint8_t)w->pending;if(fwrite(&byte,1,1,w->out)!=1)exit(2);w->bytes++;w->pending>>=8;w->used-=8;}
}

int main(int argc,char **argv){
    if(argc!=3){fprintf(stderr,"usage: construction_prefilter REGISTER OUTPUT\n");return 2;}
    int d=atoi(argv[1]);if(d<0||d>=2048)return 2;FILE *out=fopen(argv[2],"wb");if(!out)return 2;Writer w={out,0,0,0};
    put(&w,2|((uint64_t)d<<3)|((uint64_t)240<<14)|((uint64_t)241<<25),36);
    for(int plane=242;plane<256;plane++)put(&w,2|4|((uint64_t)d<<3)|((uint64_t)plane<<14),25);
    if(w.used){uint8_t byte=(uint8_t)w.pending;if(fwrite(&byte,1,1,out)!=1)return 2;w.bytes++;}
    if(fclose(out)||w.bytes!=49)return 2;
    fprintf(stderr,"prefilter instructions=15 bytes=%ld register=%d VmHWM %ld bytes\n",w.bytes,d,construction_vmhwm_bytes());return 0;
}
```

### construction_verify.c

```c
/* Freestanding construction-time parser/verifier for the stored step image. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
extern long construction_vmhwm_bytes(void);
typedef struct{FILE *file;uint8_t buffer[4096];size_t length,index;uint64_t bits;int available;long bytes;} Reader;
static int next_byte(Reader *r){if(r->index==r->length){r->length=fread(r->buffer,1,sizeof(r->buffer),r->file);r->index=0;if(!r->length)return -1;}r->bytes++;return r->buffer[r->index++];}
static uint64_t take(Reader *r,int width){while(r->available<width){int value=next_byte(r);if(value<0){fprintf(stderr,"short native step\n");exit(2);}r->bits|=(uint64_t)(unsigned)value<<r->available;r->available+=8;}uint64_t result=r->bits&(((uint64_t)1<<width)-1);r->bits>>=width;r->available-=width;return result;}
int main(int argc,char **argv){
    if(argc!=3){fprintf(stderr,"usage: construction_verify PROGRAM INSTRUCTIONS\n");return 2;}long instructions=atoi(argv[2]);FILE *file=fopen(argv[1],"rb");if(!file)return 2;
    Reader r={0};r.file=file;long forms14=0,forms25=0,forms36=0,shorts=0,mix[4]={0,0,0,0};int high=0;
    for(long i=0;i<instructions;i++){
        int op=(int)take(&r,2),same=(int)take(&r,1),d,a,b=0;if(same){a=(int)take(&r,11);d=a;shorts++;}else{d=(int)take(&r,11);a=(int)take(&r,11);}if(op!=3)b=(int)take(&r,11);
        if(op<0||op>3||d>=2048||a>=2048||b>=2048){fprintf(stderr,"native field overflow at %ld\n",i);return 2;}int width=3+(same?11:22)+(op==3?0:11);if(width==14)forms14++;else if(width==25)forms25++;else if(width==36)forms36++;else return 2;mix[op]++;
        if(d+1>high)high=d+1;if(a+1>high)high=a+1;if(b+1>high)high=b+1;
    }
    if(r.available&&r.bits){fprintf(stderr,"nonzero native padding\n");return 2;}if(next_byte(&r)>=0){fprintf(stderr,"trailing native bytes\n");return 2;}fclose(file);
    printf("instructions=%ld bytes=%ld peak=%d forms14=%ld forms25=%ld forms36=%ld short=%ld mix=%ld,%ld,%ld,%ld\n",instructions,r.bytes,high,forms14,forms25,forms36,shorts,mix[0],mix[1],mix[2],mix[3]);
    fprintf(stderr,"verify VmHWM %ld bytes\n",construction_vmhwm_bytes());return 0;
}
```

### construction_hash.c

```c
/* Freestanding streaming SHA-256 for charged construction outputs. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

extern long construction_vmhwm_bytes(void);
typedef struct{uint32_t h[8];uint64_t bits;uint8_t block[64];unsigned used;} SHA256;
static const uint32_t K[64]={
0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
static uint32_t rr(uint32_t x,unsigned n){return(x>>n)|(x<<(32-n));}
static void compress(SHA256 *s,const uint8_t b[64]){
    uint32_t w[64];for(int i=0;i<16;i++)w[i]=(uint32_t)b[4*i]<<24|(uint32_t)b[4*i+1]<<16|(uint32_t)b[4*i+2]<<8|b[4*i+3];
    for(int i=16;i<64;i++){uint32_t a=w[i-15],z=w[i-2];w[i]=(rr(z,17)^rr(z,19)^(z>>10))+w[i-7]+(rr(a,7)^rr(a,18)^(a>>3))+w[i-16];}
    uint32_t a=s->h[0],c=s->h[2],b0=s->h[1],d=s->h[3],e=s->h[4],f=s->h[5],g=s->h[6],h=s->h[7];
    for(int i=0;i<64;i++){uint32_t t1=h+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^((~e)&g))+K[i]+w[i];uint32_t t2=(rr(a,2)^rr(a,13)^rr(a,22))+((a&b0)^(a&c)^(b0&c));h=g;g=f;f=e;e=d+t1;d=c;c=b0;b0=a;a=t1+t2;}
    s->h[0]+=a;s->h[1]+=b0;s->h[2]+=c;s->h[3]+=d;s->h[4]+=e;s->h[5]+=f;s->h[6]+=g;s->h[7]+=h;
}
static void init(SHA256 *s){static const uint32_t h[8]={0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19};for(int i=0;i<8;i++)s->h[i]=h[i];s->bits=0;s->used=0;}
static void update(SHA256 *s,const uint8_t *p,size_t n){s->bits+=(uint64_t)n*8;while(n){unsigned take=64-s->used;if(take>n)take=(unsigned)n;for(unsigned i=0;i<take;i++)s->block[s->used+i]=p[i];s->used+=take;p+=take;n-=take;if(s->used==64){compress(s,s->block);s->used=0;}}}
static void finish(SHA256 *s,uint8_t out[32]){uint64_t bits=s->bits;s->block[s->used++]=0x80;if(s->used>56){while(s->used<64)s->block[s->used++]=0;compress(s,s->block);s->used=0;}while(s->used<56)s->block[s->used++]=0;for(int i=7;i>=0;i--)s->block[s->used++]=(uint8_t)(bits>>(8*i));compress(s,s->block);for(int i=0;i<8;i++)for(int j=0;j<4;j++)out[4*i+j]=(uint8_t)(s->h[i]>>(24-8*j));}
int main(int argc,char **argv){if(argc!=2){fprintf(stderr,"usage: construction_hash FILE\n");return 2;}FILE *f=fopen(argv[1],"rb");if(!f){fprintf(stderr,"open failed\n");return 2;}SHA256 s;init(&s);uint8_t buf[4096],digest[32];size_t n,total=0;while((n=fread(buf,1,sizeof(buf),f))){update(&s,buf,n);total+=n;}fclose(f);finish(&s,digest);for(int i=0;i<32;i++)printf("%02x",digest[i]);printf("  %s\n",argv[1]);fprintf(stderr,"hash bytes=%lu VmHWM %ld bytes\n",(unsigned long)total,construction_vmhwm_bytes());return 0;}
```

## Appendix C. Measured construction record

```json
{
  "address_space_limit": 1048576,
  "construction_peak_bytes": 723346,
  "emitted_artifacts": {
    "controller_bin": {
      "bytes": 8472,
      "instructions": 1007,
      "literal_count": 13,
      "sha256": "9dfd1cd4d59bd717d622908296d254a4f0a6e205c372d06fe8b131799c7f7d3d"
    },
    "prefilter_bin": {
      "bytes": 49,
      "destination": 1942,
      "operations": 15,
      "sha256": "99e02ffb2a22f6d5c1c87916e71f77301f091f05d5f281d17b77de76362f0bf6"
    },
    "step_bin": {
      "bytes": 90367,
      "operations": 25303,
      "register_peak": 1938,
      "sha256": "e25689a00d8806212d3ec479d41c070e47fa1a5f42347fe6a757fce836b6526b"
    }
  },
  "overall_peak_bytes": 1030120,
  "phases": [
    {
      "binary": "r6_tables",
      "charged_peak_bytes": 723346,
      "image": {
        "bss": 584672,
        "data": 24,
        "image": 621114,
        "text": 36418
      },
      "name": "Phase 1: CHI4_BOTH/CHAINED_BOTH/LAST4 tables and 7-lane R0+theta_1 linear graph",
      "retained_input_output_bytes": 36696,
      "seconds": 0.0427,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 655360
    },
    {
      "binary": "r6_plan_opt",
      "charged_peak_bytes": 387484,
      "image": {
        "bss": 222496,
        "data": 24,
        "image": 282715,
        "text": 60195
      },
      "name": "Phase 2A: 14 sequential forward-SA + joint-polish seeds (r6_plan_opt fwd)",
      "retained_input_output_bytes": 39233,
      "runs": 14,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 290816
    },
    {
      "binary": "r6_plan_opt",
      "charged_peak_bytes": 390021,
      "image": {
        "bss": 222496,
        "data": 24,
        "image": 282715,
        "text": 60195
      },
      "name": "Phase 2B: 14 sequential boundary+joint polish seeds (r6_plan_opt polish)",
      "retained_input_output_bytes": 41770,
      "runs": 14,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 299008
    },
    {
      "binary": "r6_plan_opt",
      "charged_peak_bytes": 390021,
      "image": {
        "bss": 222496,
        "data": 24,
        "image": 282715,
        "text": 60195
      },
      "name": "Phase 2C: 14 sequential second-pass polish seeds (r6_plan_opt polish)",
      "retained_input_output_bytes": 41770,
      "runs": 14,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 299008
    },
    {
      "binary": "r6_step_emit",
      "charged_peak_bytes": 677091,
      "image": {
        "bss": 430048,
        "data": 24,
        "image": 481955,
        "text": 51883
      },
      "name": "Phase 3: streaming two-address step emission (r6_step_emit)",
      "retained_input_output_bytes": 129600,
      "seconds": 0.6078,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 503808
    },
    {
      "binary": "construction_verify",
      "charged_peak_bytes": 168821,
      "image": {
        "bss": 4128,
        "data": 24,
        "image": 12918,
        "text": 8766
      },
      "name": "Phase 4: construction-time step parsing and field verification",
      "retained_input_output_bytes": 90367,
      "seconds": 0.0015,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 53248
    },
    {
      "binary": "construction_hash",
      "charged_peak_bytes": 169887,
      "image": {
        "bss": 4128,
        "data": 24,
        "image": 13984,
        "text": 9832
      },
      "name": "Phase 5: streaming step SHA-256",
      "retained_input_output_bytes": 90367,
      "seconds": 0.0024,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 49152
    },
    {
      "binary": "construction_prefilter",
      "charged_peak_bytes": 76718,
      "image": {
        "bss": 4128,
        "data": 24,
        "image": 11133,
        "text": 6981
      },
      "name": "Phase 6: native 15-OR prefilter emission",
      "retained_input_output_bytes": 49,
      "seconds": 0.0018,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 45056
    },
    {
      "binary": "construction_hash",
      "charged_peak_bytes": 79569,
      "image": {
        "bss": 4128,
        "data": 24,
        "image": 13984,
        "text": 9832
      },
      "name": "Phase 7: streaming prefilter SHA-256",
      "retained_input_output_bytes": 49,
      "seconds": 0.001,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 49152
    },
    {
      "binary": "r6_ctl_emit",
      "charged_peak_bytes": 180672,
      "image": {
        "bss": 76136,
        "data": 24,
        "image": 106664,
        "text": 30504
      },
      "name": "Phase 8: native8 controller emission (r6_ctl_emit)",
      "retained_input_output_bytes": 8472,
      "seconds": 0.0073,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 126976
    },
    {
      "binary": "construction_hash",
      "charged_peak_bytes": 87992,
      "image": {
        "bss": 4128,
        "data": 24,
        "image": 13984,
        "text": 9832
      },
      "name": "Phase 9: streaming controller SHA-256",
      "retained_input_output_bytes": 8472,
      "seconds": 0.001,
      "sequential": true,
      "stack_reserve": 65536,
      "vmhwm_bytes": 53248
    }
  ],
  "plan": {
    "bytes": 2537,
    "sha256": "ec40164031eb768aea03c22243871421fb8f6b9e59c158949a92a06dd67ee30a",
    "winning_chain": [
      "r6_plan_opt fwd r6_tables.bin 1 1 2 120000000 140000000 fwd_1.plan (cost=12682, pred_ops=25308)",
      "r6_plan_opt polish r6_tables.bin fwd_1.plan 202 30000000 100000000 pol_1_202.plan (cost=12678, pred_ops=25304)",
      "r6_plan_opt polish r6_tables.bin pol_1_202.plan 301 30000000 100000000 pol2_a_301.plan (cost=12677, pred_ops=25303)"
    ]
  },
  "sa_campaign_runs": [
    {
      "cost": 12682,
      "id": "fwd_1",
      "phase": "2A",
      "pred_ops": 25308,
      "seed": 1,
      "vmhwm_bytes": 290816,
      "w_mid": 2,
      "w_r1": 1
    },
    {
      "cost": 12698,
      "id": "fwd_2",
      "phase": "2A",
      "pred_ops": 25324,
      "seed": 2,
      "vmhwm_bytes": 290816,
      "w_mid": 2,
      "w_r1": 2
    },
    {
      "cost": 12698,
      "id": "fwd_3",
      "phase": "2A",
      "pred_ops": 25324,
      "seed": 3,
      "vmhwm_bytes": 290816,
      "w_mid": 3,
      "w_r1": 2
    },
    {
      "cost": 12695,
      "id": "fwd_4",
      "phase": "2A",
      "pred_ops": 25321,
      "seed": 4,
      "vmhwm_bytes": 286720,
      "w_mid": 2,
      "w_r1": 3
    },
    {
      "cost": 12694,
      "id": "fwd_5",
      "phase": "2A",
      "pred_ops": 25320,
      "seed": 5,
      "vmhwm_bytes": 290816,
      "w_mid": 3,
      "w_r1": 3
    },
    {
      "cost": 12710,
      "id": "fwd_6",
      "phase": "2A",
      "pred_ops": 25336,
      "seed": 6,
      "vmhwm_bytes": 290816,
      "w_mid": 4,
      "w_r1": 3
    },
    {
      "cost": 12690,
      "id": "fwd_7",
      "phase": "2A",
      "pred_ops": 25316,
      "seed": 7,
      "vmhwm_bytes": 290816,
      "w_mid": 3,
      "w_r1": 4
    },
    {
      "cost": 12699,
      "id": "fwd_8",
      "phase": "2A",
      "pred_ops": 25325,
      "seed": 8,
      "vmhwm_bytes": 286720,
      "w_mid": 4,
      "w_r1": 4
    },
    {
      "cost": 12703,
      "id": "fwd_9",
      "phase": "2A",
      "pred_ops": 25329,
      "seed": 9,
      "vmhwm_bytes": 286720,
      "w_mid": 3,
      "w_r1": 2
    },
    {
      "cost": 12698,
      "id": "fwd_10",
      "phase": "2A",
      "pred_ops": 25324,
      "seed": 10,
      "vmhwm_bytes": 286720,
      "w_mid": 3,
      "w_r1": 3
    },
    {
      "cost": 12687,
      "id": "fwd_11",
      "phase": "2A",
      "pred_ops": 25313,
      "seed": 11,
      "vmhwm_bytes": 290816,
      "w_mid": 2,
      "w_r1": 3
    },
    {
      "cost": 12680,
      "id": "fwd_12",
      "phase": "2A",
      "pred_ops": 25306,
      "seed": 12,
      "vmhwm_bytes": 290816,
      "w_mid": 2,
      "w_r1": 4
    },
    {
      "cost": 12686,
      "id": "fwd_13",
      "phase": "2A",
      "pred_ops": 25312,
      "seed": 13,
      "vmhwm_bytes": 290816,
      "w_mid": 3,
      "w_r1": 5
    },
    {
      "cost": 12692,
      "id": "fwd_14",
      "phase": "2A",
      "pred_ops": 25318,
      "seed": 14,
      "vmhwm_bytes": 286720,
      "w_mid": 4,
      "w_r1": 2
    },
    {
      "cost": 12679,
      "id": "pol_12_101",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25305,
      "seed": 101,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12679,
      "id": "pol_12_102",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25305,
      "seed": 102,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12680,
      "id": "pol_12_103",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25306,
      "seed": 103,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12679,
      "id": "pol_12_104",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25305,
      "seed": 104,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12680,
      "id": "pol_12_105",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25306,
      "seed": 105,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12680,
      "id": "pol_12_106",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25306,
      "seed": 106,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12680,
      "id": "pol_12_107",
      "input": "fwd_12",
      "phase": "2B",
      "pred_ops": 25306,
      "seed": 107,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12682,
      "id": "pol_1_201",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25308,
      "seed": 201,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12678,
      "id": "pol_1_202",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25304,
      "seed": 202,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12682,
      "id": "pol_1_203",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25308,
      "seed": 203,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12682,
      "id": "pol_1_204",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25308,
      "seed": 204,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12682,
      "id": "pol_1_205",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25308,
      "seed": 205,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12682,
      "id": "pol_1_206",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25308,
      "seed": 206,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12682,
      "id": "pol_1_207",
      "input": "fwd_1",
      "phase": "2B",
      "pred_ops": 25308,
      "seed": 207,
      "vmhwm_bytes": 299008
    },
    {
      "cost": 12677,
      "id": "pol2_a_301",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25303,
      "seed": 301,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12678,
      "id": "pol2_a_302",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25304,
      "seed": 302,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12677,
      "id": "pol2_a_303",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25303,
      "seed": 303,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12678,
      "id": "pol2_a_304",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25304,
      "seed": 304,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12678,
      "id": "pol2_a_305",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25304,
      "seed": 305,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12678,
      "id": "pol2_a_306",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25304,
      "seed": 306,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12678,
      "id": "pol2_a_307",
      "input": "pol_1_202",
      "phase": "2C",
      "pred_ops": 25304,
      "seed": 307,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12679,
      "id": "pol2_b_401",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25305,
      "seed": 401,
      "vmhwm_bytes": 299008
    },
    {
      "cost": 12679,
      "id": "pol2_b_402",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25305,
      "seed": 402,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12679,
      "id": "pol2_b_403",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25305,
      "seed": 403,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12679,
      "id": "pol2_b_404",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25305,
      "seed": 404,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12679,
      "id": "pol2_b_405",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25305,
      "seed": 405,
      "vmhwm_bytes": 290816
    },
    {
      "cost": 12678,
      "id": "pol2_b_406",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25304,
      "seed": 406,
      "vmhwm_bytes": 294912
    },
    {
      "cost": 12679,
      "id": "pol2_b_407",
      "input": "pol_12_102",
      "phase": "2C",
      "pred_ops": 25305,
      "seed": 407,
      "vmhwm_bytes": 290816
    }
  ],
  "search_peak_bytes": 1030120,
  "tables": {
    "c_csr_max_rows": 76,
    "chained_both": {
      "checksum": "4a9d03ce91f5a490",
      "entries": 1024,
      "truth_checks": 32768
    },
    "chi4_both": {
      "checksum": "159497b46bb9479c",
      "entries": 5120,
      "truth_checks": 81920
    },
    "clean_r1_nots": 512,
    "last4": {
      "checksum": "6bd7ff3bbb7fdcbc",
      "entries": 32,
      "truth_checks": 1024
    },
    "sh_csr_max_rows": 10,
    "tables_bin_bytes": 36696,
    "tables_bin_sha256": "4bbdb7799257e7b31bede363a16c3f1bd54a758ac570b0f3a55094e1bd6e0e57"
  }
}
```

## Appendix D. Frozen round-6 plan (`pol2_a_301.plan`)

SHA-256: `ec40164031eb768aea03c22243871421fb8f6b9e59c158949a92a06dd67ee30a` (`2537` bytes).

```text
r6_7lane_v1
CO 8975e69e39e8331a2ebec8d870a59045b53a9edef3f2c5f7f8c80fb15a91ab5e3acf5ff912efc43a
R1N 8800000001000000000000000094000a00004080008000048010004340000006000142000400a110c20140000008208000200000400800009002200004040000
P 2 84d002001a5bd898a0c4460100ae464ae6b4561188e11bc65929b97ce30776690803238eb416f34ce8600fab4328ec4520ecebfbfd9d6c0513b713f5edd73cca053213a340423a31942144640320863a00814582391454344544612008890508c654b46a37fb40c7b82a1e17f770eb27318b0482f114fa1c957921062ec924b14c1fc7d76f13ef2606874e88321bfcee6a019c5c69241269342014269a67a5307488230231dd420dad9d84d71ca4035f8e772a0cfea61916d67e7364a33ffcb0801c766400e0a4b4
CN 2 00000000022000000000010000000000000000000000010400000100040000001000000000000000
DN 2 00001008200000000000200081200000020000090000000800000800000020000860000010800000
P 3 8ba3503a0348e2f839a9a2522773cd4afc8caee546b60d0bc6745f07baa530a5027201a8588823d4c1c152b20f0cc768e2919415070b0a55ae02ac0d894828051c7e09e8fab93480917c034a30e7f5aa213e9456ce780f46501fc650313d0ed9bad14821f1559139c2e0a1a94093f3004518a38c0e8363161c483b9102454837758500140747526d3b1514046562356aa83ac468d8b8e780c082f3eb99d8c89608311595c7b1000a697191aa7a6a0c8ccd401ae0fac69eb1be8e74808a04f335a2866a0c4b11e140
CN 3 00000000000000000000000000000000000000000000000000000000000000000000000000000000
DN 3 10000000000000000080000000000200000400000000000000000000000000000000000000000000
P 4 a0507231907da5b44111a6f703f8004054070d64290471c90e2e490a6c027a0babe0502ab0838f36ca23bc78a3d82a94b2970214a7b8534035a8c3051e14550b110c41817a1e00295c68b0ec406a2cb0599f0786586b0a62d0704494c254aa7066446879071084032601b0692584541d49af9102a4af788cf16228665460706450200728443440ac080b079802070c892e9f4803aa0b8f1b87d6e0d1f9882252165080660b74514934408f6c53a4533465291f88d686443748a77031a603a802028ee833005da848
CN 4 00000000000000000000000000000000001000000000000000000000000000200000000008000000
DN 4 00000000000000400000000000000081000000000080000810000010000000040000000000000100
P 5 c7cc6a88ec19443236a05f0285c4315a22a39d3311607149811b92750004ab95d958288c783beea1237d6d10ee90971813880103893ce08a1c922036257c00878d04b4c834436a4ce367f8e9669b1d78c7c4f807b29b9194b2c13309b28ba0883209075aec604aa9090a04f061cc46c16e1448a4859c3d56b8b009871be11c44b88c1c8dd602c110077d0628c41a693ac5478232001ca6aac30281520ce49e85c990546123d34614d8201c839724db8ef2498956942999efa64fa314420120690516268062d3241a
CN 5 00000000000000000000000000000000000000000000000000000000004000000000000000000000
DN 5 00000000000000000000000000000000000000000000000000000000000000000000000000000000
```
