# Ordinary Collision Search on 6-Round SHA3-256 via 40-Passive-Row Period-32 Manifold Walk, Round-2 Flat-Folding, $\text{PG}(1,2)$ Projective Span-Collapse, and Bounded-Memory Checkpointed Distinguished Points

## 1. Target Profile, Two-Block Message Domain, and Unconditional Message Distinctness

### 1.1 Exact Target Specification (`sha3-256-r6-prefix-v1`)
This candidate targets an ordinary full 256-bit digest collision on the 6-round prefix variant of NIST FIPS-202 SHA3-256 (`target_profile = "sha3-256-r6-prefix-v1"`, `rounds = 6`, `attack_class = "ordinary-collision"`):
- **Sponge parameters and initialization**: The 1600-bit state $S = (S[0], \dots, S[24]) \in (\mathbb{F}_2^{64})^{25}$ (indexed as $S[x + 5y]$ for $x, y \in \{0, \dots, 4\}$) is initialized to the all-zero initialization vector $0^{1600}$, with rate $r = 1088$ bits ($136$ bytes, lanes $0..16$) and capacity $c = 512$ bits ($64$ bytes, lanes $17..24$).
- **FIPS-202 domain separation and multi-rate padding**: Appending the SHA-3 domain suffix `0x06` followed by `pad10*1` maps every **271-byte** message $M \in \{0,1\}^{2168}$ ($271 = 136 + 135$) to exactly **two** 136-byte blocks $B_1(M) \,\|\, B_2(M)$, where $B_1(M) = M[0..135]$ and $B_2(M) = M[136..270] \,\|\, \text{0x86}$ (since $135$ message bytes leave one trailing byte in the second rate block, where `0x06 ^ 0x80 = 0x86`).
- **Round-reduced permutation and 256-bit digest**: Each absorbed 136-byte block XORs $17$ little-endian 64-bit words into lanes $0..16$ and applies the **first six rounds** ($r \in \{0, 1, 2, 3, 4, 5\}$) of $\text{Keccak-}f[1600]$, each consisting of $\theta, \rho, \pi, \chi, \iota_r$ with official FIPS-202 round constants $\text{RC}[0..5]$. No output truncation is modified: the full 256-bit digest $H_6(M) \in \{0,1\}^{256}$ is the little-endian serialization of lanes $S[0..3]$ after absorbing $B_2(M)$.

### 1.2 Two-Block 271-Byte Walk Embedding and Unconditional Injectivity ($F_{01} = 0$)
For any 256-bit walk state $x = (x_0, x_1, x_2, x_3) \in (\mathbb{F}_2^{64})^4$ and fresh 256-bit algorithmic run salt $s_{\text{run}} \in (\mathbb{F}_2^{64})^4$, the deterministic step evaluation $F_{\text{6cpC}}(x)$ constructs a 271-byte message $M(x) = M_1(x, \text{ctr}^*(x)) \,\|\, M_2(x)$ as follows:
1. **First block $M_1(x, \text{ctr})$ ($136$ bytes)**:
    - Bytes $0..31$ (lanes $0..3$): the 256-bit walk state $x$ serialized verbatim in little-endian byte order.
    - Bytes $32..39$ (lane $4$): the 64-bit deterministic anchor counter $\text{ctr}^*(x) \ge 1$.
    - Bytes $40..71$ (lanes $5..8$): the 256-bit run salt $s_{\text{run}}$.
    - Bytes $72..135$ (lanes $9..16$): zero bytes $0^{64}$.
    Applying the 6-round permutation to $M_1(x, \text{ctr}^*(x))$ produces the chaining state $S_1(x) = \text{Keccak-}f_6(M_1(x, \text{ctr}^*(x)) \,\|\, 0^{512})$, fixing the 512-bit capacity lanes $S_1(x)[17..24]$ entering the second block.
2. **Second block $M_2(x)$ ($135$ message bytes + padded byte `0x86`)**:
    Given a 1600-bit target block-2 input state $A^{(0)}(x)$ whose capacity lanes equal $S_1(x)[17..24]$ and whose byte $135$ (top byte of lane $16$) equals $S_1(x)_{\text{byte }135} \oplus \text{0x86}$, setting $M_2(x)[0..134] = (A^{(0)}(x) \oplus S_1(x))[0..134]$ forces the post-absorption block-2 state to equal $A^{(0)}(x)$ identically. The step output is $g(x) = H_6(M(x)) \in \{0,1\}^{256}$.

**Unconditional message distinctness ($F_{01} = 0$)**: Because $M(x)[0..31] = x$ verbatim, any two distinct walk states $x_a \ne x_b$ satisfy $M(x_a)[0..31] = x_a \ne x_b = M(x_b)[0..31]$, hence $M(x_a) \ne M(x_b)$ with probability **1**. If $g(x_a) = g(x_b)$ for $x_a \ne x_b$, then $(M(x_a), M(x_b))$ is guaranteed to be a genuine distinct-message collision on `sha3-256-r6-prefix-v1`; vacuous self-collisions are impossible.

---

## 2. 40-Passive-Row Period-32 Differential Core, Round-2 Flat-Folding, and $W_{166}$ Output Manifold

### 2.1 Period-32 Fold Operator, 40-Passive-Row Preimage, and Self-Derived Round-2 Flat-Folding ($w_{2,\text{rem}} = 21$)
Define the 32-bit lane-fold operator $\Delta_{32}: (\mathbb{F}_2^{64})^{25} \to (\mathbb{F}_2^{32})^{25}$ by $\Delta_{32}(A)[x, y] = (A[x, y] \bmod 2^{32}) \oplus (A[x, y] \gg 32)$. Every linear step $L = \pi \circ \rho \circ \theta$ of $\text{Keccak-}f[1600]$ commutes with 32-bit lane rotation, while $\chi$ acts independently on each 5-bit row, so $\Delta_{32}(A) = 0$ defines a $\mathbb{Z}/32\mathbb{Z}$-symmetric subspace preserved unconditionally by $\theta, \rho, \pi, \chi$ and broken only by asymmetric round constants $\Delta_{32}(\text{RC}[r]) = (\text{RC}[r] \oplus (\text{RC}[r] \gg 32)) \bmod 2^{32}$ in lane $(0,0)$.

Our solver drives the block-2 input state $A^{(0)}$ onto a locked period-32 differential trail specified by four 25-lane 32-bit arrays (`LOCKED_dB1`, `LOCKED_dA2`, `LOCKED_dA3`, `LOCKED_dA4_PRIMARY`, totaling exactly $4 \times 25 \times 4 = 400$ bytes of nonuniform advice):
1. **Round 0 ($A^{(0)} \to A^{(1)}$) and Round 1 ($A^{(1)} \to A^{(2)}$)**:
   From `LOCKED_dB1`, startup self-derives $\theta_{32}^{-1}$ (via $\theta_{32}^{95}$), $\Delta A^{(1)} = L_{32}^{-1}(\text{LOCKED\_dB1})$, and $\Delta Z^{(0)} = \Delta A^{(1)} \oplus \Delta_{32}(\text{RC}[0])$. Across the $160$ folded 5-bit rows of Round 0, **$n_{\text{act}} = 120$ rows are active and $n_{\text{pas}} = 40$ rows are passive** ($\Delta B^{(0)} = 0$; `27 / 40` passive rows have live-output mask `lm == 31` so `has_quad == 1`), reducing the active value-constraint rank to $m_u = 101$ equations on $A^{(0)}$ ($m_d = 409$ difference equations on $600$ active $\Delta B^{(0)}$ bits and `cap_conds = 10` capacity difference parities on $\Delta_{32}(S_1[17..24])$) while expanding the pre-passive Phase-2 base nullspace to $208..218$ free columns across our virgin calibration (`Vec320`, `MAX_NBFREE = 288`). Propagating `LOCKED_dB1` to `LOCKED_dA2` in Round 1 has exact differential weight $w_1 = 141$.
2. **Round 2 ($A^{(2)} \to A^{(3)} = \text{6cp\_C}$) and Symplectic Half-Rank-1 Flat-Folding (`polar0 = 3`, $w_{2,\text{rem}} = 21$)**:
   Propagating $\Delta B^{(2)} = L_{32}(\text{LOCKED\_dA2})$ into the 6-bit column-parity state `LOCKED_dA3` ($w(\Delta A^{(3)}) = 6$) imposes $w_2 = 23$ affine conditions on $B^{(2)}_{\text{lo}}$. Pulling each condition back through $L_2 \circ \iota_1 \circ \chi_1$ onto the Round-1 DDT solution flats on $B^{(1)}_{\text{lo}}$, `init_r1_and_polar0()` self-derives at startup (`0 B` extra advice) the exact symplectic half-rank decomposition:
   - **Symplectic half-rank `0` (0-based `eq#8`, row `(y=0, z=18)`, mask `16`, `rhs=1`)**: already purely affine on $B^{(1)}_{\text{lo}}$ across the Round-1 DDT flats, yielding `1` exact linear parity `polar0[0]` and eliminating `1` Round-2 condition.
   - **Symplectic half-rank `1` (0-based `eq#18`, row `(y=4, z=7)`, mask `2`, `rhs=1`)**: affine on every touched Round-1 row except passive Round-1 row `(y=0, z=15)` (where $\text{din}_1 = 0$, $|\text{sols}| = 32$, $\text{gm} = 16$, admitting `6` canonical 16-point half-spaces of $\mathbb{F}_2^5$ on which `gm & chi_5` collapses to an exact affine form). Restricting `(y=0, z=15)` to canonical half-space `3` (`mf = 2, rf = 1`, i.e., $B^{(1)}_{\text{lo}}[1, 0, 15] = 1$, stored as `polar0[1]`) collapses `eq#18` to an exact affine parity on $B^{(1)}_{\text{lo}}$ (`polar0[2]`), trading `2` linear `B^(1)` equations in Phase 2 for eliminating `eq#18` deterministically (cutting the outer Round-2/3 survival multiplier in half).
   In `experiments/verify_r6.py`, exact 800-variable cross-row `(quad, lin, const)` degree-2 algebraic normal form (ANF) elimination over $\mathbb{F}_2$ across **all 144 RREF equations** (`141` `w1_eqs` + `polar0[0..2]`) proves unconditionally across all $2^{656}$ points of the conditioned $B^{(1)}_{\text{lo}}$ subspace that both folded equations (`eq#8` and `eq#18`) vanish identically (`quad == 0, lin == 0, const == 0`, plus `2,048 / 2,048` holdout satisfaction), while the remaining `21` equations retain full quadratic monomial rank **`21 / 21`** ($w_{2,\text{rem}} = 21$).
3. **Round 3 ($A^{(3)} \to A^{(4)} = \text{4cp\_A4}$)**:
   Propagating $\Delta B^{(3)} = L_{32}(\text{LOCKED\_dA3})$ into the 4-bit column-parity target `LOCKED_dA4_PRIMARY` (active at $(2,0,18), (2,1,18), (4,1,4), (4,2,4)$) has exact DDT weight $w_3 = 11$. Together, Rounds 2 and 3 impose **$w_{2,\text{rem}} + w_3 = 21 + 11 = 32$** remaining bit conditions (**$2^{-32}$** survival per deterministic Phase-2 hit), **directly witnessed end-to-end by two distinct-walk-state 271-byte full-production (`demo_mode = 0`) messages reaching `LOCKED_dA4_PRIMARY` and $W_{166}$** (`A4_PRODUCTION_WITNESSES` on `sid = 9500023` and `sid = 9500000`, verified through all `154` 5-round parities in `verify_r6.py`).

### 2.2 Exact $W_{166}$ Output Manifold and First-Principles Rényi-2 Entropy $H_2 = 145.853797$
When $\Delta_{32}(A^{(4)}) = \text{LOCKED\_dA4\_PRIMARY}$, $\Delta B^{(4)} = L_{32}(\text{LOCKED\_dA4\_PRIMARY})$ activates **4** folded rows out of $160$ (`(4,16), (2,24), (1,24), (4,11)`, each of DDT weight $2$, yielding an $8$-dimensional uniform affine flat at $\Delta_{32}(A^{(5)})$), while **$156$** folded rows are passive ($\Delta B^{(4)} = 0 \implies \Delta_{32}(A^{(5)}) = 0$ outside lane $(0,0)$'s $\Delta_{32}(\text{RC}[4])$). Under the linear digest-row projection $L_5|_{y=0}: \mathbb{F}_2^8 \twoheadrightarrow V \subset \mathbb{F}_2^{160}$, two column-parity-zero difference combinations ($e_{(0,1,24)} \oplus e_{(0,2,24)}$ and $e_{(4,1,24)} \oplus e_{(4,2,24)}$) map via $\pi$ exclusively to non-digest rows $y \in \{1, 3, 4\}$, forming a $2$-dimensional kernel; thus $L_5|_{y=0}$ is an exact $4$-to-$1$ surjective $\mathbb{F}_2$-linear homomorphism onto the **6-dimensional** subspace $V$ ($|V| = 2^6 = 64$), making $\Delta_{32}(B^{(5)}[0..4, y=0]) \in c_0 + V$ strictly uniform across all $64$ cosets and imposing $160 - 6 = 154$ exact 5-round linear parity constraints (defining the 166-dimensional 5-round state manifold $W_{166}$).

Furthermore, the $156 \times 5 = 780$ passive-row lower-half value bits of $A^{(5)}$ project onto $B^{(5)}_{\text{lo}}[0..4, y=0]$ with **full rank $\text{rk}_{u_5} = 160 / 160$**, making $B^{(5)}_{\text{lo}}[0..4, y=0]$ uniform over $\mathbb{F}_2^{160}$ for every coset $\delta \in c_0 + V$. On the four output digest lanes $x \in \{0,1,2,3\}$ of row $y = 0$, the exact 256-bit digest collision probability between two independent $W_{166}$ hits is given in closed form by the $32 \times 32$ 4-lane $\chi_5$ row-collision matrix
$$P_{\text{row}}(d_1, d_2) = \frac{1}{1024} \sum_{u_1, u_2 \in \mathbb{F}_2^5:\, (\chi_5(u_1) \bmod 16,\, \chi_5(u_1 \oplus d_1) \bmod 16) = (\chi_5(u_2) \bmod 16,\, \chi_5(u_2 \oplus d_2) \bmod 16)} 1$$
summed over all $64 \times 64 = 4,096$ coset pairs $(\delta^{(1)}, \delta^{(2)}) \in (c_0 + V)^2$:
$$\Pr[H_6(M) = H_6(M') \mid A^{(4)}, A'^{(4)} \in \text{4cp\_A4}] = \frac{1}{64^2} \sum_{\delta^{(1)}, \delta^{(2)} \in c_0 + V} \prod_{z=0}^{31} P_{\text{row}}(\delta^{(1)}_z, \delta^{(2)}_z) = 2^{-160} \cdot \frac{1}{64^2} \sum_{\delta^{(1)}, \delta^{(2)} \in c_0 + V} \prod_{z=0}^{31} \bigl(32 \cdot P_{\text{row}}(\delta^{(1)}_z, \delta^{(2)}_z)\bigr) = 2^{-H_2},$$
where exact rational (`Fraction`) evaluation (derived from scratch in `experiments/verify_r6.py`) yields
$$H_2 = 145.85379679710465\text{ bits} < H_{2,\text{cons}} = 145.854297\text{ bits}, \qquad M = 2^{H_{2,\text{cons}}} \approx 8.0634 \times 10^{43}$$
(and exact `Fraction` maximum single-atom mass $p_{\max} \le 4.8429 \times 10^{-41}$ proves min-entropy $H_\infty \ge 133.9231844029$ bits, so $E \cdot p_{\max} < 4.4 \times 10^{-19} \ll 10^{-18}$, unconditionally ruling out any heavy-atom birthday distortion).

### 2.3 Nonuniform Advice and Complete Offline Discovery + Tuning Ledger (`preprocessing_log2 = 38`)
- **Nonuniform advice (`nonuniform_advice_log2_bytes = 9`)**: Only the four 100-byte trail arrays (`LOCKED_dB1`, `LOCKED_dA2`, `LOCKED_dA3`, `LOCKED_dA4_PRIMARY` = **$400\text{ B} \le 512\text{ B} = 2^9\text{ B}$**) are stored as advice. Every auxiliary structure ($\theta_{32}^{-1}$, $\Delta A^{(1)}$, the 10 capacity parities, `g_md` / `g_mu`, the 141 Round-1 equations, `g_r2_eqs`, the 3 folded-R2 `polar0` equations, the R1 incidence masks, and `g_lin8`) is derived deterministically from scratch at startup by `solver_init()`.
- **Offline trail discovery, parameter tuning, & startup preprocessing (`preprocessing_log2 = 38`)**:
  1. *Backward period-32 trail discovery* (`Appendix A`): Enumerating all $10 \times 32 = 320$ 2-column 4-bit `4cp_A4` candidates $\times$ $16$ $\chi_3^{-1}$ preimages ($5,120$ Round-3 nodes, $< 2^{18}$ ops) $\to$ canonical `6cp_C` ($w_3 = 11$) $\to$ $8^6 = 262,144$ $\chi_2^{-1}$ preimages (`LOCKED_dA2`, $< 2^{26}$ ops) $\to$ bounded-depth passive-row SAT/branch-and-bound over $(\Delta Z^{(0)}, \Delta B^{(1)})$ preimages ($\le 2^{22}$ nodes at $\le 2^{12}$ Word-RAM ops/node $= 2^{34}$ ops, $< 128\text{ KiB}$ RAM) costs $< 2^{35}$ Word-RAM ops.
  2. *Disclosed 16-seed offline threshold tuning* (`5000000..5000015`, disjoint from virgin calibration `9500000..9500127`): Evaluating $8$ candidate threshold configurations across $16$ tuning seeds ($16,384$ hits/seed at $< 7 \times 10^{11}$ ops/seed in $\le 1\text{ MiB}$ RAM) costs $< 8 \times 16 \times 7 \times 10^{11} < 9.0 \times 10^{13} < 2^{46.4}$ Word-RAM ops.
  3. *Online startup `solver_init()`*: Executes $< 6 \times 10^7$ Word-RAM ops.
  Summing all three components gives $< 9.01 \times 10^{13} < 2^{48} = 281,474,976,710,656$ Word-RAM ops ($2^{48} / 1626 \approx 2^{37.3332} \le 2^{38}$ target-compressions, $> 3\times$ headroom). `sha3_r6_vow_solve()` **literally pre-charges `ops_add(OPCAT_INIT, (1ULL << 48), 0ULL)` at entry** before `solver_init()`, and both $2^{48}$ and $6 \times 10^7$ are included in `N_BUDGET` (Section 4.3).

---

## 3. Deterministic Step Function $F_{\text{6cpC}}(x)$ and Checkpointed $L = 1$ VOW Algorithm

### 3.1 Phase 1: State-Independent Canonicalization, Bit-Sliced $M_1$, `Vec256` CDCL, and Stratified Micro-Probe
Given walk state $x \in \{0,1\}^{256}$, `F_6cpC_step_ex` evaluates `select_best_anchor_multitry` starting from $\text{ctr} = 1$:
1. **State-independent RREF canonicalization & replay timers**: At entry to `F_6cpC_step_ex` (before computing `step_stop` from `S_CAP`) and before capturing `p1_start_ops` in `select_best_anchor_multitry`, `canonicalize_md_mu_rref()` reduces `g_md` ($409$ rows) and `g_mu` ($101$ rows) in place (`0 B` backup RAM) to their unique canonical RREF (charging dirty swaps/XORs $\le 4.5 \times 10^4$ ops to `g_ops_total` while anchoring both `step_stop` and `p1_start_ops` *post-canonicalization*, so anchor selection, Phase-1 stopping thresholds at `K_sat = 2,200`, and step outputs are **100% invariant to incoming `g_md` / `g_mu` pivot state** during VOW replays, verified directly in `--full-check`).
2. **256-way bit-sliced $M_1$ pre-filter and `Vec256` 1-UIP CDCL + EGauss solver**: Counters are scanned in aligned 256-lane batches via `compute_m1_batch256` inside `g_ws.m1` (`112,640 B <= sizeof(Phase2HalfGapWS)`, `0 B` extra `.bss`), testing all $10$ capacity parities across $256$ counters simultaneously (`~485` Word-RAM ops/counter, verified bit-exact across $8,192$ lanes in `--full-check`). Passing counters enter `phase1_solve_r0_batch` (`max_confl = 16,384` initially and `fast_confl = 256` thereafter, `w2_bias_mode = 2`), amplifying low-weight $S_1$ states ($w_0 \le 339$ once `found_any && strict_s1`) up to `msol = 6` distinct $\Delta B^{(0)}$ branches via root-level (`lv = 1`) $\Delta B^{(0)}$ flips.
3. **`Vec320` 288-column pre-passive nullspace and 2-coset `8,192`-hit stratified micro-probe**: Up to $K_{\text{sat}} = 2,200$ satisfiable $S_1$ states under soft Phase-1 budget $B_{\text{P1}} = 4.80 \times 10^{11}$ ops (hard cap $9.60 \times 10^{11}$ ops) with base nullspace dimension $R_{0f} \ge 209$ (initial `!found_any` fallback floor `120`; `Vec320` up to $288$ pre-passive columns, post-passive $n_{\text{orig}} \le 253$, $n_{\text{red}} \le 58$) are scored across $8$ probe families (`prng`). Qualifying anchors (`good_fams >= 2`, adaptive `best_delta_eff <= max_deff_micro`) run an out-of-sample micro-probe (`mrng`) up to $8,192$ hits across up to $160$ sub-families (`pas_cosets = 2`, `n_try_pas = 24`, `fam_hit_cap = 1,024`), computing shift-only `div_u64_shift_bs` (`0` mul/div) and exiting early around `est_cost_th = 2,400`.

### 3.2 Phase 2: Coordinate Descent, Cross-Coset Disjointness, $\text{PG}(1,2)$ Hypergraph MVC, and M4R Round-2 Filter
On the selected anchor, `phase2_scan_families` scans up to $B_{\text{anc}} = 2^{34} = 17,179,869,184$ coset sub-families per anchor (`max_anc_rot = 64` fallback) under adaptive gap limit $\Delta_{\text{lim}}(\Delta_{\text{eff}})$:
1. **Best-of-48 + 1-pass Coordinate Descent (`DC`), within-family 8-coset disjointness, & live-quad projection**: Best-of-48 greedy passive flat selection is polished by a 1-pass Coordinate Descent sweep (skipping `best_radd[dci] == 0` rows), shaving $2..4$ passive pivots across **8 `polar0`-invariant affine cosets** (`K_COSET_PAS = 8`). Because upper-triangular RREF on `q1_mix` (`n_q1_piv >= 35` from the `27` `lm == 31` passive rows) is invertible over $\mathbb{F}_2$ on the independent `U_bfree[ppivs]` pivot columns, enforcing `seen_q1m` uniqueness on `rmask & q1_mask` across `sub = 0..7` guarantees **unconditionally pairwise disjoint affine cosets** $u_0 + \text{span}(V_u)$ in $\mathbb{F}_2^{536}$ within each outer passive basis. After RREF of the $144$ Round-1/folded-R2 equations (`q_vec_all` in `C_bs[256..383]`), only live quadratic forms (`live_qm`) are projected onto `U_z[0..n_red-1]`.
2. **$\text{PG}(1,2)$ 3-direction hypergraph MVC, span-collapse, & tree-depth linear pruning**: Using $X \cdot Y \equiv (X \oplus Y \oplus 1) \cdot Y$ over $\mathbb{F}_2$, peeling and fractional hypergraph vertex-cover scoring (`pc = 2..5+`) branch on $\{m_1,\, m_2,\, m_1 \oplus m_2\} = \text{PG}(1, 2)$, selecting the optimal prefix maximizing $\min(12, n_y - n_{\text{rem\_lin}}) - n_{\text{rem}}$. All non-branched quads falling inside $\text{span}(z_1\text{\_basis})$ (`q1_y == 0U`) collapse immediately out of `eq_cur` into `rem_peel_smask` and depth-indexed linear equations `depth_lin_head[0..m]`, which `dfs_halfgap` eliminates inside the DFS tree to prune dead subtrees early.
3. **Interleaved 6-bit `Y_mat + ylut`, `256`/`4,096`-way leaf kernels & stationary low-yield guard**: Leaves dispatch across `actual_fv == 0` (scalar 1-point), `1 <= actual_fv <= 5` (`256`-lane multi-leaf batch `flush_leaf_batch256`), and `actual_fv >= 6` (`eval_fv = min(actual_fv, 12)`, `0` duplicate witnesses within a coset), building `Y_mat` and `ylut[5][64]` in one interleaved 6-bit chunk pass and running quarter-unrolled `Vec256` kernels (`n_out in 0..4`) with multi-survivor (`<= 4` / `<= 8`) early `eval_leaf_1pt_ylut` handoff and a stationary leaf-yield guard (`fl >= 384` at `< 1/4` or `fl >= 1024` at `< 9/16` hits/leaf on `rot < 2`).
4. **Compact `r2q_z[256]` queue + 8-bit SWAR Method-of-Four-Russians Round-2 filter (`~320` ops/hit)**: `push_r2_survivor_u` enqueues 64-bit `z` coordinates (flushed before every coset update), and `load_z_to_st_lo_m4r` expands `U_z` in 8-bit chunks via `T[0..255]` (`C_lo[256..511]`) and 3-stage SWAR $8 \times 8$ byte-transposes into 32-slice folded 3-round Keccak (`23` sorted R2 parities). Survivors pass full 64-bit scalar Round-2/3 verification (`LOCKED_dA3` and `LOCKED_dA4_PRIMARY`), returning $g(x) = H_6(M(x))$ upon hitting $W_{166}$.

### 3.3 Checkpointed $L = 1$ Open-Addressed Distinguished-Point Controller ($J = 112$) and Literal Zero-Overshoot Cap
`run_vow_controller_seeded` (`sha3_r6_vow_solve`) executes a serial ($L = 1$, zero cross-walk bit-slicing) van Oorschot-Wiener (1999) search with **zero-eviction open-addressed linear probing**:
- **Fresh algorithmic random coins & salted DP table (`U = 77,824`, `max_trails = U`)**: Draws two uniform 256-bit words (`g_run_salt`, `g_dp_salt`). Under `vow_mix_dp` ($1,658$ ops), $x$ is distinguished iff $(m_2 \& 3) = 0$ and $m_1 < 610$ ($\theta = 610 \cdot 2^{-66} \approx 8.2672 \times 10^{-18}$), indexing `uint64_t g_dp_table[77824]` (`622,592 B`: `20`-bit `tid` + `44`-bit `tag44`, `25`-try bit-disjoint mod-19 home slot). Because `c.max_trails = DP_SLOTS = 77,824` and each trail performs at most one DP table lookup before terminating (`break`), **at most $U = 77,824$ table lookups can occur in ANY execution** (even if tags match, alias, or merge), each probing $\le U$ slots at $8$ ops/probe plus $\le 1$ insert ($8$ ops), making **$16 U^2 = 96,905,199,616$ ops an unconditional deterministic bound over all executions**.
- **112-checkpoint bracketed replay & literal zero-overshoot `N_BUDGET` enforcement**: Each trail records up to $J = 112$ checkpoints (`4,480 B`) spaced by $W = 31,250,000,000,000,000$ steps, capping trail length at $L_{\text{RC}} = J W = 3,500,000,000,000,000,000$ ($L_{\text{RC}} \theta \approx 28.935$, so a simple DP-free path of length $L_{\text{RC}}$ has comparator probability $(1 - \theta)^{L_{\text{RC}}} \approx 2.715 \times 10^{-13}$) and bounding replay on the genuine match under $\neg\text{alias}$ within $< 4 L_{\text{RC}}$ steps ($E_{\text{tot}} = E + 4 L_{\text{RC}} = 8,948,416,598,921,309,144,038$ steps for $E = 8,934,416,598,921,309,144,038$). While `S_CAP` acts as a soft per-step abort guard, `run_vow_controller_seeded` enforces **`N_BUDGET` literally with zero post-batch overshoot**: `solver_init()` + DP clear runs prior to `g_ops_budget` activation (`43,785,698` ops), and in 256-bit mode `g_ops_budget` subtracts `VOW_BUDGET_GUARD_OPS = 15,000,000` (`43,785,698 + 15,000,000 = 58,785,698 <= 60,000,000` init allowance, strictly exceeding the universal runtime single-`ops_add` maximum $\le 1.33 \times 10^7$ ops of `phase2_build_base_nullspace_ex` `~3.0e6` typical, with zero subsequent `ops_add` calls on the `g_ops_limit_hit` unwind path) and re-verifies `!u128_ge(g_ops_total, cfg->n_budget)` after the two final 6-round rehashes before returning `1` (verified in `--full-check`).

---

## 4. Resource Accounting: $\le 1\text{ MiB}$ Freestanding Memory, Packed Word-RAM Lowering, and $N = 128$ Time Bound

### 4.1 Freestanding Memory Audit (`memory_log2_bytes = 20`) and Packed 256-Bit Word-RAM Lowering
Compiled as a pure portable freestanding C99 object (`gcc -std=c99 -Os -Wall -Wextra -Werror -fno-builtin -ffreestanding -mno-stack-arg-probe -fstack-usage -DFREESTANDING_BUILD -c sha3_r6_vow_v3.c`, `0` warnings, `0` unresolved external symbols), `size` and `-fstack-usage` (`vow_v3_final_free.su`) establish a strict worst-case memory upper bound below $1\text{ MiB} = 1,048,576\text{ B}$ (`0` dynamic/VLA frames, `0` malloc):

| Memory Component | Exact Size (Bytes) | Verification Source |
| :--- | ---: | :--- |
| Code & read-only constants (`.text` + `.rodata`, incl. `400 B` trail advice) | `97,388` | `size vow_v3_final_free.o` (`text`) |
| Initialized static data (`.data`) | `64` | `size vow_v3_final_free.o` (`data`) |
| Uninitialized static workspace (`.bss`: `622,592 B` DP table + `4,544 B` `J=112` ckpts/salts + R0/R1/R2/LUTs + `g_ws` union `p1`/`p2`/`m1`) | `898,720` | `size vow_v3_final_free.o` (`bss`) |
| **Total Static Footprint (`static_total`)** | **`996,172`** | `972.82 KiB` |
| Deepest bounded-recursion call-chain stack (`sha3_r6_vow_solve` (`560 B`) + `vow_step_once` (`144 B`) + `F_6cpC_step_ex` (`1,328 B`) + `phase2_scan_families` (`32,128 B`) + `dfs_halfgap` (`6,256 B`) + `dfs_eval_leaf` (`3,360 B`) + `flush_leaf_batch256` (`464 B`) + `check_live_witness` (`880 B`) + `flush_r2_keccak_bs256` (`1,232 B`) + `keccak_f1600_rounds` (`272 B`) + `keccak_L64` (`40 B`), summing `23 x 272 B = 6,256 B` for `m <= 22`) | **`46,664`** | Complete call-graph sum over `vow_v3_final_free.su` |
| **Total Static + Worst-Case Stack Memory** | **`1,042,836`** | **$\le 1,048,576\text{ B}$ (`5,740 B` headroom below `1 MiB`)** |

Because `1,042,836 <= 2^20`, `memory_log2_bytes = 20` ($0$ scalar penalty). Disassembly of `-Os` (`21,385` instructions) and `-O2` (`39,713` instructions) freestanding objects confirms **`0` variable `imul`/`mul` and `0` `div`/`idiv` instructions** (reproducible directly via `gcc` + `size` + `objdump -d` commands in Appendix B). Under `collision-frontier-v5` (256-bit machine words), key inner primitives lower to explicit 256-bit Word-RAM instruction counts bounded by their charged weights (including batch counter maintenance):
- **`v256_dot240` across `V_t[0..n_red-1]` (`12` ops charged per dot product)**: High bits $\ge n_{\text{orig}}$ of `V_t[r]` are zero. Evaluating `4` dot products `a & V_t[4k + 0..3]` in parallel in 256-bit registers takes `4` 256-bit loads + `4` 256-bit `AND`s (`8` ops), `12` shifts/XORs/masks packing the four 64-bit lane reductions `(lo128 ^ hi128)` and `(lo64 ^ hi64)` into one 4-lane 256-bit word, `6` ops (`v ^= v >> 32; v ^= v >> 16; v ^= v >> 8`) folding all `4` lanes simultaneously, and `16` ops (`4` byte extracts + `g_par8` loads + bit insertions into `lm`) $= 42$ ops for $4$ dot products $= \mathbf{10.5 \le 12}$ ops/dot.
- **`Vec320` `pas_reduce_vec` (`24` ops/step) & Coordinate Descent `cur_other`**: One `Vec320` reduction step inspects `w[4]` (`2` ops), locates the top nonzero 64-bit subword + `pure_msb64` (`<= 11` ops), checks `phas[msb]` (`2` ops), and when `phas[msb] == 1` executes one 256-bit `v256_xor` (`3` ops: load, xor, store) + one `w[4]` xor (`3` ops) + `prhs` xor (`2` ops) $= \mathbf{23 \le 24}$ ops/step; representing `phas` as a 288-bit `Vec320` bitmap in 256-bit Word-RAM clears and popcounts `cur_other` in $14$ ops per active DC row ($< 450$ ops per 8-coset outer family $= 56$ ops/coset, absorbed inside `((uint64_t)n_try_pas << 8) = 12,288` ops and Step 2's `NB << 3`).

### 4.2 Virgin-Seed $N = 128$ Calibration (`sid = 9500000..9500127`)
After freezing all engine parameters on disjoint tuning seeds (`5000000..5000015`), we benchmarked $N = 128$ contiguous unseen virgin seeds `sid = 9500000..9500127` at full compiled-in production defaults (`K_sat = 2,200`, `max_confl = 16,384`, `fast_confl = 256`, `p1_budget_ops = 4.80e11`, `p1_msol = 6`, `r0f_min = 209`, `est_cost_th = 2,400`, `n_try_pas = 48`, `pas_cosets = 8`, `nred_cap = 58`, `fold_mode = 2`, `flat_choice = 3`, `use_pas_dc = 1`, `use_pg12 = 1`), collecting `16,384` distinct live Round-0/1 + 3-equation folded-R2 hits per seed (**$2,097,152$ hits**, `2` `LOCKED_dA3` hits vs $1.00$ expected) with per-coset duplicate-`z` verification, cross-coset `q1_mask` disjointness, and full 64-bit scalar Keccak + `B^(2)` folded-R2 oracle verification active on every hit (`bad = [0, 0, 0]`).

Under `H2-r2-r3-independence` ($B_{\text{anc}} = 2^{34}$ sub-families/anchor modeled as supplying the $2^{32}$ hits of a step on the selected anchor `rot = 0`, plus $2^{11}$ `LOCKED_dA3` reconstructions + Round-3 checks at $2,126$ ops and $5,000$ DP/projection ops; note `--bench` measures a `16,384`-hit within-anchor rate extrapolated to $2^{32}$ hits under `H2`), the per-seed expected full-step cost is
$$X_i = \text{P1}_i + 2^{32} \cdot \text{oph}_i + 2^{11} \cdot (1626 + 500) + 5000.$$
Across all $128$ virgin seeds (`experiments/verify_r6.py:EMBEDDED_N128_SEEDS`):
- Unweighted mean Phase-1 work: $\overline{\text{P1}} = 5.233807e+11$ ops (mean `2544.2` SAT $S_1$ branches); mean Phase-2 work: $\overline{\text{oph}} = 5961.44$ ops/hit.
- Unweighted sample mean step cost: $\hat{\mu} = 26,127,564,587,404.07$ ops (`2.612756e+13`); sample SD: $s = 13,629,003,397,668.32$ ops ($\text{CV} = 0.5216$, $\max_i X_i / \hat{\mu} = 4.6851$).
- One-sided 99% Student-$t_{127}$ UCB: $\text{UCB}_{99,t} = 28,965,732,513,319.43$ ops; 10,000-resample deterministic bootstrap UCB: $\text{UCB}_{99,\text{boot}} = 29,200,180,567,312.26$ ops.
- **Governing 99% UCB**: $\mu_{\text{UCB99}} = \max(\text{UCB}_{99,t},\, \text{UCB}_{99,\text{boot}}) = 29,200,180,567,313.00$ ops ($\lceil \mu_{\text{UCB99}} \rceil = 29,200,180,567,313$ ops).

### 4.3 Hard Worst-Case Budget `N_BUDGET` and Conversion to Target-Compressions
Setting $\text{S\_CAP} = 1024 \cdot \lceil \mu_{\text{UCB99}} \rceil = 29,900,984,900,928,512$ ops and charging offline trail discovery + 16-seed tuning ($2^{48}$ ops), online initialization + guard band ($6 \times 10^7$ ops), the unconditional linear-probing worst-case bound over all $\le U$ trails ($16 U^2 = 96,905,199,616$ ops), all $E_{\text{tot}} = 8,948,416,598,921,309,144,038$ walk + replay steps, and a $1.0001\times$ (`10001 / 10000`) Hoeffding tail factor gives the literal zero-overshoot 128-bit budget:
$$N_{\text{BUDGET}} = \left\lceil \frac{10001}{10000} \times \bigl(2^{48} + 60,000,000 + 16 U^2 + E_{\text{tot}} \cdot \lceil \mu_{\text{UCB99}} \rceil\bigr) \right\rceil = 261321510018091103135564321388861521 < 2^{128}$$
(`VOW_N_BUDGET_FULL_HI = 14166267443940344ULL`, `VOW_N_BUDGET_FULL_LO = 4730447148896065617ULL`). Dividing by $C(6) = 1,626$:
$$\log_2\!\left(\frac{N_{\text{BUDGET}}}{1626}\right) = 106.9861976603157426\dots \le \mathbf{106.98620} = \text{time\_log2}.$$
Under `hashsmash-scalar-tm-v1`, the scalar score is $106.98620 + \max(0, 20 - 20) = \mathbf{106.98620}$. (`baseline_improved = "sha3-256-r6-nominal-v2"` is the schema-required `nominal-reference-only` organizer ID.)

---

## 5. Probability Space, 200-Digit $P_F \ge 0.39$ Certificate, and Heuristic Disclosure

### 5.1 Algorithmic Random-Coin Probability Space vs. Epistemic Calibration
Over the algorithm's **512 fresh uniform internal random coin bits** $(s_{\text{run}}, s_{\text{dp}}) \leftarrow \{0,1\}^{256} \times \{0,1\}^{256}$ drawn at run start (where any nonempty coin event has discrete resolution $2^{-512}$):
$$\Pr_{s_{\text{run}},\, s_{\text{dp}}}\bigl[\text{sha3\_r6\_vow\_solve}(s_{\text{run}}, s_{\text{dp}}) \text{ outputs } M_a \ne M_b \text{ with } H_6(M_a) = H_6(M_b) \text{ within } N_{\text{BUDGET}}\bigr] \ge 0.39.$$
We explicitly separate our two `score-critical` heuristic premises from unconditionally proved properties:
1. **`H1-random-function-model` (`score-critical`)**: Under fresh uniform coins $(s_{\text{run}}, s_{\text{dp}})$, the induced deterministic 271-byte walk $g_{s_{\text{run}}}: \{0,1\}^{256} \to W_{166}$ (selecting the first surviving $W_{166}$ hit on the deterministic anchor/coset walk, where uniform $W_{166}$ sampling has exact $H_2 = 145.853797 \le H_{2,\text{cons}} = 145.854297$) and salted DP predicate/slots achieve collision-finding coverage at least that of the ideal random-mapping comparator $F$ on effective domain size $M = 2^{145.854297}$.
2. **`H2-r2-r3-independence` (`score-critical`)**: Conditioned on passing the deterministic Round-0/1 + 3-equation folded-R2 solver (`dA1`, `LOCKED_dA2`, `eq#8`, `eq#18`), the remaining $w_{2,\text{rem}} = 21$ Round-2 and $w_3 = 11$ Round-3 DDT conditions hold jointly at rate $2^{-32}$ per hit (witnessed end-to-end by our two distinct full-production `4cp_A4 -> W_166` messages), single-anchor capacity $B_{\text{anc}} = 2^{34}$ suffices without exhausting `max_anc_rot = 64`, and across $E_{\text{tot}}$ walk/replay steps the step costs behave as an ideal bounded process $Y_t \in [0, 1024\,\mu_{\text{cap}}]$ with $\mathbb{E}[Y_t] \le \mu_{\text{cap}} = 29200180567313$, aggregate step-cap/anchor-failure truncation loss $F_{\text{trunc}} \le 10^{-4}$ (debited directly in `verify_cert_200()`), and ideal-process Hoeffding budget-overflow tail
   $$F_{\text{budget,ideal}} \le \exp\!\left(-\frac{2 (0.0001)^2 E_{\text{tot}}}{1024^2}\right) < e^{-1.70 \times 10^8} \ll 2^{-500}$$
   (debited conservatively at $F_{\text{budget}} = 2^{-500} > 2^{-512}$, respecting the 512-bit coin space resolution). The $N = 128$ virgin-seed benchmark provides empirical *epistemic calibration* motivating $\mu_{\text{cap}} = \lceil \mu_{\text{UCB99}} \rceil$.

### 5.2 200-Digit Zero-Eviction Comparator-$F$ Certificate ($P_F \ge 0.390105 > 0.39$)
In `experiments/verify_r6.py:verify_cert_200`, 200-digit `Decimal` arithmetic ($10^{-200}$ intermediate precision absorbed by $F_{\text{num}} = 2^{-60}$) with outward-directed `next_plus()` / `next_minus()` aggregation on $M = \text{next\_plus}(2^{145.854297})$, $F_{\text{lem}}$, `sub_hi`, and `union_lo` evaluates the $L = 1$ zero-eviction VOW comparator-$F$ bound on $E = 8,934,416,598,921,309,144,038$, $U = 77,824$, $\theta = 610 \cdot 2^{-66}$, $J = 112$, $W = 31,250,000,000,000,000$, $L_{\text{RC}} = J W = 3.50 \times 10^{18}$:
- **Zero-eviction bracketed birthday coverage ($J = 112$)**: On $\neg F_2$ (total DPs $\le k = U - 1 = 77,823$), zero DPs are ever evicted, and $n_j = E - j W$ ensures both collision and detecting DP occur within $E$ steps:
  $$P_{\text{cov}} = \sum_{j=1}^{112} r^{j-1} (1 - r) \left(1 - \exp\!\left(-\frac{n_j(n_j - 1)}{2 M}\right)\right) \ge 0.39040509, \qquad r = (1 - \theta)^W.$$
- **Union bound over all 11 comparator failure events ($\sum F_k < 2.992 \times 10^{-4}$)**:
  1. $F_2$ (Chernoff DP table overflow beyond $k = 77,823$ vs $\mu = E \theta \approx 73,861.2$): $< 4.6 \times 10^{-46}$.
  2. $F_3$ (single-trail self-loop or intra-trail collision): $U / (\theta^2 M) < 1.42 \times 10^{-5}$.
  3. Start-state repetition ($2 U (E + 4) / M < 1.8 \times 10^{-17}$) and global pair `tag44` aliasing across all $\binom{U}{2} < U^2 / 2$ DP pairs ($U^2 / 2^{45} \approx 1.7214 \times 10^{-4}$).
  4. **$F_6$ (run-wide simple-path runaway trail $> L_{\text{RC}}$ across ALL $\le U = 77,824$ trails on $\neg F_3$)**: Any trail repeating a state before its first DP is already covered by $F_3$ (item 2); on $\neg F_3$, a trail visits distinct states and misses all DPs for $L_{\text{RC}} = 3.50 \times 10^{18}$ steps ($L_{\text{RC}} \theta \approx 28.935$) under comparator $F$ with probability at most $q \cdot (1 - E/M)^{-U}$ where $q = (1 - \theta)^{L_{\text{RC}}} \approx 2.7155 \times 10^{-13}$, so union-bounding over all $\le U = 77,824$ trails (`c.max_trails = U`) gives
     $$F_6 = U \cdot (1 - \theta)^{L_{\text{RC}}} \cdot (1 - E/M)^{-U} \le 2.12 \times 10^{-8},$$
     guaranteeing that on $\neg(F_3 \cup F_6)$ **zero trails in the entire execution ever hit the $L_{\text{RC}}$ cutoff**.
  5. $F_5 = 2^{-500}$ (DP density shortfall), $F_{\text{lem}} < 3 \times 10^{-17}$ (`2.59e-17` conditioning distortion), $F_{\text{num}} = 2^{-60}$, $F_{\text{slot}} = U (13/32)^{25} < 1.3 \times 10^{-5}$, $F_{\text{budget}} = 2^{-500}$ (under `H2`), and $F_{\text{trunc}} = 10^{-4}$ (under `H2`).
  Subtracting `sub_hi` from `pcov.next_minus()` certifies **`union_lo >= 0.3901059 >= 0.39`**.

---

## 6. Deterministic Experimental Suite, Scope Limitations, and Sensitivity Analysis

### 6.1 Isolated Container Verification Suite (`experiments/verify_r6.py`)
Both declared experiments (`exact-witness-and-h2` on 12-bit mask `ff0f00...` bits `0..11` and `success-certificate` on orthogonal 12-bit mask `00f0ff...` bits `12..23`) execute `experiments/verify_r6.py` deterministically with byte-identical replay:
1. **Exact finite algebra, $H_2$ & $H_\infty$ heavy-atom bound, & 144-eq cross-row ANF proof**: Derives from scratch $\theta_{32}^{-1}$, `dA1` (`40` passive / `120` active R0 rows, `27` with `lm == 31`), `4` active / `156` passive R4 rows, `rk_u5 == 160`, exact $4$-to-$1$ uniform $64$-coset law ($\dim(V) == 6$, `154` 5r parities), exact `Fraction` $H_2 = 145.853796797105 < 145.854297$ and $p_{\max} \le 4.843 \times 10^{-41}$ ($H_\infty \ge 133.9231844029$ bits, $E p_{\max} < 10^{-18}$), `polar0[0..2]`, and full 800-var `(quad, lin, const)` ANF (`q = l = c = 0` on `eq#8` & `eq#18`, qrank `21 / 21` on remaining `21` eqs).
2. **Joint multi-eq `B^(1)`, $16,384$-sample `R2 -> R3 -> dA4'`, & $2,048$-sample `R3 -> B^(4) -> W_166 -> H_6` tests**: Verifies $N = 2,048$ `144-eq B^(1)` states (`2,048 / 2,048` on `eq#8` & `eq#18`, 1D marginals, and joint survival across $3$ disjoint $7$-equation blocks), $N = 16,384$ `R2`-valid states through `L_3 -> chi_3 -> dA4'` ($\ge 2,020 / 2,048$ distinct $\Delta A^{(4)}$ hit, `4cp_A4` at $2^{-11}$), and $N = 2,048$ `R3`-valid `4cp_A4` states verifying full `20 / 20` affine rank and `32 / 32` $\chi^2$ uniformity on all $4$ active R4 rows, `315,392` $W_{166}$ parity checks, lower-12b uniformity, and empirical 24-bit `(lo, hi)` full-digest collision amplification matching exact `Fraction` $C_{\text{sub24}}$.
3. **Full-production `A^(4) -> W_166` witnesses & $512$ salted 271B 12-bit VOW DP runs with direct comparator KS/coverage test**: Verifies 24r NIST KATs (empty & `'abc'`), **two distinct-walk-state 271-byte full-production (`demo_mode = 0`) `A^(4) == LOCKED_dA4_PRIMARY -> W_166` witnesses**, four `A^(3) == 6cp_C` witnesses, C99 12-bit VOW DP pair (`trial 0`), and `511` independent salted 271B (`F_01 = 0`, `x` in `M_1[0..31]`) zero-eviction linear-probed checkpointed VOW DP 12-bit collision runs across bits `0..11` and `12..23`, testing empirical detection-step distributions directly against the ideal random-mapping VOW comparator via two-sided Kolmogorov-Smirnov ($D \le 0.16$) and fixed-budget coverage ($E_{12} = 72$).
4. **Live `WordRAM256` kernel audit, VOW bit-disjointness, $N = 128$ ledger, & $p_{\max}$-guarded 200-digit certificate**: Verifies bitwise disjointness of `vow_mix_dp` DP/slot/`tag44` masks, zero-eviction linear probing under collision, `WordRAM256` primitive-op overcharge ratios ($\ge 1.0\times$) across Appendix B hot kernels, exact $5,000\text{th}/100,000\text{th}$-power integer certificate for `time_log2 = 106.98620`, $N = 128$ Student-t & `10,000`-resample bootstrap $\text{UCB}_{99}$, `1,042,836 + 670 <= 1,048,576 B`, and 200-digit `P_F >= 0.3901059 >= 0.39`.

### 6.2 Limitations and Score Sensitivity
- **Experimental limitations**: Container execution proves exact $W_{166}$ $H_2$/$H_\infty$ laws, live $20/20$ R4 active-row rank & 24-bit $W_{166}$ collision amplification, full-production 271B `A^(4) -> W_166` witnesses, $512$ 12-bit VOW DP pairs with direct comparator KS/coverage tests, and Python-traced `WordRAM256` kernels within a 20s budget; it audits embedded $N = 128$ (`16,384`-hit) and freestanding object tables rather than compiling C99 inside Docker or executing $2^{72.94}$ full-scale steps.
- **Hostile parameter sensitivity**: $2\times$ op weight $\implies$ `107.98620`; $+25\%$ step-cost drift $\implies$ `107.30813`; $+0.20$-bit $H_2$ shift $\implies$ `107.08620`; $2\times$ memory ($2\text{ MiB}$) $\implies$ scalar `107.98620`.

---

## Appendix A. Global Period-32 Lower-Bound, Search-Node Accounting, and Symplectic R2 Threshold

1. **Search-node bound for `6cp_C -> 4cp_A4` ($< 2^{35}$ ops, $< 128\text{ KiB}$ RAM)**: $\Delta_{32}(\text{RC}[3]) \ne 0$ blocks `0cp_A4` kernel transitions, and all $160$ 2-bit `2cp_A4` states have excessive backward weight. Enumerating all $320$ 2-column 4-bit `4cp_A4` states $\times 16$ $\chi_3^{-1}$ preimages ($5,120$ nodes, $< 2^{18}$ ops) yields `LOCKED_dA4_PRIMARY` ($H_2 = 145.853797$) and `LOCKED_dA3` ($w_3 = 11$); enumerating all $8^6 = 262,144$ $\chi_2^{-1}$ preimages ($< 2^{26}$ ops) yields `LOCKED_dA2` ($w_2 = 23$, optimal by $> 13$ equations); and bounded-depth passive-row SAT/branch-and-bound over $(\Delta Z^{(0)}, \Delta B^{(1)})$ ($\le 2^{22}$ nodes $\times 2^{12}$ ops/node $= 2^{34}$ ops) identifies `LOCKED_dB1` ($n_{\text{pas}} = 40, w_1 = 141$). Combined with the $8 \times 16$-seed tuning pass ($< 9 \times 10^{13}$ ops), total offline work is $< 2^{46.4} \ll 2^{48}$ ops (charged at entry to `sha3_r6_vow_solve` and in `N_BUDGET`).
2. **Symplectic Round-2 threshold**: The 23 Round-2 equations have global minimum symplectic half-ranks `(0, 1, 4, 5, ...)`: folding half-rank `0` (`eq#8`) and half-rank `1` (`eq#18`, half-space `3` on passive R1 row `(y=0, z=15)`) achieves $w_{2,\text{rem}} = 21$ for $+2$ extra `B^(1)` equations (`-1.0` outer bit vs `+0.1` inner bit), whereas half-rank `4` requires $+5$ `B^(1)` equations (`+2.07` bits net loss).

---

## Appendix B. Complete Self-Contained `<= 1 MiB` C99 Engine (`sha3_r6_vow_v3.c`)

- **Exact UTF-8 LF Byte Length**: `312299` bytes (`7547` lines)
- **Exact UTF-8 LF SHA-256**: `8ee1074919bc43409f1b2bea2259e8762a3775dc5b943259198469b514e696c4`
- **Freestanding Audit Compile**: `gcc -std=c99 -Os -Wall -Wextra -Werror -fno-builtin -ffreestanding -mno-stack-arg-probe -fstack-usage -DFREESTANDING_BUILD -c sha3_r6_vow_v3.c && size sha3_r6_vow_v3.o && objdump -d sha3_r6_vow_v3.o`
- **Host Benchmark & Verification Compile**: `gcc -std=c99 -O3 -march=native -Wall -Wextra -Werror -o sha3_r6_vow_v3 sha3_r6_vow_v3.c && ./sha3_r6_vow_v3 --full-check`

```c
/*
 * sha3_r6_vow_v3.c — Self-Contained <= 1 MiB C99 Collision Search Engine
 *                    for 6-Round FIPS-202 SHA3-256 (sha3-256-r6-prefix-v1)
 *
 * Target Profile : sha3-256-r6-prefix-v1 (Fixed zero IV, rate 1088 / cap 512,
 *                  0x06 domain suffix + pad10*1, prefix rounds 0..5, 256-bit digest)
 * Cost Model     : collision-frontier-v5 (256-bit Word-RAM, C(6) = 1,626 ops,
 *                  <= 1,048,576 B total memory => memory_log2_bytes = 20, 0 penalty)
 * Key Algorithmic Architecture:
 *   1. High-passive 40-row Round-0/1 period-32 core (pas = 40, act = 120, w1 = 141, cap_conds = 10)
 *      with self-derived Round-2 flat-folding (0-based rank-0 eq#8 + half-rank-1 eq#18 canonical half-space 3
 *      on passive R1 row (y=0, z=15) => polar0 = 3 affine B^(1) equations, w2_rem = 21, 2^32 outer hits/step).
 *   2. 256-way bit-sliced M_1 6-round Keccak + 10-bit capacity pre-filter (compute_m1_batch256
 *      inside g_ws.m1, 0 B extra .bss), 256-bit Vec256 CDCL XOR watches/parities (max_confl = 16,384,
 *      fast_confl = 256, msol = 6), and 2-coset 8,192-hit stratified micro-probe (div_u64_shift_bs).
 *   3. Vec320 288-column pre-passive base nullspace + Best-of-48 + 1-pass Coordinate Descent (DC)
 *      8-coset passive-flat amortization (n_orig <= 253, n_red <= 58, cross-coset q1_mask uniqueness) + live-quad projection.
 *   4. PG(1,2) 3-direction {m1, m2, m1 ^ m2} projective hypergraph MVC + exact span-collapse + tree-depth
 *      linear elimination + interleaved 6-bit Y_mat/ylut back-substitution + 256/4,096-way leaf kernels.
 *   5. Compact uint64_t r2q_z[256] survivor queue (-16 KiB .bss) + 8-bit SWAR Method-of-Four-Russians
 *      Z_bs -> st_lo loader + 23-parity early-exit Round-2 filter (~320 ops/hit) + J=112 zero-eviction VOW.
 */
#include <stdint.h>
#include <stddef.h>
#ifndef FREESTANDING_BUILD
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#if defined(__AVX2__)
#include <immintrin.h>
#endif
#else
void *memset(void *dst, int c, size_t n) {
  unsigned char *p = (unsigned char *)dst;
  unsigned char v = (unsigned char)c;
  for (size_t i = 0; i < n; i++) p[i] = v;
  return dst;
}
void *memcpy(void *dst, const void *src, size_t n) {
  unsigned char *d = (unsigned char *)dst;
  const unsigned char *s = (const unsigned char *)src;
  for (size_t i = 0; i < n; i++) d[i] = s[i];
  return dst;
}
int memcmp(const void *a, const void *b, size_t n) {
  const unsigned char *pa = (const unsigned char *)a;
  const unsigned char *pb = (const unsigned char *)b;
  for (size_t i = 0; i < n; i++) {
    if (pa[i] != pb[i]) return (int)pa[i] - (int)pb[i];
  }
  return 0;
}
#endif

/* ==================== 1. Audited 128-Bit Primitive Op Counter (collision-frontier-v5) ==================== */
#ifndef COUNT_OPS
#define COUNT_OPS 1
#endif
#define C6_REF_OPS 1626ULL
#define OPCAT_INIT   0
#define OPCAT_P1     1
#define OPCAT_FAM    2
#define OPCAT_DFS    3
#define OPCAT_LEAF   4
#define OPCAT_R2     5
#define OPCAT_KECCAK 6
#define OPCAT_DP     7
#define OPCAT_MAX    8
typedef struct { uint64_t lo, hi; } U128;
static inline int u128_ge(U128 a, U128 b) {
  return (a.hi > b.hi) || (a.hi == b.hi && a.lo >= b.lo);
}
static inline U128 u128_add64_sat(U128 a, uint64_t d) {
  U128 r;
  r.lo = a.lo + d;
  uint64_t carry = (r.lo < a.lo) ? 1ULL : 0ULL;
  if (carry && a.hi == ~0ULL) { r.lo = ~0ULL; r.hi = ~0ULL; return r; }
  r.hi = a.hi + carry;
  return r;
}
static inline U128 u128_min(U128 a, U128 b) {
  return u128_ge(a, b) ? b : a;
}
static inline U128 u128_sub64_zero(U128 a, uint64_t d) {
  U128 r;
  if (a.hi == 0ULL && a.lo <= d) { r.lo = 0ULL; r.hi = 0ULL; return r; }
  r.lo = a.lo - d;
  r.hi = a.hi - ((a.lo < d) ? 1ULL : 0ULL);
  return r;
}
#define VOW_BUDGET_GUARD_OPS 15000000ULL
static inline uint64_t sh_mul_u64(uint64_t a, uint64_t b) {
  uint64_t r = 0ULL;
  volatile uint64_t vb = b;
  uint64_t cur = vb;
  while (cur) {
    volatile uint64_t vr = r;
    if (cur & 1ULL) r = vr + a;
    a <<= 1;
    cur >>= 1;
  }
  return r;
}
static U128 g_ops_total;
static U128 g_ops_budget       = { ~0ULL, ~0ULL };
static U128 g_ops_step_stop    = { ~0ULL, ~0ULL };
static U128 g_ops_active_limit = { ~0ULL, ~0ULL };
static int  g_budget_exceeded;
static int  g_step_cap_hit;
static int  g_ops_limit_hit;
#ifndef FREESTANDING_BUILD
static uint64_t g_ops_cat[OPCAT_MAX];
static uint64_t g_ops_w256_cat[OPCAT_MAX];
#endif
static inline void ops_refresh_limit(void) {
  g_ops_active_limit = u128_min(g_ops_budget, g_ops_step_stop);
  g_budget_exceeded  = u128_ge(g_ops_total, g_ops_budget) ? 1 : 0;
  g_step_cap_hit     = u128_ge(g_ops_total, g_ops_step_stop) ? 1 : 0;
  g_ops_limit_hit    = (g_budget_exceeded || g_step_cap_hit) ? 1 : 0;
}
static inline void ops_add(int cat, uint64_t ops, uint64_t w256) {
#if COUNT_OPS
  uint64_t old = g_ops_total.lo;
  g_ops_total.lo = old + ops;
  if (g_ops_total.lo < old) g_ops_total.hi++;
  if (g_ops_total.hi > g_ops_active_limit.hi ||
    (g_ops_total.hi == g_ops_active_limit.hi && g_ops_total.lo >= g_ops_active_limit.lo)) {
    g_ops_limit_hit = 1;
    if (g_ops_total.hi > g_ops_budget.hi ||
      (g_ops_total.hi == g_ops_budget.hi && g_ops_total.lo >= g_ops_budget.lo)) {
      g_budget_exceeded = 1;
    }
    if (g_ops_total.hi > g_ops_step_stop.hi ||
      (g_ops_total.hi == g_ops_step_stop.hi && g_ops_total.lo >= g_ops_step_stop.lo)) {
      g_step_cap_hit = 1;
    }
  }
#ifndef FREESTANDING_BUILD
  g_ops_cat[cat] += ops;
  g_ops_w256_cat[cat] += w256;
#else
  (void)cat; (void)w256;
#endif
#else
  (void)cat; (void)ops; (void)w256;
#endif
}
typedef struct {
  uint64_t keccak_6r;
  uint64_t r0_solves_sat;
  uint64_t r0_solves_unsat;
  uint64_t r0_solves_limit;
  uint64_t r0_cap_checks;
  uint64_t r0_null_builds;
  uint64_t r0_probes;
  uint64_t hg_fams;
  uint64_t hg_fams_pas_fail;
  uint64_t hg_fams_lin_bad;
  uint64_t hg_fams_gap_skip;
  uint64_t hg_dfs_nodes;
  uint64_t hg_leaves;
  uint64_t hg_r01_hits;
  uint64_t r2_bs256_flushes;
  uint64_t r2_dA3_hits;
  uint64_t r3_dA4_hits;
  uint64_t bad_da2;
  uint64_t bad_eq8;
  uint64_t bad_r2_bs256;
  uint64_t dp_inserts;
  uint64_t dp_probes;
  uint64_t anc_rotations;
  uint64_t step_caps_hit;
} SolverStats;
static SolverStats g_stats;
static const uint8_t MOD5[32] = {
  0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1
};
static const uint8_t MUL5[8] = { 0, 5, 10, 15, 20, 0, 0, 0 };
static uint8_t g_msb8[256];
static uint8_t g_lsb8[256];
static uint8_t g_par8[256];
static uint8_t g_pop8[256];
static inline uint64_t pure_rotl64(uint64_t v, unsigned r) {
  r &= 63U;
  return r ? ((v << r) | (v >> (64U - r))) : v;
}
static inline uint32_t pure_rotl32(uint32_t v, unsigned r) {
  r &= 31U;
  return r ? ((v << r) | (v >> (32U - r))) : v;
}
static inline int pure_parity64(uint64_t x) {
#ifndef FREESTANDING_BUILD
  return __builtin_parityll(x);
#else
  x ^= x >> 32;
  x ^= x >> 16;
  x ^= x >> 8;
  return (int)g_par8[x & 255ULL];
#endif
}
static inline int pure_parity32(uint32_t x) {
#ifndef FREESTANDING_BUILD
  return __builtin_parity(x);
#else
  x ^= x >> 16;
  x ^= x >> 8;
  return (int)g_par8[x & 255U];
#endif
}
static inline int fast_par24(uint32_t x) {
#ifndef FREESTANDING_BUILD
  return __builtin_parity(x);
#else
  x ^= x >> 8;
  x ^= x >> 16;
  return (int)g_par8[x & 255U];
#endif
}
static inline int pure_popcnt32(uint32_t x) {
#ifndef FREESTANDING_BUILD
  return __builtin_popcount(x);
#else
  return (int)g_pop8[x & 255U] + (int)g_pop8[(x >> 8) & 255U]
    + (int)g_pop8[(x >> 16) & 255U] + (int)g_pop8[x >> 24];
#endif
}
static inline int pure_popcnt64(uint64_t x) {
#ifndef FREESTANDING_BUILD
  return __builtin_popcountll(x);
#else
  return pure_popcnt32((uint32_t)(x & 0xFFFFFFFFULL)) + pure_popcnt32((uint32_t)(x >> 32));
#endif
}
static inline int pure_msb32(uint32_t x) {
#ifndef FREESTANDING_BUILD
  return x ? (31 - __builtin_clz(x)) : 0;
#else
  if (x >> 24) return 24 + (int)g_msb8[x >> 24];
  if (x >> 16) return 16 + (int)g_msb8[(x >> 16) & 255U];
  if (x >> 8)  return 8  + (int)g_msb8[(x >> 8) & 255U];
  return (int)g_msb8[x & 255U];
#endif
}
static inline int pure_msb64(uint64_t x) {
#ifndef FREESTANDING_BUILD
  return x ? (63 - __builtin_clzll(x)) : 0;
#else
  int r = 0;
  if (x >> 32) { x >>= 32; r += 32; }
  if (x >> 16) { x >>= 16; r += 16; }
  if (x >> 8)  { x >>= 8;  r += 8;  }
  return r + (int)g_msb8[x];
#endif
}
static inline int pure_lsb32(uint32_t x) {
#ifndef FREESTANDING_BUILD
  return x ? __builtin_ctz(x) : 0;
#else
  if (x & 0xFFU)     return (int)g_lsb8[x & 0xFFU];
  if (x & 0xFF00U)   return 8  + (int)g_lsb8[(x >> 8) & 0xFFU];
  if (x & 0xFF0000U) return 16 + (int)g_lsb8[(x >> 16) & 0xFFU];
  return 24 + (int)g_lsb8[x >> 24];
#endif
}
static inline int pure_lsb64(uint64_t x) {
#ifndef FREESTANDING_BUILD
  return x ? __builtin_ctzll(x) : 0;
#else
  int r = 0;
  if ((x & 0x00000000FFFFFFFFULL) == 0ULL) { x >>= 32; r += 32; }
  if ((x & 0x000000000000FFFFULL) == 0ULL) { x >>= 16; r += 16; }
  if ((x & 0x00000000000000FFULL) == 0ULL) { x >>= 8;  r += 8;  }
  return r + (int)g_lsb8[x & 0xFFULL];
#endif
}
typedef struct { uint64_t lo, hi; } QMask128;
static inline QMask128 qm_zero(void) { QMask128 q = {0ULL, 0ULL}; return q; }
static inline int qm_is_zero(QMask128 q) { return (q.lo | q.hi) == 0ULL; }
static inline int qm_is_single(QMask128 q) {
  if (q.lo && q.hi) return 0;
  uint64_t x = q.lo | q.hi;
  return x != 0ULL && (x & (x - 1ULL)) == 0ULL;
}
static inline void qm_set(QMask128 *q, int b) {
  if (b < 64) q->lo |= (1ULL << b);
  else        q->hi |= (1ULL << (b - 64));
}
static inline int qm_get(QMask128 q, int b) {
  return (b < 64) ? (int)((q.lo >> b) & 1ULL) : (int)((q.hi >> (b - 64)) & 1ULL);
}
static inline QMask128 qm_xor(QMask128 a, QMask128 b) {
  QMask128 r = { a.lo ^ b.lo, a.hi ^ b.hi }; return r;
}
static inline QMask128 qm_andnot(QMask128 a, QMask128 b) {
  QMask128 r = { a.lo & (~b.lo), a.hi & (~b.hi) }; return r;
}
static inline int qm_lsb(QMask128 q) {
  if (q.lo) return pure_lsb64(q.lo);
  return 64 + pure_lsb64(q.hi);
}
static inline int qm_msb(QMask128 q) {
  if (q.hi) return 64 + pure_msb64(q.hi);
  if (q.lo) return pure_msb64(q.lo);
  return -1;
}
static inline int qm_pop_lsb(QMask128 *q) {
  if (q->lo) {
    int b = pure_lsb64(q->lo);
    q->lo &= q->lo - 1ULL;
    return b;
  }
  int b = pure_lsb64(q->hi);
  q->hi &= q->hi - 1ULL;
  return 64 + b;
}
static inline int qm_popcnt(QMask128 q) {
  return pure_popcnt64(q.lo) + pure_popcnt64(q.hi);
}
static int init_popcnt8(uint32_t x) {
  int c = 0;
  for (int i = 0; i < 8; i++) c += (int)((x >> i) & 1U);
  return c;
}
static void init_byte_luts(void) {
  g_msb8[0] = 0; g_lsb8[0] = 0; g_par8[0] = 0; g_pop8[0] = 0;
  for (int v = 1; v < 256; v++) {
    int pc = init_popcnt8((uint32_t)v);
    g_pop8[v] = (uint8_t)pc;
    g_par8[v] = (uint8_t)(pc & 1);
    int msb = 7;
    while (msb > 0 && !((v >> msb) & 1)) msb--;
    g_msb8[v] = (uint8_t)msb;
    int lsb = 0;
    while (lsb < 7 && !((v >> lsb) & 1)) lsb++;
    g_lsb8[v] = (uint8_t)lsb;
  }
  ops_add(OPCAT_INIT, 4096ULL, 0ULL);
}
static inline void divmod5_u16(int v, int *q_out, int *r_out) {
  int q = 0;
  if (v >= 1280) { v -= 1280; q += 256; }
  if (v >= 640)  { v -= 640;  q += 128; }
  if (v >= 320)  { v -= 320;  q += 64; }
  if (v >= 160)  { v -= 160;  q += 32; }
  if (v >= 80)   { v -= 80;   q += 16; }
  if (v >= 40)   { v -= 40;   q += 8; }
  if (v >= 20)   { v -= 20;   q += 4; }
  if (v >= 10)   { v -= 10;   q += 2; }
  if (v >= 5)    { v -= 5;    q += 1; }
    *q_out = q;
    *r_out = v;
}
typedef struct { uint64_t s[4]; } PureRng;
static inline uint64_t pure_rng_next(PureRng *r, int cat) {
  uint64_t res = pure_rotl64(r->s[0] + r->s[3], 23U) + r->s[0];
  uint64_t t = r->s[1] << 17;
  r->s[2] ^= r->s[0];
  r->s[3] ^= r->s[1];
  r->s[1] ^= r->s[2];
  r->s[0] ^= r->s[3];
  r->s[2] ^= t;
  r->s[3] = pure_rotl64(r->s[3], 45U);
  ops_add(cat, 22ULL, 0ULL);
  return res;
}
static inline int pure_rng_mod(PureRng *r, int n, int cat) {
  if (n <= 1) { ops_add(cat, 2ULL, 0ULL); return 0; }
  uint32_t m = (uint32_t)(n - 1);
  m |= m >> 1; m |= m >> 2; m |= m >> 4; m |= m >> 8;
  ops_add(cat, 11ULL, 0ULL);
  while (1) {
    if (g_ops_limit_hit) return 0;
    uint32_t v = (uint32_t)(pure_rng_next(r, cat) & (uint64_t)m);
    ops_add(cat, 3ULL, 0ULL);
    if ((int)v < n) return (int)v;
  }
}

/* ==================== 2. Canonical FIPS-202 Keccak-f[1600] & Locked 6cp_C -> 4cp_A4 Trail ==================== */
static const uint64_t KECCAK_RC[24] = {
  0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL,
  0x8000000080008000ULL, 0x000000000000808BULL, 0x0000000080000001ULL,
  0x8000000080008081ULL, 0x8000000000008009ULL, 0x000000000000008AULL,
  0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
  0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL,
  0x8000000000008003ULL, 0x8000000000008002ULL, 0x8000000000000080ULL,
  0x000000000000800AULL, 0x800000008000000AULL, 0x8000000080008081ULL,
  0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL,
};
static const uint8_t KECCAK_RHO[25] = {
  0,  1,  62, 28, 27,
  36, 44, 6,  55, 20,
  3,  10, 43, 25, 39,
  41, 45, 15, 21, 8,
  18, 2,  61, 56, 14,
};
static const uint8_t KECCAK_PI_DST[25] = {
  0,  10, 20, 5,  15,
  16, 1,  11, 21, 6,
  7,  17, 2,  12, 22,
  23, 8,  18, 3,  13,
  14, 24, 9,  19, 4,
};
static const uint8_t KECCAK_PI_SRC[25] = {
  0,  6,  12, 18, 24,
  3,  9,  10, 16, 22,
  1,  7,  13, 19, 20,
  4,  5,  11, 17, 23,
  2,  8,  14, 15, 21,
};
#define R64C(x, n) (((x) << (n)) | ((x) >> (64U - (n))))
static inline void keccak_L64(const uint64_t A[25], uint64_t B[25]) {
  uint64_t C0 = A[0] ^ A[5] ^ A[10] ^ A[15] ^ A[20];
  uint64_t C1 = A[1] ^ A[6] ^ A[11] ^ A[16] ^ A[21];
  uint64_t C2 = A[2] ^ A[7] ^ A[12] ^ A[17] ^ A[22];
  uint64_t C3 = A[3] ^ A[8] ^ A[13] ^ A[18] ^ A[23];
  uint64_t C4 = A[4] ^ A[9] ^ A[14] ^ A[19] ^ A[24];
  uint64_t D0 = C4 ^ R64C(C1, 1U);
  uint64_t D1 = C0 ^ R64C(C2, 1U);
  uint64_t D2 = C1 ^ R64C(C3, 1U);
  uint64_t D3 = C2 ^ R64C(C4, 1U);
  uint64_t D4 = C3 ^ R64C(C0, 1U);
  B[0]  = A[0] ^ D0;
  B[10] = R64C(A[1]  ^ D1,  1U);
  B[20] = R64C(A[2]  ^ D2, 62U);
  B[5]  = R64C(A[3]  ^ D3, 28U);
  B[15] = R64C(A[4]  ^ D4, 27U);
  B[16] = R64C(A[5]  ^ D0, 36U);
  B[1]  = R64C(A[6]  ^ D1, 44U);
  B[11] = R64C(A[7]  ^ D2,  6U);
  B[21] = R64C(A[8]  ^ D3, 55U);
  B[6]  = R64C(A[9]  ^ D4, 20U);
  B[7]  = R64C(A[10] ^ D0,  3U);
  B[17] = R64C(A[11] ^ D1, 10U);
  B[2]  = R64C(A[12] ^ D2, 43U);
  B[12] = R64C(A[13] ^ D3, 25U);
  B[22] = R64C(A[14] ^ D4, 39U);
  B[23] = R64C(A[15] ^ D0, 41U);
  B[8]  = R64C(A[16] ^ D1, 45U);
  B[18] = R64C(A[17] ^ D2, 15U);
  B[3]  = R64C(A[18] ^ D3, 21U);
  B[13] = R64C(A[19] ^ D4,  8U);
  B[14] = R64C(A[20] ^ D0, 18U);
  B[24] = R64C(A[21] ^ D1,  2U);
  B[9]  = R64C(A[22] ^ D2, 61U);
  B[19] = R64C(A[23] ^ D3, 56U);
  B[4]  = R64C(A[24] ^ D4, 14U);
}
static inline void keccak_chi_iota64(const uint64_t B[25], uint64_t A[25], int r) {
  for (int y = 0; y < 5; y++) {
    int o = (y << 2) + y;
    uint64_t b0 = B[o], b1 = B[o + 1], b2 = B[o + 2], b3 = B[o + 3], b4 = B[o + 4];
    A[o + 0] = b0 ^ ((~b1) & b2);
    A[o + 1] = b1 ^ ((~b2) & b3);
    A[o + 2] = b2 ^ ((~b3) & b4);
    A[o + 3] = b3 ^ ((~b4) & b0);
    A[o + 4] = b4 ^ ((~b0) & b1);
  }
  A[0] ^= KECCAK_RC[r];
}
static void keccak_f1600_rounds(uint64_t st[25], int r0, int r1) {
  uint64_t B[25];
  for (int r = r0; r < r1; r++) {
    keccak_L64(st, B);
    keccak_chi_iota64(B, st, r);
  }
}
static void sha3_256_2block_271B_6r(const uint8_t msg[271], uint8_t dig[32]) {
  uint64_t st[25];
  for (int i = 0; i < 25; i++) st[i] = 0ULL;
  for (int l = 0; l < 17; l++) {
    uint64_t v = 0ULL;
    int off = l << 3;
    for (int b = 0; b < 8; b++) v |= ((uint64_t)msg[off + b]) << (b << 3);
    st[l] ^= v;
  }
  keccak_f1600_rounds(st, 0, 6);
  for (int l = 0; l < 17; l++) {
    uint64_t v = 0ULL;
    int off = 136 + (l << 3);
    for (int b = 0; b < 8; b++) {
      uint8_t byte_v = (l == 16 && b == 7) ? 0x86U : msg[off + b];
      v |= ((uint64_t)byte_v) << (b << 3);
    }
    st[l] ^= v;
  }
  keccak_f1600_rounds(st, 0, 6);
  g_stats.keccak_6r += 2;
  ops_add(OPCAT_KECCAK, (C6_REF_OPS << 1) + 600ULL, 0ULL);
  for (int l = 0; l < 4; l++) {
    int off = l << 3;
    for (int b = 0; b < 8; b++) dig[off + b] = (uint8_t)((st[l] >> (b << 3)) & 0xFFULL);
  }
}
static uint8_t chi5_u8(uint8_t x) {
  uint8_t out = 0;
  for (int i = 0; i < 5; i++) {
    uint8_t b0 = (uint8_t)((x >> i) & 1U);
    uint8_t b1 = (uint8_t)((x >> MOD5[i + 1]) & 1U);
    uint8_t b2 = (uint8_t)((x >> MOD5[i + 2]) & 1U);
    out |= (uint8_t)((b0 ^ ((1U ^ b1) & b2)) << i);
  }
  return out;
}
#ifndef FREESTANDING_BUILD
static int verify_nist_kat_24r(void) {
  uint64_t st[25];
  for (int i = 0; i < 25; i++) st[i] = 0ULL;
  st[0] = 0x06ULL;
  st[16] = 0x80ULL << 56;
  keccak_f1600_rounds(st, 0, 24);
  ops_add(OPCAT_INIT, C6_REF_OPS << 2, 0ULL);
  static const uint64_t EXP[4] = {
    0x66d71ebff8c6ffa7ULL, 0x62d661a05647c151ULL,
    0xfa493be44dff80f5ULL, 0x4a43f8804b0ad882ULL
  };
  for (int i = 0; i < 4; i++) if (st[i] != EXP[i]) return 0;
  return 1;
}
#endif
/* Locked 40-passive-row period-32 trail 6cp_C -> 4cp_A4 (400 B advice; 3 R2-folded B1 parities self-derived!) */
static const uint32_t LOCKED_dB1[25] = {
  0x00000092U, 0x00020040U, 0x00100009U, 0x00054022U, 0x00000004U,
  0x80048092U, 0x00020002U, 0x00000009U, 0x00014020U, 0x00000004U,
  0x80048091U, 0x00020000U, 0x0010400bU, 0x00010023U, 0x00000004U,
  0x80048092U, 0x00020080U, 0x00000009U, 0x000140a2U, 0x00000004U,
  0x80058092U, 0x00030000U, 0x00010009U, 0x00014022U, 0x00010004U
};
static const uint32_t LOCKED_dA2[25] = {
  0x00008019U, 0x00024043U, 0x0011400fU, 0x00054026U, 0x00000014U,
  0x80048093U, 0x00020003U, 0x0001400dU, 0x00054026U, 0x00000014U,
  0x80048093U, 0x00020003U, 0x0011400fU, 0x00050026U, 0x00000015U,
  0x80048093U, 0x00020003U, 0x0001400fU, 0x00014026U, 0x80000014U,
  0x80048093U, 0x00030003U, 0x0001400fU, 0x00054026U, 0x00020014U,
};
static const uint32_t LOCKED_dA3[25] = {
  0x00048000U, 0, 0, 0, 0,  0, 0, 0, 0, 0,
  0x00008000U, 0, 0x00000080U, 0, 0,  0, 0, 0, 0, 0,
  0x00040000U, 0, 0x00000080U, 0, 0,
};
static const uint32_t LOCKED_dA4_PRIMARY[25] = {
  0, 0, 0x00040000U, 0, 0,  0, 0, 0x00040000U, 0, 0x00000010U,
  0, 0, 0, 0, 0x00000010U,  0, 0, 0, 0, 0,  0, 0, 0, 0, 0,
};

/* ==================== 3. Strictly <= 1 MiB Static Memory Layout (Zero malloc in Solver!) ==================== */
typedef struct { uint64_t w[9]; } Row537;
typedef struct { uint64_t w[4]; } Vec256;
static inline void r537_zero(Row537 *r) { for (int i = 0; i < 9; i++) r->w[i] = 0ULL; }
static inline void r537_xor(Row537 *d, const Row537 *s); /* defined after v256_xor */
static inline void r537_set(Row537 *r, int b) { r->w[b >> 6] |= 1ULL << (b & 63); }
static inline int  r537_get(const Row537 *r, int b) { return (int)((r->w[b >> 6] >> (b & 63)) & 1ULL); }
static inline void r537_flip_rhs(Row537 *r) { r->w[8] ^= (1ULL << 24); }
static inline int  r537_rhs(const Row537 *r) { return (int)((r->w[8] >> 24) & 1ULL); }
static inline int  r537_msb(const Row537 *r) {
  uint64_t top = r->w[8] & 0x00FFFFFFULL;
  if (top) return 512 + pure_msb32((uint32_t)top);
  for (int i = 7; i >= 0; i--) if (r->w[i]) return (i << 6) + pure_msb64(r->w[i]);
  return -1;
}
static inline int r537_dot_lhs(const Row537 *a, const Row537 *b) {
  uint64_t acc = 0ULL;
  for (int i = 0; i < 8; i++) acc ^= (a->w[i] & b->w[i]);
  acc ^= (a->w[8] & b->w[8]) & 0x00FFFFFFULL;
  return pure_parity64(acc);
}
static inline void v256_zero(Vec256 *v) { v->w[0] = v->w[1] = v->w[2] = v->w[3] = 0ULL; }
static inline void v256_xor(Vec256 *a, const Vec256 *b) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
  __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)a);
  __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)b);
  _mm256_storeu_si256((__m256i *)(void *)a, _mm256_xor_si256(va, vb));
#else
  a->w[0] ^= b->w[0]; a->w[1] ^= b->w[1]; a->w[2] ^= b->w[2]; a->w[3] ^= b->w[3];
#endif
}
static inline void v256_xor_out(Vec256 *dst, const Vec256 *a, const Vec256 *b) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
  __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)a);
  __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)b);
  _mm256_storeu_si256((__m256i *)(void *)dst, _mm256_xor_si256(va, vb));
#else
  dst->w[0] = a->w[0] ^ b->w[0]; dst->w[1] = a->w[1] ^ b->w[1];
  dst->w[2] = a->w[2] ^ b->w[2]; dst->w[3] = a->w[3] ^ b->w[3];
#endif
}
static inline void r537_xor(Row537 *d, const Row537 *s) {
  v256_xor((Vec256 *)(void *)&d->w[0], (const Vec256 *)(const void *)&s->w[0]);
  v256_xor((Vec256 *)(void *)&d->w[4], (const Vec256 *)(const void *)&s->w[4]);
  d->w[8] ^= s->w[8];
}
static inline void v256_and_out(Vec256 *dst, const Vec256 *a, const Vec256 *b) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
  __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)a);
  __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)b);
  _mm256_storeu_si256((__m256i *)(void *)dst, _mm256_and_si256(va, vb));
#else
  dst->w[0] = a->w[0] & b->w[0]; dst->w[1] = a->w[1] & b->w[1];
  dst->w[2] = a->w[2] & b->w[2]; dst->w[3] = a->w[3] & b->w[3];
#endif
}
static inline void v256_set(Vec256 *v, int b) { v->w[b >> 6] |= 1ULL << (b & 63); }
static inline int  v256_get(const Vec256 *v, int b) { return (int)((v->w[b >> 6] >> (b & 63)) & 1ULL); }
#define V240_W3_MASK 0x3FFFFFFFFFFFFFFFULL
static inline int v256_msb240(const Vec256 *v) {
  uint64_t w3 = v->w[3] & V240_W3_MASK;
  if (w3)      return 192 + pure_msb64(w3);
  if (v->w[2]) return 128 + pure_msb64(v->w[2]);
  if (v->w[1]) return 64  + pure_msb64(v->w[1]);
  if (v->w[0]) return pure_msb64(v->w[0]);
  return -1;
}
static inline int v256_dot240(const Vec256 *a, const Vec256 *b) {
  uint64_t acc = (a->w[0] & b->w[0]) ^ (a->w[1] & b->w[1])
        ^ (a->w[2] & b->w[2]) ^ ((a->w[3] & b->w[3]) & V240_W3_MASK);
  return pure_parity64(acc);
}
typedef struct { uint64_t w[5]; } Vec320;
#define V288_W4_MASK 0x00000000FFFFFFFFULL
static inline void v320_zero(Vec320 *v) { v->w[0] = v->w[1] = v->w[2] = v->w[3] = v->w[4] = 0ULL; }
static inline void v320_xor(Vec320 *a, const Vec320 *b) {
  v256_xor((Vec256 *)(void *)&a->w[0], (const Vec256 *)(const void *)&b->w[0]);
  a->w[4] ^= b->w[4];
}
static inline void v320_set(Vec320 *v, int b) { v->w[b >> 6] |= 1ULL << (b & 63); }
static inline int  v320_get(const Vec320 *v, int b) { return (int)((v->w[b >> 6] >> (b & 63)) & 1ULL); }
static inline int  v320_msb288(const Vec320 *v) {
  uint64_t w4 = v->w[4] & V288_W4_MASK;
  if (w4)      return 256 + pure_msb64(w4);
  if (v->w[3]) return 192 + pure_msb64(v->w[3]);
  if (v->w[2]) return 128 + pure_msb64(v->w[2]);
  if (v->w[1]) return 64  + pure_msb64(v->w[1]);
  if (v->w[0]) return pure_msb64(v->w[0]);
  return -1;
}
/* ---- 3A. Open-Addressed Linear-Probed 64-Bit DP Table: U = 77,824 slots = 622,592 B (zero eviction on ~F2) ---- */
#define DP_SLOTS             77824U
#define DP_WORDS             19456U
#define VOW_TAG44_MASK       0x00000FFFFFFFFFFFULL
#define VOW_J_CKPT           112U
#define VOW_DT_FULL          610ULL
#define VOW_TH_BITS          66U
#define VOW_W_FULL           31250000000000000ULL
#define VOW_LRC_FULL         3500000000000000000ULL
#define VOW_E_FULL_HI        484ULL
#define VOW_E_FULL_LO        6192467245886161894ULL
#define VOW_N_BUDGET_FULL_HI 14166267443940344ULL
#define VOW_N_BUDGET_FULL_LO 4730447148896065617ULL
#define VOW_S_CAP_FULL       29900984900928512ULL
#define VOW_B_ANC_FULL       17179869184ULL
#define VOW_MAX_ANC_ROT      64
#define VOW_K_SAT_FULL       2200
#define VOW_R0F_MIN_FULL     209
#define VOW_EST_COST_TH_FULL 2400ULL
#define VOW_MAX_CONFL_FULL   16384ULL
static uint64_t g_dp_table[DP_SLOTS] __attribute__((aligned(32))); /* 622,592 B */
static uint64_t g_vow_ckpt_x[VOW_J_CKPT][4]; /*   3,584 B */
static uint64_t g_vow_ckpt_s[VOW_J_CKPT];    /*     896 B */
static uint64_t g_run_salt[4];               /*      32 B */
static uint64_t g_dp_salt[4];                /*      32 B */
static void draw_fresh_random256(uint64_t out[4], const uint64_t caller_coins[4]) {
  if (caller_coins) {
    for (int i = 0; i < 4; i++) out[i] = caller_coins[i];
  } else {
#ifndef FREESTANDING_BUILD
    static uint64_t host_ctr = 0x20261212A5A55A5AULL;
    uint64_t t = (uint64_t)clock() ^ (++host_ctr * 0x9E3779B97F4A7C15ULL);
    for (int i = 0; i < 4; i++) {
      t ^= t >> 30; t *= 0xBF58476D1CE4E5B9ULL;
      t ^= t >> 27; t *= 0x94D049BB133111EBULL;
      out[i] = t ^ (t >> 31);
    }
#else
    for (int i = 0; i < 4; i++) out[i] = 0ULL;
#endif
  }
  ops_add(OPCAT_INIT, 1ULL, 1ULL);
}
/* ---- 3B. Compact Self-Derived R0/R1 Context (~99 KiB, 0 B table advice!) ---- */
#define MAX_ACT_ROWS   134
#define MAX_PAS_ROWS   50
#define MAX_DB_VARS    670
#define MAX_VARS       1340
#define MAX_LITS       2680
#define MD_VAR_WORDS   11   /* bits 0..669 in w[0..10]; dcap in w[11..14]; rhs in w[15] */
#define MD_WORDS       16   /* 4 x Vec256 = 128 B/row */
#define MAX_MD_ROWS    464
#define MU_VAR_WORDS   21   /* bits 0..1339 in w[0..20]; ucap in w[21..24]; pad_b in w[25]; rhs in w[26] */
#define MU_WORDS       32   /* 8 x Vec256 = 256 B/row */
#define MAX_MU_ROWS    144
#define MAX_CAP_CONDS  20
#define MAX_R1_EQS     152
#define MAX_R2_EQS     28
#define MAX_POLAR0     12
#define MAX_NBFREE     288
#define MAX_NORIG      254
#define MAX_QUADS      128
#define MAX_NRED       62
typedef struct { uint8_t y, z, dout, pad; } ActRowInfo;
typedef struct { uint8_t y, z; } PasRowInfo;
typedef struct { uint8_t y, z, m, rhs; } R1SingleEq;
static uint32_t g_theta32_inv_circ[5];
static uint32_t g_dA1[25];
static uint32_t g_dRC0, g_dRC1, g_dRC2;
static uint16_t g_chi_pairs[32][32];
static uint32_t g_chi_col32[32][10];
static uint32_t g_chi_valid_mask[32];
static uint8_t  g_chi_npairs[32];
static uint8_t  g_chi_w[32];
static uint8_t  g_chi_fl_cnt[32];
static uint8_t  g_chi_fl_eq[32][8];
static ActRowInfo g_act_rows[MAX_ACT_ROWS];
static PasRowInfo g_pas_rows[MAX_PAS_ROWS];
static int g_n_act, g_n_pas, g_n_db_vars, g_n_vars, g_n_lits;
static int g_md_vwords, g_mu_vwords;
static uint8_t  g_var_ri[MAX_VARS];
static uint8_t  g_var_br[MAX_VARS];
static uint64_t g_cap_cond_mask[MAX_CAP_CONDS][4];
static uint8_t  g_cap_cond_rhs[MAX_CAP_CONDS];
static int      g_n_cap_conds;
static uint64_t g_md[MAX_MD_ROWS][MD_WORDS] __attribute__((aligned(32))); /* 54,272 B */
static uint64_t g_mu[MAX_MU_ROWS][MU_WORDS] __attribute__((aligned(32))); /* 36,864 B */
static int16_t  g_md_basic[MAX_MD_ROWS];
static int16_t  g_mu_basic[MAX_MU_ROWS];
static int      g_n_md, g_n_mu;
static R1SingleEq g_r1_eqs[MAX_R1_EQS];
static int        g_n_r1_eqs;
static R1SingleEq g_r2_eqs[MAX_R2_EQS];
static int        g_n_r2_eqs;
static uint32_t   g_polar0_mask[MAX_POLAR0][25];
static uint8_t    g_polar0_rhs[MAX_POLAR0];
static int        g_n_polar0;
static uint8_t    g_row_live_mask[160];
typedef struct {
  uint8_t m_a, rhs_a, m_b, rhs_b;
  uint8_t has_quad, m1, m2, aout;
} PasFlatOpt;
static Vec256     g_lin8[256];
static PasFlatOpt g_pas_uopts[32][32];
static uint8_t    g_pas_n_uopts[32];
static uint8_t    g_act_w2_mask[MAX_ACT_ROWS];
static uint8_t    g_act_dead_w2[MAX_ACT_ROWS];
static int8_t     g_act_pref_x[MAX_ACT_ROWS];
static uint8_t    g_act_w2_din[MAX_ACT_ROWS][2];
static uint8_t    g_act_w2_m1[MAX_ACT_ROWS][2];
static uint8_t    g_act_w2_m2[MAX_ACT_ROWS][2];
static uint64_t   g_act_w2_r1_inc[MAX_ACT_ROWS][2][3];
static int        g_n_pas_hg;
static uint8_t    g_pas_hg_y[MAX_PAS_ROWS];
static uint8_t    g_pas_hg_z[MAX_PAS_ROWS];
static uint8_t    g_pas_hg_lm[MAX_PAS_ROWS];
static uint64_t   g_pas_r1_inc[MAX_PAS_ROWS][5][3];
/* Runtime tuning knobs */
static int        g_cfg_use_p4_flats    = 1;
static int        g_cfg_leaf_bits       = 10;
static int        g_cfg_w2_bias_mode    = 2;
static int        g_cfg_verify_oracle   = 0;
static int        g_cfg_max_gap_filter  = 99;
static int        g_cfg_n_try_pas       = 48;
static int        g_cfg_pas_cosets      = 8;
static int        g_cfg_r0f_min         = VOW_R0F_MIN_FULL;
static uint64_t   g_cfg_est_cost_th     = VOW_EST_COST_TH_FULL;
static uint64_t   g_cfg_max_confl       = VOW_MAX_CONFL_FULL;
static int        g_cfg_use_peel_np     = 1;
static int        g_cfg_p1_msol         = 6;
static uint64_t   g_cfg_fast_confl      = 256ULL;
static uint64_t   g_cfg_p1_budget_ops   = 480000000000ULL;
static int        g_cfg_nred_cap        = 58;
static int        g_cfg_w2rk_margin     = 99;
static int        g_cfg_fold_mode       = 2; /* 0-based rank-0 eq#8 + half-rank-1 eq#18 => w2_rem = 21 */
static int        g_cfg_flat_choice     = 3; /* canonical half-space 3 on R1 row (y=0, z=15) => polar0 = 3 */
static int        g_in_f_step_rot0      = 0;
static int        g_cfg_use_pas_dc      = 1; /* 1-pass Coordinate Descent on passive flats */
static int        g_cfg_use_pg12        = 1; /* PG(1,2) 3-dir {m1, m2, m1^m2} + span collapse */
static int        g_w2_rem_bits         = 21;
static uint8_t    g_r2_is_folded[MAX_R2_EQS];
static int        g_cur_anc_rot         = 0;
#ifndef FREESTANDING_BUILD
static uint64_t   g_oracle_seen_z[65536];
static uint8_t    g_oracle_seen_used[65536];
#endif
static inline int compute_adaptive_gap_limit(int deff) {
  if (deff <= 14) return deff + 2;
  if (deff <= 18) return deff + 1;
  return deff;
}
static inline uint64_t div_u64_shift_bs(uint64_t num, uint64_t den, int cat) {
  if (den == 0ULL) return ~0ULL;
  uint64_t q = 0ULL, rem = num;
  for (int sh = 24; sh >= 0; sh--) {
    if (den <= (rem >> sh)) {
      rem -= (den << sh);
      q |= (1ULL << sh);
    }
  }
  ops_add(cat, 104ULL, 0ULL);
  return (rem >= den) ? ((1ULL << 25) - 1ULL) : q;
}
#define P1_BATCH_CAP 64
static uint32_t   g_p1_batch_dB0[P1_BATCH_CAP][25];
static uint16_t   g_p1_batch_w0[P1_BATCH_CAP];
static uint16_t   g_p1_batch_dw2[P1_BATCH_CAP];
/* ---- 3C. Shared Mutually-Exclusive Phase 1 / Phase 2 / M1-Batch Working Union (~123 KiB) ---- */
#define ARENA_CAP     16384
#define MAX_CL_WATCH  4096
typedef struct {
  int16_t  md_nonbasic[MAX_MD_ROWS];
  uint8_t  md_rhs[MAX_MD_ROWS];
  int16_t  md_basic_of_var[MAX_DB_VARS];
  int16_t  md_nb_head[MAX_DB_VARS];
  int16_t  md_nb_next[MAX_MD_ROWS];
  int16_t  mu_nonbasic[MAX_MU_ROWS];
  uint8_t  mu_rhs[MAX_MU_ROWS];
  int16_t  mu_basic_of_var[MAX_VARS];
  int16_t  mu_nb_head[MAX_VARS];
  int16_t  mu_nb_next[MAX_MU_ROWS];
  uint64_t unassigned[24] __attribute__((aligned(32)));
  uint64_t val_bits[24]   __attribute__((aligned(32)));
  uint64_t seen_lvl0[24]  __attribute__((aligned(32)));
  int8_t   val[MAX_VARS];
  int8_t   saved_phase[MAX_VARS];
  int16_t  level[MAX_VARS];
  uint8_t  rtype[MAX_VARS];
  int32_t  rid[MAX_VARS];
  uint16_t chi_rmask[MAX_VARS];
  uint32_t act[MAX_VARS];
  uint32_t vsids_inc;
  int16_t  trail[MAX_VARS];
  int16_t  trail_lim[MAX_VARS + 1];
  int      trail_sz, qhead, dec_level;
  uint16_t row_known[MAX_ACT_ROWS];
  uint16_t row_vals[MAX_ACT_ROWS];
  int16_t  arena[ARENA_CAP];
  int32_t  arena_sz;
  int16_t  cl_whead[MAX_LITS];
  int16_t  cl_wnext[MAX_CL_WATCH];
  int32_t  cl_wcref[MAX_CL_WATCH];
  int16_t  cl_wblock[MAX_CL_WATCH];
  int      cl_wcnt;
  uint8_t  seen[MAX_VARS];
  int16_t  learnt[MAX_VARS + 2];
  int      learnt_len;
  int16_t  confl_lits[MAX_VARS + 2];
  int      confl_len;
  int16_t  seen_stack[MAX_VARS];
  int      seen_sp;
  int      w2_bias_mode;
  int16_t  heap[MAX_VARS];
  int16_t  heap_pos[MAX_VARS];
  int      heap_sz;
} Phase1SolverWS;
typedef struct {
  uint64_t r1_inc[3];
  uint8_t  y, z, m1, m2; /* 28 B -> 32 B */
} W2QuadInfo;
typedef struct {
  int        n_bfree;
  Row537     u_base0;
  Row537     U_bfree[MAX_NBFREE];
  Vec320     pas_B_proj[MAX_PAS_ROWS][5];
  int        n_w2q;
  W2QuadInfo w2q[MAX_QUADS];
  union {
    Row537 piv536[536];
    struct {
      Vec320 pbasis[MAX_NBFREE];
    } pas_sel;
    struct {
      Vec256 st_bs[800];                 /* 25,600 B (32-slice folded!) */
      Vec256 C_bs[512];                  /* 16,384 B (supports 4 * 128 Q[0..3] cache!) */
    } bs;
  } scr;
  Vec256   pl_row[MAX_NORIG];
  uint8_t  phas[MAX_NBFREE];
  uint8_t  prhs[MAX_NBFREE];
  Row537   V_u[MAX_NORIG];
  uint64_t r2q_z[256];                       /*  2,048 B (-16,384 B .bss!) */
  int      r2q_cnt;
  /* Iterative-Peeling Half-Gap Context (ny <= 30, m <= 22, n_red <= 62, MAX_QUADS = 128) */
  int      m, m_eq, ny, n_rem, n_rem_lin, n_red, k_quad, nq;
  uint32_t c_mask;
  uint64_t y_mask;
  int8_t   chosen_eq_at[24];
  uint8_t  chosen_qi_at[24];
  uint32_t peel_cmask[24];
  uint32_t peel_q2_y[24];
  uint64_t aug_base[24], aug_q2[24];
  uint64_t Z0, Zc[24], Zy[32];
  uint8_t  rem_lin_eq[64];
  uint32_t rem_lin_pmask[64];
  uint64_t rem_lin_smask[64];
  uint64_t rem_lin_base[64];
  int8_t   depth_lin_head[25];
  int8_t   rem_lin_next[64];
  uint32_t rem_peel_mask[64];
  uint64_t rem_peel_smask[64];
  int      n_span;
  uint8_t  span_qi[64];
  uint32_t span_q2_y[64];
  uint32_t span_q2_c[64];
  uint8_t  span_q2_0[64];
  uint64_t span_aug_q2[64];
  uint64_t qz1m[MAX_QUADS], qz2m[MAX_QUADS];
  uint8_t  qz1c[MAX_QUADS], qz2c[MAX_QUADS];
  QMask128 eq_qmask_orig[64];
  QMask128 eq_qmask[64];
  uint64_t eq_lm[64];
  uint8_t  eq_lc[64], rem_eq[64];
  uint32_t q1_y[MAX_QUADS], q1_c[MAX_QUADS], q2_y[MAX_QUADS], q2_c[MAX_QUADS];
  uint32_t lm_y[64], lm_c[64];
  uint8_t  q1_0[MAX_QUADS], q2_0[MAX_QUADS], lm_0[64];
  Row537   u_z0;
  Row537   U_z[MAX_NRED];
  Vec256   lb_y[30];
  Vec256   lb_c[22];
  Vec256   lb_valid;
  uint32_t lb_c_or;
  uint32_t lb_c_and;
  int      lb_cnt;
} Phase2HalfGapWS;
typedef struct {
  Vec256 A[1600]; /* 51,200 B */
  Vec256 B[1600]; /* 51,200 B */
  Vec256 C[320];  /* 10,240 B (total 112,640 B <= sizeof(Phase2HalfGapWS), 0 B extra .bss!) */
} M1Batch256WS;
static union {
  Phase1SolverWS  p1;
  Phase2HalfGapWS p2;
  M1Batch256WS    m1;
} g_ws;
typedef struct {
  uint64_t S1[25];
  uint32_t dA0[25];
  uint32_t dB0[25];
  uint8_t  pad_b;
  uint64_t ctr;
  int      w0;
  int      n_bfree;
  int      n_w2q;
  int      n_w2;
  int      n_dead_w2;
} AnchorR0;
static AnchorR0 g_cur_r0;
static AnchorR0 g_best_r0;

/* ==================== 4. Self-Derivation Startup Routines (Zero Table Advice!) ==================== */
static void init_theta32_inv(void) {
  uint32_t st[25];
  for (int i = 0; i < 25; i++) st[i] = 0U;
  st[0] = 1U;
  for (int k = 0; k < 95; k++) {
    uint32_t C[5], D[5];
    for (int x = 0; x < 5; x++) C[x] = st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20];
    for (int x = 0; x < 5; x++) D[x] = C[MOD5[x + 4]] ^ pure_rotl32(C[MOD5[x + 1]], 1U);
    for (int y = 0; y < 5; y++) {
      int o = (y << 2) + y;
      for (int x = 0; x < 5; x++) st[o + x] ^= D[x];
    }
  }
  for (int x = 0; x < 5; x++) g_theta32_inv_circ[x] = st[x] ^ (x == 0 ? 1U : 0U);
}
static void keccak_L_inv32(const uint32_t B[25], uint32_t A[25]) {
  uint32_t T[25];
  for (int y = 0; y < 5; y++) {
    int base = (y << 2) + y;
    for (int x = 0; x < 5; x++) {
      int idx = base + x;
      unsigned r = (32U - (KECCAK_RHO[idx] & 31U)) & 31U;
      T[idx] = pure_rotl32(B[KECCAK_PI_DST[idx]], r);
    }
  }
  uint32_t C[5], D[5];
  for (int x = 0; x < 5; x++) {
    C[x] = T[x] ^ T[x + 5] ^ T[x + 10] ^ T[x + 15] ^ T[x + 20];
    D[x] = 0U;
  }
  for (int dx = 0; dx < 5; dx++) {
    uint32_t mask = g_theta32_inv_circ[dx];
    for (unsigned z = 0; z < 32U; z++) {
      if ((mask >> z) & 1U) {
        for (int x = 0; x < 5; x++) D[MOD5[x + dx]] ^= pure_rotl32(C[x], z);
      }
    }
  }
  for (int y = 0; y < 5; y++) {
    int o = (y << 2) + y;
    for (int x = 0; x < 5; x++) A[o + x] = T[o + x] ^ D[x];
  }
}
static void keccak_L32(const uint32_t A[25], uint32_t B[25]) {
  uint32_t C[5], D[5];
  for (int x = 0; x < 5; x++) C[x] = A[x] ^ A[x+5] ^ A[x+10] ^ A[x+15] ^ A[x+20];
  for (int x = 0; x < 5; x++) D[x] = C[MOD5[x + 4]] ^ pure_rotl32(C[MOD5[x + 1]], 1U);
  for (int y = 0; y < 5; y++) {
    int rb = (y << 2) + y;
    for (int x = 0; x < 5; x++) {
      int idx = rb + x;
      B[KECCAK_PI_DST[idx]] = pure_rotl32(A[idx] ^ D[x], (unsigned)(KECCAK_RHO[idx] & 31U));
    }
  }
}
static void init_chi_tables(void) {
  uint8_t chi_tbl[32];
  for (int u = 0; u < 32; u++) chi_tbl[u] = chi5_u8((uint8_t)u);
  g_chi_w[0] = 0;
  for (int d = 1; d < 32; d++) {
    uint32_t seen_out = 0U;
    for (int u = 0; u < 32; u++) seen_out |= 1U << (chi_tbl[u] ^ chi_tbl[u ^ d]);
    int cnt = pure_popcnt32(seen_out);
    g_chi_w[d] = (uint8_t)((cnt == 4) ? 2 : ((cnt == 8) ? 3 : 4));
  }
  for (int dout = 0; dout < 32; dout++) {
    g_chi_npairs[dout] = 0;
    g_chi_fl_cnt[dout] = 0;
    if (dout == 0) {
      g_chi_fl_cnt[0] = 5;
      for (int x = 0; x < 5; x++) g_chi_fl_eq[0][x] = (uint8_t)(1U << x);
      continue;
    }
    uint32_t valid_d_mask = 0U;
    for (int d = 1; d < 32; d++) {
      if (g_chi_w[d] > 3) continue;
      int any = 0;
      for (int u = 0; u < 32; u++) {
        if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ d]) == (uint8_t)dout) {
          g_chi_pairs[dout][g_chi_npairs[dout]++] = (uint16_t)(d | (u << 5));
          any = 1;
        }
      }
      if (any) valid_d_mask |= 1U << d;
    }
    int np_d = (int)g_chi_npairs[dout];
    g_chi_valid_mask[dout] = (np_d >= 32) ? ~0U : ((1U << np_d) - 1U);
    for (int b = 0; b < 10; b++) {
      uint32_t cm = 0U;
      for (int k = 0; k < np_d; k++) {
        if ((g_chi_pairs[dout][k] >> b) & 1U) cm |= 1U << k;
      }
      g_chi_col32[dout][b] = cm;
    }
    uint8_t fl_piv[5] = {0, 0, 0, 0, 0};
    for (int m = 1; m < 32; m++) {
      int s0 = 0, s1 = 0;
      for (int d = 1; d < 32; d++) {
        if (!((valid_d_mask >> d) & 1U)) continue;
        if (pure_popcnt32((uint32_t)(m & d)) & 1) s1 = 1; else s0 = 1;
        if (s0 && s1) break;
      }
      if (s0 && s1) continue;
      uint8_t v = (uint8_t)m;
      int ind = 0;
      while (v) {
        int msb = pure_msb64((uint64_t)v);
        if (fl_piv[msb]) v ^= fl_piv[msb];
        else { fl_piv[msb] = v; ind = 1; break; }
      }
      if (ind) g_chi_fl_eq[dout][g_chi_fl_cnt[dout]++] = (uint8_t)(m | ((s1 ? 1U : 0U) << 5));
    }
  }
}
static void compute_delta_wrap32(const uint32_t dA0[25], uint32_t wrap_B0[25]) {
  uint32_t dC[5], dD[5], uDw[5];
  for (int x = 0; x < 5; x++) dC[x] = dA0[x] ^ dA0[x + 5] ^ dA0[x + 10] ^ dA0[x + 15] ^ dA0[x + 20];
  for (int x = 0; x < 5; x++) {
    dD[x] = dC[MOD5[x + 4]] ^ pure_rotl32(dC[MOD5[x + 1]], 1U);
    uDw[x] = (dC[MOD5[x + 1]] >> 31) & 1U;
  }
  for (int i = 0; i < 25; i++) wrap_B0[i] = 0U;
  for (int y = 0; y < 5; y++) {
    int base = (y << 2) + y;
    for (int x = 0; x < 5; x++) {
      int lane = base + x;
      int dst = KECCAK_PI_DST[lane];
      int rot = KECCAK_RHO[lane];
      uint32_t wv = 0U;
      for (int nz = 0; nz < 32; nz++) {
        int src = (nz - rot + 64) & 63;
        int sz = src & 31;
        uint32_t bit = (sz == 0) ? uDw[x] : 0U;
        if (src >= 32) bit ^= ((dA0[lane] ^ dD[x]) >> sz) & 1U;
        if (bit) wv |= 1U << nz;
      }
      wrap_B0[dst] = wv;
    }
  }
}
static void init_md_and_cap_conds(void) {
  uint64_t (*tmp_rows)[MD_WORDS] = (uint64_t (*)[MD_WORDS])(void *)&g_dp_table[0];
  memset(tmp_rows, 0, (size_t)256 * MD_WORDS * sizeof(uint64_t));
  g_n_md = 0;
  g_n_cap_conds = 0;
  for (int b = 0; b < 256; b++) tmp_rows[b][MD_VAR_WORDS + (b >> 6)] = 1ULL << (b & 63);
  for (int ri = 0; ri < g_n_act; ri++) {
    int y = g_act_rows[ri].y, z = g_act_rows[ri].z;
    int base_bit = (ri << 2) + ri;
    for (int x = 0; x < 5; x++) {
      int bid = base_bit + x;
      uint32_t in_b[25], out_a[25];
      for (int i = 0; i < 25; i++) in_b[i] = 0U;
      in_b[(y << 2) + y + x] = 1U << z;
      keccak_L_inv32(in_b, out_a);
      for (int cl = 0; cl < 8; cl++) {
        uint32_t v = out_a[17 + cl];
        while (v) {
          int bz = pure_lsb64((uint64_t)v);
          int ridx = (cl << 5) + bz;
          tmp_rows[ridx][bid >> 6] |= 1ULL << (bid & 63);
          v ^= 1U << bz;
        }
      }
    }
  }
  int16_t piv_of_col[MAX_DB_VARS];
  for (int c = 0; c < MAX_DB_VARS; c++) piv_of_col[c] = -1;
  for (int pass = 0; pass < 2; pass++) {
    int total_in = (pass == 0) ? 256 : g_n_act;
    for (int idx = 0; idx < total_in; idx++) {
      int n_sub = (pass == 0) ? 1 : (int)g_chi_fl_cnt[g_act_rows[idx].dout];
      for (int sub = 0; sub < n_sub; sub++) {
        uint64_t row[MD_WORDS];
        if (pass == 0) {
          for (int w = 0; w < MD_WORDS; w++) row[w] = tmp_rows[idx][w];
        } else {
          for (int w = 0; w < MD_WORDS; w++) row[w] = 0ULL;
          uint8_t eq = g_chi_fl_eq[g_act_rows[idx].dout][sub];
          int base_bit = (idx << 2) + idx;
          for (int x = 0; x < 5; x++) {
            if ((eq >> x) & 1U) {
              int bid = base_bit + x;
              row[bid >> 6] |= 1ULL << (bid & 63);
            }
          }
          if ((eq >> 5) & 1U) row[MD_VAR_WORDS + 4] = 1ULL;
        }
        while (1) {
          int msb = -1;
          for (int w = g_md_vwords - 1; w >= 0; w--) {
            if (row[w]) { msb = (w << 6) + pure_msb64(row[w]); break; }
          }
          if (msb < 0) {
            uint64_t cm[4] = {
              row[MD_VAR_WORDS + 0], row[MD_VAR_WORDS + 1],
              row[MD_VAR_WORDS + 2], row[MD_VAR_WORDS + 3]
            };
            uint8_t crhs = (uint8_t)(row[MD_VAR_WORDS + 4] & 1ULL);
            for (int ci = 0; ci < g_n_cap_conds; ci++) {
              int cmsb = -1;
              for (int w = 3; w >= 0; w--) {
                if (g_cap_cond_mask[ci][w]) { cmsb = (w << 6) + pure_msb64(g_cap_cond_mask[ci][w]); break; }
              }
              if (cmsb >= 0 && ((cm[cmsb >> 6] >> (cmsb & 63)) & 1ULL)) {
                for (int w = 0; w < 4; w++) cm[w] ^= g_cap_cond_mask[ci][w];
                crhs ^= g_cap_cond_rhs[ci];
              }
            }
            if ((cm[0] | cm[1] | cm[2] | cm[3]) != 0ULL && g_n_cap_conds < MAX_CAP_CONDS) {
              for (int w = 0; w < 4; w++) g_cap_cond_mask[g_n_cap_conds][w] = cm[w];
              g_cap_cond_rhs[g_n_cap_conds] = crhs;
              g_n_cap_conds++;
            }
            break;
          }
          if (piv_of_col[msb] >= 0) {
            int pr = piv_of_col[msb];
            for (int w = 0; w < MD_WORDS; w++) row[w] ^= g_md[pr][w];
          } else {
            if (g_n_md < MAX_MD_ROWS) {
              int r = g_n_md++;
              for (int w = 0; w < MD_WORDS; w++) g_md[r][w] = row[w];
              g_md_basic[r] = (int16_t)msb;
              piv_of_col[msb] = (int16_t)r;
            }
            break;
          }
        }
      }
    }
  }
  for (int i = 0; i < g_n_md; i++) {
    int pcol = g_md_basic[i];
    int pw = pcol >> 6;
    uint64_t pm = 1ULL << (pcol & 63);
    for (int j = 0; j < g_n_md; j++) {
      if (j != i && (g_md[j][pw] & pm)) {
        for (int w = 0; w < MD_WORDS; w++) g_md[j][w] ^= g_md[i][w];
      }
    }
  }
}
static void init_mu(void) {
  uint64_t (*piv_rest)[MU_WORDS] = (uint64_t (*)[MU_WORDS])(void *)&g_dp_table[0];
  uint64_t (*piv_pas)[4]         = (uint64_t (*)[4])(void *)&g_dp_table[8400];
  uint64_t (*b_rest)[MU_WORDS]   = (uint64_t (*)[MU_WORDS])(void *)&g_dp_table[9600];
  uint64_t (*b_pas)[4]           = (uint64_t (*)[4])(void *)&g_dp_table[18400];
  memset(b_rest, 0, (size_t)264 * MU_WORDS * sizeof(uint64_t));
  memset(b_pas, 0, (size_t)264 * 4 * sizeof(uint64_t));
  int16_t pas_piv_of[256];
  for (int i = 0; i < 256; i++) pas_piv_of[i] = -1;
  int n_pas_piv = 0;
  g_n_mu = 0;
  for (int k = 0; k < 264; k++) {
    if (k < 256) b_rest[k][MU_VAR_WORDS + (k >> 6)] = 1ULL << (k & 63);
    else         b_rest[k][MU_VAR_WORDS + 4] = 1ULL << (k - 256);
  }
  for (int pi = 0; pi < g_n_pas; pi++) {
    int y = g_pas_rows[pi].y, z = g_pas_rows[pi].z;
    int base_p = (pi << 2) + pi;
    for (int x = 0; x < 5; x++) {
      int pid = base_p + x;
      uint32_t in_b[25], out_a[25];
      for (int i = 0; i < 25; i++) in_b[i] = 0U;
      in_b[(y << 2) + y + x] = 1U << z;
      keccak_L_inv32(in_b, out_a);
      for (int k = 0; k < 264; k++) {
        int tl = (k < 256) ? (17 + (k >> 5)) : 16;
        int tz = (k < 256) ? (k & 31) : (24 + (k - 256));
        if ((out_a[tl] >> tz) & 1U) b_pas[k][pid >> 6] |= 1ULL << (pid & 63);
      }
    }
  }
  for (int ri = 0; ri < g_n_act; ri++) {
    int y = g_act_rows[ri].y, z = g_act_rows[ri].z;
    int base_b = (ri << 2) + ri;
    for (int x = 0; x < 5; x++) {
      int bid = base_b + x, uid = g_n_db_vars + bid;
      uint32_t in_b[25], out_a[25], wrap_b[25], out_w[25];
      for (int i = 0; i < 25; i++) in_b[i] = 0U;
      in_b[(y << 2) + y + x] = 1U << z;
      keccak_L_inv32(in_b, out_a);
      compute_delta_wrap32(out_a, wrap_b);
      keccak_L_inv32(wrap_b, out_w);
      for (int k = 0; k < 264; k++) {
        int tl = (k < 256) ? (17 + (k >> 5)) : 16;
        int tz = (k < 256) ? (k & 31) : (24 + (k - 256));
        if ((out_a[tl] >> tz) & 1U) b_rest[k][uid >> 6] |= 1ULL << (uid & 63);
        uint32_t dbit = (out_w[tl] >> tz) & 1U;
        if (k >= 256) dbit ^= (out_a[tl] >> tz) & 1U;
        if (dbit) b_rest[k][bid >> 6] |= 1ULL << (bid & 63);
      }
    }
  }
  for (int k = 0; k < 264; k++) {
    uint64_t rp[4] = { b_pas[k][0], b_pas[k][1], b_pas[k][2], b_pas[k][3] };
    uint64_t rr[MU_WORDS];
    for (int w = 0; w < MU_WORDS; w++) rr[w] = b_rest[k][w];
    while (1) {
      int msb = -1;
      for (int w = 3; w >= 0; w--) {
        if (rp[w]) { msb = (w << 6) + pure_msb64(rp[w]); break; }
      }
      if (msb < 0) {
        if (g_n_mu < MAX_MU_ROWS) {
          for (int w = 0; w < MU_WORDS; w++) g_mu[g_n_mu][w] = rr[w];
          g_n_mu++;
        }
        break;
      }
      if (pas_piv_of[msb] >= 0) {
        int pr = pas_piv_of[msb];
        for (int w = 0; w < 4; w++) rp[w] ^= piv_pas[pr][w];
        for (int w = 0; w < MU_WORDS; w++) rr[w] ^= piv_rest[pr][w];
      } else {
        int pr = n_pas_piv++;
        for (int w = 0; w < 4; w++) piv_pas[pr][w] = rp[w];
        for (int w = 0; w < MU_WORDS; w++) piv_rest[pr][w] = rr[w];
        pas_piv_of[msb] = (int16_t)pr;
        break;
      }
    }
  }
  int out_r = 0;
  for (int i = 0; i < g_n_mu; i++) {
    uint64_t row[MU_WORDS];
    for (int w = 0; w < MU_WORDS; w++) row[w] = g_mu[i][w];
    for (int j = 0; j < out_r; j++) {
      int pc = g_mu_basic[j];
      if ((row[pc >> 6] >> (pc & 63)) & 1ULL) {
        for (int w = 0; w < MU_WORDS; w++) row[w] ^= g_mu[j][w];
      }
    }
    int msb = -1;
    for (int w = g_mu_vwords - 1; w >= 0; w--) {
      if (row[w]) { msb = (w << 6) + pure_msb64(row[w]); break; }
    }
    if (msb >= 0) {
      for (int w = 0; w < MU_WORDS; w++) g_mu[out_r][w] = row[w];
      g_mu_basic[out_r] = (int16_t)msb;
      out_r++;
    }
  }
  g_n_mu = out_r;
  for (int i = 0; i < g_n_mu; i++) {
    int pc = g_mu_basic[i];
    int pw = pc >> 6;
    uint64_t pm = 1ULL << (pc & 63);
    for (int j = 0; j < g_n_mu; j++) {
      if (j != i && (g_mu[j][pw] & pm)) {
        for (int w = 0; w < MU_WORDS; w++) g_mu[j][w] ^= g_mu[i][w];
      }
    }
  }
}
static int derive_w2_quad(uint8_t din, uint8_t dout, uint8_t *m1_o, uint8_t *m2_o, uint8_t *om_o);
/* Self-derive ALL 141 R1 DDT equations + 3 folded-R2 B^(1) parities (0-based eq#8 & eq#18) + row_live_mask[160] */
static void init_r1_and_polar0(void) {
  g_n_r1_eqs = 0;
  g_n_polar0 = 0;
  uint8_t chi_tbl[32];
  for (int v = 0; v < 32; v++) chi_tbl[v] = chi5_u8((uint8_t)v);
  for (int y = 0; y < 5; y++) {
    int row_b = (y << 2) + y;
    for (int z = 0; z < 32; z++) {
      uint8_t din = 0, dout = 0;
      for (int x = 0; x < 5; x++) {
        if ((LOCKED_dB1[row_b + x] >> z) & 1U) din |= (uint8_t)(1U << x);
        uint32_t db = (LOCKED_dA2[row_b + x] >> z) & 1U;
        if (x == 0 && y == 0) db ^= (g_dRC1 >> z) & 1U;
        if (db) dout |= (uint8_t)(1U << x);
      }
      if (din == 0) continue;
      uint32_t valid_u = 0U;
      for (int u = 0; u < 32; u++) {
        if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ din]) == dout) valid_u |= 1U << u;
      }
      uint8_t lpiv[5] = {0, 0, 0, 0, 0};
      for (int m = 1; m < 32; m++) {
        int s0 = 0, s1 = 0;
        for (int u = 0; u < 32; u++) {
          if (!((valid_u >> u) & 1U)) continue;
          if (pure_popcnt32((uint32_t)(m & u)) & 1) s1 = 1; else s0 = 1;
          if (s0 && s1) break;
        }
        if (s0 && s1) continue;
        uint8_t v = (uint8_t)m;
        int ind = 0;
        while (v) {
          int msb = pure_msb64((uint64_t)v);
          if (lpiv[msb]) v ^= lpiv[msb];
          else { lpiv[msb] = v; ind = 1; break; }
        }
        if (!ind) continue;
        R1SingleEq *eq = &g_r1_eqs[g_n_r1_eqs++];
        eq->y = (uint8_t)y; eq->z = (uint8_t)z;
        eq->m = (uint8_t)m; eq->rhs = s1 ? 1U : 0U;
      }
    }
  }
  /* Automatically detect & extract R2 parity checks on B^(2)_lo + polar0 in B^(1)_lo (0 B advice!) */
  g_n_r2_eqs = 0;
  g_w2_rem_bits = 23;
  memset(g_r2_is_folded, 0, sizeof(g_r2_is_folded));
  uint32_t dB2[25], dC2[5], dD2[5];
  keccak_L32(LOCKED_dA2, dB2);
  for (int x = 0; x < 5; x++) dC2[x] = LOCKED_dA2[x] ^ LOCKED_dA2[x+5] ^ LOCKED_dA2[x+10] ^ LOCKED_dA2[x+15] ^ LOCKED_dA2[x+20];
  for (int x = 0; x < 5; x++) dD2[x] = dC2[MOD5[x + 4]] ^ pure_rotl32(dC2[MOD5[x + 1]], 1U);
  for (int y2 = 0; y2 < 5; y2++) {
    int rb2 = (y2 << 2) + y2;
    for (int z2 = 0; z2 < 32; z2++) {
      uint8_t din2 = 0, dout2 = 0;
      for (int x = 0; x < 5; x++) {
        if ((dB2[rb2 + x] >> z2) & 1U) din2 |= (uint8_t)(1U << x);
        uint32_t db = (LOCKED_dA3[rb2 + x] >> z2) & 1U;
        if (x == 0 && y2 == 0) db ^= (g_dRC2 >> z2) & 1U;
        if (db) dout2 |= (uint8_t)(1U << x);
      }
      if (din2 == 0) continue;
      uint32_t valid_u = 0U;
      for (int u = 0; u < 32; u++) {
        if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ din2]) == dout2) valid_u |= 1U << u;
      }
      uint8_t lpiv[5] = {0, 0, 0, 0, 0};
      for (int m2 = 1; m2 < 32; m2++) {
        int s0 = 0, s1 = 0;
        for (int u = 0; u < 32; u++) {
          if (!((valid_u >> u) & 1U)) continue;
          if (pure_popcnt32((uint32_t)(m2 & u)) & 1) s1 = 1; else s0 = 1;
          if (s0 && s1) break;
        }
        if (s0 && s1) continue;
        uint8_t vv = (uint8_t)m2; int ind = 0;
        while (vv) {
          int msb = pure_msb64((uint64_t)vv);
          if (lpiv[msb]) vv ^= lpiv[msb]; else { lpiv[msb] = vv; ind = 1; break; }
        }
        if (!ind) continue;
        if (g_n_r2_eqs < MAX_R2_EQS) {
          int pos = g_n_r2_eqs++;
          int pc_m2 = pure_popcnt32((uint32_t)m2);
          while (pos > 0 && pure_popcnt32((uint32_t)g_r2_eqs[pos - 1].m) > pc_m2) {
            g_r2_eqs[pos] = g_r2_eqs[pos - 1];
            g_r2_is_folded[pos] = g_r2_is_folded[pos - 1];
            pos--;
          }
          g_r2_is_folded[pos] = 0U;
          g_r2_eqs[pos].y   = (uint8_t)y2;
          g_r2_eqs[pos].z   = (uint8_t)z2;
          g_r2_eqs[pos].m   = (uint8_t)m2;
          g_r2_eqs[pos].rhs = s1 ? 1U : 0U;
        }
        uint32_t a2_m[25];
        for (int i = 0; i < 25; i++) a2_m[i] = 0U;
        int c_tot = s1 ? 1 : 0;
        for (int x = 0; x < 5; x++) {
          if (!((m2 >> x) & 1)) continue;
          int dst = rb2 + x, src_l = KECCAK_PI_SRC[dst];
          int sx, sy; divmod5_u16(src_l, &sy, &sx);
          int src = (z2 - (int)KECCAK_RHO[src_l] + 64) & 63;
          int sz = src & 31;
          a2_m[src_l] ^= 1U << sz;
          int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31;
          for (int yy = 0; yy < 5; yy++) {
            int ob = (yy << 2) + yy;
            a2_m[ob + xm1] ^= 1U << sz;
            a2_m[ob + xp1] ^= 1U << szm1;
          }
          if (sz == 0 && ((dC2[xp1] >> 31) & 1U)) c_tot ^= 1;
          if (src >= 32 && (((LOCKED_dA2[src_l] ^ dD2[sx]) >> sz) & 1U)) c_tot ^= 1;
        }
        int max_hr = (g_cfg_fold_mode >= 3) ? 4 : ((g_cfg_fold_mode >= 2) ? 1 : 0);
        int tot_hr = 0, possible = 1;
        uint32_t b1_lin[25];
        for (int i = 0; i < 25; i++) b1_lin[i] = 0U;
        uint32_t extra_masks[8][25];
        uint8_t  extra_rhs[8];
        int      n_extra = 0;
        for (int y1 = 0; y1 < 5 && possible; y1++) {
          int rb1 = (y1 << 2) + y1;
          for (int z1 = 0; z1 < 32 && possible; z1++) {
            uint8_t gm = 0;
            for (int x1 = 0; x1 < 5; x1++) if ((a2_m[rb1 + x1] >> z1) & 1U) gm |= (uint8_t)(1U << x1);
            if (!gm) continue;
            if (y1 == 0 && (gm & 1U)) c_tot ^= (int)((KECCAK_RC[1] >> z1) & 1ULL);
            uint8_t din1 = 0, dout1 = 0;
            for (int x1 = 0; x1 < 5; x1++) {
              if ((LOCKED_dB1[rb1 + x1] >> z1) & 1U) din1 |= (uint8_t)(1U << x1);
              uint32_t db = (LOCKED_dA2[rb1 + x1] >> z1) & 1U;
              if (x1 == 0 && y1 == 0) db ^= (g_dRC1 >> z1) & 1U;
              if (db) dout1 |= (uint8_t)(1U << x1);
            }
            uint8_t sols[32]; int ns = 0;
            for (int u = 0; u < 32; u++) {
              if (din1 == 0) { sols[ns++] = (uint8_t)u; }
              else if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ din1]) == dout1) sols[ns++] = (uint8_t)u;
            }
            int found_lm = -1, found_lc = 0;
            for (int lm = 0; lm < 32; lm++) {
              int c0 = (pure_popcnt32((uint32_t)(gm & chi_tbl[sols[0]])) & 1)
                 ^ (pure_popcnt32((uint32_t)(lm & sols[0])) & 1);
              int ok = 1;
              for (int k = 1; k < ns; k++) {
                int ck = (pure_popcnt32((uint32_t)(gm & chi_tbl[sols[k]])) & 1)
                   ^ (pure_popcnt32((uint32_t)(lm & sols[k])) & 1);
                if (ck != c0) { ok = 0; break; }
              }
              if (ok) { found_lm = lm; found_lc = c0; break; }
            }
            if (found_lm >= 0) {
              c_tot ^= found_lc;
              for (int xx = 0; xx < 5; xx++) if ((found_lm >> xx) & 1U) b1_lin[rb1 + xx] ^= 1U << z1;
              continue;
            }
            if (tot_hr + 1 > max_hr) { possible = 0; break; }
            /* Try half-rank 1 on this 5-bit row: find all canonical half-spaces S_half (|S_half| == ns/2) making gm&chi affine! */
            uint32_t seen_hmask[8];
            uint8_t cand_mf[8], cand_rf[8], cand_lm[8], cand_lc[8];
            int n_cand_h = 0;
            for (int mf = 1; mf < 32; mf++) {
              for (int rf = 0; rf < 2; rf++) {
                uint8_t sh[16]; int nsh = 0;
                uint32_t hbits = 0U;
                for (int k = 0; k < ns; k++) {
                  if ((pure_popcnt32((uint32_t)(mf & sols[k])) & 1) == rf) {
                    if (nsh < 16) sh[nsh] = sols[k];
                    nsh++;
                    hbits |= 1U << sols[k];
                  }
                }
                if (nsh * 2 != ns) continue;
                int dup_h = 0;
                for (int d = 0; d < n_cand_h; d++) if (seen_hmask[d] == hbits) { dup_h = 1; break; }
                if (dup_h) continue;
                int h_lm = -1, h_lc = 0;
                for (int lm = 0; lm < 32; lm++) {
                  int c0 = (pure_popcnt32((uint32_t)(gm & chi_tbl[sh[0]])) & 1)
                     ^ (pure_popcnt32((uint32_t)(lm & sh[0])) & 1);
                  int ok = 1;
                  for (int k = 1; k < nsh; k++) {
                    int ck = (pure_popcnt32((uint32_t)(gm & chi_tbl[sh[k]])) & 1)
                       ^ (pure_popcnt32((uint32_t)(lm & sh[k])) & 1);
                    if (ck != c0) { ok = 0; break; }
                  }
                  if (ok) { h_lm = lm; h_lc = c0; break; }
                }
                if (h_lm >= 0 && n_cand_h < 8) {
                  seen_hmask[n_cand_h] = hbits;
                  cand_mf[n_cand_h] = (uint8_t)mf;
                  cand_rf[n_cand_h] = (uint8_t)rf;
                  cand_lm[n_cand_h] = (uint8_t)h_lm;
                  cand_lc[n_cand_h] = (uint8_t)h_lc;
                  n_cand_h++;
                }
              }
            }
            if (n_cand_h > 0 && n_extra < 8) {
              int pick = (g_cfg_flat_choice >= 0 && g_cfg_flat_choice < n_cand_h) ? g_cfg_flat_choice : 0;
              for (int l = 0; l < 25; l++) extra_masks[n_extra][l] = 0U;
              for (int xx = 0; xx < 5; xx++) if ((cand_mf[pick] >> xx) & 1U) extra_masks[n_extra][rb1 + xx] ^= 1U << z1;
              extra_rhs[n_extra] = cand_rf[pick];
              n_extra++;
              tot_hr += 1;
              c_tot ^= (int)cand_lc[pick];
              for (int xx = 0; xx < 5; xx++) if ((cand_lm[pick] >> xx) & 1U) b1_lin[rb1 + xx] ^= 1U << z1;
              continue;
            }
            /* Try half-rank 2 on passive R1 row (ns == 32, |S_qtr| == 8) if tot_hr + 2 <= max_hr */
            if (tot_hr + 2 <= max_hr && n_extra + 2 <= 8) {
              int got2 = 0;
              for (int m1f = 1; m1f < 32 && !got2; m1f++) {
                for (int m2f = m1f + 1; m2f < 32 && !got2; m2f++) {
                  for (int r1f = 0; r1f < 2 && !got2; r1f++) {
                    for (int r2f = 0; r2f < 2 && !got2; r2f++) {
                      uint8_t sq[32]; int nsq = 0;
                      for (int k = 0; k < ns; k++) {
                        if ((pure_popcnt32((uint32_t)(m1f & sols[k])) & 1) == r1f &&
                            (pure_popcnt32((uint32_t)(m2f & sols[k])) & 1) == r2f) sq[nsq++] = sols[k];
                      }
                      if (nsq * 4 != ns) continue;
                      int q_lm = -1, q_lc = 0;
                      for (int lm = 0; lm < 32; lm++) {
                        int c0 = (pure_popcnt32((uint32_t)(gm & chi_tbl[sq[0]])) & 1)
                           ^ (pure_popcnt32((uint32_t)(lm & sq[0])) & 1);
                        int ok = 1;
                        for (int k = 1; k < nsq; k++) {
                          int ck = (pure_popcnt32((uint32_t)(gm & chi_tbl[sq[k]])) & 1)
                             ^ (pure_popcnt32((uint32_t)(lm & sq[k])) & 1);
                          if (ck != c0) { ok = 0; break; }
                        }
                        if (ok) { q_lm = lm; q_lc = c0; break; }
                      }
                      if (q_lm >= 0) {
                        for (int l = 0; l < 25; l++) { extra_masks[n_extra][l] = 0U; extra_masks[n_extra + 1][l] = 0U; }
                        for (int xx = 0; xx < 5; xx++) {
                          if ((m1f >> xx) & 1U) extra_masks[n_extra][rb1 + xx] ^= 1U << z1;
                          if ((m2f >> xx) & 1U) extra_masks[n_extra + 1][rb1 + xx] ^= 1U << z1;
                        }
                        extra_rhs[n_extra] = (uint8_t)r1f;
                        extra_rhs[n_extra + 1] = (uint8_t)r2f;
                        n_extra += 2;
                        tot_hr += 2;
                        c_tot ^= q_lc;
                        for (int xx = 0; xx < 5; xx++) if ((q_lm >> xx) & 1U) b1_lin[rb1 + xx] ^= 1U << z1;
                        got2 = 1;
                      }
                    }
                  }
                }
              }
              if (got2) continue;
            }
            possible = 0;
          }
        }
        if (possible && g_n_polar0 + n_extra + 1 <= MAX_POLAR0) {
          /* Only fold at most ONE hr==4 equation so fold_mode=3 targets w2_rem=20 cleanly */
          if (tot_hr == 4 && g_w2_rem_bits <= 20) possible = 0;
        }
        if (possible && g_n_polar0 + n_extra + 1 <= MAX_POLAR0) {
          for (int ex = 0; ex < n_extra; ex++) {
            for (int l = 0; l < 25; l++) g_polar0_mask[g_n_polar0][l] = extra_masks[ex][l];
            g_polar0_rhs[g_n_polar0] = extra_rhs[ex];
            g_n_polar0++;
          }
          for (int l = 0; l < 25; l++) g_polar0_mask[g_n_polar0][l] = b1_lin[l];
          g_polar0_rhs[g_n_polar0] = (uint8_t)(c_tot & 1);
          g_n_polar0++;
          g_w2_rem_bits--;
          /* Tag this R2 equation as folded so oracle check_live_witness verifies it directly on scalar B^(2)! */
          for (int ei = 0; ei < g_n_r2_eqs; ei++) {
            if (g_r2_eqs[ei].y == (uint8_t)y2 && g_r2_eqs[ei].z == (uint8_t)z2 && g_r2_eqs[ei].m == (uint8_t)m2) {
              g_r2_is_folded[ei] = 1U;
            }
          }
        }
      }
    }
  }
  uint32_t live_A1[25];
  for (int i = 0; i < 25; i++) live_A1[i] = 0U;
  for (int e = 0; e < g_n_r1_eqs + g_n_polar0; e++) {
    uint32_t eq_a1[25];
    for (int i = 0; i < 25; i++) eq_a1[i] = 0U;
    if (e < g_n_r1_eqs) {
      int ey = g_r1_eqs[e].y, ez = g_r1_eqs[e].z, em = g_r1_eqs[e].m;
      int rb = (ey << 2) + ey;
      for (int x = 0; x < 5; x++) {
        if (!((em >> x) & 1)) continue;
        int dst = rb + x, src_l = KECCAK_PI_SRC[dst];
        int sx, sy; divmod5_u16(src_l, &sy, &sx);
        int sz = (ez - (int)(KECCAK_RHO[src_l] & 31U) + 32) & 31;
        eq_a1[src_l] ^= 1U << sz;
        int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31;
        for (int yy = 0; yy < 5; yy++) {
          int ob = (yy << 2) + yy;
          eq_a1[ob + xm1] ^= 1U << sz;
          eq_a1[ob + xp1] ^= 1U << szm1;
        }
      }
    } else {
      int pidx = e - g_n_r1_eqs;
      for (int dst = 0; dst < 25; dst++) {
        uint32_t mask = g_polar0_mask[pidx][dst];
        while (mask) {
          int nz = pure_lsb64((uint64_t)mask);
          int src_l = KECCAK_PI_SRC[dst];
          int sx, sy; divmod5_u16(src_l, &sy, &sx);
          int sz = (nz - (int)(KECCAK_RHO[src_l] & 31U) + 32) & 31;
          eq_a1[src_l] ^= 1U << sz;
          int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31;
          for (int yy = 0; yy < 5; yy++) {
            int ob = (yy << 2) + yy;
            eq_a1[ob + xm1] ^= 1U << sz;
            eq_a1[ob + xp1] ^= 1U << szm1;
          }
          mask ^= 1U << nz;
        }
      }
    }
    for (int i = 0; i < 25; i++) live_A1[i] |= eq_a1[i];
  }
  for (int y = 0; y < 5; y++) {
    int rb = (y << 2) + y;
    for (int z = 0; z < 32; z++) {
      uint8_t lm = 0;
      for (int x = 0; x < 5; x++) if ((live_A1[rb + x] >> z) & 1U) lm |= (uint8_t)(1U << x);
      g_row_live_mask[(y << 5) + z] = lm;
    }
  }
}
static void init_lin8(void) {
  for (int m = 0; m < 256; m++) {
    Vec256 v;
    v256_zero(&v);
    for (int s = 0; s < 256; s++) {
      if (g_par8[(uint32_t)(m & s)]) v.w[s >> 6] |= 1ULL << (s & 63);
    }
    g_lin8[m] = v;
  }
  ops_add(OPCAT_INIT, 262144ULL, 0ULL);
}
static int derive_w2_quad(uint8_t din, uint8_t dout, uint8_t *m1_o, uint8_t *m2_o, uint8_t *om_o) {
  uint8_t pts[8];
  int np = 0;
  for (int u = 0; u < 32; u++) {
    if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout && np < 8) pts[np++] = (uint8_t)u;
  }
  if (np != 8) return 0;
  uint8_t u0 = pts[0], v[3] = {0, 0, 0}, piv[5] = {0, 0, 0, 0, 0};
  int nv = 0;
  for (int i = 1; i < 8 && nv < 3; i++) {
    uint8_t t = (uint8_t)(pts[i] ^ u0), orig = t;
    while (t) {
      int msb = pure_msb64((uint64_t)t);
      if (piv[msb]) t ^= piv[msb];
      else { piv[msb] = t; v[nv++] = orig; break; }
    }
  }
  if (nv != 3) return 0;
  uint8_t f0 = chi5_u8(u0);
  uint8_t d01 = (uint8_t)(f0 ^ chi5_u8((uint8_t)(u0 ^ v[0])) ^ chi5_u8((uint8_t)(u0 ^ v[1])) ^ chi5_u8((uint8_t)(u0 ^ v[0] ^ v[1])));
  uint8_t d02 = (uint8_t)(f0 ^ chi5_u8((uint8_t)(u0 ^ v[0])) ^ chi5_u8((uint8_t)(u0 ^ v[2])) ^ chi5_u8((uint8_t)(u0 ^ v[0] ^ v[2])));
  uint8_t d12 = (uint8_t)(f0 ^ chi5_u8((uint8_t)(u0 ^ v[1])) ^ chi5_u8((uint8_t)(u0 ^ v[2])) ^ chi5_u8((uint8_t)(u0 ^ v[1] ^ v[2])));
  uint8_t om = (uint8_t)(d01 | d02 | d12);
  if (om == 0) return 0;
  int s01 = (d01 != 0), s02 = (d02 != 0), s12 = (d12 != 0);
  int c1[3] = {0, 0, 0}, c2[3] = {0, 0, 0};
  if (s01)      { c1[0] = 1; c1[2] = s12; c2[1] = 1; c2[2] = s02; }
  else if (s02) { c1[0] = 1; c1[1] = s12; c2[2] = 1; c2[1] = s01; }
  else          { c1[1] = 1; c1[0] = s02; c2[2] = 1; c2[0] = s01; }
  uint8_t m1 = 0, m2 = 0;
  for (int m = 1; m < 32; m++) {
    int p0 = pure_popcnt32((uint32_t)(m & v[0])) & 1;
    int p1 = pure_popcnt32((uint32_t)(m & v[1])) & 1;
    int p2 = pure_popcnt32((uint32_t)(m & v[2])) & 1;
    if (!m1 && p0 == c1[0] && p1 == c1[1] && p2 == c1[2]) m1 = (uint8_t)m;
    if (!m2 && p0 == c2[0] && p1 == c2[1] && p2 == c2[2]) m2 = (uint8_t)m;
  }
  if (!m1 || !m2) return 0;
    *m1_o = m1; *m2_o = m2; *om_o = om;
  return 1;
}
static void init_pas_flat_tables(void) {
  uint8_t chi_tbl[32];
  for (int v = 0; v < 32; v++) chi_tbl[v] = chi5_u8((uint8_t)v);
  for (int lm = 0; lm < 32; lm++) {
    g_pas_n_uopts[lm] = 0;
    if (lm == 0) continue;
    for (int m = 1; m < 32; m++) {
      for (int r = 0; r < 2; r++) {
        uint8_t pts[16]; int np = 0;
        for (int v = 0; v < 32; v++) {
          if ((pure_popcnt32((uint32_t)(m & v)) & 1) == r) pts[np++] = (uint8_t)v;
        }
        uint8_t a0 = pts[0], f0 = chi_tbl[a0];
        int ok = 1;
        for (int i = 1; i < 16 && ok; i++) {
          for (int j = i + 1; j < 16; j++) {
            uint8_t w = (uint8_t)(a0 ^ pts[i] ^ pts[j]);
            if (((f0 ^ chi_tbl[pts[i]] ^ chi_tbl[pts[j]] ^ chi_tbl[w]) & (uint8_t)lm) != 0) { ok = 0; break; }
          }
        }
        if (ok && g_pas_n_uopts[lm] < 32) {
          PasFlatOpt *op = &g_pas_uopts[lm][g_pas_n_uopts[lm]++];
          op->m_a = (uint8_t)m; op->rhs_a = (uint8_t)r;
          op->m_b = 0; op->rhs_b = 0;
          op->has_quad = 0; op->m1 = 0; op->m2 = 0; op->aout = 0;
        }
      }
    }
    if (g_pas_n_uopts[lm] > 0) continue;
    for (int e1 = 1; e1 < 32; e1++) {
      int p1 = pure_msb64((uint64_t)e1);
      for (int e2 = e1 + 1; e2 < 32; e2++) {
        int p2 = pure_msb64((uint64_t)e2);
        if (p2 <= p1) continue;
        if ((e2 >> p1) & 1) continue;
        for (int r1 = 0; r1 < 2; r1++) {
          for (int r2 = 0; r2 < 2; r2++) {
            uint8_t pts[8]; int np = 0;
            for (int v = 0; v < 32; v++) {
              if ((pure_popcnt32((uint32_t)(e1 & v)) & 1) == r1 &&
                (pure_popcnt32((uint32_t)(e2 & v)) & 1) == r2) pts[np++] = (uint8_t)v;
            }
            if (np != 8) continue;
            uint8_t a0 = pts[0], f0 = chi_tbl[a0];
            int ok = 1;
            for (int i = 1; i < 8 && ok; i++) {
              for (int j = i + 1; j < 8; j++) {
                uint8_t w = (uint8_t)(a0 ^ pts[i] ^ pts[j]);
                if (((f0 ^ chi_tbl[pts[i]] ^ chi_tbl[pts[j]] ^ chi_tbl[w]) & (uint8_t)lm) != 0) { ok = 0; break; }
              }
            }
            if (ok && g_pas_n_uopts[lm] < 32) {
              PasFlatOpt *op = &g_pas_uopts[lm][g_pas_n_uopts[lm]++];
              op->m_a = (uint8_t)e1; op->rhs_a = (uint8_t)r1;
              op->m_b = (uint8_t)e2; op->rhs_b = (uint8_t)r2;
              op->has_quad = 0; op->m1 = 0; op->m2 = 0; op->aout = 0;
            }
          }
        }
      }
    }
    if (g_pas_n_uopts[lm] > 0) continue;
    for (int a = 0; a < 5; a++) {
      int aout = MOD5[a + 2];
      for (int r1 = 0; r1 < 2; r1++) {
        for (int r2 = 0; r2 < 2; r2++) {
          PasFlatOpt *op = &g_pas_uopts[lm][g_pas_n_uopts[lm]++];
          op->m_a = (uint8_t)(1U << a);
          op->rhs_a = (uint8_t)r1;
          op->m_b = (uint8_t)(1U << aout);
          op->rhs_b = (uint8_t)r2;
          op->has_quad = 1;
          op->m1 = (uint8_t)(1U << MOD5[a + 3]);
          op->m2 = (uint8_t)(1U << MOD5[a + 4]);
          op->aout = (uint8_t)aout;
        }
      }
    }
  }
}
static void init_act_w2_tables(void) {
  for (int ri = 0; ri < g_n_act; ri++) {
    uint8_t dout = g_act_rows[ri].dout;
    uint8_t lm = g_row_live_mask[((int)g_act_rows[ri].y << 5) + (int)g_act_rows[ri].z];
    uint8_t w2m = 0, dw2m = 0;
    int8_t pref = -1;
    for (int x = 0; x < 5; x++) {
      uint8_t din = (uint8_t)(1U << x);
      int valid = 0;
      for (int u = 0; u < 32; u++) {
        if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout) { valid = 1; break; }
      }
      if (!valid) continue;
      w2m |= din;
      uint8_t m1 = 0, m2 = 0, om = 0;
      int hq = derive_w2_quad(din, dout, &m1, &m2, &om);
      if (!hq || (om & lm) == 0) {
        dw2m |= din;
        if (pref < 0) pref = (int8_t)x;
      }
    }
    if (pref < 0 && w2m) pref = (int8_t)pure_lsb64((uint64_t)w2m);
    g_act_w2_mask[ri] = w2m;
    g_act_dead_w2[ri] = dw2m;
    g_act_pref_x[ri] = pref;
  }
}
static void solver_init(void) {
  init_byte_luts();
  init_theta32_inv();
  init_chi_tables();
  init_lin8();
  g_dRC0 = (uint32_t)((KECCAK_RC[0] ^ pure_rotl64(KECCAK_RC[0], 32U)) & 0xFFFFFFFFULL);
  g_dRC1 = (uint32_t)((KECCAK_RC[1] ^ pure_rotl64(KECCAK_RC[1], 32U)) & 0xFFFFFFFFULL);
  g_dRC2 = (uint32_t)((KECCAK_RC[2] ^ pure_rotl64(KECCAK_RC[2], 32U)) & 0xFFFFFFFFULL);
  keccak_L_inv32(LOCKED_dB1, g_dA1);
  g_n_act = 0; g_n_pas = 0;
  for (int y = 0; y < 5; y++) {
    int rb = (y << 2) + y;
    for (int z = 0; z < 32; z++) {
      uint8_t dout = 0;
      for (int x = 0; x < 5; x++) {
        uint32_t bit = (g_dA1[rb + x] >> z) & 1U;
        if (x == 0 && y == 0) bit ^= (g_dRC0 >> z) & 1U;
        dout |= (uint8_t)(bit << x);
      }
      if (dout == 0) {
        g_pas_rows[g_n_pas].y = (uint8_t)y;
        g_pas_rows[g_n_pas].z = (uint8_t)z;
        g_n_pas++;
      } else {
        g_act_rows[g_n_act].y = (uint8_t)y;
        g_act_rows[g_n_act].z = (uint8_t)z;
        g_act_rows[g_n_act].dout = dout;
        g_n_act++;
      }
    }
  }
  g_n_db_vars = (g_n_act << 2) + g_n_act;
  g_n_vars    = g_n_db_vars << 1;
  g_n_lits    = g_n_vars << 1;
  g_md_vwords = (g_n_db_vars + 63) >> 6;
  g_mu_vwords = (g_n_vars + 63) >> 6;
  for (int v = 0; v < g_n_vars; v++) {
    int ri, br;
    if (v < g_n_db_vars) { divmod5_u16(v, &ri, &br); }
    else { divmod5_u16(v - g_n_db_vars, &ri, &br); br += 5; }
    g_var_ri[v] = (uint8_t)ri;
    g_var_br[v] = (uint8_t)br;
  }
  init_md_and_cap_conds();
  init_mu();
  init_r1_and_polar0();
  init_pas_flat_tables();
  init_act_w2_tables();
  /* Precompute anchor-invariant passive-row R1 quadratic incidence masks ONCE at startup! */
  g_n_pas_hg = 0;
  for (int pi = 0; pi < g_n_pas; pi++) {
    int y = (int)g_pas_rows[pi].y, z = (int)g_pas_rows[pi].z;
    uint8_t lm = g_row_live_mask[(y << 5) + z];
    if (!lm || g_n_pas_hg >= MAX_PAS_ROWS) continue;
    int pid = g_n_pas_hg++;
    g_pas_hg_y[pid]  = (uint8_t)y;
    g_pas_hg_z[pid]  = (uint8_t)z;
    g_pas_hg_lm[pid] = lm;
    int rb = (y << 2) + y;
    for (int aout = 0; aout < 5; aout++) {
      uint64_t sa[25], sb[25];
      uint32_t b1_q[25];
      for (int i = 0; i < 25; i++) sa[i] = 0ULL;
      sa[rb + aout] = (1ULL << z) | (1ULL << (z + 32));
      keccak_L64(sa, sb);
      for (int i = 0; i < 25; i++) b1_q[i] = (uint32_t)(sb[i] & 0xFFFFFFFFULL);
      g_pas_r1_inc[pid][aout][0] = 0ULL;
      g_pas_r1_inc[pid][aout][1] = 0ULL;
      g_pas_r1_inc[pid][aout][2] = 0ULL;
      for (int e = 0; e < g_n_r1_eqs; e++) {
        int rbe = (int)MUL5[g_r1_eqs[e].y], ez = (int)g_r1_eqs[e].z;
        uint8_t em = g_r1_eqs[e].m;
        int bq = 0;
        for (int x = 0; x < 5; x++) if ((em >> x) & 1U) bq ^= (int)((b1_q[rbe + x] >> ez) & 1U);
        if (bq & 1) g_pas_r1_inc[pid][aout][e >> 6] |= 1ULL << (e & 63);
      }
      for (int p = 0; p < g_n_polar0; p++) {
        int e = g_n_r1_eqs + p;
        uint32_t acc = 0U;
        for (int l = 0; l < 25; l++) acc ^= (b1_q[l] & g_polar0_mask[p][l]);
        if (pure_parity32(acc)) g_pas_r1_inc[pid][aout][e >> 6] |= 1ULL << (e & 63);
      }
    }
  }
  for (int ri = 0; ri < g_n_act; ri++) {
    for (int s = 0; s < 2; s++) {
      g_act_w2_din[ri][s] = 0;
      g_act_w2_m1[ri][s] = 0;
      g_act_w2_m2[ri][s] = 0;
      g_act_w2_r1_inc[ri][s][0] = 0ULL;
      g_act_w2_r1_inc[ri][s][1] = 0ULL;
      g_act_w2_r1_inc[ri][s][2] = 0ULL;
    }
    int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z;
    uint8_t dout = g_act_rows[ri].dout;
    uint8_t lm = g_row_live_mask[(y << 5) + z];
    int slot = 0;
    for (int din = 1; din < 32 && slot < 2; din++) {
      if (g_chi_w[din] != 2) continue;
      if (!((g_chi_valid_mask[dout] >> din) & 1U)) continue;
      uint8_t m1 = 0, m2 = 0, om = 0;
      if (derive_w2_quad((uint8_t)din, dout, &m1, &m2, &om) && (om & lm) != 0) {
        g_act_w2_din[ri][slot] = (uint8_t)din;
        g_act_w2_m1[ri][slot] = m1;
        g_act_w2_m2[ri][slot] = m2;
        uint64_t sa[25], sb[25];
        uint32_t b1_q[25];
        int rb = (y << 2) + y;
        for (int i = 0; i < 25; i++) sa[i] = 0ULL;
        for (int x = 0; x < 5; x++) if ((om >> x) & 1U) sa[rb + x] = (1ULL << z) | (1ULL << (z + 32));
        keccak_L64(sa, sb);
        for (int i = 0; i < 25; i++) b1_q[i] = (uint32_t)(sb[i] & 0xFFFFFFFFULL);
        for (int e = 0; e < g_n_r1_eqs; e++) {
          int rbe = (int)MUL5[g_r1_eqs[e].y], ez = (int)g_r1_eqs[e].z;
          uint8_t em = g_r1_eqs[e].m;
          int bq = 0;
          for (int x = 0; x < 5; x++) if ((em >> x) & 1U) bq ^= (int)((b1_q[rbe + x] >> ez) & 1U);
          if (bq & 1) g_act_w2_r1_inc[ri][slot][e >> 6] |= 1ULL << (e & 63);
        }
        for (int p = 0; p < g_n_polar0; p++) {
          int e = g_n_r1_eqs + p;
          uint32_t acc = 0U;
          for (int l = 0; l < 25; l++) acc ^= (b1_q[l] & g_polar0_mask[p][l]);
          if (pure_parity32(acc)) g_act_w2_r1_inc[ri][slot][e >> 6] |= 1ULL << (e & 63);
        }
        slot++;
      }
    }
  }
  memset(g_dp_table, 0, sizeof(g_dp_table));
  ops_add(OPCAT_INIT, 43500000ULL, (uint64_t)DP_WORDS);
}

/* ==================== 5. Phase 1: Generalized CDCL + Dual-EGauss + chi_5-GAC Solver ==================== */
#define REASON_DEC    0
#define REASON_CLAUSE 1
#define REASON_CHI5   2
#define REASON_XORD   3
#define REASON_XORU   4
static inline int p1_lit_make(int v, int vb) { return (v << 1) | ((vb & 1) ^ 1); }
static inline int p1_lit_var(int l)          { return l >> 1; }
static inline int p1_lit_sign(int l)         { return l & 1; }
static inline int p1_lit_val(int l) {
  int8_t v = g_ws.p1.val[l >> 1];
  return (v < 0) ? -1 : (v ^ (l & 1));
}
static inline int p1_var_better(const Phase1SolverWS *s, int a, int b) {
  uint32_t aa = s->act[a], ab = s->act[b];
  return (aa > ab) || (aa == ab && a < b);
}
static inline uint64_t p1_heap_up(Phase1SolverWS *s, int i) {
  int v = (int)s->heap[i];
  uint32_t av = s->act[v];
  uint64_t steps = 0ULL;
  while (i > 0) {
    int p = (i - 1) >> 1;
    int pv = (int)s->heap[p];
    uint32_t apv = s->act[pv];
    if (apv > av || (apv == av && pv < v)) break;
    s->heap[i] = (int16_t)pv;
    s->heap_pos[pv] = (int16_t)i;
    i = p;
    steps++;
  }
  s->heap[i] = (int16_t)v;
  s->heap_pos[v] = (int16_t)i;
  return steps;
}
static inline uint64_t p1_heap_down(Phase1SolverWS *s, int i) {
  int n = s->heap_sz;
  int v = (int)s->heap[i];
  uint32_t av = s->act[v];
  uint64_t steps = 0ULL;
  while (1) {
    int l = (i << 1) + 1;
    if (l >= n) break;
    int r = l + 1;
    int best = l;
    if (r < n && p1_var_better(s, (int)s->heap[r], (int)s->heap[l])) best = r;
    int bv = (int)s->heap[best];
    uint32_t abv = s->act[bv];
    if (av > abv || (av == abv && v < bv)) break;
    s->heap[i] = (int16_t)bv;
    s->heap_pos[bv] = (int16_t)i;
    i = best;
    steps++;
  }
  s->heap[i] = (int16_t)v;
  s->heap_pos[v] = (int16_t)i;
  return steps;
}
static inline uint64_t p1_heap_insert(Phase1SolverWS *s, int v) {
  int i = s->heap_sz++;
  s->heap[i] = (int16_t)v;
  s->heap_pos[v] = (int16_t)i;
  return p1_heap_up(s, i);
}
static int p1_enqueue(int v, int val, uint8_t rtype, int32_t rid, uint16_t chi_rm) {
  Phase1SolverWS *s = &g_ws.p1;
  if (s->val[v] >= 0) {
    ops_add(OPCAT_P1, 4ULL, 0ULL);
    return (s->val[v] == (int8_t)val) ? 1 : 0;
  }
  s->val[v] = (int8_t)val;
  int ri = (int)g_var_ri[v];
  int br = (int)g_var_br[v];
  if (s->w2_bias_mode == 0 || s->w2_bias_mode == 3 || v >= g_n_db_vars || g_act_w2_mask[ri] == 0) {
    s->saved_phase[v] = (int8_t)val;
  } else if (s->w2_bias_mode == 1 && val == 0) {
    s->saved_phase[v] = 0;
  }
  s->level[v] = (int16_t)s->dec_level;
  s->rtype[v] = rtype;
  s->rid[v] = rid;
  s->chi_rmask[v] = chi_rm;
  uint64_t vm = 1ULL << (v & 63);
  int vw = v >> 6;
  s->unassigned[vw] &= ~vm;
  if (s->dec_level == 0) s->seen_lvl0[vw] |= vm;
  if (val) s->val_bits[vw] |= vm;
  else     s->val_bits[vw] &= ~vm;
  uint16_t bm = (uint16_t)(1U << br);
  s->row_known[ri] |= bm;
  if (val) s->row_vals[ri] |= bm;
  else     s->row_vals[ri] &= (uint16_t)(~bm);
  s->trail[s->trail_sz++] = (int16_t)v;
  ops_add(OPCAT_P1, 28ULL, 0ULL);
  return 1;
}
static void p1_backtrack(int lvl) {
  Phase1SolverWS *s = &g_ws.p1;
  uint64_t popped = 0ULL, hsteps = 0ULL;
  while (s->trail_sz > s->trail_lim[lvl]) {
    int v = s->trail[--s->trail_sz];
    s->val[v] = -1;
    uint64_t vm = 1ULL << (v & 63);
    int vw = v >> 6;
    s->unassigned[vw] |= vm;
    s->val_bits[vw] &= ~vm;
    int ri = (int)g_var_ri[v];
    int br = (int)g_var_br[v];
    uint16_t bm = (uint16_t)(1U << br);
    s->row_known[ri] &= (uint16_t)(~bm);
    s->row_vals[ri] &= (uint16_t)(~bm);
    if (s->heap_pos[v] < 0) hsteps += 1ULL + p1_heap_insert(s, v);
    popped++;
  }
  s->dec_level = lvl;
  s->qhead = s->trail_sz;
  ops_add(OPCAT_P1, 8ULL + (popped << 5) + (hsteps << 4), 0ULL);
}
static void p1_move_md_nb(int r, int old_nb, int new_nb) {
  Phase1SolverWS *s = &g_ws.p1;
  if (old_nb == new_nb) { ops_add(OPCAT_P1, 2ULL, 0ULL); return; }
  uint64_t steps = 0ULL;
  if (old_nb >= 0) {
    int16_t *pp = &s->md_nb_head[old_nb];
    while (*pp >= 0) {
      steps++;
      if (*pp == r) { *pp = s->md_nb_next[r]; break; }
      pp = &s->md_nb_next[*pp];
    }
  }
  s->md_nonbasic[r] = (int16_t)new_nb;
  if (new_nb >= 0) { s->md_nb_next[r] = s->md_nb_head[new_nb]; s->md_nb_head[new_nb] = (int16_t)r; }
  ops_add(OPCAT_P1, 12ULL + (steps << 3), 0ULL);
}
static void p1_move_mu_nb(int r, int old_nb, int new_nb) {
  Phase1SolverWS *s = &g_ws.p1;
  if (old_nb == new_nb) { ops_add(OPCAT_P1, 2ULL, 0ULL); return; }
  uint64_t steps = 0ULL;
  if (old_nb >= 0) {
    int16_t *pp = &s->mu_nb_head[old_nb];
    while (*pp >= 0) {
      steps++;
      if (*pp == r) { *pp = s->mu_nb_next[r]; break; }
      pp = &s->mu_nb_next[*pp];
    }
  }
  s->mu_nonbasic[r] = (int16_t)new_nb;
  if (new_nb >= 0) { s->mu_nb_next[r] = s->mu_nb_head[new_nb]; s->mu_nb_head[new_nb] = (int16_t)r; }
  ops_add(OPCAT_P1, 12ULL + (steps << 3), 0ULL);
}
/* 256-bit Vec256-native linear watch scanners & parity evaluators for g_md (3 Vec256s) and g_mu (6 Vec256s) */
static inline int p1_find_nb_md256(const Phase1SolverWS *s, int r, int bc) {
  const Vec256 *md_v = (const Vec256 *)(const void *)g_md[r];
  const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned;
  int bc_blk = bc >> 8;
  uint64_t bsc = 0ULL;
  for (int blk = 0; blk < 3; blk++) {
    bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
    __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&md_v[blk]);
    __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
    if (blk < 2 && blk != bc_blk && _mm256_testz_si256(va, vb)) continue;
    Vec256 mv;
    _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
    Vec256 mv;
    v256_and_out(&mv, &md_v[blk], &un_v[blk]);
#endif
    if (blk == 2) mv.w[3] = 0ULL; /* w[11] holds dcap[0], not dB0 vars! */
    if (blk == bc_blk) mv.w[(bc >> 6) & 3] &= ~(1ULL << (bc & 63));
    if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) != 0ULL) {
      int k = mv.w[0] ? 0 : (mv.w[1] ? 1 : (mv.w[2] ? 2 : 3));
      uint64_t w256 = (bsc << 1) + bsc;
      ops_add(OPCAT_P1, 14ULL + (bsc << 3) + w256, w256);
      return (((blk << 2) + k) << 6) + pure_lsb64(mv.w[k]);
    }
  }
  ops_add(OPCAT_P1, 47ULL, 9ULL);
  return -1;
}
static inline void p1_find_two_md256(const Phase1SolverWS *s, int r, int *piv_o, int *sec_o) {
  const Vec256 *md_v = (const Vec256 *)(const void *)g_md[r];
  const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned;
  int piv_c = -1, sec_c = -1;
  uint64_t bsc = 0ULL;
  for (int blk = 0; blk < 3 && sec_c < 0; blk++) {
    bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
    __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&md_v[blk]);
    __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
    if (blk < 2 && _mm256_testz_si256(va, vb)) continue;
    Vec256 mv;
    _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
    Vec256 mv;
    v256_and_out(&mv, &md_v[blk], &un_v[blk]);
#endif
    if (blk == 2) mv.w[3] = 0ULL;
    if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) == 0ULL) continue;
    for (int k = 0; k < 4; k++) {
      uint64_t m = mv.w[k];
      if (!m) continue;
      int w = (blk << 2) + k;
      int c = (w << 6) + pure_lsb64(m);
      if (piv_c < 0) {
        piv_c = c;
        m &= m - 1ULL;
        if (m) { sec_c = (w << 6) + pure_lsb64(m); break; }
      } else {
        sec_c = c;
        break;
      }
    }
  }
  uint64_t w256 = (bsc << 1) + bsc;
  ops_add(OPCAT_P1, 18ULL + (bsc << 3) + w256, w256);
    *piv_o = piv_c;
    *sec_o = sec_c;
}
static inline int p1_find_nb_mu256(const Phase1SolverWS *s, int r, int bc) {
  const Vec256 *mu_v = (const Vec256 *)(const void *)g_mu[r];
  const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned;
  int bc_blk = bc >> 8;
  uint64_t bsc = 0ULL;
  for (int blk = 0; blk < 6; blk++) {
    bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
    __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&mu_v[blk]);
    __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
    if (blk != bc_blk && _mm256_testz_si256(va, vb)) continue;
    Vec256 mv;
    _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
    Vec256 mv;
    v256_and_out(&mv, &mu_v[blk], &un_v[blk]); /* unassigned[21..23] == 0ULL! */
#endif
    if (blk == bc_blk) mv.w[(bc >> 6) & 3] &= ~(1ULL << (bc & 63));
    if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) != 0ULL) {
      int k = mv.w[0] ? 0 : (mv.w[1] ? 1 : (mv.w[2] ? 2 : 3));
      uint64_t w256 = (bsc << 1) + bsc;
      ops_add(OPCAT_P1, 14ULL + (bsc << 3) + w256, w256);
      return (((blk << 2) + k) << 6) + pure_lsb64(mv.w[k]);
    }
  }
  ops_add(OPCAT_P1, 80ULL, 18ULL);
  return -1;
}
static inline void p1_find_two_mu256(const Phase1SolverWS *s, int r, int *piv_o, int *sec_o) {
  const Vec256 *mu_v = (const Vec256 *)(const void *)g_mu[r];
  const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned;
  int piv_c = -1, sec_c = -1;
  uint64_t bsc = 0ULL;
  for (int blk = 0; blk < 6 && sec_c < 0; blk++) {
    bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
    __m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&mu_v[blk]);
    __m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
    if (_mm256_testz_si256(va, vb)) continue;
    Vec256 mv;
    _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
    Vec256 mv;
    v256_and_out(&mv, &mu_v[blk], &un_v[blk]);
#endif
    if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) == 0ULL) continue;
    for (int k = 0; k < 4; k++) {
      uint64_t m = mv.w[k];
      if (!m) continue;
      int w = (blk << 2) + k;
      int c = (w << 6) + pure_lsb64(m);
      if (piv_c < 0) {
        piv_c = c;
        m &= m - 1ULL;
        if (m) { sec_c = (w << 6) + pure_lsb64(m); break; }
      } else {
        sec_c = c;
        break;
      }
    }
  }
  uint64_t w256 = (bsc << 1) + bsc;
  ops_add(OPCAT_P1, 18ULL + (bsc << 3) + w256, w256);
    *piv_o = piv_c;
    *sec_o = sec_c;
}
static int p1_eval_md(int r, int skip_v, int *hi_out) {
  Phase1SolverWS *s = &g_ws.p1;
  if (!hi_out) {
    const Vec256 *md_v = (const Vec256 *)(const void *)g_md[r];
    const Vec256 *vb_v = (const Vec256 *)(const void *)s->val_bits;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
    __m256i x0 = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&md_v[0]),
                   _mm256_loadu_si256((const __m256i *)(const void *)&vb_v[0]));
    __m256i x1 = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&md_v[1]),
                   _mm256_loadu_si256((const __m256i *)(const void *)&vb_v[1]));
    __m256i x2 = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&md_v[2]),
                   _mm256_loadu_si256((const __m256i *)(const void *)&vb_v[2]));
    x2 = _mm256_and_si256(x2, _mm256_setr_epi64x(-1LL, -1LL, -1LL, 0LL));
    x0 = _mm256_xor_si256(_mm256_xor_si256(x0, x1), x2);
    __m128i h = _mm_xor_si128(_mm256_castsi256_si128(x0), _mm256_extracti128_si256(x0, 1));
    uint64_t acc = (uint64_t)_mm_cvtsi128_si64(h) ^ (uint64_t)_mm_extract_epi64(h, 1);
#else
    Vec256 a0, a1, a2;
    v256_and_out(&a0, &md_v[0], &vb_v[0]);
    v256_and_out(&a1, &md_v[1], &vb_v[1]);
    v256_and_out(&a2, &md_v[2], &vb_v[2]);
    a2.w[3] = 0ULL;
    v256_xor(&a0, &a1);
    v256_xor(&a0, &a2);
    uint64_t acc = a0.w[0] ^ a0.w[1] ^ a0.w[2] ^ a0.w[3];
#endif
    if (skip_v >= 0) {
      int sw = skip_v >> 6;
      acc ^= (g_md[r][sw] & s->val_bits[sw]) & (1ULL << (skip_v & 63));
    }
    ops_add(OPCAT_P1, 24ULL, 11ULL);
    return (int)s->md_rhs[r] ^ pure_parity64(acc);
  }
  uint64_t acc = 0ULL, nbits = 0ULL;
  int hi_l = -1, hi_v = -1;
  for (int w = 0; w < g_md_vwords; w++) {
    uint64_t m = g_md[r][w];
    if (skip_v >= 0 && w == (skip_v >> 6)) m &= ~(1ULL << (skip_v & 63));
    acc ^= (m & s->val_bits[w]);
    while (m) {
      int b = pure_lsb64(m), v = (w << 6) + b;
      if (s->level[v] > hi_l) { hi_l = s->level[v]; hi_v = v; }
      m &= m - 1ULL;
      nbits++;
    }
  }
    *hi_out = hi_v;
  ops_add(OPCAT_P1, 48ULL + (nbits << 4), 0ULL);
  return (int)s->md_rhs[r] ^ pure_parity64(acc);
}
static int p1_eval_mu(int r, int skip_v, int *hi_out) {
  Phase1SolverWS *s = &g_ws.p1;
  if (!hi_out) {
    const Vec256 *mu_v = (const Vec256 *)(const void *)g_mu[r];
    const Vec256 *vb_v = (const Vec256 *)(const void *)s->val_bits;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
    __m256i x = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&mu_v[0]),
                  _mm256_loadu_si256((const __m256i *)(const void *)&vb_v[0]));
    for (int blk = 1; blk < 6; blk++) {
      __m256i t = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&mu_v[blk]),
                    _mm256_loadu_si256((const __m256i *)(const void *)&vb_v[blk]));
      x = _mm256_xor_si256(x, t);
    }
    __m128i h = _mm_xor_si128(_mm256_castsi256_si128(x), _mm256_extracti128_si256(x, 1));
    uint64_t acc = (uint64_t)_mm_cvtsi128_si64(h) ^ (uint64_t)_mm_extract_epi64(h, 1);
#else
    Vec256 acc_v, t_v;
    v256_and_out(&acc_v, &mu_v[0], &vb_v[0]);
    for (int blk = 1; blk < 6; blk++) {
      v256_and_out(&t_v, &mu_v[blk], &vb_v[blk]);
      v256_xor(&acc_v, &t_v);
    }
    uint64_t acc = acc_v.w[0] ^ acc_v.w[1] ^ acc_v.w[2] ^ acc_v.w[3];
#endif
    if (skip_v >= 0) {
      int sw = skip_v >> 6;
      acc ^= (g_mu[r][sw] & s->val_bits[sw]) & (1ULL << (skip_v & 63));
    }
    ops_add(OPCAT_P1, 36ULL, 23ULL);
    return (int)s->mu_rhs[r] ^ pure_parity64(acc);
  }
  uint64_t acc = 0ULL, nbits = 0ULL;
  int hi_l = -1, hi_v = -1;
  for (int w = 0; w < g_mu_vwords; w++) {
    uint64_t m = g_mu[r][w];
    if (skip_v >= 0 && w == (skip_v >> 6)) m &= ~(1ULL << (skip_v & 63));
    acc ^= (m & s->val_bits[w]);
    while (m) {
      int b = pure_lsb64(m), v = (w << 6) + b;
      if (s->level[v] > hi_l) { hi_l = s->level[v]; hi_v = v; }
      m &= m - 1ULL;
      nbits++;
    }
  }
    *hi_out = hi_v;
  ops_add(OPCAT_P1, 72ULL + (nbits << 4), 0ULL);
  return (int)s->mu_rhs[r] ^ pure_parity64(acc);
}
static void p1_confl_md(int r) {
  Phase1SolverWS *s = &g_ws.p1;
  s->confl_len = 0;
  for (int w = 0; w < g_md_vwords; w++) {
    uint64_t m = g_md[r][w];
    while (m) {
      int b = pure_lsb64(m), v = (w << 6) + b;
      s->confl_lits[s->confl_len++] = (int16_t)p1_lit_make(v, s->val[v] ^ 1);
      m &= m - 1ULL;
    }
  }
  uint64_t cl = (uint64_t)s->confl_len;
  ops_add(OPCAT_P1, 44ULL + (cl << 4), 0ULL);
}
static void p1_confl_mu(int r) {
  Phase1SolverWS *s = &g_ws.p1;
  s->confl_len = 0;
  for (int w = 0; w < g_mu_vwords; w++) {
    uint64_t m = g_mu[r][w];
    while (m) {
      int b = pure_lsb64(m), v = (w << 6) + b;
      s->confl_lits[s->confl_len++] = (int16_t)p1_lit_make(v, s->val[v] ^ 1);
      m &= m - 1ULL;
    }
  }
  uint64_t cl = (uint64_t)s->confl_len;
  ops_add(OPCAT_P1, 76ULL + (cl << 4), 0ULL);
}
static int p1_prop_md(int v) {
  Phase1SolverWS *s = &g_ws.p1;
  int16_t *pp = &s->md_nb_head[v];
  while (*pp >= 0) {
    int r = *pp, bc = g_md_basic[r];
    int new_nb = p1_find_nb_md256(s, r, bc);
    if (new_nb >= 0) {
            *pp = s->md_nb_next[r];
      s->md_nonbasic[r] = (int16_t)new_nb;
      s->md_nb_next[r] = s->md_nb_head[new_nb];
      s->md_nb_head[new_nb] = (int16_t)r;
      ops_add(OPCAT_P1, 14ULL, 0ULL);
    } else {
      int need = p1_eval_md(r, bc, NULL);
      pp = &s->md_nb_next[r];
      if (s->val[bc] < 0) {
        ops_add(OPCAT_P1, 5ULL, 0ULL);
        p1_enqueue(bc, need, REASON_XORD, r, 0);
      } else {
        ops_add(OPCAT_P1, 6ULL, 0ULL);
        if (s->val[bc] != need) { p1_confl_md(r); return 0; }
      }
    }
  }
  int r = s->md_basic_of_var[v];
  ops_add(OPCAT_P1, 4ULL, 0ULL);
  if (r >= 0) {
    int piv_c = -1, sec_c = -1;
    p1_find_two_md256(s, r, &piv_c, &sec_c);
    if (piv_c < 0) {
      if (s->val[v] != p1_eval_md(r, v, NULL)) { p1_confl_md(r); return 0; }
    } else if (sec_c < 0) {
      p1_move_md_nb(r, s->md_nonbasic[r], piv_c);
      p1_enqueue(piv_c, p1_eval_md(r, piv_c, NULL), REASON_XORD, r, 0);
    } else {
      int pw = piv_c >> 6;
      uint64_t pm = 1ULL << (piv_c & 63);
      s->md_basic_of_var[v] = -1;
      g_md_basic[r] = (int16_t)piv_c;
      s->md_basic_of_var[piv_c] = (int16_t)r;
      p1_move_md_nb(r, s->md_nonbasic[r], sec_c);
      int16_t dirty[MAX_MD_ROWS];
      int n_dirty = 0;
      uint64_t elim_cnt = 0ULL;
      const Vec256 *src = (const Vec256 *)(const void *)g_md[r];
      Vec256 s0 = src[0], s1 = src[1], s2 = src[2], s3 = src[3];
      uint8_t mr = s->md_rhs[r];
      for (int r2 = 0; r2 < g_n_md; r2++) {
        if (r2 != r && (g_md[r2][pw] & pm)) {
          Vec256 *dst = (Vec256 *)(void *)g_md[r2];
          v256_xor(&dst[0], &s0);
          v256_xor(&dst[1], &s1);
          v256_xor(&dst[2], &s2);
          v256_xor(&dst[3], &s3);
          s->md_rhs[r2] ^= mr;
          int onb = s->md_nonbasic[r2];
          if (onb < 0 || !((g_md[r2][onb >> 6] >> (onb & 63)) & 1ULL)) dirty[n_dirty++] = (int16_t)r2;
          elim_cnt++;
        }
      }
      uint64_t w_el = 4ULL + ((elim_cnt << 3) + (elim_cnt << 2));
      uint64_t s_el = 20ULL + ((uint64_t)g_n_md << 2) + ((elim_cnt << 3) + (elim_cnt << 2));
      ops_add(OPCAT_P1, s_el + w_el, w_el);
      int confl_r = -1;
      for (int di = 0; di < n_dirty; di++) {
        int r2 = dirty[di], bc2 = g_md_basic[r2], onb = s->md_nonbasic[r2];
        int nb2 = p1_find_nb_md256(s, r2, bc2);
        if (nb2 >= 0) p1_move_md_nb(r2, onb, nb2);
        else {
          int hi2 = -1, need2 = p1_eval_md(r2, bc2, &hi2);
          p1_move_md_nb(r2, onb, hi2);
          if (s->val[bc2] < 0) p1_enqueue(bc2, need2, REASON_XORD, r2, 0);
          else if (s->val[bc2] != need2 && confl_r < 0) confl_r = r2;
        }
      }
      if (confl_r >= 0) { p1_confl_md(confl_r); return 0; }
    }
  }
  return 1;
}
static int p1_prop_mu(int v) {
  Phase1SolverWS *s = &g_ws.p1;
  int16_t *pp = &s->mu_nb_head[v];
  while (*pp >= 0) {
    int r = *pp, bc = g_mu_basic[r];
    int new_nb = p1_find_nb_mu256(s, r, bc);
    if (new_nb >= 0) {
            *pp = s->mu_nb_next[r];
      s->mu_nonbasic[r] = (int16_t)new_nb;
      s->mu_nb_next[r] = s->mu_nb_head[new_nb];
      s->mu_nb_head[new_nb] = (int16_t)r;
      ops_add(OPCAT_P1, 14ULL, 0ULL);
    } else {
      int need = p1_eval_mu(r, bc, NULL);
      pp = &s->mu_nb_next[r];
      if (s->val[bc] < 0) {
        ops_add(OPCAT_P1, 5ULL, 0ULL);
        p1_enqueue(bc, need, REASON_XORU, r, 0);
      } else {
        ops_add(OPCAT_P1, 6ULL, 0ULL);
        if (s->val[bc] != need) { p1_confl_mu(r); return 0; }
      }
    }
  }
  int r = s->mu_basic_of_var[v];
  ops_add(OPCAT_P1, 4ULL, 0ULL);
  if (r >= 0) {
    int piv_c = -1, sec_c = -1;
    p1_find_two_mu256(s, r, &piv_c, &sec_c);
    if (piv_c < 0) {
      if (s->val[v] != p1_eval_mu(r, v, NULL)) { p1_confl_mu(r); return 0; }
    } else if (sec_c < 0) {
      p1_move_mu_nb(r, s->mu_nonbasic[r], piv_c);
      p1_enqueue(piv_c, p1_eval_mu(r, piv_c, NULL), REASON_XORU, r, 0);
    } else {
      int pw = piv_c >> 6;
      uint64_t pm = 1ULL << (piv_c & 63);
      s->mu_basic_of_var[v] = -1;
      g_mu_basic[r] = (int16_t)piv_c;
      s->mu_basic_of_var[piv_c] = (int16_t)r;
      p1_move_mu_nb(r, s->mu_nonbasic[r], sec_c);
      int16_t dirty[MAX_MU_ROWS];
      int n_dirty = 0;
      uint64_t elim_cnt = 0ULL;
      const Vec256 *src = (const Vec256 *)(const void *)g_mu[r];
      Vec256 s0 = src[0], s1 = src[1], s2 = src[2], s3 = src[3];
      Vec256 s4 = src[4], s5 = src[5], s6 = src[6], s7 = src[7];
      uint8_t mr = s->mu_rhs[r];
      for (int r2 = 0; r2 < g_n_mu; r2++) {
        if (r2 != r && (g_mu[r2][pw] & pm)) {
          Vec256 *dst = (Vec256 *)(void *)g_mu[r2];
          v256_xor(&dst[0], &s0); v256_xor(&dst[1], &s1);
          v256_xor(&dst[2], &s2); v256_xor(&dst[3], &s3);
          v256_xor(&dst[4], &s4); v256_xor(&dst[5], &s5);
          v256_xor(&dst[6], &s6); v256_xor(&dst[7], &s7);
          s->mu_rhs[r2] ^= mr;
          int onb = s->mu_nonbasic[r2];
          if (onb < 0 || !((g_mu[r2][onb >> 6] >> (onb & 63)) & 1ULL)) dirty[n_dirty++] = (int16_t)r2;
          elim_cnt++;
        }
      }
      uint64_t w_el = 8ULL + ((elim_cnt << 4) + (elim_cnt << 3));
      uint64_t s_el = 20ULL + ((uint64_t)g_n_mu << 2) + ((elim_cnt << 3) + (elim_cnt << 2));
      ops_add(OPCAT_P1, s_el + w_el, w_el);
      int confl_r = -1;
      for (int di = 0; di < n_dirty; di++) {
        int r2 = dirty[di], bc2 = g_mu_basic[r2], onb = s->mu_nonbasic[r2];
        int nb2 = p1_find_nb_mu256(s, r2, bc2);
        if (nb2 >= 0) p1_move_mu_nb(r2, onb, nb2);
        else {
          int hi2 = -1, need2 = p1_eval_mu(r2, bc2, &hi2);
          p1_move_mu_nb(r2, onb, hi2);
          if (s->val[bc2] < 0) p1_enqueue(bc2, need2, REASON_XORU, r2, 0);
          else if (s->val[bc2] != need2 && confl_r < 0) confl_r = r2;
        }
      }
      if (confl_r >= 0) { p1_confl_mu(confl_r); return 0; }
    }
  }
  return 1;
}
static int p1_prop_chi5(int ri) {
  Phase1SolverWS *s = &g_ws.p1;
  uint8_t dout = g_act_rows[ri].dout;
  uint32_t km = (uint32_t)s->row_known[ri], kv = (uint32_t)s->row_vals[ri];
  const uint32_t *cols = g_chi_col32[dout];
  uint32_t surv = g_chi_valid_mask[dout];
  uint32_t tkm = km;
  uint64_t nk = 0ULL;
  while (tkm) {
    int b = pure_lsb32(tkm); tkm &= tkm - 1U;
    uint32_t c = cols[b];
    surv &= ((kv >> b) & 1U) ? c : (~c);
    nk++;
  }
  int base_b = (ri << 2) + ri;
  if (surv == 0U) {
    s->confl_len = 0;
    tkm = km;
    while (tkm) {
      int b = pure_lsb32(tkm); tkm &= tkm - 1U;
      int v = (b < 5) ? (base_b + b) : (g_n_db_vars + base_b + (b - 5));
      s->confl_lits[s->confl_len++] = (int16_t)p1_lit_make(v, ((kv >> b) & 1U) ^ 1U);
    }
    ops_add(OPCAT_P1, 48ULL + (nk << 4), 0ULL);
    return 0;
  }
  uint32_t ukm = (~km) & 0x3FFU;
  if (!ukm) {
    ops_add(OPCAT_P1, 20ULL + (nk << 3), 0ULL);
    return 1;
  }
  if ((surv & (surv - 1U)) == 0U) {
    int pidx = pure_lsb32(surv);
    uint32_t p = (uint32_t)g_chi_pairs[dout][pidx];
    uint16_t snap = (uint16_t)km;
    uint64_t nf = 0ULL;
    while (ukm) {
      int b = pure_lsb32(ukm); ukm &= ukm - 1U;
      int v = (b < 5) ? (base_b + b) : (g_n_db_vars + base_b + (b - 5));
      p1_enqueue(v, (int)((p >> b) & 1U), REASON_CHI5, ri, snap);
      nf++;
    }
    ops_add(OPCAT_P1, 32ULL + (nk << 3) + (nf << 3), 0ULL);
    return 1;
  }
  uint32_t forced = 0U, fvals = 0U, tuk = ukm;
  uint64_t nu = 0ULL;
  while (tuk) {
    int b = pure_lsb32(tuk); tuk &= tuk - 1U;
    uint32_t c = cols[b];
    if ((surv & c) == 0U) { forced |= 1U << b; }
    else if ((surv & (~c)) == 0U) { forced |= 1U << b; fvals |= 1U << b; }
    nu++;
  }
  ops_add(OPCAT_P1, 24ULL + (nk << 3) + (nu << 3), 0ULL);
  if (forced) {
    uint16_t snap = (uint16_t)km;
    uint64_t nf = 0ULL;
    while (forced) {
      int b = pure_lsb32(forced); forced &= forced - 1U;
      int v = (b < 5) ? (base_b + b) : (g_n_db_vars + base_b + (b - 5));
      p1_enqueue(v, (int)((fvals >> b) & 1U), REASON_CHI5, ri, snap);
      nf++;
    }
    ops_add(OPCAT_P1, 16ULL + (nf << 3), 0ULL);
  }
  return 1;
}
static int p1_prop_clauses(int false_lit) {
  Phase1SolverWS *s = &g_ws.p1;
  if (s->cl_wcnt == 0) return 1;
  int16_t *pp = &s->cl_whead[false_lit];
  while (*pp >= 0) {
    int wi = *pp;
    ops_add(OPCAT_P1, 10ULL, 0ULL);
    if (p1_lit_val(s->cl_wblock[wi]) == 1) { pp = &s->cl_wnext[wi]; continue; }
    int32_t cref = s->cl_wcref[wi];
    int16_t *cl = &s->arena[cref];
    int len = (int)cl[0];
    int16_t *lits = &cl[2];
    if (lits[0] == (int16_t)false_lit) { lits[0] = lits[1]; lits[1] = (int16_t)false_lit; }
    int16_t first = lits[0];
    ops_add(OPCAT_P1, 14ULL, 0ULL);
    if (p1_lit_val(first) == 1) { s->cl_wblock[wi] = first; pp = &s->cl_wnext[wi]; continue; }
    int found = 0;
    int k;
    for (k = 2; k < len; k++) {
      if (p1_lit_val(lits[k]) != 0) {
        lits[1] = lits[k]; lits[k] = (int16_t)false_lit;
                *pp = s->cl_wnext[wi];
        int nwl = (int)lits[1];
        s->cl_wblock[wi] = first; s->cl_wnext[wi] = s->cl_whead[nwl]; s->cl_whead[nwl] = (int16_t)wi;
        found = 1; break;
      }
    }
    ops_add(OPCAT_P1, ((uint64_t)(k - 1) << 3) + (found ? 16ULL : 0ULL), 0ULL);
    if (found) continue;
    pp = &s->cl_wnext[wi];
    if (p1_lit_val(first) == 0) {
      s->confl_len = len;
      for (int i = 0; i < len; i++) s->confl_lits[i] = lits[i];
      ops_add(OPCAT_P1, 10ULL + ((uint64_t)len << 2), 0ULL);
      return 0;
    }
    p1_enqueue(p1_lit_var(first), p1_lit_sign(first) ^ 1, REASON_CLAUSE, cref, 0);
  }
  return 1;
}
static int p1_prop_all(void) {
  Phase1SolverWS *s = &g_ws.p1;
  while (s->qhead < s->trail_sz) {
    int v = s->trail[s->qhead++];
    ops_add(OPCAT_P1, 10ULL, 0ULL);
    if (!p1_prop_clauses(p1_lit_make(v, s->val[v] ^ 1))) return 0;
    int ri = (int)g_var_ri[v];
    if (!p1_prop_chi5(ri)) return 0;
    if (v < g_n_db_vars && !p1_prop_md(v)) return 0;
    if (!p1_prop_mu(v)) return 0;
  }
  return 1;
}
static inline void p1_mark_lit(int v, int vn, int clvl, int *pc) {
  Phase1SolverWS *s = &g_ws.p1;
  if (s->seen[v] || s->level[v] == 0) { ops_add(OPCAT_P1, 6ULL, 0ULL); return; }
  s->seen[v] = 1;
  s->seen_lvl0[v >> 6] |= 1ULL << (v & 63);
  s->seen_stack[s->seen_sp++] = (int16_t)v;
  s->act[v] += s->vsids_inc;
  if (s->act[v] >= (1U << 30)) {
    for (int i = 0; i < g_n_vars; i++) s->act[i] >>= 16;
    s->vsids_inc >>= 16;
    if (s->vsids_inc < 16U) s->vsids_inc = 16U;
    ops_add(OPCAT_P1, (uint64_t)g_n_vars << 2, 0ULL);
  }
  uint64_t hup = (s->heap_pos[v] >= 0) ? p1_heap_up(s, (int)s->heap_pos[v]) : 0ULL;
  if (s->level[v] >= clvl) (*pc)++;
  else s->learnt[s->learnt_len++] = (int16_t)p1_lit_make(v, vn);
  ops_add(OPCAT_P1, 20ULL + (hup << 4), 0ULL);
}
static int p1_analyze(int *bt_out) {
  Phase1SolverWS *s = &g_ws.p1;
  s->learnt_len = 1; s->seen_sp = 0;
  int pc = 0, clvl = 0;
  for (int i = 0; i < s->confl_len; i++) {
    int lv = s->level[p1_lit_var(s->confl_lits[i])];
    if (lv > clvl) clvl = lv;
  }
  ops_add(OPCAT_P1, 16ULL + ((uint64_t)s->confl_len << 3), 0ULL);
  if (clvl == 0) { *bt_out = -1; return 0; }
  for (int i = 0; i < s->confl_len; i++) {
    int l = s->confl_lits[i];
    p1_mark_lit(p1_lit_var(l), p1_lit_sign(l) ^ 1, clvl, &pc);
  }
  int idx = s->trail_sz - 1, p = -1;
  while (1) {
    uint64_t skip = 0ULL;
    while (!s->seen[s->trail[idx]]) { idx--; skip++; }
    p = s->trail[idx--];
    s->seen[p] = 0;
    pc--;
    ops_add(OPCAT_P1, 16ULL + (skip << 3), 0ULL);
    if (pc <= 0) break;
    uint8_t rt = s->rtype[p];
    int32_t rid = s->rid[p];
    if (rt == REASON_CLAUSE) {
      int16_t *cl = &s->arena[rid];
      int len = (int)cl[0];
      ops_add(OPCAT_P1, 6ULL + ((uint64_t)len << 2), 0ULL);
      for (int k = 1; k < len; k++) {
        int l = cl[2 + k];
        p1_mark_lit(p1_lit_var(l), p1_lit_sign(l) ^ 1, clvl, &pc);
      }
    } else if (rt == REASON_CHI5) {
      int ri = (int)rid, bb = (ri << 2) + ri;
      uint16_t km = s->chi_rmask[p];
      ops_add(OPCAT_P1, 45ULL, 0ULL);
      for (int b = 0; b < 10; b++) {
        if ((km >> b) & 1U) {
          int v = (b < 5) ? (bb + b) : (g_n_db_vars + bb + (b - 5));
          if (v != p) p1_mark_lit(v, s->val[v] ^ 1, clvl, &pc);
        }
      }
    } else if (rt == REASON_XORD) {
      int r = (int)rid;
      uint64_t nbits = 0ULL;
      int pw = p >> 6;
      uint64_t n_pm = ~(1ULL << (p & 63));
      for (int w = 0; w < g_md_vwords; w++) {
        uint64_t m = g_md[r][w] & (~s->seen_lvl0[w]);
        if (w == pw) m &= n_pm;
        while (m) {
          int b = pure_lsb64(m), v = (w << 6) + b;
          p1_mark_lit(v, s->val[v] ^ 1, clvl, &pc);
          m &= m - 1ULL;
          nbits++;
        }
      }
      ops_add(OPCAT_P1, 56ULL + (nbits << 4), 0ULL);
    } else if (rt == REASON_XORU) {
      int r = (int)rid;
      uint64_t nbits = 0ULL;
      int pw = p >> 6;
      uint64_t n_pm = ~(1ULL << (p & 63));
      for (int w = 0; w < g_mu_vwords; w++) {
        uint64_t m = g_mu[r][w] & (~s->seen_lvl0[w]);
        if (w == pw) m &= n_pm;
        while (m) {
          int b = pure_lsb64(m), v = (w << 6) + b;
          p1_mark_lit(v, s->val[v] ^ 1, clvl, &pc);
          m &= m - 1ULL;
          nbits++;
        }
      }
      ops_add(OPCAT_P1, 96ULL + (nbits << 4), 0ULL);
    }
  }
  s->learnt[0] = (int16_t)p1_lit_make(p, s->val[p] ^ 1);
  for (int i = 0; i < s->seen_sp; i++) {
    int sv = s->seen_stack[i];
    s->seen[sv] = 0;
    s->seen_lvl0[sv >> 6] &= ~(1ULL << (sv & 63));
  }
  int bt = 0;
  if (s->learnt_len > 1) {
    int mi = 1; bt = s->level[p1_lit_var(s->learnt[1])];
    for (int i = 2; i < s->learnt_len; i++) {
      int lv = s->level[p1_lit_var(s->learnt[i])];
      if (lv > bt) { bt = lv; mi = i; }
    }
    int16_t tmp = s->learnt[1]; s->learnt[1] = s->learnt[mi]; s->learnt[mi] = tmp;
  }
    *bt_out = bt;
  s->vsids_inc += (s->vsids_inc >> 4) + 1U;
  if (s->vsids_inc >= (1U << 28)) {
    for (int i = 0; i < g_n_vars; i++) s->act[i] >>= 16;
    s->vsids_inc >>= 16;
    if (s->vsids_inc < 16U) s->vsids_inc = 16U;
    ops_add(OPCAT_P1, (uint64_t)g_n_vars << 2, 0ULL);
  }
  ops_add(OPCAT_P1, 24ULL + ((uint64_t)s->seen_sp << 2) + ((uint64_t)s->learnt_len << 3), 0ULL);
  return 1;
}
static void p1_compact_arena(int keep_short) {
  Phase1SolverWS *s = &g_ws.p1;
  for (int i = 0; i < s->trail_sz; i++) {
    int v = s->trail[i];
    if (s->rtype[v] == REASON_CLAUSE && s->rid[v] >= 0) s->arena[s->rid[v] + 1] |= 0x4000;
  }
  int32_t src = 0, dst = 0;
  int hcap = ARENA_CAP >> 1, hw = MAX_CL_WATCH >> 1, kcl = 0;
  while (src < s->arena_sz) {
    int len = (int)s->arena[src];
    int16_t hdr = s->arena[src + 1];
    int locked = (hdr & 0x4000) != 0;
    if (locked || (keep_short && len <= 20 && (dst + len + 2) < hcap && ((kcl + 1) << 1) < hw)) {
      int16_t ch = (int16_t)(hdr & 0x3FFF);
      if (dst != src) {
        s->arena[dst] = (int16_t)len; s->arena[dst + 1] = ch;
        for (int k = 0; k < len; k++) s->arena[dst + 2 + k] = s->arena[src + 2 + k];
        if (locked) {
          int v0 = p1_lit_var(s->arena[dst + 2]);
          if (s->rtype[v0] == REASON_CLAUSE && s->rid[v0] == src) s->rid[v0] = dst;
        }
      } else s->arena[dst + 1] = ch;
      dst += len + 2; kcl++;
    }
    src += len + 2;
  }
  ops_add(OPCAT_P1, ((uint64_t)s->trail_sz << 3) + ((uint64_t)s->arena_sz << 3) + ((uint64_t)g_n_lits << 2), 0ULL);
  s->arena_sz = dst;
  s->cl_wcnt = 0;
  for (int l = 0; l < g_n_lits; l++) s->cl_whead[l] = -1;
  int32_t pos = 0;
  while (pos < s->arena_sz) {
    int len = (int)s->arena[pos], l0 = s->arena[pos + 2], l1 = s->arena[pos + 3];
    int w0 = s->cl_wcnt++, w1 = s->cl_wcnt++;
    s->cl_wcref[w0] = pos; s->cl_wblock[w0] = (int16_t)l1; s->cl_wnext[w0] = s->cl_whead[l0]; s->cl_whead[l0] = (int16_t)w0;
    s->cl_wcref[w1] = pos; s->cl_wblock[w1] = (int16_t)l0; s->cl_wnext[w1] = s->cl_whead[l1]; s->cl_whead[l1] = (int16_t)w1;
    pos += len + 2;
  }
}
static int32_t p1_add_learnt(void) {
  Phase1SolverWS *s = &g_ws.p1;
  int len = s->learnt_len;
  if (len <= 1) return -1;
  if (s->arena_sz + len + 2 > ARENA_CAP || s->cl_wcnt + 2 > MAX_CL_WATCH) {
    p1_compact_arena(1);
    if (s->arena_sz + len + 2 > ARENA_CAP || s->cl_wcnt + 2 > MAX_CL_WATCH) {
      p1_compact_arena(0);
      if (s->arena_sz + len + 2 > ARENA_CAP || s->cl_wcnt + 2 > MAX_CL_WATCH) return -2;
    }
  }
  int32_t cref = s->arena_sz;
  s->arena[s->arena_sz++] = (int16_t)len;
  s->arena[s->arena_sz++] = (int16_t)len;
  for (int i = 0; i < len; i++) s->arena[s->arena_sz++] = s->learnt[i];
  int w0 = s->cl_wcnt++, w1 = s->cl_wcnt++, l0 = s->learnt[0], l1 = s->learnt[1];
  s->cl_wcref[w0] = cref; s->cl_wblock[w0] = (int16_t)l1; s->cl_wnext[w0] = s->cl_whead[l0]; s->cl_whead[l0] = (int16_t)w0;
  s->cl_wcref[w1] = cref; s->cl_wblock[w1] = (int16_t)l0; s->cl_wnext[w1] = s->cl_whead[l1]; s->cl_whead[l1] = (int16_t)w1;
  ops_add(OPCAT_P1, 24ULL + ((uint64_t)len << 2), 0ULL);
  return cref;
}
static uint32_t luby_u32(uint32_t x) {
  uint32_t sz = 1U;
  while (sz < x + 1U) sz = (sz << 1) | 1U;
  while (sz != x) { uint32_t h = sz >> 1; if (x > h) x -= h; sz = h; }
  return (sz + 1U) >> 1;
}
static int phase1_solve_r0_batch(const uint64_t S1[25], uint64_t ctr,
                uint64_t max_confl, int w2_bias_mode,
                int m_sol_target, int max_keep_w0,
                int keep_fallback, int *n_sat_out) {
  Phase1SolverWS *s = &g_ws.p1;
  (void)ctr;
  if (n_sat_out) *n_sat_out = 0;
  if (m_sol_target < 1) m_sol_target = 1;
  s->w2_bias_mode = w2_bias_mode;
  /* Minimal pre-level-0 setup: defer heap, VSIDS activities, saved_phase & cl_whead until level-0 succeeds! */
  for (int v = 0; v < g_n_vars; v++) {
    s->val[v] = -1; s->level[v] = 0;
    s->rtype[v] = REASON_DEC; s->rid[v] = -1;
    s->seen[v] = 0;
  }
  for (int w = 0; w < 24; w++) { s->unassigned[w] = 0ULL; s->val_bits[w] = 0ULL; s->seen_lvl0[w] = 0ULL; }
  for (int v = 0; v < g_n_vars; v++) s->unassigned[v >> 6] |= 1ULL << (v & 63);
  s->vsids_inc = 128U; s->trail_sz = 0; s->qhead = 0; s->dec_level = 0; s->trail_lim[0] = 0;
  s->arena_sz = 0; s->cl_wcnt = 0; s->heap_sz = 0;
  for (int ri = 0; ri < g_n_act; ri++) { s->row_known[ri] = 0U; s->row_vals[ri] = 0U; }
  uint64_t dcap[4], ucap[4];
  for (int i = 0; i < 4; i++) {
    uint64_t dlo = (S1[17 + (i << 1)] ^ (S1[17 + (i << 1)] >> 32)) & 0xFFFFFFFFULL;
    uint64_t dhi = (S1[18 + (i << 1)] ^ (S1[18 + (i << 1)] >> 32)) & 0xFFFFFFFFULL;
    dcap[i] = dlo | (dhi << 32);
    ucap[i] = (S1[17 + (i << 1)] & 0xFFFFFFFFULL) | ((S1[18 + (i << 1)] & 0xFFFFFFFFULL) << 32);
  }
  uint64_t pad_b = (0x86ULL ^ ((S1[16] >> 56) & 0xFFULL)) & 0xFFULL;
  for (int v = 0; v < g_n_db_vars; v++) { s->md_basic_of_var[v] = -1; s->md_nb_head[v] = -1; }
  for (int v = 0; v < g_n_vars; v++)    { s->mu_basic_of_var[v] = -1; s->mu_nb_head[v] = -1; }
  ops_add(OPCAT_P1, 9600ULL, 0ULL);
  s->w2_bias_mode = w2_bias_mode;
  for (int r = 0; r < g_n_md; r++) {
    uint64_t px = (g_md[r][MD_VAR_WORDS + 0] & dcap[0]) ^ (g_md[r][MD_VAR_WORDS + 1] & dcap[1])
          ^ (g_md[r][MD_VAR_WORDS + 2] & dcap[2]) ^ (g_md[r][MD_VAR_WORDS + 3] & dcap[3]);
    s->md_rhs[r] = (uint8_t)(pure_parity64(px) ^ (int)(g_md[r][MD_VAR_WORDS + 4] & 1ULL));
    int bc = g_md_basic[r], nb = -1, bcw = bc >> 6;
    s->md_basic_of_var[bc] = (int16_t)r;
    uint64_t bcm = ~(1ULL << (bc & 63));
    int sc = 0;
    for (int w = 0; w < g_md_vwords; w++) {
      sc++;
      uint64_t m = g_md[r][w];
      if (w == bcw) m &= bcm;
      if (m) { nb = (w << 6) + pure_lsb64(m); break; }
    }
    ops_add(OPCAT_P1, 40ULL + ((uint64_t)sc << 3), 0ULL);
    s->md_nonbasic[r] = (int16_t)nb;
    if (nb >= 0) { s->md_nb_next[r] = s->md_nb_head[nb]; s->md_nb_head[nb] = (int16_t)r; }
    else if (!p1_enqueue(bc, s->md_rhs[r], REASON_XORD, r, 0)) { g_stats.r0_solves_unsat++; return 0; }
  }
  for (int r = 0; r < g_n_mu; r++) {
    uint64_t px = (g_mu[r][MU_VAR_WORDS + 0] & ucap[0]) ^ (g_mu[r][MU_VAR_WORDS + 1] & ucap[1])
          ^ (g_mu[r][MU_VAR_WORDS + 2] & ucap[2]) ^ (g_mu[r][MU_VAR_WORDS + 3] & ucap[3])
          ^ (g_mu[r][MU_VAR_WORDS + 4] & pad_b);
    s->mu_rhs[r] = (uint8_t)(pure_parity64(px) ^ (int)(g_mu[r][MU_VAR_WORDS + 5] & 1ULL));
    int bc = g_mu_basic[r], nb = -1, bcw = bc >> 6;
    s->mu_basic_of_var[bc] = (int16_t)r;
    uint64_t bcm = ~(1ULL << (bc & 63));
    int sc = 0;
    for (int w = 0; w < g_mu_vwords; w++) {
      sc++;
      uint64_t m = g_mu[r][w];
      if (w == bcw) m &= bcm;
      if (m) { nb = (w << 6) + pure_lsb64(m); break; }
    }
    ops_add(OPCAT_P1, 48ULL + ((uint64_t)sc << 3), 0ULL);
    s->mu_nonbasic[r] = (int16_t)nb;
    if (nb >= 0) { s->mu_nb_next[r] = s->mu_nb_head[nb]; s->mu_nb_head[nb] = (int16_t)r; }
    else if (!p1_enqueue(bc, s->mu_rhs[r], REASON_XORU, r, 0)) { g_stats.r0_solves_unsat++; return 0; }
  }
  for (int ri = 0; ri < g_n_act; ri++) {
    if (!p1_prop_chi5(ri)) { g_stats.r0_solves_unsat++; return 0; }
  }
  if (!p1_prop_all()) { g_stats.r0_solves_unsat++; return 0; }
  /* Level-0 propagation succeeded! Now initialize cl_whead, activities, saved_phase, and unassigned-only heap */
  for (int v = 0; v < g_n_vars; v++) {
    s->act[v] = (v < g_n_db_vars) ? 64U : 8U;
    if (s->val[v] < 0) s->saved_phase[v] = 0;
  }
  if (w2_bias_mode > 0) {
    for (int ri = 0; ri < g_n_act; ri++) {
      int bb = (ri << 2) + ri;
      uint32_t row_act = g_act_dead_w2[ri] ? 512U : (g_act_w2_mask[ri] ? 128U : 32U);
      for (int x = 0; x < 5; x++) {
        s->act[bb + x] = row_act;
        if (s->val[bb + x] < 0) {
          if ((w2_bias_mode == 2 || w2_bias_mode == 3) && g_act_pref_x[ri] == (int8_t)x) s->saved_phase[bb + x] = 1;
          else s->saved_phase[bb + x] = 0;
        }
      }
    }
  }
  for (int l = 0; l < g_n_lits; l++) s->cl_whead[l] = -1;
  s->heap_sz = 0;
  for (int v = 0; v < g_n_vars; v++) {
    if (s->val[v] < 0) {
      int pos = s->heap_sz++;
      s->heap[pos] = (int16_t)v;
      s->heap_pos[v] = (int16_t)pos;
    } else {
      s->heap_pos[v] = -1;
    }
  }
  uint64_t h_init = 0ULL;
  for (int i = (s->heap_sz >> 1) - 1; i >= 0; i--) h_init += p1_heap_down(s, i);
  ops_add(OPCAT_P1, 9600ULL + ((uint64_t)s->heap_sz << 3) + (h_init << 4), 0ULL);
  int n_sat = 0, n_kept = 0;
  int fb_valid = 0, fb_w0 = 9999, fb_dw2 = 0;
  uint32_t fb_dB0[25];
  for (int i = 0; i < 25; i++) fb_dB0[i] = 0U;
  /* Total conflict cap for S1: max_confl for 1st SAT, then +max_confl total across all extra solutions */
  uint64_t cur_confl_lim = max_confl;
  uint64_t lc = 0ULL; uint32_t ridx = 1U;
  uint64_t nrest = (uint64_t)luby_u32(ridx) << 6;
  while (1) {
    if (g_ops_limit_hit) {
      if (n_sat == 0) return -2;
      break;
    }
    if (!p1_prop_all()) {
      lc++;
      if (s->dec_level == 0) {
        if (n_sat == 0) { g_stats.r0_solves_unsat++; return 0; }
        break;
      }
      if (lc >= cur_confl_lim) {
        g_stats.r0_solves_limit++;
        if (n_sat == 0) return -1;
        break;
      }
      int bt = 0;
      if (!p1_analyze(&bt)) {
        if (n_sat == 0) { g_stats.r0_solves_unsat++; return 0; }
        break;
      }
      p1_backtrack(bt);
      int32_t cref = p1_add_learnt();
      if (cref == -2) { p1_backtrack(0); p1_compact_arena(1); continue; }
      int l0 = s->learnt[0];
      uint8_t rt = (cref >= 0) ? REASON_CLAUSE : REASON_DEC;
      if (!p1_enqueue(p1_lit_var(l0), p1_lit_sign(l0) ^ 1, rt, cref, 0)) {
        if (n_sat == 0) { g_stats.r0_solves_unsat++; return 0; }
        break;
      }
    } else {
      if (lc >= nrest) {
        ridx++; nrest = lc + ((uint64_t)luby_u32(ridx) << 6);
        p1_backtrack(0);
        if (w2_bias_mode == 3) {
          for (int ri = 0; ri < g_n_act; ri++) {
            if (!g_act_w2_mask[ri]) continue;
            int bb = (ri << 2) + ri;
            for (int x = 0; x < 5; x++) s->saved_phase[bb + x] = (g_act_pref_x[ri] == (int8_t)x) ? 1 : 0;
          }
          ops_add(OPCAT_P1, 2000ULL, 0ULL);
        }
        if (s->arena_sz > (ARENA_CAP >> 1) + (ARENA_CAP >> 2)) p1_compact_arena(1);
        continue;
      }
      int bv = -1;
      uint64_t h_pops = 0ULL, h_steps = 0ULL;
      while (s->heap_sz > 0) {
        int v = (int)s->heap[0];
        s->heap_pos[v] = -1;
        s->heap_sz--;
        h_pops++;
        if (s->heap_sz > 0) {
          int last = (int)s->heap[s->heap_sz];
          s->heap[0] = (int16_t)last;
          s->heap_pos[last] = 0;
          h_steps += p1_heap_down(s, 0);
        }
        if (s->val[v] < 0) { bv = v; break; }
      }
      ops_add(OPCAT_P1, 24ULL + (h_pops << 4) + (h_steps << 4), 0ULL);
      if (bv >= 0) {
        s->trail_lim[s->dec_level] = (int16_t)s->trail_sz;
        s->dec_level++;
        p1_enqueue(bv, (int)s->saved_phase[bv], REASON_DEC, -1, 0);
        continue;
      }
      /* SAT solution found on S1! Extract dB0, w0, and dead-w=2 count */
      uint32_t cur_dB0[25];
      for (int i = 0; i < 25; i++) cur_dB0[i] = 0U;
      int cur_w0 = 0, cur_dw2 = 0;
      for (int ri = 0; ri < g_n_act; ri++) {
        int rb = (int)MUL5[g_act_rows[ri].y], z = g_act_rows[ri].z, bb = (ri << 2) + ri;
        uint8_t din = 0;
        for (int x = 0; x < 5; x++) {
          if (s->val[bb + x] == 1) {
            cur_dB0[rb + x] |= 1U << z;
            din |= (uint8_t)(1U << x);
          }
        }
        int w = (int)g_chi_w[din];
        cur_w0 += w;
        if (w == 2 && (g_act_dead_w2[ri] & din)) cur_dw2++;
      }
      ops_add(OPCAT_P1, 2800ULL, 0ULL);
      int eff_msol = m_sol_target;
      if (n_sat == 0 && cur_w0 > (536 - g_cfg_r0f_min + 14)) {
        /* Only spend extra intra-S1 root-flip budget on promising low-w0 gold-mine S1 states! */
        eff_msol = 1;
      }
      cur_confl_lim = lc + 64ULL;
      n_sat++;
      g_stats.r0_solves_sat++;
      if (keep_fallback && (!fb_valid || cur_w0 < fb_w0 || (cur_w0 == fb_w0 && cur_dw2 > fb_dw2))) {
        fb_valid = 1; fb_w0 = cur_w0; fb_dw2 = cur_dw2;
        for (int i = 0; i < 25; i++) fb_dB0[i] = cur_dB0[i];
      }
      if (cur_w0 <= max_keep_w0) {
        int dup = 0;
        for (int k = 0; k < n_kept; k++) {
          int eq = 1;
          for (int l = 0; l < 25; l++) {
            if (g_p1_batch_dB0[k][l] != cur_dB0[l]) { eq = 0; break; }
          }
          if (eq) { dup = 1; break; }
        }
        ops_add(OPCAT_P1, 16ULL + ((uint64_t)n_kept << 3), 0ULL);
        if (!dup) {
          int slot = -1;
          if (n_kept < P1_BATCH_CAP) {
            slot = n_kept++;
          } else {
            int wi = 0;
            for (int k = 1; k < P1_BATCH_CAP; k++) {
              if ((int)g_p1_batch_w0[k] > (int)g_p1_batch_w0[wi] ||
                (g_p1_batch_w0[k] == g_p1_batch_w0[wi] && g_p1_batch_dw2[k] < g_p1_batch_dw2[wi])) {
                wi = k;
              }
            }
            if (cur_w0 < (int)g_p1_batch_w0[wi] ||
              (cur_w0 == (int)g_p1_batch_w0[wi] && cur_dw2 > (int)g_p1_batch_dw2[wi])) {
              slot = wi;
            }
          }
          if (slot >= 0) {
            for (int l = 0; l < 25; l++) g_p1_batch_dB0[slot][l] = cur_dB0[l];
            g_p1_batch_w0[slot]  = (uint16_t)cur_w0;
            g_p1_batch_dw2[slot] = (uint16_t)cur_dw2;
          }
        }
      }
      if (n_sat >= eff_msol || s->dec_level == 0) break;
      /* Flip the ROOT-LEVEL (lv = 1) dB0 decision variable at level 0!
       Guarantees 100% pairwise distinct top-of-tree dB0 branches with 100% intact CDCL watches! */
      int root_v = -1;
      for (int lv = 1; lv <= s->dec_level; lv++) {
        int dv = (int)s->trail[s->trail_lim[lv - 1]];
        if (dv < g_n_db_vars) { root_v = dv; break; }
      }
      if (root_v < 0) break;
      int root_flip = ((int)s->val[root_v]) ^ 1;
      ops_add(OPCAT_P1, 16ULL, 0ULL);
      p1_backtrack(0);
      if (!p1_enqueue(root_v, root_flip, REASON_DEC, -1, 0)) break;
    }
  }
  if (n_sat_out) *n_sat_out = n_sat;
  if (n_sat <= 0) return 0;
  if (n_kept == 0 && keep_fallback && fb_valid) {
    for (int l = 0; l < 25; l++) g_p1_batch_dB0[0][l] = fb_dB0[l];
    g_p1_batch_w0[0]  = (uint16_t)fb_w0;
    g_p1_batch_dw2[0] = (uint16_t)fb_dw2;
    n_kept = 1;
  }
  /* Sort kept batch candidates by ascending w0 (tie-broken by descending dead-w=2) */
  for (int i = 1; i < n_kept; i++) {
    uint16_t tw0 = g_p1_batch_w0[i], tdw = g_p1_batch_dw2[i];
    uint32_t tdB[25];
    for (int l = 0; l < 25; l++) tdB[l] = g_p1_batch_dB0[i][l];
    int j = i - 1;
    while (j >= 0 && ((int)g_p1_batch_w0[j] > (int)tw0 ||
            (g_p1_batch_w0[j] == tw0 && g_p1_batch_dw2[j] < tdw))) {
      g_p1_batch_w0[j + 1]  = g_p1_batch_w0[j];
      g_p1_batch_dw2[j + 1] = g_p1_batch_dw2[j];
      for (int l = 0; l < 25; l++) g_p1_batch_dB0[j + 1][l] = g_p1_batch_dB0[j][l];
      j--;
    }
    g_p1_batch_w0[j + 1]  = tw0;
    g_p1_batch_dw2[j + 1] = tdw;
    for (int l = 0; l < 25; l++) g_p1_batch_dB0[j + 1][l] = tdB[l];
  }
  if (n_kept > 1) ops_add(OPCAT_P1, (uint64_t)(n_kept << 5), 0ULL);
  return n_kept;
}

/* ==================== 6. Phase 2: 288-Col Vec320 Nullspace, Sparse R1 Incidence, 8-Coset Reuse & Peeling Half-Gap ==================== */
static void compute_bm_row(const uint32_t dA0[25], const uint32_t dD0[5], const uint32_t dC0[5],
             const uint64_t S1[25], uint8_t pad_b, int dst_lane, int nz, Row537 *out) {
  int src_lane = KECCAK_PI_SRC[dst_lane];
  int x, y;
  divmod5_u16(src_lane, &y, &x);
  int rot = KECCAK_RHO[src_lane];
  int src = (nz - rot + 64) & 63;
  int sz = src & 31;
  r537_zero(out);
  int cols[11], zs[11], nc = 0;
  cols[nc] = src_lane; zs[nc] = sz; nc++;
  int xm1 = MOD5[x + 4], xp1 = MOD5[x + 1], szm1 = (sz - 1) & 31;
  for (int yy = 0; yy < 5; yy++) { cols[nc] = (yy << 2) + yy + xm1; zs[nc] = sz; nc++; }
  for (int yy = 0; yy < 5; yy++) { cols[nc] = (yy << 2) + yy + xp1; zs[nc] = szm1; nc++; }
  for (int k = 0; k < nc; k++) {
    int l = cols[k], z = zs[k];
    if (l < 16) {
      int bit = (l << 5) + z;
      out->w[bit >> 6] ^= 1ULL << (bit & 63);
    } else if (l == 16) {
      if (z < 24) out->w[8] ^= 1ULL << z;
      else if ((((pad_b >> (z - 24)) & 1U) ^ ((dA0[16] >> z) & 1U)) != 0U) r537_flip_rhs(out);
    } else {
      if ((S1[l] >> z) & 1ULL) r537_flip_rhs(out);
    }
  }
  if (sz == 0 && ((dC0[xp1] >> 31) & 1U)) r537_flip_rhs(out);
  if (src >= 32 && (((dA0[src_lane] ^ dD0[x]) >> sz) & 1U)) r537_flip_rhs(out);
}
static inline void u536_to_A0_2blk(const Row537 *u, uint64_t A0[25]) {
  for (int l = 0; l < 16; l++) {
    uint32_t lo = (uint32_t)((u->w[l >> 1] >> ((l & 1) << 5)) & 0xFFFFFFFFULL);
    A0[l] = (uint64_t)lo | ((uint64_t)(lo ^ g_cur_r0.dA0[l]) << 32);
  }
  uint32_t lo16 = (uint32_t)(u->w[8] & 0x00FFFFFFULL)
         | ((((uint32_t)g_cur_r0.pad_b ^ (g_cur_r0.dA0[16] >> 24)) & 0xFFU) << 24);
  A0[16] = (uint64_t)lo16 | ((uint64_t)(lo16 ^ g_cur_r0.dA0[16]) << 32);
  for (int l = 17; l < 25; l++) A0[l] = g_cur_r0.S1[l];
}
static inline int pop_mask25(const uint32_t a[25], const uint32_t m[25]) {
  uint32_t acc = 0U;
  for (int i = 0; i < 25; i++) acc ^= (a[i] & m[i]);
  return pure_parity32(acc);
}
/* Compute exact F_2 rank of active w=2 quadratic incidence vectors in Round-1+polar0 (~3,500 ops!) */
static int compute_dB0_w2_r1_rank(const uint32_t dB0[25], int cat) {
  uint64_t piv[144][3];
  uint8_t has[144];
  memset(has, 0, sizeof(has));
  int rk = 0;
  uint64_t steps = 0ULL;
  for (int ri = 0; ri < g_n_act; ri++) {
    uint8_t d0 = g_act_w2_din[ri][0], d1 = g_act_w2_din[ri][1];
    if (!d0 && !d1) continue;
    int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z;
    int rb = (y << 2) + y;
    uint8_t din = 0;
    for (int x = 0; x < 5; x++) if ((dB0[rb + x] >> z) & 1U) din |= (uint8_t)(1U << x);
    int sl = (din && din == d0) ? 0 : ((din && din == d1) ? 1 : -1);
    if (sl < 0) continue;
    uint64_t v0 = g_act_w2_r1_inc[ri][sl][0];
    uint64_t v1 = g_act_w2_r1_inc[ri][sl][1];
    uint64_t v2 = g_act_w2_r1_inc[ri][sl][2];
    while (v0 | v1 | v2) {
      steps++;
      int msb = v2 ? (128 + pure_msb64(v2)) : (v1 ? (64 + pure_msb64(v1)) : pure_msb64(v0));
      if (has[msb]) {
        v0 ^= piv[msb][0]; v1 ^= piv[msb][1]; v2 ^= piv[msb][2];
      } else {
        has[msb] = 1;
        piv[msb][0] = v0; piv[msb][1] = v1; piv[msb][2] = v2;
        rk++;
        break;
      }
    }
  }
  ops_add(cat, 640ULL + (steps << 4), 0ULL);
  return rk;
}
/* Build 288-column Vec320 Phase-2 base nullspace with early min_nf & max_w2_gap gate BEFORE RREF/pas_B_proj! */
static int phase2_build_base_nullspace_ex(int cat, int min_nf, int max_rk_minus_nf) {
  Phase2HalfGapWS *hg = &g_ws.p2;
  g_stats.r0_null_builds++;
  uint32_t dC0[5], dD0[5];
  for (int x = 0; x < 5; x++) dC0[x] = g_cur_r0.dA0[x] ^ g_cur_r0.dA0[x+5] ^ g_cur_r0.dA0[x+10] ^ g_cur_r0.dA0[x+15] ^ g_cur_r0.dA0[x+20];
  for (int x = 0; x < 5; x++) dD0[x] = dC0[MOD5[x + 4]] ^ pure_rotl32(dC0[MOD5[x + 1]], 1U);
  Row537 *piv536 = hg->scr.piv536;
  uint8_t has536[536];
  memset(has536, 0, sizeof(has536));
  int rank = 0;
  hg->n_w2q = 0;
  uint64_t r537_xors = 0ULL, r537_msbs = 0ULL;
  uint8_t cand_ri[MAX_QUADS], cand_sl[MAX_QUADS];
  int n_cand_w2 = 0;
  for (int ri = 0; ri < g_n_act; ri++) {
    int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z;
    int rb = (y << 2) + y;
    uint8_t dout = g_act_rows[ri].dout;
    uint8_t din = 0;
    for (int x = 0; x < 5; x++) {
      if ((g_cur_r0.dB0[rb + x] >> z) & 1U) din |= (uint8_t)(1U << x);
    }
    uint8_t lm = g_row_live_mask[(y << 5) + z];
    uint32_t valid_u = 0U;
    for (int u = 0; u < 32; u++) {
      if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout) valid_u |= 1U << u;
    }
    Row537 bm5[5];
    for (int x = 0; x < 5; x++) {
      compute_bm_row(g_cur_r0.dA0, dD0, dC0, g_cur_r0.S1, g_cur_r0.pad_b, rb + x, z, &bm5[x]);
    }
    uint8_t lpiv[5] = {0, 0, 0, 0, 0};
    for (int m = 1; m < 32; m++) {
      int s0 = 0, s1 = 0;
      for (int u = 0; u < 32; u++) {
        if (!((valid_u >> u) & 1U)) continue;
        if (g_par8[(uint32_t)(m & u)]) s1 = 1; else s0 = 1;
        if (s0 && s1) break;
      }
      if (s0 && s1) continue;
      uint8_t v = (uint8_t)m;
      int ind = 0;
      while (v) {
        int msb = (int)g_msb8[v];
        if (lpiv[msb]) v ^= lpiv[msb];
        else { lpiv[msb] = v; ind = 1; break; }
      }
      if (!ind) continue;
      Row537 eq; r537_zero(&eq);
      if (s1) r537_flip_rhs(&eq);
      for (int x = 0; x < 5; x++) if ((m >> x) & 1) { r537_xor(&eq, &bm5[x]); r537_xors++; }
      while (1) {
        int msb = r537_msb(&eq); r537_msbs++;
        if (msb < 0) {
          if (r537_rhs(&eq)) {
            ops_add(cat, 320000ULL + ((r537_xors << 4) - (r537_xors << 1)) + ((r537_msbs << 5) - (r537_msbs << 2)),
                (r537_xors << 3) + r537_xors);
            return 0;
          }
          break;
        }
        if (has536[msb]) { r537_xor(&eq, &piv536[msb]); r537_xors++; }
        else { has536[msb] = 1; piv536[msb] = eq; rank++; break; }
      }
    }
    if (din != 0 && n_cand_w2 < MAX_QUADS) {
      int sl = (din == g_act_w2_din[ri][0]) ? 0 : ((din == g_act_w2_din[ri][1]) ? 1 : -1);
      if (sl >= 0) { cand_ri[n_cand_w2] = (uint8_t)ri; cand_sl[n_cand_w2] = (uint8_t)sl; n_cand_w2++; }
    }
    (void)lm;
  }
  int nf = 536 - rank;
  g_cur_r0.n_bfree = nf;
  if (nf > (MAX_NBFREE - 2) || nf < min_nf) {
    ops_add(cat, 320000ULL + ((r537_xors << 3) + (r537_xors << 2)) + ((r537_msbs << 5) - (r537_msbs << 2)),
        (r537_xors << 2) + r537_xors);
    return 0;
  }
  if (max_rk_minus_nf < 900) {
    int rk_w2 = compute_dB0_w2_r1_rank(g_cur_r0.dB0, cat);
    if ((rk_w2 - nf) > max_rk_minus_nf) {
      ops_add(cat, 320000ULL + ((r537_xors << 3) + (r537_xors << 2)) + ((r537_msbs << 5) - (r537_msbs << 2)),
          (r537_xors << 2) + r537_xors);
      return 0;
    }
  }
  for (int ci = 0; ci < n_cand_w2; ci++) {
    int ri = (int)cand_ri[ci], sl = (int)cand_sl[ci];
    W2QuadInfo *wq = &hg->w2q[hg->n_w2q++];
    wq->y = g_act_rows[ri].y;
    wq->z = g_act_rows[ri].z;
    wq->m1 = g_act_w2_m1[ri][sl];
    wq->m2 = g_act_w2_m2[ri][sl];
    wq->r1_inc[0] = g_act_w2_r1_inc[ri][sl][0];
    wq->r1_inc[1] = g_act_w2_r1_inc[ri][sl][1];
    wq->r1_inc[2] = g_act_w2_r1_inc[ri][sl][2];
  }
  ops_add(cat, (uint64_t)n_cand_w2 << 3, 0ULL);
  hg->n_bfree = nf;
  g_cur_r0.n_w2q = hg->n_w2q;
  int16_t plist[536], fcols[MAX_NBFREE];
  int np = 0, nfc = 0;
  for (int c = 0; c < 536; c++) { if (has536[c]) plist[np++] = (int16_t)c; else fcols[nfc++] = (int16_t)c; }
  uint64_t rref_xors = 0ULL;
  for (int i = 0; i < np; i++) {
    int p = plist[i];
    for (int j = i + 1; j < np; j++) {
      int q = plist[j];
      if (r537_get(&piv536[q], p)) { r537_xor(&piv536[q], &piv536[p]); rref_xors++; }
    }
  }
  r537_zero(&hg->u_base0);
  for (int i = 0; i < np; i++) if (r537_rhs(&piv536[plist[i]])) r537_set(&hg->u_base0, plist[i]);
  for (int k = 0; k < nf; k++) {
    int fc = fcols[k];
    r537_zero(&hg->U_bfree[k]);
    r537_set(&hg->U_bfree[k], fc);
    for (int i = 0; i < np; i++) if (r537_get(&piv536[plist[i]], fc)) r537_set(&hg->U_bfree[k], plist[i]);
  }
  for (int pi = 0; pi < g_n_pas_hg; pi++) {
    int rb = (int)MUL5[g_pas_hg_y[pi]];
    int pz = (int)g_pas_hg_z[pi];
    for (int x = 0; x < 5; x++) {
      Row537 bm;
      compute_bm_row(g_cur_r0.dA0, dD0, dC0, g_cur_r0.S1, g_cur_r0.pad_b, rb + x, pz, &bm);
      Vec320 proj; v320_zero(&proj);
      for (int k = 0; k < nf; k++) {
        if (r537_dot_lhs(&bm, &hg->U_bfree[k])) v320_set(&proj, k);
      }
      int cb = r537_rhs(&bm) ^ r537_dot_lhs(&bm, &hg->u_base0);
      if (cb) proj.w[4] |= (1ULL << 63);
      hg->pas_B_proj[pi][x] = proj;
    }
  }
  uint64_t tot_x = r537_xors + rref_xors;
  uint64_t nph5 = (uint64_t)g_n_pas_hg + ((uint64_t)g_n_pas_hg << 2);
  uint64_t proj_dots = sh_mul_u64(nph5, (uint64_t)(nf + 1));
  uint64_t rref_pairs = (np > 1) ? (sh_mul_u64((uint64_t)np, (uint64_t)(np - 1)) >> 1) : 0ULL;
  uint64_t nf_np = sh_mul_u64((uint64_t)nf, (uint64_t)np);
  ops_add(cat,
      360000ULL + ((r537_msbs << 5) - (r537_msbs << 1)) + ((tot_x << 3) + (tot_x << 2))
      + ((rref_pairs << 3) - rref_pairs) + ((nf_np << 3) - nf_np)
      + ((proj_dots << 5) + (proj_dots << 3)),
      (tot_x << 2) + tot_x);
  return 1;
}
static inline int phase2_build_base_nullspace(int cat, int min_nf) {
  return phase2_build_base_nullspace_ex(cat, min_nf, 999);
}
/* ---- 6A. Native-W256 Bit-Sliced Keccak-f[1600] Primitives (100% L = 1 Intra-Walk!) ---- */
static void transpose64x64(uint64_t a[64], int cat) {
  static const uint64_t MASKS[6] = {
    0x00000000FFFFFFFFULL, 0x0000FFFF0000FFFFULL, 0x00FF00FF00FF00FFULL,
    0x0F0F0F0F0F0F0F0FULL, 0x3333333333333333ULL, 0x5555555555555555ULL
  };
  int j = 32;
  for (int s = 0; s < 6; s++, j >>= 1) {
    uint64_t m = MASKS[s];
    int step = j << 1;
    for (int k = 0; k < 64; k += step) {
      for (int i = 0; i < j; i++) {
        uint64_t t = ((a[k + i] >> j) ^ a[k + i + j]) & m;
        a[k + i + j] ^= t;
        a[k + i] ^= (t << j);
      }
    }
  }
  ops_add(cat, 2112ULL, 0ULL);
}
/* 32-slice folded half-width bit-sliced Keccak (processes z=0..31 = 800 Vec256s using exact Delta_32 invariance!) */
static void load_rows_to_st_lo_bs(Vec256 st_lo[800], const Row537 *rows, int n_rows,
                 const Row537 *xor_base, int append_base, int cat) {
  int N = n_rows + (append_base ? 1 : 0);
  int nblk = (N + 63) >> 6;
  if (nblk > 4) nblk = 4;
  for (int w = 0; w < 9; w++) {
    int max_b = (w == 8) ? 24 : 64;
    int base_bit = w << 6;
    for (int blk = 0; blk < nblk; blk++) {
      uint64_t mat[64];
      int idx0 = blk << 6;
      for (int k = 0; k < 64; k++) {
        int idx = idx0 + k;
        if (idx < n_rows) mat[k] = xor_base ? (xor_base->w[w] ^ rows[idx].w[w]) : rows[idx].w[w];
        else if (append_base && idx == n_rows) mat[k] = xor_base->w[w];
        else mat[k] = 0ULL;
      }
      transpose64x64(mat, cat);
      for (int b = 0; b < max_b; b++) {
        int bit = base_bit + b;
        int lane = bit >> 5;
        int z = bit & 31;
        st_lo[(lane << 5) + z].w[blk] = mat[b];
      }
    }
    for (int blk = nblk; blk < 4; blk++) {
      for (int b = 0; b < max_b; b++) {
        int bit = base_bit + b;
        int lane = bit >> 5;
        int z = bit & 31;
        st_lo[(lane << 5) + z].w[blk] = 0ULL;
      }
    }
  }
  Vec256 zvec = {{0ULL, 0ULL, 0ULL, 0ULL}};
  Vec256 ovec = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
  uint32_t pad_lo16 = ((uint32_t)g_cur_r0.pad_b ^ (g_cur_r0.dA0[16] >> 24)) & 0xFFU;
  for (int z = 24; z < 32; z++) {
    st_lo[(16 << 5) + z] = ((pad_lo16 >> (z - 24)) & 1U) ? ovec : zvec;
  }
  for (int lane = 17; lane < 25; lane++) {
    uint32_t s1_lo = (uint32_t)(g_cur_r0.S1[lane] & 0xFFFFFFFFULL);
    int lb = lane << 5;
    for (int z = 0; z < 32; z++) {
      st_lo[lb + z] = ((s1_lo >> z) & 1U) ? ovec : zvec;
    }
  }
  uint64_t nb_ops = ((uint64_t)nblk << 12);
  ops_add(cat, nb_ops + 2128ULL, 1072ULL);
}
static void keccak_L_lo_bs256(Vec256 st_lo[800], const uint32_t dA[25], Vec256 C_lo[192], int cat) {
  uint32_t dC[5], dD[5];
  for (int x = 0; x < 5; x++) dC[x] = dA[x] ^ dA[x + 5] ^ dA[x + 10] ^ dA[x + 15] ^ dA[x + 20];
  for (int x = 0; x < 5; x++) dD[x] = dC[MOD5[x + 4]] ^ pure_rotl32(dC[MOD5[x + 1]], 1U);
  for (int x = 0; x < 5; x++) {
    int x0 = x << 5, x1 = (x + 5) << 5, x2 = (x + 10) << 5, x3 = (x + 15) << 5, x4 = (x + 20) << 5;
    int cb = x << 5;
    for (int z = 0; z < 32; z++) {
      Vec256 t = st_lo[x0 + z];
      v256_xor(&t, &st_lo[x1 + z]);
      v256_xor(&t, &st_lo[x2 + z]);
      v256_xor(&t, &st_lo[x3 + z]);
      v256_xor(&t, &st_lo[x4 + z]);
      C_lo[cb + z] = t;
    }
  }
  for (int x = 0; x < 5; x++) {
    int cm = ((int)MOD5[x + 4]) << 5;
    int cp_idx = (int)MOD5[x + 1];
    int cp = cp_idx << 5;
    int flip_z0 = (int)((dC[cp_idx] >> 31) & 1U);
    int y0 = x << 5, y1 = (x + 5) << 5, y2 = (x + 10) << 5, y3 = (x + 15) << 5, y4 = (x + 20) << 5;
    for (int z = 0; z < 32; z++) {
      int zm1 = (z + 31) & 31;
      Vec256 d = C_lo[cm + z];
      v256_xor(&d, &C_lo[cp + zm1]);
      if (z == 0 && flip_z0) {
        d.w[0] = ~d.w[0]; d.w[1] = ~d.w[1]; d.w[2] = ~d.w[2]; d.w[3] = ~d.w[3];
      }
      v256_xor(&st_lo[y0 + z], &d);
      v256_xor(&st_lo[y1 + z], &d);
      v256_xor(&st_lo[y2 + z], &d);
      v256_xor(&st_lo[y3 + z], &d);
      v256_xor(&st_lo[y4 + z], &d);
    }
  }
  for (int z = 0; z < 32; z++) C_lo[z] = st_lo[32 + z];
  int dst = 1;
  for (int step = 0; step < 23; step++) {
    int src = (int)KECCAK_PI_SRC[dst];
    int rot = (int)KECCAK_RHO[src];
    int sx, sy; divmod5_u16(src, &sy, &sx);
    uint32_t dA_th = dA[src] ^ dD[sx];
    int db = dst << 5, sb = src << 5;
    for (int z = 0; z < 32; z++) {
      int s64 = (z - rot + 64) & 63;
      int sz = s64 & 31;
      Vec256 v = st_lo[sb + sz];
      if (s64 >= 32 && ((dA_th >> sz) & 1U)) {
        v.w[0] = ~v.w[0]; v.w[1] = ~v.w[1]; v.w[2] = ~v.w[2]; v.w[3] = ~v.w[3];
      }
      st_lo[db + z] = v;
    }
    dst = src;
  }
  {
    int rot = (int)KECCAK_RHO[1];
    uint32_t dA_th = dA[1] ^ dD[1];
    int db = dst << 5;
    for (int z = 0; z < 32; z++) {
      int s64 = (z - rot + 64) & 63;
      int sz = s64 & 31;
      Vec256 v = C_lo[sz];
      if (s64 >= 32 && ((dA_th >> sz) & 1U)) {
        v.w[0] = ~v.w[0]; v.w[1] = ~v.w[1]; v.w[2] = ~v.w[2]; v.w[3] = ~v.w[3];
      }
      st_lo[db + z] = v;
    }
  }
  ops_add(cat, 8320ULL, 6080ULL);
}
static void keccak_chi_iota_lo_bs256(Vec256 st_lo[800], int r, int cat) {
  for (int y = 0; y < 5; y++) {
    int o = (y << 2) + y;
    int l0 = o << 5, l1 = (o + 1) << 5, l2 = (o + 2) << 5, l3 = (o + 3) << 5, l4 = (o + 4) << 5;
    for (int z = 0; z < 32; z++) {
      Vec256 b0 = st_lo[l0 + z], b1 = st_lo[l1 + z], b2 = st_lo[l2 + z], b3 = st_lo[l3 + z], b4 = st_lo[l4 + z];
      for (int w = 0; w < 4; w++) {
        st_lo[l0 + z].w[w] = b0.w[w] ^ ((~b1.w[w]) & b2.w[w]);
        st_lo[l1 + z].w[w] = b1.w[w] ^ ((~b2.w[w]) & b3.w[w]);
        st_lo[l2 + z].w[w] = b2.w[w] ^ ((~b3.w[w]) & b4.w[w]);
        st_lo[l3 + z].w[w] = b3.w[w] ^ ((~b4.w[w]) & b0.w[w]);
        st_lo[l4 + z].w[w] = b4.w[w] ^ ((~b0.w[w]) & b1.w[w]);
      }
    }
  }
  uint32_t rc_lo = (uint32_t)(KECCAK_RC[r] & 0xFFFFFFFFULL);
  for (int z = 0; z < 32; z++) {
    if ((rc_lo >> z) & 1U) {
      st_lo[z].w[0] = ~st_lo[z].w[0]; st_lo[z].w[1] = ~st_lo[z].w[1];
      st_lo[z].w[2] = ~st_lo[z].w[2]; st_lo[z].w[3] = ~st_lo[z].w[3];
    }
  }
  ops_add(cat, 4352ULL, 4000ULL);
}
typedef struct {
  int      demo_mode;   /* 0 = full 4cp_A4; 1 = first R0+R1+polar0 6r digest; 2 = prod-speed bench; 3 = harvest A^(3)==6cp_C */
  int      found;
  uint64_t hit_limit;
  uint64_t local_hits;
  uint64_t fam_hit_cap;
  uint64_t fam_hits;
  uint64_t fam_leaves;
  uint64_t A0_hit[25];
  uint8_t  dig_hit[32];
} DfsTarget;
static inline uint64_t reconstruct_u_from_z(const Phase2HalfGapWS *hg, uint64_t z, Row537 *u_out) {
  Row537 u = hg->u_z0;
  uint64_t zz = z, nx = 0ULL;
  while (zz) {
    int r = pure_lsb64(zz); zz &= zz - 1ULL;
    r537_xor(&u, &hg->U_z[r]);
    nx++;
  }
  *u_out = u;
  return nx;
}
static void load_z_to_st_lo_m4r(const Phase2HalfGapWS *hg, Vec256 st_lo[800], Vec256 C_lo[512], int cnt) {
  int nblk = (cnt + 63) >> 6;
  if (nblk > 4) nblk = 4;
  int nr = hg->n_red;
  Vec256 *Z_bs = &C_lo[0];   /* C_lo[0..63]   */
  Vec256 *T    = &C_lo[256]; /* C_lo[256..511] */
  for (int blk = 0; blk < nblk; blk++) {
    uint64_t mat[64];
    int idx0 = blk << 6;
    for (int k = 0; k < 64; k++) {
      int idx = idx0 + k;
      mat[k] = (idx < cnt) ? hg->r2q_z[idx] : 0ULL;
    }
    transpose64x64(mat, OPCAT_R2);
    for (int r = 0; r < nr; r++) Z_bs[r].w[blk] = mat[r];
  }
  for (int blk = nblk; blk < 4; blk++) {
    for (int r = 0; r < nr; r++) Z_bs[r].w[blk] = 0ULL;
  }
  Vec256 zvec = {{0ULL, 0ULL, 0ULL, 0ULL}};
  Vec256 ovec = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
  for (int w = 0; w < 9; w++) {
    int max_b = (w == 8) ? 24 : 64;
    uint64_t uw = hg->u_z0.w[w];
    int base = w << 6;
    for (int b = 0; b < max_b; b++) {
      st_lo[base + b] = ((uw >> b) & 1ULL) ? ovec : zvec;
    }
  }
  uint32_t pad_lo16 = ((uint32_t)g_cur_r0.pad_b ^ (g_cur_r0.dA0[16] >> 24)) & 0xFFU;
  for (int z = 24; z < 32; z++) {
    st_lo[(16 << 5) + z] = ((pad_lo16 >> (z - 24)) & 1U) ? ovec : zvec;
  }
  for (int lane = 17; lane < 25; lane++) {
    uint32_t s1_lo = (uint32_t)(g_cur_r0.S1[lane] & 0xFFFFFFFFULL);
    int lb = lane << 5;
    for (int z = 0; z < 32; z++) {
      st_lo[lb + z] = ((s1_lo >> z) & 1U) ? ovec : zvec;
    }
  }
  uint64_t tbl_xors = 0ULL, row_xors = 0ULL, swar_blks = 0ULL, slots_chk = 0ULL;
  for (int r0 = 0; r0 < nr; r0 += 8) {
    int rem = nr - r0;
    if (rem > 8) rem = 8;
    v256_zero(&T[0]);
    for (int j = 0; j < rem; j++) {
      int half = 1 << j;
      Vec256 zj = Z_bs[r0 + j];
      for (int s = 0; s < half; s++) {
        v256_xor_out(&T[half + s], &T[s], &zj);
        tbl_xors++;
      }
    }
    for (int w = 0; w < 9; w++) {
      uint64_t x[8];
      for (int j = 0; j < 8; j++) x[j] = (j < rem) ? hg->U_z[r0 + j].w[w] : 0ULL;
      if ((x[0] | x[1] | x[2] | x[3] | x[4] | x[5] | x[6] | x[7]) == 0ULL) {
        slots_chk += 2ULL;
        continue;
      }
      swar_blks++;
      for (int p = 0; p < 8; p += 2) {
        uint64_t t = ((x[p] >> 1) ^ x[p + 1]) & 0x5555555555555555ULL;
        x[p + 1] ^= t; x[p] ^= (t << 1);
      }
      for (int p = 0; p < 8; p += 4) {
        for (int q = 0; q < 2; q++) {
          uint64_t t = ((x[p + q] >> 2) ^ x[p + q + 2]) & 0x3333333333333333ULL;
          x[p + q + 2] ^= t; x[p + q] ^= (t << 2);
        }
      }
      for (int q = 0; q < 4; q++) {
        uint64_t t = ((x[q] >> 4) ^ x[q + 4]) & 0x0F0F0F0F0F0F0F0FULL;
        x[q + 4] ^= t; x[q] ^= (t << 4);
      }
      int max_B = (w == 8) ? 3 : 8;
      int base_w = w << 6;
      for (int B_idx = 0; B_idx < max_B; B_idx++) {
        int sh = B_idx << 3;
        int base_B = base_w + sh;
        for (int k = 0; k < 8; k++) {
          uint32_t idx = (uint32_t)((x[k] >> sh) & 0xFFULL);
          slots_chk++;
          if (idx) {
            v256_xor(&st_lo[base_B + k], &T[idx]);
            row_xors++;
          }
        }
      }
    }
  }
  uint64_t w_ops = 800ULL + (uint64_t)(nr << 1) + (tbl_xors << 1) + (row_xors << 2);
  uint64_t s_ops = ((uint64_t)nblk << 7) + 2400ULL + (tbl_xors << 2)
                 + ((swar_blks << 6) - (swar_blks << 3)) + (slots_chk << 2);
  ops_add(OPCAT_R2, s_ops + w_ops, w_ops);
}
/* Direct 256-way bit-sliced 3-round Keccak Round-2 filter (8-bit M4R Z_bs -> st_lo!) */
static void flush_r2_keccak_bs256(DfsTarget *tgt) {
  Phase2HalfGapWS *hg = &g_ws.p2;
  int cnt = hg->r2q_cnt;
  if (cnt <= 0) return;
  hg->r2q_cnt = 0;
  g_stats.r2_bs256_flushes++;
  Vec256 *st_lo = hg->scr.bs.st_bs;
  Vec256 *C_lo  = hg->scr.bs.C_bs;
  load_z_to_st_lo_m4r(hg, st_lo, C_lo, cnt);
  keccak_L_lo_bs256(st_lo, g_cur_r0.dA0, C_lo, OPCAT_R2);
  keccak_chi_iota_lo_bs256(st_lo, 0, OPCAT_R2);
  keccak_L_lo_bs256(st_lo, g_dA1, C_lo, OPCAT_R2);
  keccak_chi_iota_lo_bs256(st_lo, 1, OPCAT_R2);
  keccak_L_lo_bs256(st_lo, LOCKED_dA2, C_lo, OPCAT_R2);
  Vec256 dead;
  for (int blk = 0; blk < 4; blk++) {
    int base = blk << 6;
    int rem = cnt - base;
    uint64_t vm = (rem <= 0) ? 0ULL : ((rem >= 64) ? ~0ULL : ((1ULL << rem) - 1ULL));
    dead.w[blk] = ~vm;
  }
  uint64_t r2_chk = 0ULL, r2_xors = 0ULL;
  for (int e = 0; e < g_n_r2_eqs; e++) {
    if ((dead.w[0] & dead.w[1] & dead.w[2] & dead.w[3]) == ~0ULL) break;
    r2_chk++;
    int rb = (int)MUL5[g_r2_eqs[e].y];
    int ez = (int)g_r2_eqs[e].z;
    uint8_t em = g_r2_eqs[e].m;
    Vec256 p = {{0ULL, 0ULL, 0ULL, 0ULL}};
    for (int x = 0; x < 5; x++) {
      if ((em >> x) & 1U) {
        v256_xor(&p, &st_lo[((rb + x) << 5) + ez]);
        r2_xors++;
      }
    }
    if (g_r2_eqs[e].rhs) {
      p.w[0] = ~p.w[0]; p.w[1] = ~p.w[1]; p.w[2] = ~p.w[2]; p.w[3] = ~p.w[3];
    }
    dead.w[0] |= p.w[0]; dead.w[1] |= p.w[1]; dead.w[2] |= p.w[2]; dead.w[3] |= p.w[3];
  }
  uint64_t w_r2c = (r2_chk << 1) + (r2_xors << 1) + 4ULL;
  ops_add(OPCAT_R2, 32ULL + (r2_chk << 4) + (r2_xors << 3) + w_r2c, w_r2c);
  if (g_cfg_verify_oracle) {
    for (int k = 0; k < cnt; k++) {
      uint64_t A0[25], st[25];
      Row537 u_tmp;
      reconstruct_u_from_z(hg, hg->r2q_z[k], &u_tmp);
      u536_to_A0_2blk(&u_tmp, A0);
      for (int i = 0; i < 25; i++) st[i] = A0[i];
      keccak_f1600_rounds(st, 0, 3);
      int ok_scal = 1;
      for (int i = 0; i < 25; i++) {
        uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL);
        if (d != LOCKED_dA3[i]) { ok_scal = 0; break; }
      }
      int ok_bs = !((dead.w[k >> 6] >> (k & 63)) & 1ULL);
      if (ok_scal != ok_bs) g_stats.bad_r2_bs256++;
    }
  }
  for (int blk = 0; blk < 4; blk++) {
    int base = blk << 6;
    if (base >= cnt) break;
    int rem = cnt - base;
    uint64_t valid_m = (rem >= 64) ? ~0ULL : ((1ULL << rem) - 1ULL);
    uint64_t alive = (~dead.w[blk]) & valid_m;
    while (alive) {
      int b = pure_lsb64(alive); alive &= alive - 1ULL;
      int k = base + b;
      g_stats.r2_dA3_hits++;
      if (tgt->demo_mode == 2) continue;
      uint64_t A0[25], st[25], B[25];
      Row537 u_tmp;
      uint64_t nx_u = reconstruct_u_from_z(hg, hg->r2q_z[k], &u_tmp);
      ops_add(OPCAT_R2, 12ULL + ((nx_u << 3) + (nx_u << 2)), (nx_u << 2) + nx_u);
      u536_to_A0_2blk(&u_tmp, A0);
      ops_add(OPCAT_R2, 128ULL, 0ULL);
      if (tgt->demo_mode == 3) {
        for (int i = 0; i < 25; i++) st[i] = A0[i];
        keccak_f1600_rounds(st, 0, 6);
        g_stats.keccak_6r++;
        ops_add(OPCAT_KECCAK, C6_REF_OPS, 0ULL);
        for (int i = 0; i < 25; i++) tgt->A0_hit[i] = A0[i];
        for (int l = 0; l < 4; l++) {
          int off = l << 3;
          for (int bb = 0; bb < 8; bb++) tgt->dig_hit[off + bb] = (uint8_t)((st[l] >> (bb << 3)) & 0xFFULL);
        }
        tgt->found = 1;
        return;
      }
      for (int i = 0; i < 25; i++) st[i] = A0[i];
      keccak_f1600_rounds(st, 0, 4);
      ops_add(OPCAT_KECCAK, C6_REF_OPS, 0ULL);
      int ok4 = 1;
      for (int i = 0; i < 25; i++) {
        uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL);
        if (d != LOCKED_dA4_PRIMARY[i]) { ok4 = 0; break; }
      }
      if (!ok4) continue;
      g_stats.r3_dA4_hits++;
      keccak_L64(st, B); keccak_chi_iota64(B, st, 4);
      keccak_L64(st, B); keccak_chi_iota64(B, st, 5);
      g_stats.keccak_6r++;
      ops_add(OPCAT_KECCAK, 650ULL, 0ULL);
      for (int i = 0; i < 25; i++) tgt->A0_hit[i] = A0[i];
      for (int l = 0; l < 4; l++) {
        int off = l << 3;
        for (int bb = 0; bb < 8; bb++) tgt->dig_hit[off + bb] = (uint8_t)((st[l] >> (bb << 3)) & 0xFFULL);
      }
      tgt->found = 1;
      return;
    }
  }
}
static void push_r2_survivor_u(uint64_t z, DfsTarget *tgt) {
  Phase2HalfGapWS *hg = &g_ws.p2;
  ops_add(OPCAT_R2, 6ULL, 1ULL);
  hg->r2q_z[hg->r2q_cnt++] = z;
  if (hg->r2q_cnt >= 256) flush_r2_keccak_bs256(tgt);
}
static void check_live_witness(uint64_t z, DfsTarget *tgt) {
  Phase2HalfGapWS *hg = &g_ws.p2;
  if (g_cfg_verify_oracle) {
    Row537 u_sol = hg->u_z0;
    uint64_t zz = z;
    while (zz) { int r = pure_lsb64(zz); zz &= zz - 1ULL; r537_xor(&u_sol, &hg->U_z[r]); }
    uint64_t A0[25], st[25], B[25];
    u536_to_A0_2blk(&u_sol, A0);
    for (int i = 0; i < 25; i++) st[i] = A0[i];
    keccak_L64(st, B); keccak_chi_iota64(B, st, 0); keccak_L64(st, B);
    uint32_t b1_lo[25];
    for (int i = 0; i < 25; i++) b1_lo[i] = (uint32_t)(B[i] & 0xFFFFFFFFULL);
    for (int p = 0; p < g_n_polar0; p++) {
      if (pop_mask25(b1_lo, g_polar0_mask[p]) != (int)g_polar0_rhs[p]) { g_stats.bad_eq8++; return; }
    }
#ifndef FREESTANDING_BUILD
    {
      uint32_t h = (uint32_t)((z ^ (z >> 19) ^ (z >> 37)) & 65535ULL);
      while (g_oracle_seen_used[h]) {
        if (g_oracle_seen_z[h] == z) { g_stats.bad_da2++; return; }
        h = (h + 1U) & 65535U;
      }
      g_oracle_seen_used[h] = 1U;
      g_oracle_seen_z[h] = z;
    }
#endif
    keccak_chi_iota64(B, st, 1);
    for (int i = 0; i < 25; i++) {
      uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL);
      if (d != LOCKED_dA2[i]) { g_stats.bad_da2++; return; }
    }
    uint64_t B2_sc[25];
    keccak_L64(st, B2_sc);
    for (int ei = 0; ei < g_n_r2_eqs; ei++) {
      if (!g_r2_is_folded[ei]) continue;
      int rb2 = (int)MUL5[g_r2_eqs[ei].y], ez2 = (int)g_r2_eqs[ei].z;
      uint8_t em2 = g_r2_eqs[ei].m;
      int par2 = 0;
      for (int xx = 0; xx < 5; xx++) if ((em2 >> xx) & 1U) par2 ^= (int)((B2_sc[rb2 + xx] >> ez2) & 1ULL);
      if (par2 != (int)g_r2_eqs[ei].rhs) { g_stats.bad_eq8++; return; }
    }
  }
  g_stats.hg_r01_hits++;
  tgt->local_hits++;
  if (tgt->demo_mode == 1) {
    Row537 u_sol = hg->u_z0;
    uint64_t zz = z;
    uint64_t nx = 0ULL;
    while (zz) { int r = pure_lsb64(zz); zz &= zz - 1ULL; r537_xor(&u_sol, &hg->U_z[r]); nx++; }
    uint64_t A0[25], st[25], B[25];
    u536_to_A0_2blk(&u_sol, A0);
    for (int i = 0; i < 25; i++) st[i] = A0[i];
    keccak_L64(st, B); keccak_chi_iota64(B, st, 0); keccak_L64(st, B);
    uint32_t b1_lo[25];
    for (int i = 0; i < 25; i++) b1_lo[i] = (uint32_t)(B[i] & 0xFFFFFFFFULL);
    for (int p = 0; p < g_n_polar0; p++) {
      if (pop_mask25(b1_lo, g_polar0_mask[p]) != (int)g_polar0_rhs[p]) { g_stats.bad_eq8++; return; }
    }
    keccak_chi_iota64(B, st, 1);
    for (int i = 0; i < 25; i++) {
      uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL);
      if (d != LOCKED_dA2[i]) { g_stats.bad_da2++; return; }
    }
    keccak_f1600_rounds(st, 2, 6);
    g_stats.keccak_6r++;
    ops_add(OPCAT_KECCAK, C6_REF_OPS + 150ULL + ((nx << 4) + (nx << 3)), (nx << 3) + nx);
    for (int i = 0; i < 25; i++) tgt->A0_hit[i] = A0[i];
    for (int l = 0; l < 4; l++) {
      int off = l << 3;
      for (int b = 0; b < 8; b++) tgt->dig_hit[off + b] = (uint8_t)((st[l] >> (b << 3)) & 0xFFULL);
    }
    tgt->found = 1;
    return;
  }
  push_r2_survivor_u(z, tgt);
  tgt->fam_hits++;
  if (tgt->demo_mode == 2 && tgt->hit_limit && tgt->local_hits >= tgt->hit_limit) {
    flush_r2_keccak_bs256(tgt);
    tgt->found = 1;
  } else if (tgt->fam_hit_cap && tgt->fam_hits >= tgt->fam_hit_cap) {
    tgt->found = 2;
  }
}
static inline Vec256 eval_lin256(uint32_t m8, int c) {
  Vec256 v = g_lin8[m8 & 255U];
  if (c) {
    v.w[0] = ~v.w[0]; v.w[1] = ~v.w[1]; v.w[2] = ~v.w[2]; v.w[3] = ~v.w[3];
  }
  return v;
}
static inline uint64_t bcast16_nomul(uint16_t rv) {
  uint64_t r = (uint64_t)rv;
  volatile uint64_t vr2 = r | (r << 16);
  uint64_t r2 = vr2;
  return r2 | (r2 << 32);
}
static inline uint32_t ylut6_eval(const uint16_t ylut[5][64], uint32_t ym, int n_chunks) {
  uint32_t v = (uint32_t)ylut[0][ym & 63U]
       ^ (uint32_t)ylut[1][(ym >> 6) & 63U]
       ^ (uint32_t)ylut[2][(ym >> 12) & 63U];
  if (n_chunks > 3) v ^= (uint32_t)ylut[3][(ym >> 18) & 63U];
  if (n_chunks > 4) v ^= (uint32_t)ylut[4][(ym >> 24) & 63U];
  return v;
}
static const uint64_t LIN6_VAR[6] = {
  0xAAAAAAAAAAAAAAAAULL,
  0xCCCCCCCCCCCCCCCCULL,
  0xF0F0F0F0F0F0F0F0ULL,
  0xFF00FF00FF00FF00ULL,
  0xFFFF0000FFFF0000ULL,
  0xFFFFFFFF00000000ULL
};
static inline uint64_t build_bs4_chunk(Vec256 *t, const Vec256 *src, int rem) {
  v256_zero(&t[0]);
  uint64_t wops = 1ULL;
  if (rem >= 1) { t[1] = src[0]; wops += 2ULL; }
  if (rem >= 2) {
    t[2] = src[1];
    v256_xor_out(&t[3], &t[1], &t[2]);
    wops += 5ULL;
  }
  if (rem >= 3) {
    t[4] = src[2];
    v256_xor_out(&t[5], &t[1], &t[4]);
    v256_xor_out(&t[6], &t[2], &t[4]);
    v256_xor_out(&t[7], &t[3], &t[4]);
    wops += 11ULL;
  }
  if (rem >= 4) {
    t[8] = src[3];
    for (int i = 1; i < 8; i++) v256_xor_out(&t[8 + i], &t[i], &t[8]);
    wops += 23ULL;
  }
  return wops;
}
static inline Vec256 eval_bs_lin(
  const Vec256 *ylut_bs, const Vec256 *clut_bs,
  int n_yc, const int var_cc[6], int n_var_cc, uint32_t c_const_val,
  uint32_t ym, uint32_t cm, int c0, uint64_t *w_ops, uint64_t *s_ops)
{
  int cb = c0 ^ fast_par24(cm & c_const_val);
  uint64_t cm64 = -(uint64_t)cb;
  const Vec256 *p0 = &ylut_bs[ym & 15U];
  Vec256 acc = {{ p0->w[0] ^ cm64, p0->w[1] ^ cm64, p0->w[2] ^ cm64, p0->w[3] ^ cm64 }};
  uint64_t wx = 2ULL;
  uint32_t ysh = ym >> 4;
  for (int ci = 1; ci < n_yc; ci++, ysh >>= 4) {
    uint32_t nib = ysh & 15U;
    if (nib) {
      const Vec256 *p = &ylut_bs[(ci << 4) + (int)nib];
      v256_xor(&acc, p);
      wx += 2ULL;
    }
  }
  for (int vi = 0; vi < n_var_cc; vi++) {
    uint32_t nib = (cm >> (var_cc[vi] << 2)) & 15U;
    if (nib) {
      const Vec256 *p = &clut_bs[(vi << 4) + (int)nib];
      v256_xor(&acc, p);
      wx += 2ULL;
    }
  }
    *w_ops += wx;
    *s_ops += 12ULL + ((uint64_t)(n_yc + n_var_cc) << 2);
  return acc;
}
/* Flush 256-way bit-sliced multi-leaf batch using C_bs[0..351] (ny <= 30, m <= 22, MAX_QUADS = 128) */
static __attribute__((noinline)) void flush_leaf_batch256(DfsTarget *tgt) {
  Phase2HalfGapWS *hg = &g_ws.p2;
  if (hg->lb_cnt == 0) return;
  int ny = hg->ny, m = hg->m;
  int n_yc = (ny + 3) >> 2; /* <= 8 */
  int n_cc = (m + 3) >> 2;  /* <= 6 */
  Vec256 *ylut_bs = hg->scr.bs.C_bs;          /* up to 8*16 = 128 Vec256 */
  Vec256 *clut_bs = hg->scr.bs.C_bs + 128;    /* up to 6*16 =  96 Vec256 */
  Vec256 *q_cache = hg->scr.bs.C_bs + 224;    /* MAX_QUADS  = 128 Vec256 (total 352 <= 512!) */
  uint64_t w_ops = 0ULL, s_ops = 48ULL;
  for (int ci = 0; ci < n_yc; ci++) {
    int base = ci << 2;
    int rem = ny - base;
    if (rem > 4) rem = 4;
    w_ops += build_bs4_chunk(&ylut_bs[ci << 4], &hg->lb_y[base], rem);
  }
  uint32_t c_var = hg->lb_c_or ^ hg->lb_c_and;
  uint32_t c_const_mask = 0U;
  int var_cc[6], n_var_cc = 0;
  for (int ci = 0; ci < n_cc; ci++) {
    uint32_t ch_mask = 15U << (ci << 2);
    if ((c_var & ch_mask) == 0U) {
      c_const_mask |= ch_mask;
    } else {
      int base = ci << 2;
      int rem = m - base;
      if (rem > 4) rem = 4;
      w_ops += build_bs4_chunk(&clut_bs[n_var_cc << 4], &hg->lb_c[base], rem);
      var_cc[n_var_cc++] = ci;
    }
  }
  uint32_t c_const_val = hg->lb_c_and & c_const_mask;
  s_ops += ((uint64_t)(n_yc + n_var_cc) << 4) + ((uint64_t)n_cc << 3);
  Vec256 alive = hg->lb_valid;
  QMask128 q_done = qm_zero();
  for (int ri = 0; ri < hg->n_rem; ri++) {
    if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
    int e = (int)hg->rem_eq[ri];
    Vec256 acc = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
                hg->lm_y[e], hg->lm_c[e], (int)hg->lm_0[e], &w_ops, &s_ops);
    QMask128 qm = hg->eq_qmask_orig[e];
    if (qm_is_single(qm)) {
      int qi = qm_lsb(qm);
      Vec256 t1 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
                  hg->q1_y[qi], hg->q1_c[qi], (int)hg->q1_0[qi], &w_ops, &s_ops);
      Vec256 t2 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
                  hg->q2_y[qi], hg->q2_c[qi], (int)hg->q2_0[qi], &w_ops, &s_ops);
      acc.w[0] ^= t1.w[0] & t2.w[0];
      acc.w[1] ^= t1.w[1] & t2.w[1];
      acc.w[2] ^= t1.w[2] & t2.w[2];
      acc.w[3] ^= t1.w[3] & t2.w[3];
      w_ops += 2ULL; s_ops += 12ULL;
    } else {
      while (!qm_is_zero(qm)) {
        int qi = qm_pop_lsb(&qm);
        if (!qm_get(q_done, qi)) {
          Vec256 t1 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
                      hg->q1_y[qi], hg->q1_c[qi], (int)hg->q1_0[qi], &w_ops, &s_ops);
          Vec256 t2 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
                      hg->q2_y[qi], hg->q2_c[qi], (int)hg->q2_0[qi], &w_ops, &s_ops);
          q_cache[qi].w[0] = t1.w[0] & t2.w[0];
          q_cache[qi].w[1] = t1.w[1] & t2.w[1];
          q_cache[qi].w[2] = t1.w[2] & t2.w[2];
          q_cache[qi].w[3] = t1.w[3] & t2.w[3];
          qm_set(&q_done, qi);
          w_ops += 2ULL; s_ops += 14ULL;
        } else {
          w_ops += 1ULL; s_ops += 8ULL;
        }
        acc.w[0] ^= q_cache[qi].w[0];
        acc.w[1] ^= q_cache[qi].w[1];
        acc.w[2] ^= q_cache[qi].w[2];
        acc.w[3] ^= q_cache[qi].w[3];
        w_ops += 1ULL;
      }
    }
    alive.w[0] &= ~acc.w[0];
    alive.w[1] &= ~acc.w[1];
    alive.w[2] &= ~acc.w[2];
    alive.w[3] &= ~acc.w[3];
    w_ops += 2ULL; s_ops += 10ULL;
  }
  ops_add(OPCAT_LEAF, s_ops + w_ops, w_ops);
  hg->lb_cnt = 0;
  if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) != 0ULL) {
    for (int w = 0; w < 4; w++) {
      uint64_t al = alive.w[w];
      while (al) {
        int bit = pure_lsb64(al); al &= al - 1ULL;
        int k = (w << 6) | bit;
        uint64_t z = hg->Z0;
        for (int a = 0; a < m; a++)  if (v256_get(&hg->lb_c[a], k)) z ^= hg->Zc[a];
        for (int j = 0; j < ny; j++) if (v256_get(&hg->lb_y[j], k)) z ^= hg->Zy[j];
        ops_add(OPCAT_LEAF, 24ULL + ((uint64_t)(m + ny) << 3), 0ULL);
        check_live_witness(z, tgt);
        if (tgt->found || g_ops_limit_hit) return;
      }
    }
  }
}
/* Zero-setup ylut-based single-point residual evaluator (0 setup ops; uses existing ylut[5][64]!) */
static inline void eval_leaf_1pt_ylut(
  const Phase2HalfGapWS *hg, const uint16_t ylut[5][64], int n_chunks,
  const uint16_t Y_mat[32], int ny, int const_sh,
  int ri_start, uint32_t c_cur, uint32_t c_q2_val, uint64_t s_active, uint64_t s_q2_val, uint64_t z_cur,
  uint32_t s8, uint32_t outer4, DfsTarget *tgt)
{
  QMask128 q_pt_done = qm_zero();
  QMask128 q_pt_val  = qm_zero();
  uint64_t sc_ops = 12ULL;
  for (int ri = ri_start; ri < hg->n_rem; ri++) {
    int e = (int)hg->rem_eq[ri];
    uint32_t pm = hg->rem_peel_mask[e] & c_cur;
    uint64_t sm = hg->rem_peel_smask[e] & s_active;
    uint32_t ly = hg->lm_y[e];
    int acc_bit = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
    while (pm) {
      int a = pure_lsb32(pm); pm &= pm - 1U;
      ly ^= hg->peel_q2_y[a];
      sc_ops += 6ULL;
    }
    while (sm) {
      int s = pure_lsb64(sm); sm &= sm - 1ULL;
      ly ^= hg->span_q2_y[s];
      sc_ops += 6ULL;
    }
    uint32_t vy = ylut6_eval(ylut, ly, n_chunks);
    acc_bit ^= (int)(((vy >> const_sh) & 1U) ^ g_par8[(vy & 255U) & s8] ^ g_par8[((vy >> 8) & 15U) & outer4]);
    sc_ops += 18ULL;
    QMask128 qm = hg->eq_qmask[e];
    while (!qm_is_zero(qm)) {
      int qi = qm_pop_lsb(&qm);
      if (!qm_get(q_pt_done, qi)) {
        uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
        uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
        int b1 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur)
           ^ (int)(((v1 >> const_sh) & 1U) ^ g_par8[(v1 & 255U) & s8] ^ g_par8[((v1 >> 8) & 15U) & outer4]);
        int b2 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur)
           ^ (int)(((v2 >> const_sh) & 1U) ^ g_par8[(v2 & 255U) & s8] ^ g_par8[((v2 >> 8) & 15U) & outer4]);
        if (b1 & b2) qm_set(&q_pt_val, qi);
        qm_set(&q_pt_done, qi);
        sc_ops += 28ULL;
      } else {
        sc_ops += 6ULL;
      }
      if (qm_get(q_pt_val, qi)) acc_bit ^= 1;
    }
    if (acc_bit != 0) {
      ops_add(OPCAT_LEAF, sc_ops, 0ULL);
      return;
    }
  }
  uint64_t z = z_cur;
  for (int j = 0; j < ny; j++) {
    uint32_t ym = (uint32_t)Y_mat[j];
    int ybit = (int)(((ym >> const_sh) & 1U) ^ g_par8[(ym & 255U) & s8] ^ g_par8[((ym >> 8) & 15U) & outer4]);
    if (ybit) z ^= hg->Zy[j];
  }
  ops_add(OPCAT_LEAF, sc_ops + 24ULL + ((uint64_t)ny << 4), 0ULL);
  check_live_witness(z, tgt);
}
/* Isolated noinline leaf evaluator (ny <= 30, m <= 22, MAX_QUADS = 128, ylut[5][64]) */
static __attribute__((noinline)) void dfs_eval_leaf(
  uint32_t c_cur, uint64_t z_cur,
  const uint64_t piv_row_in[32], uint32_t piv_has,
  const uint32_t c_con_mask[64], const uint8_t c_con_rhs[64], int n_ccon,
  DfsTarget *tgt)
{
  Phase2HalfGapWS *hg = &g_ws.p2;
  g_stats.hg_leaves++;
  if (tgt) {
    uint64_t fl = ++tgt->fam_leaves;
    ops_add(OPCAT_LEAF, 4ULL, 0ULL);
    if (g_cur_anc_rot < 2 && g_cfg_max_gap_filter < 90 &&
        ((fl >= 384ULL && (tgt->fam_hits << 2) < fl) ||
         (fl >= 1024ULL && (tgt->fam_hits << 4) < ((fl << 3) + fl)))) {
      tgt->found = 2;
      return;
    }
  }
  int ny = hg->ny, m = hg->m;
  uint32_t y_mask = (uint32_t)hg->y_mask, c_mask = hg->c_mask;
  for (int ci = 0; ci < n_ccon; ci++) {
    if ((uint8_t)fast_par24(c_con_mask[ci] & c_cur) != c_con_rhs[ci]) {
      uint64_t c1 = (uint64_t)(ci + 1);
      ops_add(OPCAT_LEAF, 16ULL + (c1 << 3) + (c1 << 2), 0ULL);
      return;
    }
  }
  const uint64_t *piv_row = piv_row_in;
  int n_piv = pure_popcnt32(piv_has);
  int actual_fv = ny - n_piv;
  if (actual_fv >= 1 && actual_fv <= 5) {
    int cnt = 1 << actual_fv;
    if ((hg->lb_cnt & 63) + cnt > 64) hg->lb_cnt = (hg->lb_cnt + 63) & ~63;
    if (hg->lb_cnt >= 256) {
      flush_leaf_batch256(tgt);
      if (tgt->found || g_ops_limit_hit) return;
    }
    if (hg->lb_cnt == 0) {
      for (int j = 0; j < ny; j++) v256_zero(&hg->lb_y[j]);
      for (int a = 0; a < m; a++)  v256_zero(&hg->lb_c[a]);
      v256_zero(&hg->lb_valid);
      hg->lb_c_or = 0U;
      hg->lb_c_and = ~0U;
      ops_add(OPCAT_LEAF, 16ULL + (uint64_t)(ny + m + 1), (uint64_t)(ny + m + 1));
    }
    uint32_t free_bits = y_mask ^ piv_has;
    uint64_t fsub_xors = 0ULL;
    uint64_t y64[32];
    int fi = 0;
    uint32_t fb = free_bits;
    while (fb) {
      int j = pure_lsb32(fb); fb &= fb - 1U;
      y64[j] = LIN6_VAR[fi++];
    }
    uint32_t ph = piv_has;
    while (ph) {
      int p = pure_lsb32(ph); ph &= ph - 1U;
      uint64_t v = piv_row[p];
      uint32_t cm = (uint32_t)((v >> ny) & c_mask);
      uint32_t rc = ((uint32_t)(v >> (ny + m)) & 1U) ^ (uint32_t)fast_par24(cm & c_cur);
      uint64_t acc = -(uint64_t)rc;
      uint32_t low = (uint32_t)v & ((1U << p) - 1U);
      while (low) {
        int j = pure_lsb32(low); low &= low - 1U;
        acc ^= y64[j];
        fsub_xors++;
      }
      y64[p] = acc;
    }
    int pos = hg->lb_cnt;
    int w = pos >> 6, sh = pos & 63;
    uint64_t raw_mask = (1ULL << cnt) - 1ULL;
    uint64_t cmask = raw_mask << sh;
    for (int j = 0; j < ny; j++) hg->lb_y[j].w[w] |= (y64[j] & raw_mask) << sh;
    uint32_t cc = c_cur;
    uint64_t c_pop = 0ULL;
    while (cc) {
      int a = pure_lsb32(cc); cc &= cc - 1U;
      hg->lb_c[a].w[w] |= cmask;
      c_pop++;
    }
    hg->lb_valid.w[w] |= cmask;
    hg->lb_c_or |= c_cur;
    hg->lb_c_and &= c_cur;
    hg->lb_cnt = pos + cnt;
    ops_add(OPCAT_LEAF,
        48ULL + ((uint64_t)n_ccon << 4) + ((uint64_t)actual_fv << 4)
        + ((uint64_t)n_piv << 5) + (fsub_xors << 4)
        + ((uint64_t)ny << 3) + (c_pop << 4),
        0ULL);
    if (hg->lb_cnt >= 256) flush_leaf_batch256(tgt);
    return;
  }
  (void)n_ccon;
  uint64_t s_active = 0ULL, s_q2_val = 0ULL, s_act_cnt = 0ULL;
  if (hg->n_span > 0) {
    for (int s = 0; s < hg->n_span; s++) {
      int sqi = (int)hg->span_qi[s];
      int q1v = (int)hg->q1_0[sqi] ^ fast_par24(hg->q1_c[sqi] & c_cur);
      if (q1v) {
        s_act_cnt++;
        s_active |= (1ULL << s);
        if ((int)hg->span_q2_0[s] ^ fast_par24(hg->span_q2_c[s] & c_cur)) s_q2_val |= (1ULL << s);
      }
    }
  }
  uint64_t rl_ops = ((uint64_t)hg->n_span << 3) + ((uint64_t)hg->n_span << 1) + ((s_act_cnt << 3) + (s_act_cnt << 2));
  if (actual_fv == 0) {
    uint32_t y_pt = 0U;
    uint32_t ph = piv_has;
    uint64_t sc1 = 36ULL + rl_ops + ((uint64_t)n_piv << 4);
    while (ph) {
      int p = pure_lsb32(ph); ph &= ph - 1U;
      uint64_t v = piv_row[p];
      uint32_t cm = (uint32_t)((v >> ny) & c_mask);
      uint32_t rc = ((uint32_t)(v >> (ny + m)) & 1U) ^ (uint32_t)fast_par24(cm & c_cur);
      uint32_t low = (uint32_t)v & ((1U << p) - 1U);
      if (rc ^ (uint32_t)pure_parity32(low & y_pt)) y_pt |= 1U << p;
    }
    uint32_t c_q2_0 = 0U, cm_act0 = c_cur;
    while (cm_act0) {
      int a = pure_lsb32(cm_act0); cm_act0 &= cm_act0 - 1U;
      int pqi = (int)hg->chosen_qi_at[a];
      if ((int)hg->q2_0[pqi] ^ fast_par24(hg->q2_c[pqi] & c_cur)) c_q2_0 |= 1U << a;
      sc1 += 12ULL;
    }
    QMask128 q_done0 = qm_zero(), q_val0 = qm_zero();
    for (int ri = 0; ri < hg->n_rem; ri++) {
      int e = (int)hg->rem_eq[ri];
      uint32_t pm = hg->rem_peel_mask[e] & c_cur;
      uint64_t sm = hg->rem_peel_smask[e] & s_active;
      uint32_t ly = hg->lm_y[e];
      int acc_bit = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_0)) ^ pure_parity64(sm & s_q2_val);
      while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U; ly ^= hg->peel_q2_y[a]; sc1 += 6ULL; }
      while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL; ly ^= hg->span_q2_y[s]; sc1 += 6ULL; }
      acc_bit ^= pure_parity32(ly & y_pt);
      sc1 += 16ULL;
      QMask128 qm = hg->eq_qmask[e];
      while (!qm_is_zero(qm)) {
        int qi = qm_pop_lsb(&qm);
        if (!qm_get(q_done0, qi)) {
          int b1 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ pure_parity32(hg->q1_y[qi] & y_pt);
          int b2 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ pure_parity32(hg->q2_y[qi] & y_pt);
          if (b1 & b2) qm_set(&q_val0, qi);
          qm_set(&q_done0, qi);
          sc1 += 24ULL;
        } else {
          sc1 += 6ULL;
        }
        if (qm_get(q_val0, qi)) acc_bit ^= 1;
      }
      if (acc_bit != 0) { ops_add(OPCAT_LEAF, sc1, 0ULL); return; }
    }
    uint64_t z = z_cur;
    uint32_t yt = y_pt;
    while (yt) { int j = pure_lsb32(yt); yt &= yt - 1U; z ^= hg->Zy[j]; }
    ops_add(OPCAT_LEAF, sc1 + 24ULL + ((uint64_t)ny << 3), 0ULL);
    check_live_witness(z, tgt);
    return;
  }
  int eval_fv = (actual_fv > 12) ? 12 : actual_fv;
  int n_in = (eval_fv < 8) ? eval_fv : 8;
  int n_out = eval_fv - n_in;
  uint16_t Y_mat[32];
  uint16_t ylut[5][64] __attribute__((aligned(32)));
  int fi = 0, n_chunks = 0;
  int const_sh = (n_out == 0) ? 8 : 12;
  uint64_t fsub_xors = 0ULL, chunk_lkups = 0ULL, lut_s_ops = 0ULL, lut_w_ops = 0ULL;
  for (int base = 0; base < ny; base += 6, n_chunks++) {
    int rem = ny - base;
    if (rem > 6) rem = 6;
    for (int off = 0; off < rem; off++) {
      int p = base + off;
      if (!((piv_has >> p) & 1U)) {
        Y_mat[p] = (fi < 12) ? (uint16_t)(1U << fi) : 0U;
        fi++;
      } else {
        uint64_t v = piv_row[p];
        uint32_t cm = (uint32_t)((v >> ny) & c_mask);
        uint32_t rc = ((uint32_t)(v >> (ny + m)) & 1U) ^ (uint32_t)fast_par24(cm & c_cur);
        uint32_t acc = rc << const_sh;
        uint32_t low = (uint32_t)v & ((1U << p) - 1U);
        for (int cc = 0; cc < n_chunks; cc++) {
          acc ^= (uint32_t)ylut[cc][(low >> (cc * 6)) & 63U];
          chunk_lkups++;
        }
        uint32_t low_tail = low >> base;
        while (low_tail) {
          int b = pure_lsb32(low_tail); low_tail &= low_tail - 1U;
          acc ^= (uint32_t)Y_mat[base + b];
          fsub_xors++;
        }
        Y_mat[p] = (uint16_t)acc;
      }
    }
    uint16_t *t = ylut[n_chunks];
    t[0] = 0;
    if (rem >= 1) { t[1] = Y_mat[base + 0]; lut_s_ops += 4ULL; }
    if (rem >= 2) {
      uint16_t r = Y_mat[base + 1];
      t[2] = r; t[3] = (uint16_t)(t[1] ^ r);
      lut_s_ops += 6ULL;
    }
    if (rem >= 3) {
      uint64_t r4 = bcast16_nomul(Y_mat[base + 2]);
      uint64_t *t64 = (uint64_t *)(void *)t;
      t64[1] = t64[0] ^ r4;
      lut_s_ops += 10ULL;
    }
    if (rem >= 4) {
      uint64_t r4 = bcast16_nomul(Y_mat[base + 3]);
      uint64_t *t64 = (uint64_t *)(void *)t;
      t64[2] = t64[0] ^ r4;
      t64[3] = t64[1] ^ r4;
      lut_s_ops += 14ULL;
    }
    if (rem >= 5) {
      uint64_t r4 = bcast16_nomul(Y_mat[base + 4]);
      Vec256 *tv = (Vec256 *)(void *)t;
      tv[1].w[0] = tv[0].w[0] ^ r4; tv[1].w[1] = tv[0].w[1] ^ r4;
      tv[1].w[2] = tv[0].w[2] ^ r4; tv[1].w[3] = tv[0].w[3] ^ r4;
      lut_s_ops += 12ULL;
      lut_w_ops += 3ULL;
    }
    if (rem >= 6) {
      uint64_t r4 = bcast16_nomul(Y_mat[base + 5]);
      Vec256 *tv = (Vec256 *)(void *)t;
      tv[2].w[0] = tv[0].w[0] ^ r4; tv[2].w[1] = tv[0].w[1] ^ r4;
      tv[2].w[2] = tv[0].w[2] ^ r4; tv[2].w[3] = tv[0].w[3] ^ r4;
      tv[3].w[0] = tv[1].w[0] ^ r4; tv[3].w[1] = tv[1].w[1] ^ r4;
      tv[3].w[2] = tv[1].w[2] ^ r4; tv[3].w[3] = tv[1].w[3] ^ r4;
      lut_s_ops += 16ULL;
      lut_w_ops += 6ULL;
    }
  }
  for (int c = n_chunks; c < 5; c++) ylut[c][0] = 0;
  uint32_t c_q2_val = 0U;
  uint32_t cm_act = c_cur;
  uint64_t cq2_cnt = 0ULL;
  while (cm_act) {
    int a = pure_lsb32(cm_act); cm_act &= cm_act - 1U;
    int pqi = (int)hg->chosen_qi_at[a];
    if ((int)hg->q2_0[pqi] ^ fast_par24(hg->q2_c[pqi] & c_cur)) c_q2_val |= 1U << a;
    cq2_cnt++;
  }
  uint64_t pre_ops = 56ULL + rl_ops + ((cq2_cnt << 3) + (cq2_cnt << 2))
          + ((uint64_t)actual_fv << 3)
          + ((uint64_t)n_piv << 4) + ((uint64_t)n_piv << 2)
          + (chunk_lkups << 2)
          + ((fsub_xors << 2) + (fsub_xors << 1))
          + lut_s_ops + lut_w_ops;
  ops_add(OPCAT_LEAF, pre_ops, lut_w_ops);
  Vec256 init_alive = {{0ULL, 0ULL, 0ULL, 0ULL}};
  if (n_in <= 6) init_alive.w[0] = (n_in == 6) ? ~0ULL : ((1ULL << (1 << n_in)) - 1ULL);
  else if (n_in == 7) { init_alive.w[0] = ~0ULL; init_alive.w[1] = ~0ULL; }
  else { init_alive.w[0] = init_alive.w[1] = init_alive.w[2] = init_alive.w[3] = ~0ULL; }
  Vec256 *q_cache = g_ws.p2.scr.bs.C_bs;
  if (n_out == 0) {
    Vec256 alive = init_alive;
    QMask128 q_done = qm_zero();
    uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL;
    for (int ri = 0; ri < hg->n_rem; ri++) {
      if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
      eq_cnt++;
      int e = (int)hg->rem_eq[ri];
      uint32_t pm = hg->rem_peel_mask[e] & c_cur;
      uint64_t sm = hg->rem_peel_smask[e] & s_active;
      uint32_t ly = hg->lm_y[e];
      int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
      while (pm) {
        int a = pure_lsb32(pm); pm &= pm - 1U;
        ly ^= hg->peel_q2_y[a];
        pfold_cnt++;
      }
      while (sm) {
        int s = pure_lsb64(sm); sm &= sm - 1ULL;
        ly ^= hg->span_q2_y[s];
        pfold_cnt++;
      }
      uint32_t vy = ylut6_eval(ylut, ly, n_chunks);
      int cr = lc0 ^ (int)((vy >> 8) & 1U);
      uint64_t mr = -(uint64_t)cr;
      const Vec256 *pl = &g_lin8[vy & 255U];
      Vec256 acc = {{ pl->w[0] ^ mr, pl->w[1] ^ mr, pl->w[2] ^ mr, pl->w[3] ^ mr }};
      QMask128 qm = hg->eq_qmask[e];
      if (qm_is_single(qm)) {
        q_single_cnt++;
        int qi = qm_lsb(qm);
        uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
        uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
        uint64_t m1 = -(uint64_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 8) & 1U));
        uint64_t m2 = -(uint64_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 8) & 1U));
        const Vec256 *p1 = &g_lin8[v1 & 255U];
        const Vec256 *p2 = &g_lin8[v2 & 255U];
        acc.w[0] ^= (p1->w[0] ^ m1) & (p2->w[0] ^ m2);
        acc.w[1] ^= (p1->w[1] ^ m1) & (p2->w[1] ^ m2);
        acc.w[2] ^= (p1->w[2] ^ m1) & (p2->w[2] ^ m2);
        acc.w[3] ^= (p1->w[3] ^ m1) & (p2->w[3] ^ m2);
      } else {
        while (!qm_is_zero(qm)) {
          int qi = qm_pop_lsb(&qm);
          if (!qm_get(q_done, qi)) {
            q_eval_cnt++;
            uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
            uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
            uint64_t m1 = -(uint64_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 8) & 1U));
            uint64_t m2 = -(uint64_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 8) & 1U));
            const Vec256 *p1 = &g_lin8[v1 & 255U];
            const Vec256 *p2 = &g_lin8[v2 & 255U];
            q_cache[qi].w[0] = (p1->w[0] ^ m1) & (p2->w[0] ^ m2);
            q_cache[qi].w[1] = (p1->w[1] ^ m1) & (p2->w[1] ^ m2);
            q_cache[qi].w[2] = (p1->w[2] ^ m1) & (p2->w[2] ^ m2);
            q_cache[qi].w[3] = (p1->w[3] ^ m1) & (p2->w[3] ^ m2);
            qm_set(&q_done, qi);
          } else {
            q_hit_cnt++;
          }
          acc.w[0] ^= q_cache[qi].w[0];
          acc.w[1] ^= q_cache[qi].w[1];
          acc.w[2] ^= q_cache[qi].w[2];
          acc.w[3] ^= q_cache[qi].w[3];
        }
      }
      alive.w[0] &= ~acc.w[0]; alive.w[1] &= ~acc.w[1];
      alive.w[2] &= ~acc.w[2]; alive.w[3] &= ~acc.w[3];
      if (ri >= 5 && ri + 1 < hg->n_rem) {
        uint64_t u = alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3];
        if (u == 0ULL) break;
        if ((u & (u - 1ULL)) == 0ULL) {
          int nzw = (alive.w[0] != 0ULL) + (alive.w[1] != 0ULL) + (alive.w[2] != 0ULL) + (alive.w[3] != 0ULL);
          if (nzw == 1) {
            uint64_t wl = ((eq_cnt << 2) + eq_cnt) + ((q_single_cnt << 2) + (q_single_cnt << 1)) + ((q_eval_cnt << 3) - q_eval_cnt) + (q_hit_cnt << 1);
            uint64_t sl = ((eq_cnt << 4) + (eq_cnt << 3)) + (pfold_cnt << 3) + ((q_single_cnt << 5) + (q_single_cnt << 2)) + ((q_eval_cnt << 5) + (q_eval_cnt << 2)) + (q_hit_cnt << 3) + 28ULL;
            ops_add(OPCAT_LEAF, sl + wl, wl);
            int widx = alive.w[0] ? 0 : (alive.w[1] ? 1 : (alive.w[2] ? 2 : 3));
            uint32_t s8 = (uint32_t)((widx << 6) | pure_lsb64(u));
            eval_leaf_1pt_ylut(hg, ylut, n_chunks, Y_mat, ny, 8, ri + 1, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, 0U, tgt);
            return;
          }
        }
      }
    }
    uint64_t w_leaf = ((eq_cnt << 2) + eq_cnt)
            + ((q_single_cnt << 2) + (q_single_cnt << 1))
            + ((q_eval_cnt << 3) - q_eval_cnt)
            + (q_hit_cnt << 1);
    uint64_t s_leaf = ((eq_cnt << 4) + (eq_cnt << 3))
            + (pfold_cnt << 3)
            + ((q_single_cnt << 5) + (q_single_cnt << 2))
            + ((q_eval_cnt << 5) + (q_eval_cnt << 2))
            + (q_hit_cnt << 3) + 20ULL;
    ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
    if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) != 0ULL) {
      for (int w = 0; w < 4; w++) {
        uint64_t al = alive.w[w];
        while (al) {
          int bit = pure_lsb64(al); al &= al - 1ULL;
          uint32_t s = (uint32_t)((w << 6) | bit);
          uint64_t z = z_cur;
          for (int j = 0; j < ny; j++) {
            uint32_t ym = (uint32_t)Y_mat[j];
            int ybit = (int)(((ym >> 8) & 1U) ^ g_par8[(ym & 255U) & s]);
            if (ybit) z ^= hg->Zy[j];
          }
          ops_add(OPCAT_LEAF, 24ULL + ((uint64_t)ny << 4), 0ULL);
          check_live_witness(z, tgt);
          if (tgt->found || g_ops_limit_hit) return;
        }
      }
    }
    return;
  }
  if (n_out == 1) {
    Vec256 alive0 = init_alive, alive1 = init_alive;
    Vec256 *q_cache0 = q_cache;
    Vec256 *q_cache1 = q_cache + MAX_QUADS;
    QMask128 q_done = qm_zero();
    uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL;
    for (int ri = 0; ri < hg->n_rem; ri++) {
      uint64_t any0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
      uint64_t any1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
      if ((any0 | any1) == 0ULL) break;
      eq_cnt++;
      int e = (int)hg->rem_eq[ri];
      uint32_t pm = hg->rem_peel_mask[e] & c_cur;
      uint64_t sm = hg->rem_peel_smask[e] & s_active;
      uint32_t ly = hg->lm_y[e];
      int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
      while (pm) {
        int a = pure_lsb32(pm); pm &= pm - 1U;
        ly ^= hg->peel_q2_y[a];
        pfold_cnt++;
      }
      while (sm) {
        int s = pure_lsb64(sm); sm &= sm - 1ULL;
        ly ^= hg->span_q2_y[s];
        pfold_cnt++;
      }
      uint32_t vy = ylut6_eval(ylut, ly, n_chunks);
      int cr0 = lc0 ^ (int)((vy >> 12) & 1U);
      int cr1 = cr0 ^ (int)((vy >> 8) & 1U);
      uint64_t mr0 = -(uint64_t)cr0, mr1 = -(uint64_t)cr1;
      const Vec256 *pl = &g_lin8[vy & 255U];
      Vec256 acc0 = {{ pl->w[0] ^ mr0, pl->w[1] ^ mr0, pl->w[2] ^ mr0, pl->w[3] ^ mr0 }};
      Vec256 acc1 = {{ pl->w[0] ^ mr1, pl->w[1] ^ mr1, pl->w[2] ^ mr1, pl->w[3] ^ mr1 }};
      QMask128 qm = hg->eq_qmask[e];
      if (qm_is_single(qm)) {
        q_single_cnt++;
        int qi = qm_lsb(qm);
        uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
        uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
        int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
        int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
        uint64_t m1_0 = -(uint64_t)c1_0, m1_1 = -(uint64_t)(c1_0 ^ (int)((v1 >> 8) & 1U));
        uint64_t m2_0 = -(uint64_t)c2_0, m2_1 = -(uint64_t)(c2_0 ^ (int)((v2 >> 8) & 1U));
        const Vec256 *p1 = &g_lin8[v1 & 255U];
        const Vec256 *p2 = &g_lin8[v2 & 255U];
        acc0.w[0] ^= (p1->w[0] ^ m1_0) & (p2->w[0] ^ m2_0);
        acc0.w[1] ^= (p1->w[1] ^ m1_0) & (p2->w[1] ^ m2_0);
        acc0.w[2] ^= (p1->w[2] ^ m1_0) & (p2->w[2] ^ m2_0);
        acc0.w[3] ^= (p1->w[3] ^ m1_0) & (p2->w[3] ^ m2_0);
        acc1.w[0] ^= (p1->w[0] ^ m1_1) & (p2->w[0] ^ m2_1);
        acc1.w[1] ^= (p1->w[1] ^ m1_1) & (p2->w[1] ^ m2_1);
        acc1.w[2] ^= (p1->w[2] ^ m1_1) & (p2->w[2] ^ m2_1);
        acc1.w[3] ^= (p1->w[3] ^ m1_1) & (p2->w[3] ^ m2_1);
      } else {
        while (!qm_is_zero(qm)) {
          int qi = qm_pop_lsb(&qm);
          if (!qm_get(q_done, qi)) {
            q_eval_cnt++;
            uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
            uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
            int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
            int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
            uint64_t m1_0 = -(uint64_t)c1_0, m1_1 = -(uint64_t)(c1_0 ^ (int)((v1 >> 8) & 1U));
            uint64_t m2_0 = -(uint64_t)c2_0, m2_1 = -(uint64_t)(c2_0 ^ (int)((v2 >> 8) & 1U));
            const Vec256 *p1 = &g_lin8[v1 & 255U];
            const Vec256 *p2 = &g_lin8[v2 & 255U];
            q_cache0[qi].w[0] = (p1->w[0] ^ m1_0) & (p2->w[0] ^ m2_0);
            q_cache0[qi].w[1] = (p1->w[1] ^ m1_0) & (p2->w[1] ^ m2_0);
            q_cache0[qi].w[2] = (p1->w[2] ^ m1_0) & (p2->w[2] ^ m2_0);
            q_cache0[qi].w[3] = (p1->w[3] ^ m1_0) & (p2->w[3] ^ m2_0);
            q_cache1[qi].w[0] = (p1->w[0] ^ m1_1) & (p2->w[0] ^ m2_1);
            q_cache1[qi].w[1] = (p1->w[1] ^ m1_1) & (p2->w[1] ^ m2_1);
            q_cache1[qi].w[2] = (p1->w[2] ^ m1_1) & (p2->w[2] ^ m2_1);
            q_cache1[qi].w[3] = (p1->w[3] ^ m1_1) & (p2->w[3] ^ m2_1);
            qm_set(&q_done, qi);
          } else {
            q_hit_cnt++;
          }
          acc0.w[0] ^= q_cache0[qi].w[0]; acc0.w[1] ^= q_cache0[qi].w[1];
          acc0.w[2] ^= q_cache0[qi].w[2]; acc0.w[3] ^= q_cache0[qi].w[3];
          acc1.w[0] ^= q_cache1[qi].w[0]; acc1.w[1] ^= q_cache1[qi].w[1];
          acc1.w[2] ^= q_cache1[qi].w[2]; acc1.w[3] ^= q_cache1[qi].w[3];
        }
      }
      alive0.w[0] &= ~acc0.w[0]; alive0.w[1] &= ~acc0.w[1];
      alive0.w[2] &= ~acc0.w[2]; alive0.w[3] &= ~acc0.w[3];
      alive1.w[0] &= ~acc1.w[0]; alive1.w[1] &= ~acc1.w[1];
      alive1.w[2] &= ~acc1.w[2]; alive1.w[3] &= ~acc1.w[3];
      if (ri >= 6 && ri + 1 < hg->n_rem) {
        uint64_t u0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
        uint64_t u1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
        uint64_t ut = u0 | u1;
        if (ut == 0ULL) break;
        if ((u0 == 0ULL || u1 == 0ULL) && (ut & (ut - 1ULL)) == 0ULL) {
          const Vec256 *av = u0 ? &alive0 : &alive1;
          int nzw = (av->w[0] != 0ULL) + (av->w[1] != 0ULL) + (av->w[2] != 0ULL) + (av->w[3] != 0ULL);
          if (nzw == 1) {
            uint64_t wl = ((eq_cnt << 3) + eq_cnt) + ((q_single_cnt << 3) + (q_single_cnt << 1)) + ((q_eval_cnt << 3) + (q_eval_cnt << 2)) + (q_hit_cnt << 2);
            uint64_t sl = ((eq_cnt << 4) + (eq_cnt << 3) + (eq_cnt << 2)) + (pfold_cnt << 3) + ((q_single_cnt << 5) + (q_single_cnt << 3) + (q_single_cnt << 2)) + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2)) + ((q_hit_cnt << 3) + (q_hit_cnt << 2)) + 32ULL;
            ops_add(OPCAT_LEAF, sl + wl, wl);
            int widx = av->w[0] ? 0 : (av->w[1] ? 1 : (av->w[2] ? 2 : 3));
            uint32_t s8 = (uint32_t)((widx << 6) | pure_lsb64(ut));
            eval_leaf_1pt_ylut(hg, ylut, n_chunks, Y_mat, ny, 12, ri + 1, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, u0 ? 0U : 1U, tgt);
            return;
          }
        }
      }
    }
    uint64_t w_leaf = ((eq_cnt << 3) + eq_cnt)
            + ((q_single_cnt << 3) + (q_single_cnt << 1))
            + ((q_eval_cnt << 3) + (q_eval_cnt << 2))
            + (q_hit_cnt << 2);
    uint64_t s_leaf = ((eq_cnt << 4) + (eq_cnt << 3) + (eq_cnt << 2))
            + (pfold_cnt << 3)
            + ((q_single_cnt << 5) + (q_single_cnt << 3) + (q_single_cnt << 2))
            + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2))
            + ((q_hit_cnt << 3) + (q_hit_cnt << 2)) + 24ULL;
    ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
    for (int outer = 0; outer < 2; outer++) {
      const Vec256 *alv = outer ? &alive1 : &alive0;
      if ((alv->w[0] | alv->w[1] | alv->w[2] | alv->w[3]) != 0ULL) {
        for (int w = 0; w < 4; w++) {
          uint64_t al = alv->w[w];
          while (al) {
            int bit = pure_lsb64(al); al &= al - 1ULL;
            uint32_t s = (uint32_t)((w << 6) | bit);
            uint64_t z = z_cur;
            for (int j = 0; j < ny; j++) {
              uint32_t ym = (uint32_t)Y_mat[j];
              int ybit = (int)(((ym >> 12) & 1U) ^ g_par8[(ym & 255U) & s] ^ (outer ? ((ym >> 8) & 1U) : 0U));
              if (ybit) z ^= hg->Zy[j];
            }
            ops_add(OPCAT_LEAF, 32ULL + ((uint64_t)ny << 4), 0ULL);
            check_live_witness(z, tgt);
            if (tgt->found || g_ops_limit_hit) return;
          }
        }
      }
    }
    return;
  }
  if (n_out == 2) {
    Vec256 alive0 = init_alive, alive1 = init_alive, alive2 = init_alive, alive3 = init_alive;
    uint8_t q_c1[MAX_QUADS], q_c2[MAX_QUADS], q_om1[MAX_QUADS], q_om2[MAX_QUADS];
    QMask128 q_done = qm_zero();
    uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL;
    for (int ri = 0; ri < hg->n_rem; ri++) {
      uint64_t any0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
      uint64_t any1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
      uint64_t any2 = alive2.w[0] | alive2.w[1] | alive2.w[2] | alive2.w[3];
      uint64_t any3 = alive3.w[0] | alive3.w[1] | alive3.w[2] | alive3.w[3];
      if ((any0 | any1 | any2 | any3) == 0ULL) break;
      eq_cnt++;
      int e = (int)hg->rem_eq[ri];
      uint32_t pm = hg->rem_peel_mask[e] & c_cur;
      uint64_t sm = hg->rem_peel_smask[e] & s_active;
      uint32_t ly = hg->lm_y[e];
      int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
      while (pm) {
        int a = pure_lsb32(pm); pm &= pm - 1U;
        ly ^= hg->peel_q2_y[a];
        pfold_cnt++;
      }
      while (sm) {
        int s = pure_lsb64(sm); sm &= sm - 1ULL;
        ly ^= hg->span_q2_y[s];
        pfold_cnt++;
      }
      uint32_t vy = ylut6_eval(ylut, ly, n_chunks);
      int b8 = (int)((vy >> 8) & 1U), b9 = (int)((vy >> 9) & 1U);
      int cr0 = lc0 ^ (int)((vy >> 12) & 1U);
      uint64_t mr0 = -(uint64_t)cr0, mr1 = -(uint64_t)(cr0 ^ b8);
      uint64_t mr2 = -(uint64_t)(cr0 ^ b9), mr3 = -(uint64_t)(cr0 ^ b8 ^ b9);
      const Vec256 *pl = &g_lin8[vy & 255U];
      Vec256 acc0 = {{ pl->w[0] ^ mr0, pl->w[1] ^ mr0, pl->w[2] ^ mr0, pl->w[3] ^ mr0 }};
      Vec256 acc1 = {{ pl->w[0] ^ mr1, pl->w[1] ^ mr1, pl->w[2] ^ mr1, pl->w[3] ^ mr1 }};
      Vec256 acc2 = {{ pl->w[0] ^ mr2, pl->w[1] ^ mr2, pl->w[2] ^ mr2, pl->w[3] ^ mr2 }};
      Vec256 acc3 = {{ pl->w[0] ^ mr3, pl->w[1] ^ mr3, pl->w[2] ^ mr3, pl->w[3] ^ mr3 }};
      QMask128 qm = hg->eq_qmask[e];
      if (qm_is_single(qm)) {
        q_single_cnt++;
        int qi = qm_lsb(qm);
        uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
        uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
        int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
        int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
        int u1_8 = (int)((v1 >> 8) & 1U), u1_9 = (int)((v1 >> 9) & 1U);
        int u2_8 = (int)((v2 >> 8) & 1U), u2_9 = (int)((v2 >> 9) & 1U);
        const Vec256 *p1 = &g_lin8[v1 & 255U];
        const Vec256 *p2 = &g_lin8[v2 & 255U];
        Vec256 Q[4];
        for (int w = 0; w < 4; w++) {
          uint64_t a = p1->w[w], b = p2->w[w];
          uint64_t q0 = a & b;
          Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b);
        }
        v256_xor(&acc0, &Q[(c1_0 << 1) | c2_0]);
        v256_xor(&acc1, &Q[((c1_0 ^ u1_8) << 1) | (c2_0 ^ u2_8)]);
        v256_xor(&acc2, &Q[((c1_0 ^ u1_9) << 1) | (c2_0 ^ u2_9)]);
        v256_xor(&acc3, &Q[((c1_0 ^ u1_8 ^ u1_9) << 1) | (c2_0 ^ u2_8 ^ u2_9)]);
      } else {
        while (!qm_is_zero(qm)) {
          int qi = qm_pop_lsb(&qm);
          Vec256 *Q = &q_cache[qi << 2];
          if (!qm_get(q_done, qi)) {
            q_eval_cnt++;
            uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
            uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
            q_c1[qi]  = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
            q_c2[qi]  = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
            q_om1[qi] = (uint8_t)((v1 >> 8) & 3U);
            q_om2[qi] = (uint8_t)((v2 >> 8) & 3U);
            const Vec256 *p1 = &g_lin8[v1 & 255U];
            const Vec256 *p2 = &g_lin8[v2 & 255U];
            for (int w = 0; w < 4; w++) {
              uint64_t a = p1->w[w], b = p2->w[w];
              uint64_t q0 = a & b;
              Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b);
            }
            qm_set(&q_done, qi);
          } else {
            q_hit_cnt++;
          }
          int c1_0 = (int)q_c1[qi], c2_0 = (int)q_c2[qi];
          int u1_8 = (int)(q_om1[qi] & 1U), u1_9 = (int)(q_om1[qi] >> 1);
          int u2_8 = (int)(q_om2[qi] & 1U), u2_9 = (int)(q_om2[qi] >> 1);
          v256_xor(&acc0, &Q[(c1_0 << 1) | c2_0]);
          v256_xor(&acc1, &Q[((c1_0 ^ u1_8) << 1) | (c2_0 ^ u2_8)]);
          v256_xor(&acc2, &Q[((c1_0 ^ u1_9) << 1) | (c2_0 ^ u2_9)]);
          v256_xor(&acc3, &Q[((c1_0 ^ u1_8 ^ u1_9) << 1) | (c2_0 ^ u2_8 ^ u2_9)]);
        }
      }
      for (int w = 0; w < 4; w++) {
        alive0.w[w] &= ~acc0.w[w];
        alive1.w[w] &= ~acc1.w[w];
        alive2.w[w] &= ~acc2.w[w];
        alive3.w[w] &= ~acc3.w[w];
      }
      if (ri >= 7 && ri + 1 < hg->n_rem) {
        uint64_t u0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
        uint64_t u1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
        uint64_t u2 = alive2.w[0] | alive2.w[1] | alive2.w[2] | alive2.w[3];
        uint64_t u3 = alive3.w[0] | alive3.w[1] | alive3.w[2] | alive3.w[3];
        uint64_t ut = u0 | u1 | u2 | u3;
        if (ut == 0ULL) break;
        int nzo = (u0 != 0ULL) + (u1 != 0ULL) + (u2 != 0ULL) + (u3 != 0ULL);
        if (nzo == 1 && (ut & (ut - 1ULL)) == 0ULL) {
          uint32_t out_k = u0 ? 0U : (u1 ? 1U : (u2 ? 2U : 3U));
          const Vec256 *av = (out_k == 0U) ? &alive0 : ((out_k == 1U) ? &alive1 : ((out_k == 2U) ? &alive2 : &alive3));
          int nzw = (av->w[0] != 0ULL) + (av->w[1] != 0ULL) + (av->w[2] != 0ULL) + (av->w[3] != 0ULL);
          if (nzw == 1) {
            uint64_t wl = ((eq_cnt << 4) + eq_cnt) + ((q_single_cnt << 3) + (q_single_cnt << 2) + (q_single_cnt << 1)) + ((q_eval_cnt << 4) + (q_eval_cnt << 2)) + (q_hit_cnt << 3);
            uint64_t sl = ((eq_cnt << 5) + (eq_cnt << 3)) + (pfold_cnt << 3) + ((q_single_cnt << 5) + (q_single_cnt << 3) + (q_single_cnt << 2)) + ((q_eval_cnt << 5) + (q_eval_cnt << 4)) + ((q_hit_cnt << 4) + (q_hit_cnt << 2)) + 40ULL;
            ops_add(OPCAT_LEAF, sl + wl, wl);
            int widx = av->w[0] ? 0 : (av->w[1] ? 1 : (av->w[2] ? 2 : 3));
            uint32_t s8 = (uint32_t)((widx << 6) | pure_lsb64(ut));
            eval_leaf_1pt_ylut(hg, ylut, n_chunks, Y_mat, ny, 12, ri + 1, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, out_k, tgt);
            return;
          }
        }
      }
    }
    uint64_t w_leaf = ((eq_cnt << 4) + eq_cnt)
            + ((q_single_cnt << 3) + (q_single_cnt << 2) + (q_single_cnt << 1))
            + ((q_eval_cnt << 4) + (q_eval_cnt << 2))
            + (q_hit_cnt << 3);
    uint64_t s_leaf = ((eq_cnt << 5) + (eq_cnt << 3))
            + (pfold_cnt << 3)
            + ((q_single_cnt << 5) + (q_single_cnt << 3) + (q_single_cnt << 2))
            + ((q_eval_cnt << 5) + (q_eval_cnt << 4))
            + ((q_hit_cnt << 4) + (q_hit_cnt << 2)) + 32ULL;
    ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
    const Vec256 *alvs[4] = { &alive0, &alive1, &alive2, &alive3 };
    for (int outer = 0; outer < 4; outer++) {
      const Vec256 *alv = alvs[outer];
      if ((alv->w[0] | alv->w[1] | alv->w[2] | alv->w[3]) != 0ULL) {
        for (int w = 0; w < 4; w++) {
          uint64_t al = alv->w[w];
          while (al) {
            int bit = pure_lsb64(al); al &= al - 1ULL;
            uint32_t s = (uint32_t)((w << 6) | bit);
            uint64_t z = z_cur;
            for (int j = 0; j < ny; j++) {
              uint32_t ym = (uint32_t)Y_mat[j];
              int ybit = (int)(((ym >> 12) & 1U) ^ g_par8[(ym & 255U) & s]
                  ^ ((outer & 1) ? ((ym >> 8) & 1U) : 0U)
                  ^ ((outer & 2) ? ((ym >> 9) & 1U) : 0U));
              if (ybit) z ^= hg->Zy[j];
            }
            ops_add(OPCAT_LEAF, 36ULL + ((uint64_t)ny << 4), 0ULL);
            check_live_witness(z, tgt);
            if (tgt->found || g_ops_limit_hit) return;
          }
        }
      }
    }
    return;
  }
  if (n_out == 3) {
    Vec256 alive0 = init_alive, alive1 = init_alive, alive2 = init_alive, alive3 = init_alive;
    Vec256 alive4 = init_alive, alive5 = init_alive, alive6 = init_alive, alive7 = init_alive;
    uint8_t q_c1[MAX_QUADS], q_c2[MAX_QUADS], q_om1[MAX_QUADS], q_om2[MAX_QUADS];
    QMask128 q_done = qm_zero();
    uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL, half_saved = 0ULL, pop_chk3 = 0ULL;
    for (int ri = 0; ri < hg->n_rem; ri++) {
      uint64_t u0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
      uint64_t u1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
      uint64_t u2 = alive2.w[0] | alive2.w[1] | alive2.w[2] | alive2.w[3];
      uint64_t u3 = alive3.w[0] | alive3.w[1] | alive3.w[2] | alive3.w[3];
      uint64_t u4 = alive4.w[0] | alive4.w[1] | alive4.w[2] | alive4.w[3];
      uint64_t u5 = alive5.w[0] | alive5.w[1] | alive5.w[2] | alive5.w[3];
      uint64_t u6 = alive6.w[0] | alive6.w[1] | alive6.w[2] | alive6.w[3];
      uint64_t u7 = alive7.w[0] | alive7.w[1] | alive7.w[2] | alive7.w[3];
      uint64_t any_lo = u0 | u1 | u2 | u3;
      uint64_t any_hi = u4 | u5 | u6 | u7;
      uint64_t any = any_lo | any_hi;
      if (any == 0ULL) break;
      if (ri >= 6 && ri + 2 < hg->n_rem) {
        int nzo = (u0 != 0ULL) + (u1 != 0ULL) + (u2 != 0ULL) + (u3 != 0ULL)
            + (u4 != 0ULL) + (u5 != 0ULL) + (u6 != 0ULL) + (u7 != 0ULL);
        if (nzo <= 4) {
          const Vec256 *alvs8[8] = { &alive0, &alive1, &alive2, &alive3, &alive4, &alive5, &alive6, &alive7 };
          uint64_t us8[8] = { u0, u1, u2, u3, u4, u5, u6, u7 };
          int tot_sv = 0;
          for (int ok = 0; ok < 8 && tot_sv <= 4; ok++) {
            if (!us8[ok]) continue;
            pop_chk3++;
            tot_sv += pure_popcnt64(alvs8[ok]->w[0]) + pure_popcnt64(alvs8[ok]->w[1])
                    + pure_popcnt64(alvs8[ok]->w[2]) + pure_popcnt64(alvs8[ok]->w[3]);
          }
          if (tot_sv <= 4) {
            uint64_t wl = ((eq_cnt << 4) + (eq_cnt << 3) + eq_cnt) + ((q_single_cnt << 4) + (q_single_cnt << 3)) + ((q_eval_cnt << 4) + (q_eval_cnt << 3) + (q_eval_cnt << 2)) + (q_hit_cnt << 4);
            uint64_t sl = ((eq_cnt << 5) + (eq_cnt << 4)) + (pfold_cnt << 3) + ((q_single_cnt << 5) + (q_single_cnt << 4) + (q_single_cnt << 3)) + (q_eval_cnt << 6) + ((q_hit_cnt << 4) + (q_hit_cnt << 3) + (q_hit_cnt << 2)) + (pop_chk3 << 4) + 64ULL;
            if (wl > (half_saved << 2)) wl -= (half_saved << 2);
            if (sl > (half_saved << 3)) sl -= (half_saved << 3);
            ops_add(OPCAT_LEAF, sl + wl, wl);
            for (uint32_t ok = 0; ok < 8 && !tgt->found && !g_ops_limit_hit; ok++) {
              if (!us8[ok]) continue;
              for (int w = 0; w < 4 && !tgt->found && !g_ops_limit_hit; w++) {
                uint64_t al = alvs8[ok]->w[w];
                while (al && !tgt->found && !g_ops_limit_hit) {
                  int bit = pure_lsb64(al); al &= al - 1ULL;
                  uint32_t s8 = (uint32_t)((w << 6) | bit);
                  eval_leaf_1pt_ylut(hg, ylut, n_chunks, Y_mat, ny, 12, ri, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, ok, tgt);
                }
              }
            }
            return;
          }
        }
      }
      eq_cnt++;
      int e = (int)hg->rem_eq[ri];
      uint32_t pm = hg->rem_peel_mask[e] & c_cur;
      uint64_t sm = hg->rem_peel_smask[e] & s_active;
      uint32_t ly = hg->lm_y[e];
      int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
      while (pm) {
        int a = pure_lsb32(pm); pm &= pm - 1U;
        ly ^= hg->peel_q2_y[a];
        pfold_cnt++;
      }
      while (sm) {
        int s = pure_lsb64(sm); sm &= sm - 1ULL;
        ly ^= hg->span_q2_y[s];
        pfold_cnt++;
      }
      uint32_t vy = ylut6_eval(ylut, ly, n_chunks);
      int b8 = (int)((vy >> 8) & 1U), b9 = (int)((vy >> 9) & 1U), b10 = (int)((vy >> 10) & 1U);
      int cr0 = lc0 ^ (int)((vy >> 12) & 1U), cr4 = cr0 ^ b10;
      uint64_t mr0 = -(uint64_t)cr0, mr1 = -(uint64_t)(cr0 ^ b8);
      uint64_t mr2 = -(uint64_t)(cr0 ^ b9), mr3 = -(uint64_t)(cr0 ^ b8 ^ b9);
      uint64_t mr4 = -(uint64_t)cr4, mr5 = -(uint64_t)(cr4 ^ b8);
      uint64_t mr6 = -(uint64_t)(cr4 ^ b9), mr7 = -(uint64_t)(cr4 ^ b8 ^ b9);
      const Vec256 *pl = &g_lin8[vy & 255U];
      Vec256 acc0 = {{ pl->w[0] ^ mr0, pl->w[1] ^ mr0, pl->w[2] ^ mr0, pl->w[3] ^ mr0 }};
      Vec256 acc1 = {{ pl->w[0] ^ mr1, pl->w[1] ^ mr1, pl->w[2] ^ mr1, pl->w[3] ^ mr1 }};
      Vec256 acc2 = {{ pl->w[0] ^ mr2, pl->w[1] ^ mr2, pl->w[2] ^ mr2, pl->w[3] ^ mr2 }};
      Vec256 acc3 = {{ pl->w[0] ^ mr3, pl->w[1] ^ mr3, pl->w[2] ^ mr3, pl->w[3] ^ mr3 }};
      Vec256 acc4 = {{ pl->w[0] ^ mr4, pl->w[1] ^ mr4, pl->w[2] ^ mr4, pl->w[3] ^ mr4 }};
      Vec256 acc5 = {{ pl->w[0] ^ mr5, pl->w[1] ^ mr5, pl->w[2] ^ mr5, pl->w[3] ^ mr5 }};
      Vec256 acc6 = {{ pl->w[0] ^ mr6, pl->w[1] ^ mr6, pl->w[2] ^ mr6, pl->w[3] ^ mr6 }};
      Vec256 acc7 = {{ pl->w[0] ^ mr7, pl->w[1] ^ mr7, pl->w[2] ^ mr7, pl->w[3] ^ mr7 }};
      QMask128 qm = hg->eq_qmask[e];
      if (qm_is_single(qm)) {
        q_single_cnt++;
        int qi = qm_lsb(qm);
        uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
        uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
        int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
        int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
        int u1_8 = (int)((v1 >> 8) & 1U), u1_9 = (int)((v1 >> 9) & 1U), u1_10 = (int)((v1 >> 10) & 1U);
        int u2_8 = (int)((v2 >> 8) & 1U), u2_9 = (int)((v2 >> 9) & 1U), u2_10 = (int)((v2 >> 10) & 1U);
        int c1_4 = c1_0 ^ u1_10, c2_4 = c2_0 ^ u2_10;
        const Vec256 *p1 = &g_lin8[v1 & 255U];
        const Vec256 *p2 = &g_lin8[v2 & 255U];
        Vec256 Q[4];
        for (int w = 0; w < 4; w++) {
          uint64_t a = p1->w[w], b = p2->w[w];
          uint64_t q0 = a & b;
          Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b);
        }
        if (any_lo) {
          v256_xor(&acc0, &Q[(c1_0 << 1) | c2_0]);
          v256_xor(&acc1, &Q[((c1_0 ^ u1_8) << 1) | (c2_0 ^ u2_8)]);
          v256_xor(&acc2, &Q[((c1_0 ^ u1_9) << 1) | (c2_0 ^ u2_9)]);
          v256_xor(&acc3, &Q[((c1_0 ^ u1_8 ^ u1_9) << 1) | (c2_0 ^ u2_8 ^ u2_9)]);
        } else half_saved++;
        if (any_hi) {
          v256_xor(&acc4, &Q[(c1_4 << 1) | c2_4]);
          v256_xor(&acc5, &Q[((c1_4 ^ u1_8) << 1) | (c2_4 ^ u2_8)]);
          v256_xor(&acc6, &Q[((c1_4 ^ u1_9) << 1) | (c2_4 ^ u2_9)]);
          v256_xor(&acc7, &Q[((c1_4 ^ u1_8 ^ u1_9) << 1) | (c2_4 ^ u2_8 ^ u2_9)]);
        } else half_saved++;
      } else {
        while (!qm_is_zero(qm)) {
          int qi = qm_pop_lsb(&qm);
          Vec256 *Q = &q_cache[qi << 2];
          if (!qm_get(q_done, qi)) {
            q_eval_cnt++;
            uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
            uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
            q_c1[qi]  = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
            q_c2[qi]  = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
            q_om1[qi] = (uint8_t)((v1 >> 8) & 7U);
            q_om2[qi] = (uint8_t)((v2 >> 8) & 7U);
            const Vec256 *p1 = &g_lin8[v1 & 255U];
            const Vec256 *p2 = &g_lin8[v2 & 255U];
            for (int w = 0; w < 4; w++) {
              uint64_t a = p1->w[w], b = p2->w[w];
              uint64_t q0 = a & b;
              Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b);
            }
            qm_set(&q_done, qi);
          } else {
            q_hit_cnt++;
          }
          int c1_0 = (int)q_c1[qi], c2_0 = (int)q_c2[qi];
          int u1_8 = (int)(q_om1[qi] & 1U), u1_9 = (int)((q_om1[qi] >> 1) & 1U), u1_10 = (int)(q_om1[qi] >> 2);
          int u2_8 = (int)(q_om2[qi] & 1U), u2_9 = (int)((q_om2[qi] >> 1) & 1U), u2_10 = (int)(q_om2[qi] >> 2);
          int c1_4 = c1_0 ^ u1_10, c2_4 = c2_0 ^ u2_10;
          if (any_lo) {
            v256_xor(&acc0, &Q[(c1_0 << 1) | c2_0]);
            v256_xor(&acc1, &Q[((c1_0 ^ u1_8) << 1) | (c2_0 ^ u2_8)]);
            v256_xor(&acc2, &Q[((c1_0 ^ u1_9) << 1) | (c2_0 ^ u2_9)]);
            v256_xor(&acc3, &Q[((c1_0 ^ u1_8 ^ u1_9) << 1) | (c2_0 ^ u2_8 ^ u2_9)]);
          } else half_saved++;
          if (any_hi) {
            v256_xor(&acc4, &Q[(c1_4 << 1) | c2_4]);
            v256_xor(&acc5, &Q[((c1_4 ^ u1_8) << 1) | (c2_4 ^ u2_8)]);
            v256_xor(&acc6, &Q[((c1_4 ^ u1_9) << 1) | (c2_4 ^ u2_9)]);
            v256_xor(&acc7, &Q[((c1_4 ^ u1_8 ^ u1_9) << 1) | (c2_4 ^ u2_8 ^ u2_9)]);
          } else half_saved++;
        }
      }
      for (int w = 0; w < 4; w++) {
        alive0.w[w] &= ~acc0.w[w]; alive1.w[w] &= ~acc1.w[w];
        alive2.w[w] &= ~acc2.w[w]; alive3.w[w] &= ~acc3.w[w];
        alive4.w[w] &= ~acc4.w[w]; alive5.w[w] &= ~acc5.w[w];
        alive6.w[w] &= ~acc6.w[w]; alive7.w[w] &= ~acc7.w[w];
      }
    }
    uint64_t w_leaf = ((eq_cnt << 4) + (eq_cnt << 3) + eq_cnt)
            + ((q_single_cnt << 4) + (q_single_cnt << 3))
            + ((q_eval_cnt << 4) + (q_eval_cnt << 3) + (q_eval_cnt << 2))
            + (q_hit_cnt << 4);
    uint64_t s_leaf = ((eq_cnt << 5) + (eq_cnt << 4))
            + (pfold_cnt << 3)
            + ((q_single_cnt << 5) + (q_single_cnt << 4) + (q_single_cnt << 3))
            + (q_eval_cnt << 6)
            + ((q_hit_cnt << 4) + (q_hit_cnt << 3) + (q_hit_cnt << 2)) + (pop_chk3 << 4) + 40ULL;
    if (w_leaf > (half_saved << 2)) w_leaf -= (half_saved << 2);
    if (s_leaf > (half_saved << 3)) s_leaf -= (half_saved << 3);
    ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
    const Vec256 *alvs[8] = { &alive0, &alive1, &alive2, &alive3, &alive4, &alive5, &alive6, &alive7 };
    for (int outer = 0; outer < 8; outer++) {
      const Vec256 *alv = alvs[outer];
      if ((alv->w[0] | alv->w[1] | alv->w[2] | alv->w[3]) != 0ULL) {
        for (int w = 0; w < 4; w++) {
          uint64_t al = alv->w[w];
          while (al) {
            int bit = pure_lsb64(al); al &= al - 1ULL;
            uint32_t s = (uint32_t)((w << 6) | bit);
            uint64_t z = z_cur;
            for (int j = 0; j < ny; j++) {
              uint32_t ym = (uint32_t)Y_mat[j];
              int ybit = (int)(((ym >> 12) & 1U) ^ g_par8[(ym & 255U) & s]
                  ^ ((outer & 1) ? ((ym >> 8) & 1U) : 0U)
                  ^ ((outer & 2) ? ((ym >> 9) & 1U) : 0U)
                  ^ ((outer & 4) ? ((ym >> 10) & 1U) : 0U));
              if (ybit) z ^= hg->Zy[j];
            }
            ops_add(OPCAT_LEAF, 40ULL + ((uint64_t)ny << 4), 0ULL);
            check_live_witness(z, tgt);
            if (tgt->found || g_ops_limit_hit) return;
          }
        }
      }
    }
    return;
  }
  (void)n_out;
  Vec256 alive_a[16], acc_a[16];
  for (int k = 0; k < 16; k++) alive_a[k] = init_alive;
  QMask128 q_done = qm_zero();
  uint8_t q_c1[MAX_QUADS], q_c2[MAX_QUADS], q_om1[MAX_QUADS], q_om2[MAX_QUADS];
  uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL, qtr_saved = 0ULL, pop_chk4 = 0ULL;
  for (int ri = 0; ri < hg->n_rem; ri++) {
    uint64_t uq[4] = {0ULL, 0ULL, 0ULL, 0ULL};
    uint32_t nz_mask = 0U;
    for (int q = 0; q < 4; q++) {
      int qb = q << 2;
      uint64_t a0 = alive_a[qb + 0].w[0] | alive_a[qb + 0].w[1] | alive_a[qb + 0].w[2] | alive_a[qb + 0].w[3];
      uint64_t a1 = alive_a[qb + 1].w[0] | alive_a[qb + 1].w[1] | alive_a[qb + 1].w[2] | alive_a[qb + 1].w[3];
      uint64_t a2 = alive_a[qb + 2].w[0] | alive_a[qb + 2].w[1] | alive_a[qb + 2].w[2] | alive_a[qb + 2].w[3];
      uint64_t a3 = alive_a[qb + 3].w[0] | alive_a[qb + 3].w[1] | alive_a[qb + 3].w[2] | alive_a[qb + 3].w[3];
      if (a0) nz_mask |= 1U << (qb + 0);
      if (a1) nz_mask |= 1U << (qb + 1);
      if (a2) nz_mask |= 1U << (qb + 2);
      if (a3) nz_mask |= 1U << (qb + 3);
      uq[q] = a0 | a1 | a2 | a3;
    }
    uint64_t any = uq[0] | uq[1] | uq[2] | uq[3];
    if (any == 0ULL) break;
    if (ri >= 7 && ri + 2 < hg->n_rem && pure_popcnt32(nz_mask) <= 10) {
      int tot_sv = 0;
      uint32_t tm = nz_mask;
      while (tm && tot_sv <= 8) {
        int ok = pure_lsb32(tm); tm &= tm - 1U;
        const Vec256 *av = &alive_a[ok];
        pop_chk4++;
        tot_sv += pure_popcnt64(av->w[0]) + pure_popcnt64(av->w[1])
                + pure_popcnt64(av->w[2]) + pure_popcnt64(av->w[3]);
      }
      if (tot_sv <= 8) {
        uint64_t wl = ((eq_cnt << 5) + (eq_cnt << 4) + eq_cnt) + ((q_single_cnt << 5) + (q_single_cnt << 3))
              + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2)) + (q_hit_cnt << 5);
        uint64_t sl = ((eq_cnt << 6) + (eq_cnt << 4) + (eq_cnt << 3)) + (pfold_cnt << 3)
              + ((q_single_cnt << 6) + (q_single_cnt << 4) + (q_single_cnt << 3))
              + ((q_eval_cnt << 6) + (q_eval_cnt << 5))
              + ((q_hit_cnt << 5) + (q_hit_cnt << 4) + (q_hit_cnt << 3)) + (pop_chk4 << 4) + 80ULL;
        if (wl > (qtr_saved << 2)) wl -= (qtr_saved << 2);
        if (sl > (qtr_saved << 3)) sl -= (qtr_saved << 3);
        ops_add(OPCAT_LEAF, sl + wl, wl);
        tm = nz_mask;
        while (tm && !tgt->found && !g_ops_limit_hit) {
          uint32_t out_k = (uint32_t)pure_lsb32(tm); tm &= tm - 1U;
          const Vec256 *av = &alive_a[out_k];
          for (int w = 0; w < 4 && !tgt->found && !g_ops_limit_hit; w++) {
            uint64_t al = av->w[w];
            while (al && !tgt->found && !g_ops_limit_hit) {
              int bit = pure_lsb64(al); al &= al - 1ULL;
              uint32_t s8 = (uint32_t)((w << 6) | bit);
              eval_leaf_1pt_ylut(hg, ylut, n_chunks, Y_mat, ny, 12, ri, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, out_k, tgt);
            }
          }
        }
        return;
      }
    }
    eq_cnt++;
    int e = (int)hg->rem_eq[ri];
    uint32_t pm = hg->rem_peel_mask[e] & c_cur;
    uint64_t sm = hg->rem_peel_smask[e] & s_active;
    uint32_t ly = hg->lm_y[e];
    int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
    while (pm) {
      int a = pure_lsb32(pm); pm &= pm - 1U;
      ly ^= hg->peel_q2_y[a];
      pfold_cnt++;
    }
    while (sm) {
      int s = pure_lsb64(sm); sm &= sm - 1ULL;
      ly ^= hg->span_q2_y[s];
      pfold_cnt++;
    }
    uint32_t vy = ylut6_eval(ylut, ly, n_chunks);
    int b8 = (int)((vy >> 8) & 1U), b9 = (int)((vy >> 9) & 1U), b10 = (int)((vy >> 10) & 1U), b11 = (int)((vy >> 11) & 1U);
    int cr_q[4];
    cr_q[0] = lc0 ^ (int)((vy >> 12) & 1U);
    cr_q[1] = cr_q[0] ^ b10;
    cr_q[2] = cr_q[0] ^ b11;
    cr_q[3] = cr_q[1] ^ b11;
    const Vec256 *pl = &g_lin8[vy & 255U];
    for (int q = 0; q < 4; q++) {
      if (!uq[q]) { qtr_saved++; continue; }
      int qb = q << 2, cq = cr_q[q];
      uint64_t m0 = -(uint64_t)cq, m1 = -(uint64_t)(cq ^ b8), m2 = -(uint64_t)(cq ^ b9), m3 = -(uint64_t)(cq ^ b8 ^ b9);
      for (int w = 0; w < 4; w++) {
        uint64_t pw = pl->w[w];
        acc_a[qb + 0].w[w] = pw ^ m0; acc_a[qb + 1].w[w] = pw ^ m1;
        acc_a[qb + 2].w[w] = pw ^ m2; acc_a[qb + 3].w[w] = pw ^ m3;
      }
    }
    QMask128 qm = hg->eq_qmask[e];
    if (qm_is_single(qm)) {
      q_single_cnt++;
      int qi = qm_lsb(qm);
      uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
      uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
      int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
      int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
      int u1_8 = (int)((v1 >> 8) & 1U), u1_9 = (int)((v1 >> 9) & 1U), u1_10 = (int)((v1 >> 10) & 1U), u1_11 = (int)((v1 >> 11) & 1U);
      int u2_8 = (int)((v2 >> 8) & 1U), u2_9 = (int)((v2 >> 9) & 1U), u2_10 = (int)((v2 >> 10) & 1U), u2_11 = (int)((v2 >> 11) & 1U);
      const Vec256 *p1 = &g_lin8[v1 & 255U];
      const Vec256 *p2 = &g_lin8[v2 & 255U];
      Vec256 Q[4];
      for (int w = 0; w < 4; w++) {
        uint64_t a = p1->w[w], b = p2->w[w];
        uint64_t q0 = a & b;
        Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b);
      }
      int c1_q[4] = { c1_0, c1_0 ^ u1_10, c1_0 ^ u1_11, c1_0 ^ u1_10 ^ u1_11 };
      int c2_q[4] = { c2_0, c2_0 ^ u2_10, c2_0 ^ u2_11, c2_0 ^ u2_10 ^ u2_11 };
      for (int q = 0; q < 4; q++) {
        if (!uq[q]) { qtr_saved++; continue; }
        int qb = q << 2, s1 = c1_q[q], s2 = c2_q[q];
        v256_xor(&acc_a[qb + 0], &Q[(s1 << 1) | s2]);
        v256_xor(&acc_a[qb + 1], &Q[((s1 ^ u1_8) << 1) | (s2 ^ u2_8)]);
        v256_xor(&acc_a[qb + 2], &Q[((s1 ^ u1_9) << 1) | (s2 ^ u2_9)]);
        v256_xor(&acc_a[qb + 3], &Q[((s1 ^ u1_8 ^ u1_9) << 1) | (s2 ^ u2_8 ^ u2_9)]);
      }
    } else {
      while (!qm_is_zero(qm)) {
        int qi = qm_pop_lsb(&qm);
        Vec256 *Q = &q_cache[qi << 2];
        if (!qm_get(q_done, qi)) {
          q_eval_cnt++;
          uint32_t v1 = ylut6_eval(ylut, hg->q1_y[qi], n_chunks);
          uint32_t v2 = ylut6_eval(ylut, hg->q2_y[qi], n_chunks);
          q_c1[qi]  = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
          q_c2[qi]  = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
          q_om1[qi] = (uint8_t)((v1 >> 8) & 15U);
          q_om2[qi] = (uint8_t)((v2 >> 8) & 15U);
          const Vec256 *p1 = &g_lin8[v1 & 255U];
          const Vec256 *p2 = &g_lin8[v2 & 255U];
          for (int w = 0; w < 4; w++) {
            uint64_t a = p1->w[w], b = p2->w[w];
            uint64_t q0 = a & b;
            Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b);
          }
          qm_set(&q_done, qi);
        } else {
          q_hit_cnt++;
        }
        int c1_0 = (int)q_c1[qi], c2_0 = (int)q_c2[qi];
        int u1_8 = (int)(q_om1[qi] & 1U), u1_9 = (int)((q_om1[qi] >> 1) & 1U), u1_10 = (int)((q_om1[qi] >> 2) & 1U), u1_11 = (int)((q_om1[qi] >> 3) & 1U);
        int u2_8 = (int)(q_om2[qi] & 1U), u2_9 = (int)((q_om2[qi] >> 1) & 1U), u2_10 = (int)((q_om2[qi] >> 2) & 1U), u2_11 = (int)((q_om2[qi] >> 3) & 1U);
        int c1_q[4] = { c1_0, c1_0 ^ u1_10, c1_0 ^ u1_11, c1_0 ^ u1_10 ^ u1_11 };
        int c2_q[4] = { c2_0, c2_0 ^ u2_10, c2_0 ^ u2_11, c2_0 ^ u2_10 ^ u2_11 };
        for (int q = 0; q < 4; q++) {
          if (!uq[q]) { qtr_saved++; continue; }
          int qb = q << 2, s1 = c1_q[q], s2 = c2_q[q];
          v256_xor(&acc_a[qb + 0], &Q[(s1 << 1) | s2]);
          v256_xor(&acc_a[qb + 1], &Q[((s1 ^ u1_8) << 1) | (s2 ^ u2_8)]);
          v256_xor(&acc_a[qb + 2], &Q[((s1 ^ u1_9) << 1) | (s2 ^ u2_9)]);
          v256_xor(&acc_a[qb + 3], &Q[((s1 ^ u1_8 ^ u1_9) << 1) | (s2 ^ u2_8 ^ u2_9)]);
        }
      }
    }
    for (int q = 0; q < 4; q++) {
      if (!uq[q]) continue;
      int qb = q << 2;
      for (int w = 0; w < 4; w++) {
        alive_a[qb + 0].w[w] &= ~acc_a[qb + 0].w[w];
        alive_a[qb + 1].w[w] &= ~acc_a[qb + 1].w[w];
        alive_a[qb + 2].w[w] &= ~acc_a[qb + 2].w[w];
        alive_a[qb + 3].w[w] &= ~acc_a[qb + 3].w[w];
      }
    }
  }
  uint64_t w_leaf = ((eq_cnt << 5) + (eq_cnt << 4) + eq_cnt)
          + ((q_single_cnt << 5) + (q_single_cnt << 3))
          + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2))
          + (q_hit_cnt << 5);
  uint64_t s_leaf = ((eq_cnt << 6) + (eq_cnt << 4) + (eq_cnt << 3))
          + (pfold_cnt << 3)
          + ((q_single_cnt << 6) + (q_single_cnt << 4) + (q_single_cnt << 3))
          + ((q_eval_cnt << 6) + (q_eval_cnt << 5))
          + ((q_hit_cnt << 5) + (q_hit_cnt << 4) + (q_hit_cnt << 3)) + (pop_chk4 << 4) + 56ULL;
  if (w_leaf > (qtr_saved << 2)) w_leaf -= (qtr_saved << 2);
  if (s_leaf > (qtr_saved << 3)) s_leaf -= (qtr_saved << 3);
  ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
  for (int outer = 0; outer < 16; outer++) {
    if ((alive_a[outer].w[0] | alive_a[outer].w[1] | alive_a[outer].w[2] | alive_a[outer].w[3]) == 0ULL) continue;
    for (int w = 0; w < 4; w++) {
      uint64_t al = alive_a[outer].w[w];
      while (al) {
        int bit = pure_lsb64(al); al &= al - 1ULL;
        uint32_t s = (uint32_t)((w << 6) | bit);
        uint64_t z = z_cur;
        for (int j = 0; j < ny; j++) {
          uint32_t ym = (uint32_t)Y_mat[j];
          int ybit = (int)(((ym >> 12) & 1U) ^ g_par8[(ym & 255U) & s] ^ g_par8[((ym >> 8) & 15U) & (uint32_t)outer]);
          if (ybit) z ^= hg->Zy[j];
        }
        ops_add(OPCAT_LEAF, 32ULL + ((uint64_t)ny << 4), 0ULL);
        check_live_witness(z, tgt);
        if (tgt->found || g_ops_limit_hit) return;
      }
    }
  }
}
/* Iterative-Peeling DFS-Tree Augmented Half-Gap */
static void dfs_halfgap(int depth, uint32_t c_cur, uint64_t z_cur,
            uint64_t piv_row[32], uint32_t piv_has,
            uint32_t c_con_mask[64], uint8_t c_con_rhs[64], int n_ccon,
            DfsTarget *tgt) {
  const Phase2HalfGapWS *hg = &g_ws.p2;
  if (tgt->found || g_ops_limit_hit) return;
  int ny = hg->ny, m = hg->m;
  if (depth == m) {
    dfs_eval_leaf(c_cur, z_cur, piv_row, piv_has, c_con_mask, c_con_rhs, n_ccon, tgt);
    return;
  }
  uint32_t chosen_mask = (1U << (depth + 1)) - 1U;
  uint32_t future_mask = hg->c_mask ^ chosen_mask;
  uint32_t cm_mask = hg->c_mask;
  uint64_t y_mask = hg->y_mask;
  int head_k = (int)hg->depth_lin_head[depth + 1];
  for (int bit = 0; bit < 2; bit++) {
    g_stats.hg_dfs_nodes++;
    uint32_t c_next = c_cur | ((uint32_t)bit << depth);
    uint64_t z_next = bit ? (z_cur ^ hg->Zc[depth]) : z_cur;
    int bad = 0;
    uint64_t ccon_par = 0ULL;
    int ci;
    for (ci = 0; ci < n_ccon; ci++) {
      if ((c_con_mask[ci] & future_mask) == 0U) {
        ccon_par++;
        if ((uint8_t)fast_par24(c_con_mask[ci] & c_next) != c_con_rhs[ci]) { bad = 1; break; }
      }
    }
    if (bad) {
      ops_add(OPCAT_DFS, 16ULL + ((uint64_t)(ci + 1) << 3) + (ccon_par << 3), 0ULL);
      continue;
    }
    if (head_k < 0) {
      ops_add(OPCAT_DFS, 18ULL + ((uint64_t)n_ccon << 3) + (ccon_par << 3), 0ULL);
      dfs_halfgap(depth + 1, c_next, z_next, piv_row, piv_has,
            c_con_mask, c_con_rhs, n_ccon, tgt);
      if (tgt->found || g_ops_limit_hit) return;
      continue;
    }
    uint32_t ins_piv_mask = 0U;
    int n_ccon_cur = n_ccon;
    uint64_t peel_xors = 0ULL, elim_iters = 0ULL;
    for (int k = head_k; k >= 0 && !bad; k = (int)hg->rem_lin_next[k]) {
      uint64_t v = hg->rem_lin_base[k];
      uint32_t pm = hg->rem_lin_pmask[k] & c_next;
      while (pm) {
        int b = pure_lsb32(pm); pm &= pm - 1U;
        v ^= hg->aug_q2[b];
        peel_xors++;
      }
      uint64_t sm = hg->rem_lin_smask[k];
      while (sm) {
        int s = pure_lsb64(sm); sm &= sm - 1ULL;
        int sqi = (int)hg->span_qi[s];
        if ((int)hg->q1_0[sqi] ^ fast_par24(hg->q1_c[sqi] & c_next)) v ^= hg->span_aug_q2[s];
        peel_xors += 2ULL;
      }
      while (1) {
        uint32_t lhs = (uint32_t)(v & y_mask);
        if (!lhs) {
          uint32_t cm = (uint32_t)((v >> ny) & cm_mask);
          uint8_t rc = (uint8_t)((v >> (ny + m)) & 1ULL);
          if ((cm & future_mask) == 0U) {
            ccon_par++;
            if ((uint8_t)fast_par24(cm & c_next) != rc) bad = 1;
          } else if (n_ccon_cur < 64) {
            c_con_mask[n_ccon_cur] = cm; c_con_rhs[n_ccon_cur] = rc; n_ccon_cur++;
          }
          break;
        }
        elim_iters++;
        int msb = pure_msb32(lhs);
        if ((piv_has >> msb) & 1U) v ^= piv_row[msb];
        else { piv_row[msb] = v; piv_has |= 1U << msb; ins_piv_mask |= 1U << msb; break; }
      }
    }
    ops_add(OPCAT_DFS, 24ULL + ((uint64_t)n_ccon << 3) + (ccon_par << 3) + (peel_xors << 3) + (elim_iters << 4), 0ULL);
    if (!bad) {
      dfs_halfgap(depth + 1, c_next, z_next, piv_row, piv_has,
            c_con_mask, c_con_rhs, n_ccon_cur, tgt);
    }
    piv_has ^= ins_piv_mask;
    if (tgt->found || g_ops_limit_hit) return;
  }
}
typedef struct {
  int      good_fams;
  int      best_delta_eff;
  uint64_t best_est_cost;
  uint64_t second_est_cost;
  int      best_n_orig;
  int      best_n_red;
  int      best_nq;
  int      best_eqs_pas;
} ProbeSummary;
static inline int pas_reduce_vec(const Phase2HalfGapWS *hg, Vec320 *v, uint8_t *rb, uint64_t *n_steps) {
  uint64_t st = 0ULL;
  while (1) {
    int msb = v320_msb288(v);
    st++;
    if (msb < 0) { *n_steps += st; return -1; }
    if (hg->phas[msb]) {
      v320_xor(v, &hg->scr.pas_sel.pbasis[msb]);
      *rb ^= hg->prhs[msb];
    } else {
      *n_steps += st;
      return msb;
    }
  }
}
static int pas_eval_row_opts(const Phase2HalfGapWS *hg, int pid, int cands[32], int *best_add_out, uint64_t *n_steps) {
  uint8_t lm = g_pas_hg_lm[pid];
  int best_add = 99, nc = 0;
  if (lm == 31) {
    Vec320 rv[5];
    int rp[5];
    uint8_t rcb[5];
    for (int x = 0; x < 5; x++) {
      rv[x] = hg->pas_B_proj[pid][x];
      rcb[x] = (uint8_t)(rv[x].w[4] >> 63);
      rv[x].w[4] &= V288_W4_MASK;
      rp[x] = pas_reduce_vec(hg, &rv[x], &rcb[x], n_steps);
    }
    for (int a = 0; a < 5; a++) {
      int b = (int)MOD5[a + 2];
      int add_a = (rp[a] >= 0) ? 1 : 0;
      int add_b = 0;
      int dep_ab = 0;
      uint8_t dep_cb = 0;
      if (rp[b] < 0) {
        add_b = 0;
      } else if (rp[a] >= 0 && rp[b] == rp[a]) {
        Vec320 tmp = rv[b];
        v320_xor(&tmp, &rv[a]);
        uint8_t tcb = (uint8_t)(rcb[b] ^ rcb[a]);
        int tp = pas_reduce_vec(hg, &tmp, &tcb, n_steps);
        if (tp < 0) { add_b = 0; dep_ab = 1; dep_cb = tcb; }
        else add_b = 1;
      } else {
        add_b = 1;
      }
      int add = add_a + add_b;
      if (add > best_add) continue;
      if (add < best_add) { best_add = add; nc = 0; }
      for (int r1 = 0; r1 < 2; r1++) {
        if (rp[a] < 0 && (uint8_t)r1 != rcb[a]) continue;
        for (int r2 = 0; r2 < 2; r2++) {
          if (rp[b] < 0 && (uint8_t)r2 != rcb[b]) continue;
          if (dep_ab && ((uint8_t)(r1 ^ r2) != dep_cb)) continue;
          cands[nc++] = (a << 2) | (r1 << 1) | r2;
        }
      }
    }
    *best_add_out = best_add;
    return nc;
  }
  int nopts = (int)g_pas_n_uopts[lm];
  const PasFlatOpt *uopts = g_pas_uopts[lm];
  int o = 0;
  while (o < nopts) {
    uint8_t ma = uopts[o].m_a, mb = uopts[o].m_b;
    int o_end = o + 1;
    while (o_end < nopts && uopts[o_end].m_a == ma && uopts[o_end].m_b == mb) o_end++;
    Vec320 va; v320_zero(&va); uint8_t cba = 0; int pa = -1;
    if (ma) {
      for (int x = 0; x < 5; x++) if ((ma >> x) & 1U) {
        v320_xor(&va, &hg->pas_B_proj[pid][x]);
        cba ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63);
      }
      va.w[4] &= V288_W4_MASK;
      pa = pas_reduce_vec(hg, &va, &cba, n_steps);
    }
    Vec320 vb; v320_zero(&vb); uint8_t cbb = 0; int pb = -1;
    int dep_ab = 0; uint8_t dep_cb = 0;
    if (mb) {
      for (int x = 0; x < 5; x++) if ((mb >> x) & 1U) {
        v320_xor(&vb, &hg->pas_B_proj[pid][x]);
        cbb ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63);
      }
      vb.w[4] &= V288_W4_MASK;
      pb = pas_reduce_vec(hg, &vb, &cbb, n_steps);
      if (pa >= 0 && pb == pa) {
        Vec320 tmp = vb; v320_xor(&tmp, &va);
        uint8_t tcb = (uint8_t)(cbb ^ cba);
        int tp = pas_reduce_vec(hg, &tmp, &tcb, n_steps);
        if (tp < 0) { pb = -2; dep_ab = 1; dep_cb = tcb; }
      }
    }
    int add = ((pa >= 0) ? 1 : 0) + ((pb >= 0) ? 1 : 0);
    if (add <= best_add) {
      for (int oi = o; oi < o_end; oi++) {
        uint8_t ra = uopts[oi].rhs_a, rb = uopts[oi].rhs_b;
        if (ma && pa < 0 && ra != cba) continue;
        if (mb && pb == -1 && rb != cbb) continue;
        if (dep_ab && ((uint8_t)(ra ^ rb) != dep_cb)) continue;
        if (add < best_add) { best_add = add; nc = 0; }
        cands[nc++] = oi;
      }
    }
    o = o_end;
  }
  *best_add_out = best_add;
  return nc;
}
static inline void pas_insert_opt(Phase2HalfGapWS *hg, int pid, const PasFlatOpt *op,
                 uint8_t *p_is_q1, uint64_t *n_steps) {
  uint8_t ms[2] = { op->m_a, op->m_b }, rs[2] = { op->rhs_a, op->rhs_b };
  for (int r = 0; r < 2; r++) {
    if (!ms[r]) continue;
    Vec320 v; v320_zero(&v);
    uint8_t rb = rs[r];
    for (int x = 0; x < 5; x++) {
      if ((ms[r] >> x) & 1U) {
        v320_xor(&v, &hg->pas_B_proj[pid][x]);
        rb ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63);
      }
    }
    v.w[4] &= V288_W4_MASK;
    int msb = pas_reduce_vec(hg, &v, &rb, n_steps);
    if (msb >= 0) {
      hg->phas[msb] = 1;
      hg->scr.pas_sel.pbasis[msb] = v;
      hg->prhs[msb] = rb;
      if (p_is_q1) p_is_q1[msb] = op->has_quad ? 1U : 0U;
    }
  }
}
/* Helper: try adding linear form `vec` into echelon basis `basis[64]`; return 1 if independent (and inserted if commit) */
static inline int echelon64_try(uint64_t basis[64], uint64_t vec, int commit, uint64_t *ops_cnt) {
  uint64_t tmp = vec, st = 0ULL;
  while (tmp) {
    st++;
    int msb = pure_msb64(tmp);
    if (basis[msb]) tmp ^= basis[msb];
    else {
      if (commit) basis[msb] = tmp;
      *ops_cnt += 4ULL + (st << 4);
      return 1;
    }
  }
  *ops_cnt += 4ULL + (st << 4);
  return 0;
}
/* Multi-Coset Passive-Basis Reuse + Sparse R1 Incidence + Iterative-Peeling Half-Gap Scanner */
static int phase2_scan_families(PureRng *rng, uint64_t max_fams, U128 ops_stop,
                DfsTarget *tgt, ProbeSummary *probe_out) {
  Phase2HalfGapWS *hg = &g_ws.p2;
  int NB = hg->n_bfree;
  int cat = probe_out ? OPCAT_P1 : OPCAT_FAM;
  int good_fams = 0, lin_bad_cnt = 0;
  if (!probe_out) {
    hg->r2q_cnt = 0;
  } else {
    probe_out->good_fams = 0; probe_out->best_delta_eff = 999;
    probe_out->best_est_cost = ~0ULL; probe_out->second_est_cost = ~0ULL;
    probe_out->best_n_orig = 0; probe_out->best_n_red = 0;
    probe_out->best_nq = 99; probe_out->best_eqs_pas = 99;
  }
  typedef struct { uint8_t y, z, m1, m2; const uint64_t *r1_inc; } QSpecLive;
  uint64_t fam = 0ULL;
  while (fam < max_fams && (!tgt || !tgt->found) && !g_ops_limit_hit) {
    if (!probe_out && u128_ge(g_ops_total, ops_stop)) break;
    QSpecLive qspecs_base[MAX_QUADS];
    uint8_t p_is_q1[MAX_NBFREE];
    memset(p_is_q1, 0, sizeof(p_is_q1));
    int k_base = 0, pas_fail = 0;
    /* 1. Pre-reduced Full-P4 Best-of-T passive flat selection */
    {
      int n_try_pas = probe_out ? 8 : g_cfg_n_try_pas;
      if (n_try_pas < 1) n_try_pas = 1;
      int best_npp = 999, found_pas = 0;
      uint8_t best_perm[MAX_PAS_ROWS], best_opt[MAX_PAS_ROWS], best_radd[MAX_PAS_ROWS];
      uint64_t pas_steps = 0ULL;
      for (int tp = 0; tp < n_try_pas; tp++) {
        memset(hg->phas, 0, (size_t)NB);
        uint8_t perm[MAX_PAS_ROWS], chosen_o[MAX_PAS_ROWS], cur_radd[MAX_PAS_ROWS];
        int n_lt5 = 0, n_eq5 = 0;
        uint8_t p_lt5[MAX_PAS_ROWS], p_eq5[MAX_PAS_ROWS];
        for (int i = 0; i < g_n_pas_hg; i++) {
          if (g_pas_hg_lm[i] != 31) p_lt5[n_lt5++] = (uint8_t)i;
          else p_eq5[n_eq5++] = (uint8_t)i;
        }
        for (int i = n_lt5 - 1; i > 0; i--) { int j = pure_rng_mod(rng, i + 1, cat); uint8_t t = p_lt5[i]; p_lt5[i] = p_lt5[j]; p_lt5[j] = t; }
        for (int i = n_eq5 - 1; i > 0; i--) { int j = pure_rng_mod(rng, i + 1, cat); uint8_t t = p_eq5[i]; p_eq5[i] = p_eq5[j]; p_eq5[j] = t; }
        for (int i = 0; i < n_lt5; i++) perm[i] = p_lt5[i];
        for (int i = 0; i < n_eq5; i++) perm[n_lt5 + i] = p_eq5[i];
        int cur_npp = 0, tfail = 0;
        for (int pi = 0; pi < g_n_pas_hg; pi++) {
          int pid = (int)perm[pi];
          int cands[32], best_add = 99;
          int nc = pas_eval_row_opts(hg, pid, cands, &best_add, &pas_steps);
          if (nc == 0) { tfail = 1; break; }
          cur_npp += best_add;
          if (cur_npp >= best_npp) { tfail = 1; break; }
          int o = cands[pure_rng_mod(rng, nc, cat)];
          chosen_o[pi] = (uint8_t)o;
          cur_radd[pi] = (uint8_t)best_add;
          pas_insert_opt(hg, pid, &g_pas_uopts[g_pas_hg_lm[pid]][o], NULL, &pas_steps);
        }
        if (!tfail && cur_npp < best_npp) {
          best_npp = cur_npp;
          for (int i = 0; i < g_n_pas_hg; i++) { best_perm[i] = perm[i]; best_opt[i] = chosen_o[i]; best_radd[i] = cur_radd[i]; }
          found_pas = 1;
        }
      }
      if (!found_pas) {
        pas_fail = 1;
      } else {
        if (g_cfg_use_pas_dc && g_n_pas_hg > 1) {
          for (int dci = 0; dci < g_n_pas_hg; dci++) {
            if (best_radd[dci] == 0U) continue;
            memset(hg->phas, 0, (size_t)NB);
            for (int pj = 0; pj < g_n_pas_hg; pj++) {
              if (pj == dci) continue;
              int pid_j = (int)best_perm[pj];
              pas_insert_opt(hg, pid_j, &g_pas_uopts[g_pas_hg_lm[pid_j]][best_opt[pj]], NULL, &pas_steps);
            }
            int cur_other = 0;
            for (int c = 0; c < NB; c++) if (hg->phas[c]) cur_other++;
            int pid_i = (int)best_perm[dci];
            int cands[32], add_i = 99;
            int nc = pas_eval_row_opts(hg, pid_i, cands, &add_i, &pas_steps);
            if (nc > 0 && cur_other + add_i < best_npp) {
              best_npp = cur_other + add_i;
              best_opt[dci] = (uint8_t)cands[pure_rng_mod(rng, nc, cat)];
              best_radd[dci] = (uint8_t)add_i;
            }
          }
        }
        memset(hg->phas, 0, (size_t)NB);
        for (int pi = 0; pi < g_n_pas_hg; pi++) {
          int pid = (int)best_perm[pi];
          uint8_t lm = g_pas_hg_lm[pid];
          const PasFlatOpt *op = &g_pas_uopts[lm][best_opt[pi]];
          pas_insert_opt(hg, pid, op, p_is_q1, &pas_steps);
          if (op->has_quad && k_base < MAX_QUADS) {
            qspecs_base[k_base].y = g_pas_hg_y[pid];
            qspecs_base[k_base].z = g_pas_hg_z[pid];
            qspecs_base[k_base].m1 = op->m1;
            qspecs_base[k_base].m2 = op->m2;
            qspecs_base[k_base].r1_inc = g_pas_r1_inc[pid][op->aout];
            k_base++;
          }
        }
      }
      ops_add(cat, ((uint64_t)n_try_pas << 8) + ((pas_steps << 4) + (pas_steps << 3)), pas_steps << 1);
    }
    if (pas_fail) {
      fam++;
      if (!probe_out) { g_stats.hg_fams++; g_stats.hg_fams_pas_fail++; }
      continue;
    }
    for (int i = 0; i < hg->n_w2q && k_base < MAX_QUADS; i++) {
      qspecs_base[k_base].y = hg->w2q[i].y;
      qspecs_base[k_base].z = hg->w2q[i].z;
      qspecs_base[k_base].m1 = hg->w2q[i].m1;
      qspecs_base[k_base].m2 = hg->w2q[i].m2;
      qspecs_base[k_base].r1_inc = hg->w2q[i].r1_inc;
      k_base++;
    }
    /* 2. RREF pbasis & construct V_u[0..n_orig-1] ONCE across up to g_cfg_pas_cosets parallel cosets! */
    int ppivs[MAX_NBFREE], npp = 0, fcols[MAX_NBFREE], n_orig = 0;
    for (int c = 0; c < NB; c++) { if (hg->phas[c]) ppivs[npp++] = c; else fcols[n_orig++] = c; }
    if (n_orig >= MAX_NORIG || n_orig < 20) {
      fam++;
      if (!probe_out) g_stats.hg_fams++;
      ops_add(cat, 400ULL, 0ULL);
      continue;
    }
    uint64_t q1_mix[MAX_NBFREE];
    int n_q1_piv = 0;
    for (int i = 0; i < npp; i++) {
      if (p_is_q1[ppivs[i]] && n_q1_piv < 63) q1_mix[i] = 1ULL << (n_q1_piv++);
      else q1_mix[i] = 0ULL;
    }
    uint64_t pb_xors = 0ULL;
    for (int i = 0; i < npp; i++) {
      int p = ppivs[i];
      for (int j = i + 1; j < npp; j++) {
        int q = ppivs[j];
        if (v320_get(&hg->scr.pas_sel.pbasis[q], p)) {
          v320_xor(&hg->scr.pas_sel.pbasis[q], &hg->scr.pas_sel.pbasis[p]);
          hg->prhs[q] ^= hg->prhs[p];
          q1_mix[j]   ^= q1_mix[i];
          pb_xors++;
        }
      }
    }
    uint64_t vu_xors = 0ULL;
    for (int j = 0; j < n_orig; j++) {
      int fc = fcols[j];
      hg->V_u[j] = hg->U_bfree[fc];
      for (int i = 0; i < npp; i++) {
        if (v320_get(&hg->scr.pas_sel.pbasis[ppivs[i]], fc)) {
          r537_xor(&hg->V_u[j], &hg->U_bfree[ppivs[i]]);
          vu_xors++;
        }
      }
    }
    uint8_t prhs0[MAX_NBFREE];
    for (int i = 0; i < npp; i++) prhs0[i] = hg->prhs[ppivs[i]];
    uint64_t npp_sq = sh_mul_u64((uint64_t)npp, (uint64_t)npp);
    uint64_t nor_npp = sh_mul_u64((uint64_t)n_orig, (uint64_t)npp);
    ops_add(cat,
        ((uint64_t)NB << 3) + (npp_sq << 3) + (pb_xors << 3)
        + (nor_npp << 3) + (vu_xors << 4),
        (pb_xors << 1) + ((vu_xors << 2) + vu_xors));
    Vec256 norig_mask = {{0ULL, 0ULL, 0ULL, 0ULL}};
    Vec256 norig_p1_mask = {{0ULL, 0ULL, 0ULL, 0ULL}};
    for (int j = 0; j < n_orig; j++) v256_set(&norig_mask, j);
    norig_p1_mask = norig_mask;
    v256_set(&norig_p1_mask, n_orig);
    int max_sub = (probe_out || g_cfg_pas_cosets <= 1 || n_q1_piv == 0) ? 1 : g_cfg_pas_cosets;
    if (max_sub > 16) max_sub = 16;
    uint64_t q1_mask = (n_q1_piv >= 64) ? ~0ULL : ((n_q1_piv > 0) ? ((1ULL << n_q1_piv) - 1ULL) : 0ULL);
    uint64_t seen_q1m[16];
    int n_seen_q1m = 0;
    for (int sub = 0; sub < max_sub && fam < max_fams && (!tgt || !tgt->found) && !g_ops_limit_hit; sub++) {
      if (!probe_out && u128_ge(g_ops_total, ops_stop)) break;
      uint64_t rmask = 0ULL;
      if (sub > 0) {
        int dup_try = 0, got_uniq = 0;
        while (dup_try < 16) {
          rmask = pure_rng_next(rng, cat);
          uint64_t eff_m = rmask & q1_mask;
          int is_dup = 0;
          for (int sr = 0; sr < n_seen_q1m; sr++) {
            if (seen_q1m[sr] == eff_m) { is_dup = 1; break; }
          }
          if (!is_dup) { seen_q1m[n_seen_q1m++] = eff_m; got_uniq = 1; break; }
          dup_try++;
          ops_add(cat, 16ULL, 0ULL);
        }
        if (!got_uniq) continue;
      } else {
        seen_q1m[n_seen_q1m++] = 0ULL;
      }
      fam++;
      if (!probe_out) g_stats.hg_fams++;
      if (tgt) { tgt->fam_hits = 0ULL; tgt->fam_leaves = 0ULL; }
      Row537 u0 = hg->u_base0;
      uint64_t u0_xors = 0ULL;
      for (int i = 0; i < npp; i++) {
        int bit_i = (int)prhs0[i] ^ pure_parity64(q1_mix[i] & rmask);
        if (bit_i) {
          r537_xor(&u0, &hg->U_bfree[ppivs[i]]);
          u0_xors++;
        }
      }
      ops_add(cat, ((uint64_t)npp << 3) + (u0_xors << 4), (u0_xors << 2) + u0_xors);
      /* 3. 32-Slice Folded Half-Width Bit-Sliced Round 0 L + Live Quad Extraction + chi_0 + Round 1 L */
      Vec256 *st_lo = hg->scr.bs.st_bs;
      Vec256 *C_bs  = hg->scr.bs.C_bs;
      load_rows_to_st_lo_bs(st_lo, hg->V_u, n_orig, &u0, 1, cat);
      keccak_L_lo_bs256(st_lo, g_cur_r0.dA0, C_bs, cat);
      QSpecLive qspecs[MAX_QUADS];
      Vec256 l1_t[MAX_QUADS], l2_t[MAX_QUADS];
      Vec256 *q_vec_all = &C_bs[256];
      uint8_t l1_c[MAX_QUADS], l2_c[MAX_QUADS];
      int k_quad = 0;
      for (int qi = 0; qi < k_base; qi++) {
        int rb = (int)MUL5[qspecs_base[qi].y], z = (int)qspecs_base[qi].z;
        int m1 = (int)qspecs_base[qi].m1, m2 = (int)qspecs_base[qi].m2;
        Vec256 v1 = {{0ULL,0ULL,0ULL,0ULL}}, v2 = {{0ULL,0ULL,0ULL,0ULL}};
        for (int x = 0; x < 5; x++) {
          int idx = ((rb + x) << 5) + z;
          if ((m1 >> x) & 1) v256_xor(&v1, &st_lo[idx]);
          if ((m2 >> x) & 1) v256_xor(&v2, &st_lo[idx]);
        }
        int c1 = v256_get(&v1, n_orig);
        int c2 = v256_get(&v2, n_orig);
        Vec256 v1_t, v2_t, qva;
        uint64_t cm1 = c1 ? ~0ULL : 0ULL, cm2 = c2 ? ~0ULL : 0ULL;
        for (int w = 0; w < 4; w++) {
          v1_t.w[w] = (v1.w[w] ^ cm1) & norig_mask.w[w];
          v2_t.w[w] = (v2.w[w] ^ cm2) & norig_mask.w[w];
          qva.w[w]  = (v1.w[w] & v2.w[w]) & norig_p1_mask.w[w];
        }
        int z1 = ((v1_t.w[0] | v1_t.w[1] | v1_t.w[2] | v1_t.w[3]) == 0ULL);
        int z2 = ((v2_t.w[0] | v2_t.w[1] | v2_t.w[2] | v2_t.w[3]) == 0ULL);
        int eq12 = (v1_t.w[0] == v2_t.w[0] && v1_t.w[1] == v2_t.w[1]
            && v1_t.w[2] == v2_t.w[2] && v1_t.w[3] == v2_t.w[3]);
        if (g_cfg_use_p4_flats && (z1 || z2 || eq12)) continue;
        qspecs[k_quad] = qspecs_base[qi];
        l1_c[k_quad] = (uint8_t)c1; l2_c[k_quad] = (uint8_t)c2;
        l1_t[k_quad] = v1_t; l2_t[k_quad] = v2_t;
        q_vec_all[k_quad] = qva;
        k_quad++;
      }
      ops_add(cat, (uint64_t)k_base << 6, (uint64_t)k_base << 4);
      keccak_chi_iota_lo_bs256(st_lo, 0, cat);
      keccak_L_lo_bs256(st_lo, g_dA1, C_bs, cat);
      /* 4. Sparse 144-eq R1+polar0 extraction using precomputed r1_inc[3] (0 B stack via C_bs[0..231]!) */
      int n_eq_tot = g_n_r1_eqs + g_n_polar0;
      Vec256 *raw_arr   = &C_bs[0];                         /* 144 Vec256 */
      QMask128 *nm_arr  = (QMask128 *)(void *)&C_bs[160];   /* 144 QMask128 = 72 Vec256 */
      uint64_t r1_lin_xors = 0ULL, r1_q_xors = 0ULL, r1_elim_nm = 0ULL, r1_elim_pl = 0ULL;
      for (int e = 0; e < n_eq_tot; e++) {
        v256_zero(&raw_arr[e]);
        nm_arr[e] = qm_zero();
        if (e < g_n_r1_eqs) {
          int rb_row = (int)MUL5[g_r1_eqs[e].y];
          int ez = (int)g_r1_eqs[e].z;
          uint8_t em = g_r1_eqs[e].m;
          for (int x = 0; x < 5; x++) {
            if ((em >> x) & 1U) {
              v256_xor(&raw_arr[e], &st_lo[((rb_row + x) << 5) + ez]);
              r1_lin_xors++;
            }
          }
        } else {
          int pidx = e - g_n_r1_eqs;
          for (int l = 0; l < 25; l++) {
            uint32_t lm8 = g_polar0_mask[pidx][l];
            while (lm8) {
              int bz = pure_lsb64((uint64_t)lm8); lm8 &= lm8 - 1U;
              v256_xor(&raw_arr[e], &st_lo[(l << 5) + bz]);
              r1_lin_xors++;
            }
          }
        }
      }
      for (int qi = 0; qi < k_quad; qi++) {
        const uint64_t *inc = qspecs[qi].r1_inc;
        for (int w = 0; w < 3; w++) {
          uint64_t m_inc = inc[w];
          int base_e = w << 6;
          while (m_inc) {
            int b = pure_lsb64(m_inc); m_inc &= m_inc - 1ULL;
            int e = base_e + b;
            if (e < n_eq_tot) {
              qm_set(&nm_arr[e], qi);
              v256_xor(&raw_arr[e], &q_vec_all[qi]);
              r1_q_xors++;
            }
          }
        }
      }
      uint8_t n_has[MAX_QUADS]; memset(n_has, 0, sizeof(n_has));
      QMask128 n_nm[MAX_QUADS];
      Vec256 n_mm[MAX_QUADS];
      uint8_t n_rb[MAX_QUADS];
      uint8_t pl_has[MAX_NORIG]; memset(pl_has, 0, sizeof(pl_has));
      uint8_t pl_rhs[MAX_NORIG];
      int lin_bad = 0;
      for (int e = 0; e < n_eq_tot; e++) {
        uint8_t eq_rhs = (e < g_n_r1_eqs) ? g_r1_eqs[e].rhs : g_polar0_rhs[e - g_n_r1_eqs];
        int base_bit = v256_get(&raw_arr[e], n_orig);
        uint8_t rb = (uint8_t)(eq_rhs ^ (uint8_t)base_bit);
        uint64_t bm = base_bit ? ~0ULL : 0ULL;
        Vec256 mm;
        for (int w = 0; w < 4; w++) mm.w[w] = (raw_arr[e].w[w] ^ bm) & norig_mask.w[w];
        QMask128 nm = nm_arr[e];
        while (!qm_is_zero(nm)) {
          int msb = qm_msb(nm); r1_elim_nm++;
          if (n_has[msb]) { nm = qm_xor(nm, n_nm[msb]); v256_xor(&mm, &n_mm[msb]); rb ^= n_rb[msb]; }
          else { n_has[msb] = 1; n_nm[msb] = nm; n_mm[msb] = mm; n_rb[msb] = rb; break; }
        }
        if (qm_is_zero(nm)) {
          while (1) {
            int msb = v256_msb240(&mm); r1_elim_pl++;
            if (msb < 0) { if (rb) lin_bad = 1; break; }
            if (pl_has[msb]) { v256_xor(&mm, &hg->pl_row[msb]); rb ^= pl_rhs[msb]; }
            else { pl_has[msb] = 1; hg->pl_row[msb] = mm; pl_rhs[msb] = rb; break; }
          }
        }
      }
      uint64_t neq_u = (uint64_t)n_eq_tot;
      uint64_t kq_u  = (uint64_t)k_quad;
      uint64_t w_r1  = ((neq_u << 2) + neq_u)
             + ((r1_lin_xors + r1_q_xors + r1_elim_nm + r1_elim_pl) << 1)
             + (r1_lin_xors + r1_q_xors + r1_elim_nm + r1_elim_pl);
      uint64_t s_r1  = (neq_u << 5) + ((kq_u << 4) + (kq_u << 3))
             + (r1_lin_xors << 3) + (r1_q_xors << 4)
             + ((r1_elim_nm + r1_elim_pl) << 3) + ((r1_elim_nm + r1_elim_pl) << 2);
      ops_add(cat, s_r1 + w_r1, w_r1);
      if (lin_bad) {
        if (!probe_out) g_stats.hg_fams_lin_bad++;
        lin_bad_cnt++;
        if (good_fams == 0 && lin_bad_cnt >= (probe_out ? 4 : 16)) {
          if (!probe_out) flush_r2_keccak_bs256(tgt);
          return 0;
        }
        if (sub == 0) break; /* do not waste extra cosets if sub==0 had lin_bad */
        continue;
      }
      good_fams++;
      int qp[64], nq = 0;
      for (int c = 0; c < k_quad && nq < 64; c++) if (n_has[c]) qp[nq++] = c;
      int lp[MAX_NORIG], nlp = 0, free_t[MAX_NRED], n_red = 0;
      for (int c = 0; c < n_orig; c++) {
        if (pl_has[c]) lp[nlp++] = c;
        else if (n_red < g_cfg_nred_cap) free_t[n_red++] = c;
      }
      int real_n_red = n_orig - nlp;
      if (probe_out) {
        int deff = (nq << 1) - n_red;
        int lb_est = (g_cfg_leaf_bits >= 8 && g_cfg_leaf_bits <= 12) ? g_cfg_leaf_bits : 10;
        int m_est = (n_red > lb_est) ? ((n_red - lb_est) >> 1) : 0;
        if (m_est < 0) m_est = 0;
        if (m_est > 20) m_est = 20;
        int fv_rem = n_red - (m_est << 1);
        int out_sh = (fv_rem > 8) ? (fv_rem - 8) : 0;
        if (out_sh > 4) out_sh = 4;
        int nrem_est = (nq > m_est) ? (nq - m_est) : 1;
        uint64_t leaf_c = (2800ULL + ((uint64_t)nrem_est << 9)) << out_sh;
        uint64_t fam_c = 175000ULL + (leaf_c << m_est);
        int surp = n_red - nq;
        uint64_t est_c;
        if (surp >= 0) {
          int sh = (surp > 30) ? 30 : surp;
          est_c = (fam_c << 16) >> sh;
        } else {
          int sh = ((-surp) > 20) ? 20 : (-surp);
          est_c = (fam_c << 16) << sh;
        }
        probe_out->good_fams++;
        if (est_c < probe_out->best_est_cost ||
          (est_c == probe_out->best_est_cost && n_orig > probe_out->best_n_orig)) {
          probe_out->second_est_cost = probe_out->best_est_cost;
          probe_out->best_est_cost = est_c;
          probe_out->best_delta_eff = deff;
          probe_out->best_n_orig = n_orig;
          probe_out->best_n_red = n_red;
          probe_out->best_nq = nq;
          probe_out->best_eqs_pas = npp;
        } else if (est_c < probe_out->second_est_cost) {
          probe_out->second_est_cost = est_c;
        }
        if (fam == 4ULL && (probe_out->good_fams == 0 || probe_out->best_delta_eff >= 32)) return 0;
        continue;
      }
      {
        int cur_gap = (nq << 1) - n_red;
        int lim_gap = g_cfg_max_gap_filter;
        if (lim_gap < 90 && fam >= 64ULL && tgt && tgt->local_hits == 0ULL) lim_gap += 4;
        if (lim_gap < 90 && fam >= 256ULL && tgt && tgt->local_hits == 0ULL) lim_gap += 4;
        if (g_cfg_use_p4_flats && lim_gap < 90 && cur_gap > lim_gap) {
          g_stats.hg_fams_gap_skip++;
          if (sub == 0) break; /* only amortize 8x on proven low-gap passive bases! */
          continue;
        }
      }
      if (real_n_red > MAX_NRED) continue;
      /* 5. Back-substitute n_nm and pl_row, build U_z[0..n_red-1], project LIVE quads ONLY */
      uint64_t bs_xors = 0ULL;
      for (int i = 0; i < nq; i++) {
        int p = qp[i];
        for (int j = i + 1; j < nq; j++) {
          int q = qp[j];
          if (qm_get(n_nm[q], p)) {
            n_nm[q] = qm_xor(n_nm[q], n_nm[p]);
            v256_xor(&n_mm[q], &n_mm[p]);
            n_rb[q] ^= n_rb[p];
            bs_xors++;
          }
        }
      }
      uint64_t pl_xors = 0ULL;
      for (int i = 0; i < nlp; i++) {
        int p = lp[i];
        for (int j = i + 1; j < nlp; j++) {
          int q = lp[j];
          if (v256_get(&hg->pl_row[q], p)) {
            v256_xor(&hg->pl_row[q], &hg->pl_row[p]);
            pl_rhs[q] ^= pl_rhs[p];
            pl_xors++;
          }
        }
      }
      Vec256 t0; v256_zero(&t0);
      for (int i = 0; i < nlp; i++) if (pl_rhs[lp[i]]) v256_set(&t0, lp[i]);
      Vec256 V_t[MAX_NRED];
      for (int r = 0; r < n_red; r++) {
        int fc = free_t[r];
        v256_zero(&V_t[r]); v256_set(&V_t[r], fc);
        for (int i = 0; i < nlp; i++) if (v256_get(&hg->pl_row[lp[i]], fc)) v256_set(&V_t[r], lp[i]);
      }
      if (!probe_out && tgt && hg->r2q_cnt > 0) {
        flush_r2_keccak_bs256(tgt);
        if (tgt->found || g_ops_limit_hit) return (tgt->found == 1) ? 1 : 0;
      }
#ifndef FREESTANDING_BUILD
      if (g_cfg_verify_oracle) memset(g_oracle_seen_used, 0, sizeof(g_oracle_seen_used));
#endif
      hg->u_z0 = u0;
      uint64_t uz_xors = 0ULL;
      for (int j = 0; j < n_orig; j++) if (v256_get(&t0, j)) { r537_xor(&hg->u_z0, &hg->V_u[j]); uz_xors++; }
      for (int r = 0; r < n_red; r++) {
        r537_zero(&hg->U_z[r]);
        for (int j = 0; j < n_orig; j++) if (v256_get(&V_t[r], j)) { r537_xor(&hg->U_z[r], &hg->V_u[j]); uz_xors++; }
      }
      QMask128 live_qm = qm_zero();
      for (int i = 0; i < nq; i++) {
        int p = qp[i];
        live_qm.lo |= n_nm[p].lo;
        live_qm.hi |= n_nm[p].hi;
        hg->eq_qmask_orig[i] = n_nm[p];
        hg->eq_qmask[i]      = n_nm[p];
        hg->eq_lc[i] = (uint8_t)((int)n_rb[p] ^ v256_dot240(&n_mm[p], &t0));
        uint64_t lm = 0ULL;
        for (int r = 0; r < n_red; r++) if (v256_dot240(&n_mm[p], &V_t[r])) lm |= 1ULL << r;
        hg->eq_lm[i] = lm;
      }
      int n_live_q = 0;
      for (int qi = 0; qi < k_quad; qi++) {
        if (!qm_get(live_qm, qi)) {
          hg->qz1c[qi] = 0U; hg->qz2c[qi] = 0U;
          hg->qz1m[qi] = 0ULL; hg->qz2m[qi] = 0ULL;
          continue;
        }
        n_live_q++;
        hg->qz1c[qi] = (uint8_t)((int)l1_c[qi] ^ v256_dot240(&l1_t[qi], &t0));
        hg->qz2c[qi] = (uint8_t)((int)l2_c[qi] ^ v256_dot240(&l2_t[qi], &t0));
        uint64_t m1 = 0ULL, m2 = 0ULL;
        for (int r = 0; r < n_red; r++) {
          if (v256_dot240(&l1_t[qi], &V_t[r])) m1 |= 1ULL << r;
          if (v256_dot240(&l2_t[qi], &V_t[r])) m2 |= 1ULL << r;
        }
        hg->qz1m[qi] = m1; hg->qz2m[qi] = m2;
      }
      hg->k_quad = k_quad;
      hg->nq = nq;
      hg->n_red = n_red;
      uint64_t dot_cnt = sh_mul_u64((uint64_t)((n_live_q << 1) + nq), (uint64_t)(n_red + 1));
      uint64_t nq_sq = sh_mul_u64((uint64_t)nq, (uint64_t)nq);
      uint64_t nlp_sq = sh_mul_u64((uint64_t)nlp, (uint64_t)nlp);
      uint64_t nr_nl = sh_mul_u64((uint64_t)(n_red + 1), (uint64_t)(nlp + n_orig));
      ops_add(cat,
          (nq_sq << 2) + (bs_xors << 3)
          + (nlp_sq << 2) + (pl_xors << 3)
          + (nr_nl << 3)
          + (uz_xors << 4) + ((dot_cnt << 3) + (dot_cnt << 2)),
          ((bs_xors + pl_xors) << 1) + ((uz_xors << 2) + uz_xors));
      if (n_red <= 10) {
        int n_in = (n_red < 8) ? n_red : 8;
        int n_out = n_red - n_in;
        Vec256 init_alive = {{0ULL, 0ULL, 0ULL, 0ULL}};
        if (n_in <= 6) init_alive.w[0] = (n_in == 6) ? ~0ULL : ((1ULL << (1 << n_in)) - 1ULL);
        else if (n_in == 7) { init_alive.w[0] = ~0ULL; init_alive.w[1] = ~0ULL; }
        else { init_alive.w[0] = init_alive.w[1] = init_alive.w[2] = init_alive.w[3] = ~0ULL; }
        int n_outer = 1 << n_out;
        uint64_t in_m = (1ULL << n_in) - 1ULL;
        for (int outer = 0; outer < n_outer && !tgt->found && !g_ops_limit_hit; outer++) {
          g_stats.hg_leaves++;
          uint64_t z_base = ((uint64_t)outer) << n_in;
          Vec256 alive = init_alive;
          uint64_t eq_c = 0ULL, q_c = 0ULL;
          for (int i = 0; i < nq; i++) {
            if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
            eq_c++;
            int cr = (int)hg->eq_lc[i] ^ pure_parity64(hg->eq_lm[i] & z_base);
            Vec256 acc = eval_lin256((uint32_t)(hg->eq_lm[i] & in_m), cr);
            QMask128 qm = hg->eq_qmask[i];
            while (!qm_is_zero(qm)) {
              q_c++;
              int qi = qm_pop_lsb(&qm);
              int c1 = (int)hg->qz1c[qi] ^ pure_parity64(hg->qz1m[qi] & z_base);
              int c2 = (int)hg->qz2c[qi] ^ pure_parity64(hg->qz2m[qi] & z_base);
              Vec256 t1 = eval_lin256((uint32_t)(hg->qz1m[qi] & in_m), c1);
              Vec256 t2 = eval_lin256((uint32_t)(hg->qz2m[qi] & in_m), c2);
              for (int w = 0; w < 4; w++) acc.w[w] ^= (t1.w[w] & t2.w[w]);
            }
            for (int w = 0; w < 4; w++) alive.w[w] &= ~acc.w[w];
          }
          ops_add(OPCAT_LEAF, (eq_c << 5) + (q_c << 6), (eq_c << 2) + ((q_c << 2) + q_c));
          for (int w = 0; w < 4; w++) {
            uint64_t al = alive.w[w];
            while (al) {
              int bit = pure_lsb64(al); al &= al - 1ULL;
              uint64_t z = z_base | (uint64_t)((w << 6) | bit);
              check_live_witness(z, tgt);
              if (tgt->found || g_ops_limit_hit) break;
            }
            if (tgt->found || g_ops_limit_hit) break;
          }
        }
        if (tgt && tgt->found == 2) tgt->found = 0;
        if (!probe_out && tgt && !g_ops_limit_hit && !tgt->found && hg->r2q_cnt > 0) flush_r2_keccak_bs256(tgt);
        if (tgt && tgt->found) return 1;
        continue;
      }
      /* 6. RNG-Synchronized Best-of-2 Iterative Peeling (Try 0 = rng shuffle, Try 1 = cascade-frequency order) */
      int m_target = (n_red > g_cfg_leaf_bits) ? ((n_red - g_cfg_leaf_bits) >> 1) : 0;
      if (m_target > 22) m_target = 22;
      uint8_t q_freq[MAX_QUADS];
      memset(q_freq, 0, sizeof(q_freq));
      for (int i = 0; i < nq; i++) {
        QMask128 tq = hg->eq_qmask_orig[i];
        while (!qm_is_zero(tq)) {
          int qi = qm_pop_lsb(&tq);
          q_freq[qi]++;
        }
      }
      int m = 0, best_lin_eqs = 0, best_sc = -999999;
      uint8_t best_qi_at[24];
      uint8_t best_qdir[MAX_QUADS]; memset(best_qdir, 0, sizeof(best_qdir));
      uint64_t peel_ops = 0ULL;
      int n_dirs = g_cfg_use_pg12 ? 3 : 2;
      int m_max = 22;
      if (m_max > n_red - 1) m_max = n_red - 1;
      (void)m_target;
      for (int pt = 0; pt < 2; pt++) {
        int eq_ord[64];
        for (int i = 0; i < nq; i++) eq_ord[i] = i;
        if (pt == 0) {
          peel_ops += ((uint64_t)nq << 2);
          for (int i = nq - 1; i > 0; i--) {
            int j = pure_rng_mod(rng, i + 1, cat);
            int t = eq_ord[i]; eq_ord[i] = eq_ord[j]; eq_ord[j] = t;
          }
        } else {
          uint8_t eq_sc[64];
          peel_ops += ((uint64_t)nq << 3);
          for (int i = 0; i < nq; i++) {
            uint8_t mx = 0;
            QMask128 tq = hg->eq_qmask_orig[i];
            while (!qm_is_zero(tq)) {
              int qi = qm_pop_lsb(&tq);
              if (q_freq[qi] > mx) mx = q_freq[qi];
              peel_ops += 8ULL;
            }
            eq_sc[i] = mx;
          }
          for (int i = 1; i < nq; i++) {
            int key = eq_ord[i], p = i - 1;
            uint8_t ks = eq_sc[key];
            while (p >= 0 && eq_sc[eq_ord[p]] < ks) { eq_ord[p + 1] = eq_ord[p]; p--; peel_ops += 6ULL; }
            eq_ord[p + 1] = key;
          }
        }
        int cm = 0, n_sp_col = 0;
        uint8_t q_used[MAX_QUADS]; memset(q_used, 0, sizeof(q_used));
        uint8_t c_qdir[MAX_QUADS]; memset(c_qdir, 0, sizeof(c_qdir));
        uint64_t z1_basis[64]; memset(z1_basis, 0, sizeof(z1_basis));
        QMask128 eq_cur[64];
        uint8_t c_qi_at[24];
        for (int i = 0; i < nq; i++) eq_cur[i] = hg->eq_qmask_orig[i];
        peel_ops += 64ULL + ((uint64_t)nq << 2) + ((uint64_t)k_quad << 2);
        for (int qj = 0; qj < k_quad; qj++) if (q_freq[qj] == 0) q_used[qj] = 1;
        if (g_cfg_use_pg12) {
          peel_ops += ((uint64_t)k_quad << 3);
          QMask128 zclear = qm_zero();
          for (int qj = 0; qj < k_quad; qj++) {
            if (q_used[qj]) continue;
            uint64_t dm0 = hg->qz1m[qj], dm1 = hg->qz2m[qj], dm2 = dm0 ^ dm1;
            int d_zero = (dm0 == 0ULL) ? 0 : ((dm1 == 0ULL) ? 1 : ((dm2 == 0ULL) ? 2 : -1));
            if (d_zero >= 0 && n_sp_col < 60) {
              q_used[qj] = 1; c_qdir[qj] = (uint8_t)d_zero; n_sp_col++;
              qm_set(&zclear, qj);
            }
          }
          if (!qm_is_zero(zclear)) {
            peel_ops += ((uint64_t)nq << 2);
            for (int jj = 0; jj < nq; jj++) eq_cur[jj] = qm_andnot(eq_cur[jj], zclear);
          }
        }
        while (cm < m_max) {
          int cur_lin_eqs = 0;
          peel_ops += ((uint64_t)nq << 2);
          for (int i = 0; i < nq; i++) if (qm_is_zero(eq_cur[i])) cur_lin_eqs++;
          if (cm >= 2) {
            int p_ny = (n_red - cm > 30) ? 30 : (n_red - cm);
            if (p_ny + cm + 1 > 63) p_ny = 62 - cm;
            int p_efv = p_ny - cur_lin_eqs;
            if (p_efv > 12) p_efv = 12;
            if (p_efv < 0) p_efv = 0;
            int p_nrem = nq - cur_lin_eqs;
            int p_sc = ((p_efv - p_nrem) << 10) - (p_nrem << 5) - (cm << 4);
            if (p_sc > best_sc) {
              best_sc = p_sc;
              m = cm; best_lin_eqs = cur_lin_eqs;
              memcpy(best_qi_at, c_qi_at, sizeof(best_qi_at));
              memcpy(best_qdir, c_qdir, sizeof(best_qdir));
            }
          }
          if (cur_lin_eqs == nq) break;
          int picked_qi = -1, picked_d = -1;
          for (int ii = 0; ii < nq; ii++) {
            peel_ops += 6ULL;
            int i = eq_ord[ii];
            if (!qm_is_single(eq_cur[i])) continue;
            int qi = qm_lsb(eq_cur[i]);
            if (q_used[qi]) continue;
            uint64_t dms[3] = { hg->qz1m[qi], hg->qz2m[qi], hg->qz1m[qi] ^ hg->qz2m[qi] };
            int best_d = -1, best_hits = -1;
            for (int d = 0; d < n_dirs; d++) {
              if (!echelon64_try(z1_basis, dms[d], 0, &peel_ops)) continue;
              if (!g_cfg_use_pg12) { best_d = d; break; }
              int hits = 0;
              for (int qj = 0; qj < k_quad; qj++) {
                peel_ops += 10ULL;
                if (qj == qi || q_used[qj]) continue;
                uint64_t m1j = hg->qz1m[qj], m2j = hg->qz2m[qj];
                if (m1j == dms[d] || m2j == dms[d] || (m1j ^ m2j) == dms[d]) hits += (int)q_freq[qj];
              }
              if (hits > best_hits) { best_hits = hits; best_d = d; }
            }
            if (best_d >= 0) { picked_qi = qi; picked_d = best_d; break; }
          }
          if (picked_qi < 0 && g_cfg_use_peel_np) {
            if (cm >= 2 && (n_red - cm) <= 30 && (n_red - cm - cur_lin_eqs) <= 8) break;
            uint16_t w_mvc[MAX_QUADS];
            memset(w_mvc, 0, sizeof(w_mvc));
            peel_ops += 32ULL + ((uint64_t)nq << 4);
            for (int i = 0; i < nq; i++) {
              int pc = qm_popcnt(eq_cur[i]);
              if (pc <= 0) continue;
              uint16_t weq = (pc == 2) ? 16U : ((pc == 3) ? 8U : ((pc == 4) ? 4U : 2U));
              QMask128 tq = eq_cur[i];
              while (!qm_is_zero(tq)) {
                w_mvc[qm_pop_lsb(&tq)] += weq;
                peel_ops += 4ULL;
              }
            }
            int best_sc_u = 0;
            for (int qi = 0; qi < k_quad; qi++) {
              peel_ops += 6ULL;
              if (q_used[qi] || w_mvc[qi] == 0U) continue;
              uint64_t dms[3] = { hg->qz1m[qi], hg->qz2m[qi], hg->qz1m[qi] ^ hg->qz2m[qi] };
              for (int d = 0; d < n_dirs; d++) {
                if (!echelon64_try(z1_basis, dms[d], 0, &peel_ops)) continue;
                int sc_u = (int)w_mvc[qi];
                if (g_cfg_use_pg12) {
                  for (int qj = 0; qj < k_quad; qj++) {
                    peel_ops += 10ULL;
                    if (qj == qi || q_used[qj] || w_mvc[qj] == 0U) continue;
                    uint64_t m1j = hg->qz1m[qj], m2j = hg->qz2m[qj];
                    if (m1j == dms[d] || m2j == dms[d] || (m1j ^ m2j) == dms[d]) sc_u += (int)w_mvc[qj] + 6;
                  }
                }
                if (pt == 0) sc_u += (int)(pure_rng_next(rng, cat) & 3ULL);
                if (sc_u > best_sc_u) { best_sc_u = sc_u; picked_qi = qi; picked_d = d; }
              }
            }
            if (picked_qi < 0) break;
          }
          uint64_t bdm = (picked_d == 0) ? hg->qz1m[picked_qi]
                       : ((picked_d == 1) ? hg->qz2m[picked_qi] : (hg->qz1m[picked_qi] ^ hg->qz2m[picked_qi]));
          echelon64_try(z1_basis, bdm, 1, &peel_ops);
          c_qdir[picked_qi] = (uint8_t)picked_d;
          c_qi_at[cm] = (uint8_t)picked_qi;
          q_used[picked_qi] = 1;
          cm++;
          QMask128 qbit = qm_zero();
          qm_set(&qbit, picked_qi);
          if (g_cfg_use_pg12) {
            for (int qj = 0; qj < k_quad && n_sp_col < 60; qj++) {
              peel_ops += 6ULL;
              if (q_used[qj]) continue;
              uint64_t jm[3] = { hg->qz1m[qj], hg->qz2m[qj], hg->qz1m[qj] ^ hg->qz2m[qj] };
              for (int d = 0; d < 3; d++) {
                if (!echelon64_try(z1_basis, jm[d], 0, &peel_ops)) {
                  q_used[qj] = 1; c_qdir[qj] = (uint8_t)d; n_sp_col++;
                  qm_set(&qbit, qj);
                  break;
                }
              }
            }
          }
          peel_ops += ((uint64_t)nq << 2);
          for (int jj = 0; jj < nq; jj++) eq_cur[jj] = qm_andnot(eq_cur[jj], qbit);
        }
        if (cm >= 1) {
          int c_nrem = 0, c_lin_eqs = 0;
          peel_ops += ((uint64_t)nq << 3);
          for (int i = 0; i < nq; i++) {
            if (qm_is_zero(eq_cur[i])) c_lin_eqs++;
            else c_nrem++;
          }
          int c_ny = (n_red - cm > 30) ? 30 : (n_red - cm);
          if (c_ny + cm + 1 > 63) c_ny = 62 - cm;
          int c_efv = c_ny - c_lin_eqs;
          if (c_efv > 12) c_efv = 12;
          if (c_efv < 0) c_efv = 0;
          int c_sc = ((c_efv - c_nrem) << 10) - (c_nrem << 5) - (cm << 4);
          if (c_sc > best_sc) {
            best_sc = c_sc;
            m = cm; best_lin_eqs = c_lin_eqs;
            memcpy(best_qi_at, c_qi_at, sizeof(best_qi_at));
            memcpy(best_qdir, c_qdir, sizeof(best_qdir));
          }
        }
      }
      for (int a = 0; a < m; a++) hg->chosen_qi_at[a] = best_qi_at[a];
      for (int qi = 0; qi < k_quad; qi++) {
        if (best_qdir[qi] == 1) {
          uint64_t tm = hg->qz1m[qi]; hg->qz1m[qi] = hg->qz2m[qi]; hg->qz2m[qi] = tm;
          uint8_t  tc = hg->qz1c[qi]; hg->qz1c[qi] = hg->qz2c[qi]; hg->qz2c[qi] = tc;
        } else if (best_qdir[qi] == 2) {
          /* Exact PG(1,2) identity over GF(2): X * Y == (X ^ Y ^ 1) * Y */
          hg->qz1m[qi] ^= hg->qz2m[qi];
          hg->qz1c[qi] ^= (uint8_t)(hg->qz2c[qi] ^ 1U);
        }
      }
      ops_add(cat, 512ULL + peel_ops + ((uint64_t)k_quad << 3), 0ULL);
      int m_eq = best_lin_eqs;
      int ny_raw = n_red - m;
      int max_ny = 30;
      if (max_ny + m + 1 > 63) max_ny = 62 - m;
      int ny = (ny_raw > max_ny) ? max_ny : ny_raw;
      if (m < 1 || m > 22 || ny < 1) {
        ops_add(cat, 400ULL, 0ULL);
        if (sub == 0) break;
        continue;
      }
      uint64_t rb_lhs[64], rb_cm[64]; uint8_t rb_c[64], rb_h[64];
      memset(rb_lhs, 0, sizeof(rb_lhs)); memset(rb_cm, 0, sizeof(rb_cm));
      memset(rb_c, 0, sizeof(rb_c)); memset(rb_h, 0, sizeof(rb_h));
      for (int a = 0; a < m; a++) {
        int qi = (int)hg->chosen_qi_at[a];
        uint64_t lhs = hg->qz1m[qi], cm = 1ULL << a; uint8_t rc = hg->qz1c[qi];
        while (lhs) {
          int msb = pure_msb64(lhs);
          if (rb_h[msb]) { lhs ^= rb_lhs[msb]; cm ^= rb_cm[msb]; rc ^= rb_c[msb]; }
          else { rb_h[msb] = 1; rb_lhs[msb] = lhs; rb_cm[msb] = cm; rb_c[msb] = rc; break; }
        }
      }
      int rp[64], nrp = 0, free_y[MAX_NRED], ny_chk = 0;
      for (int r = 0; r < n_red; r++) { if (rb_h[r]) rp[nrp++] = r; else free_y[ny_chk++] = r; }
      if (ny_chk != ny_raw) { ops_add(cat, 1200ULL, 0ULL); continue; }
      for (int i = 0; i < nrp; i++) {
        int p = rp[i];
        for (int j = i + 1; j < nrp; j++) {
          int q = rp[j];
          if ((rb_lhs[q] >> p) & 1ULL) { rb_lhs[q] ^= rb_lhs[p]; rb_cm[q] ^= rb_cm[p]; rb_c[q] ^= rb_c[p]; }
        }
      }
      hg->Z0 = 0ULL;
      memset(hg->Zc, 0, sizeof(hg->Zc));
      memset(hg->Zy, 0, sizeof(hg->Zy));
      for (int i = 0; i < nrp; i++) {
        int p = rp[i];
        if (rb_c[p]) hg->Z0 |= 1ULL << p;
        for (int a = 0; a < m; a++) if ((rb_cm[p] >> a) & 1ULL) hg->Zc[a] |= 1ULL << p;
      }
      for (int b = 0; b < ny_raw; b++) {
        int fy = free_y[b];
        uint64_t vec = 1ULL << fy;
        for (int i = 0; i < nrp; i++) if ((rb_lhs[rp[i]] >> fy) & 1ULL) vec |= 1ULL << rp[i];
        if (b < ny) {
          hg->Zy[b] = vec;
        } else {
          if (pure_rng_next(rng, cat) & 1ULL) hg->Z0 ^= vec;
        }
      }
      for (int a = 0; a < m; a++) {
        int qi = (int)hg->chosen_qi_at[a];
        uint64_t mq = hg->qz2m[qi];
        uint64_t cq = (uint64_t)((int)hg->qz2c[qi] ^ pure_parity64(mq & hg->Z0));
        uint64_t ryq = 0ULL, mcq = 0ULL;
        for (int b = 0; b < ny; b++)  if (pure_parity64(mq & hg->Zy[b])) ryq |= 1ULL << b;
        for (int a2 = 0; a2 < m; a2++) if (pure_parity64(mq & hg->Zc[a2])) mcq |= 1ULL << a2;
        hg->aug_q2[a] = ryq | (mcq << ny) | (cq << (ny + m));
      }
      for (int qi = 0; qi < k_quad; qi++) {
        if (q_freq[qi] == 0) {
          hg->q1_0[qi] = 0U; hg->q2_0[qi] = 0U;
          hg->q1_y[qi] = 0U; hg->q2_y[qi] = 0U;
          hg->q1_c[qi] = 0U; hg->q2_c[qi] = 0U;
          continue;
        }
        hg->q1_0[qi] = (uint8_t)((int)hg->qz1c[qi] ^ pure_parity64(hg->qz1m[qi] & hg->Z0));
        hg->q2_0[qi] = (uint8_t)((int)hg->qz2c[qi] ^ pure_parity64(hg->qz2m[qi] & hg->Z0));
        uint32_t y1 = 0U, y2 = 0U, c1 = 0U, c2 = 0U;
        for (int b = 0; b < ny; b++) {
          if (pure_parity64(hg->qz1m[qi] & hg->Zy[b])) y1 |= 1U << b;
          if (pure_parity64(hg->qz2m[qi] & hg->Zy[b])) y2 |= 1U << b;
        }
        for (int a = 0; a < m; a++) {
          if (pure_parity64(hg->qz1m[qi] & hg->Zc[a])) c1 |= 1U << a;
          if (pure_parity64(hg->qz2m[qi] & hg->Zc[a])) c2 |= 1U << a;
        }
        hg->q1_y[qi] = y1; hg->q2_y[qi] = y2; hg->q1_c[qi] = c1; hg->q2_c[qi] = c2;
      }
      for (int a = 0; a < m; a++) {
        hg->peel_q2_y[a] = hg->q2_y[(int)hg->chosen_qi_at[a]];
      }
      hg->n_span = 0;
      if (g_cfg_use_pg12) {
        uint8_t is_ch_q[MAX_QUADS]; memset(is_ch_q, 0, sizeof(is_ch_q));
        for (int a = 0; a < m; a++) is_ch_q[(int)hg->chosen_qi_at[a]] = 1;
        for (int qi = 0; qi < k_quad && hg->n_span < 64; qi++) {
          if (!is_ch_q[qi] && q_freq[qi] > 0 && hg->q1_y[qi] == 0U) {
            int s = hg->n_span++;
            hg->span_qi[s] = (uint8_t)qi;
            hg->span_q2_y[s] = hg->q2_y[qi];
            hg->span_q2_c[s] = hg->q2_c[qi];
            hg->span_q2_0[s] = hg->q2_0[qi];
            hg->span_aug_q2[s] = (uint64_t)hg->q2_y[qi]
                               | ((uint64_t)hg->q2_c[qi] << ny)
                               | ((uint64_t)hg->q2_0[qi] << (ny + m));
          }
        }
      }
      for (int d = 0; d <= m; d++) hg->depth_lin_head[d] = -1;
      hg->n_rem = 0;
      hg->n_rem_lin = 0;
      uint8_t rem_qcnt[64];
      for (int i = 0; i < nq; i++) {
        QMask128 qm_rem = hg->eq_qmask_orig[i];
        uint32_t pmask = 0U;
        uint64_t smask = 0ULL;
        for (int a = 0; a < m; a++) {
          int pqi = (int)hg->chosen_qi_at[a];
          if (qm_get(qm_rem, pqi)) {
            pmask |= (1U << a);
            QMask128 qbit = qm_zero();
            qm_set(&qbit, pqi);
            qm_rem = qm_andnot(qm_rem, qbit);
          }
        }
        for (int s = 0; s < hg->n_span; s++) {
          int sqi = (int)hg->span_qi[s];
          if (qm_get(qm_rem, sqi)) {
            smask |= (1ULL << s);
            QMask128 qbit = qm_zero();
            qm_set(&qbit, sqi);
            qm_rem = qm_andnot(qm_rem, qbit);
          }
        }
        int qc = qm_popcnt(qm_rem);
        if (qc == 0) {
          uint64_t m0 = hg->eq_lm[i];
          uint64_t c0 = (uint64_t)((int)hg->eq_lc[i] ^ pure_parity64(m0 & hg->Z0));
          uint64_t ry0 = 0ULL, mc0 = 0ULL;
          for (int b = 0; b < ny; b++) if (pure_parity64(m0 & hg->Zy[b])) ry0 |= 1ULL << b;
          for (int a2 = 0; a2 < m; a2++) if (pure_parity64(m0 & hg->Zc[a2])) mc0 |= 1ULL << a2;
          uint32_t dep_c = pmask;
          uint64_t sm_tmp = smask;
          while (sm_tmp) {
            int s = pure_lsb64(sm_tmp); sm_tmp &= sm_tmp - 1ULL;
            dep_c |= hg->q1_c[(int)hg->span_qi[s]];
          }
          int rdep = dep_c ? pure_msb32(dep_c) : -1;
          int idx = hg->n_rem_lin++;
          hg->rem_lin_eq[idx] = (uint8_t)i;
          hg->rem_lin_pmask[idx] = pmask;
          hg->rem_lin_smask[idx] = smask;
          hg->rem_lin_base[idx] = ry0 | (mc0 << ny) | (c0 << (ny + m));
          hg->rem_lin_next[idx] = hg->depth_lin_head[rdep + 1];
          hg->depth_lin_head[rdep + 1] = (int8_t)idx;
          continue;
        }
        hg->eq_qmask[i] = qm_rem;
        hg->rem_peel_mask[i] = pmask;
        hg->rem_peel_smask[i] = smask;
        hg->lm_0[i] = (uint8_t)((int)hg->eq_lc[i] ^ pure_parity64(hg->eq_lm[i] & hg->Z0));
        uint32_t ym = 0U, cm = 0U;
        for (int b = 0; b < ny; b++) if (pure_parity64(hg->eq_lm[i] & hg->Zy[b])) ym |= 1U << b;
        for (int a = 0; a < m; a++)  if (pure_parity64(hg->eq_lm[i] & hg->Zc[a])) cm |= 1U << a;
        hg->lm_y[i] = ym; hg->lm_c[i] = cm;
        int pos = hg->n_rem++;
        while (pos > 0 && rem_qcnt[pos - 1] > (uint8_t)qc) {
          hg->rem_eq[pos] = hg->rem_eq[pos - 1];
          rem_qcnt[pos] = rem_qcnt[pos - 1];
          pos--;
        }
        hg->rem_eq[pos] = (uint8_t)i;
        rem_qcnt[pos] = (uint8_t)qc;
      }
      uint64_t hg_proj = sh_mul_u64((uint64_t)((m << 1) + (n_live_q << 1) + hg->n_rem + hg->n_rem_lin), (uint64_t)(n_red + 1));
      uint64_t hg_qsub = sh_mul_u64((uint64_t)nq, (uint64_t)m);
      ops_add(cat, 1600ULL + (hg_proj << 3) + (hg_qsub << 2), 0ULL);
      hg->m = m; hg->m_eq = m_eq; hg->ny = ny; hg->n_red = n_red;
      hg->y_mask = (1ULL << ny) - 1ULL;
      hg->c_mask = (1U << m) - 1U;
      uint64_t piv_row[32]; memset(piv_row, 0, sizeof(piv_row));
      uint32_t piv_has_root = 0U;
      uint32_t c_con_mask[64]; memset(c_con_mask, 0, sizeof(c_con_mask));
      uint8_t c_con_rhs[64]; memset(c_con_rhs, 0, sizeof(c_con_rhs));
      int n_ccon_root = 0, root_bad = 0;
      uint64_t root_ops = 0ULL;
      for (int k = (int)hg->depth_lin_head[0]; k >= 0 && !root_bad; k = (int)hg->rem_lin_next[k]) {
        uint64_t v = hg->rem_lin_base[k];
        uint64_t sm = hg->rem_lin_smask[k];
        while (sm) {
          int s = pure_lsb64(sm); sm &= sm - 1ULL;
          if (hg->q1_0[(int)hg->span_qi[s]]) v ^= hg->span_aug_q2[s];
          root_ops += 8ULL;
        }
        while (1) {
          uint32_t lhs = (uint32_t)(v & hg->y_mask);
          if (!lhs) {
            uint32_t cm = (uint32_t)((v >> ny) & hg->c_mask);
            uint8_t rc = (uint8_t)((v >> (ny + m)) & 1ULL);
            root_ops += 12ULL;
            if (cm == 0U) { if (rc != 0U) root_bad = 1; }
            else if (n_ccon_root < 64) { c_con_mask[n_ccon_root] = cm; c_con_rhs[n_ccon_root] = rc; n_ccon_root++; }
            break;
          }
          root_ops += 16ULL;
          int msb = pure_msb32(lhs);
          if ((piv_has_root >> msb) & 1U) v ^= piv_row[msb];
          else { piv_row[msb] = v; piv_has_root |= 1U << msb; break; }
        }
      }
      if (root_ops) ops_add(OPCAT_DFS, root_ops, 0ULL);
      hg->lb_cnt = 0;
      if (!root_bad) {
        dfs_halfgap(0, 0U, hg->Z0, piv_row, piv_has_root, c_con_mask, c_con_rhs, n_ccon_root, tgt);
      }
      if (tgt->found == 2) tgt->found = 0;
      if (!tgt->found && !g_ops_limit_hit && hg->lb_cnt > 0) flush_leaf_batch256(tgt);
      if (tgt->found == 2) tgt->found = 0;
      if (!probe_out && !g_ops_limit_hit && !tgt->found && hg->r2q_cnt > 0) flush_r2_keccak_bs256(tgt);
      if (tgt->found) return 1;
    }
  }
  if (!probe_out && tgt && !g_ops_limit_hit && !tgt->found && hg->r2q_cnt > 0) {
    flush_r2_keccak_bs256(tgt);
  }
  return (tgt && tgt->found) ? 1 : 0;
}

/* ==================== 7. Deterministic F_6cpC(x) Step, Full-Scale L=1 VOW Controller & Freestanding Entry ==================== */
/* 256-way bit-sliced 6-round M_1 Keccak + early-exit 10-condition capacity pre-filter
 * Evaluates ctr = (ctr_base | k) for k = 0..255 ((ctr_base & 255ULL) == 0ULL) inside g_ws.m1 (0 B extra .bss!) */
static void keccak_L_fused_bs256(const Vec256 A[1600], Vec256 B[1600], Vec256 C[320], int cat) {
  for (int x = 0; x < 5; x++) {
    int x0 = x << 6, x1 = (x + 5) << 6, x2 = (x + 10) << 6, x3 = (x + 15) << 6, x4 = (x + 20) << 6;
    int cb = x << 6;
    for (int z = 0; z < 64; z++) {
      Vec256 t = A[x0 + z];
      v256_xor(&t, &A[x1 + z]);
      v256_xor(&t, &A[x2 + z]);
      v256_xor(&t, &A[x3 + z]);
      v256_xor(&t, &A[x4 + z]);
      C[cb + z] = t;
    }
  }
  for (int x = 0; x < 5; x++) {
    int cm = ((int)MOD5[x + 4]) << 6;
    int cp = ((int)MOD5[x + 1]) << 6;
    int s0 = x, s1 = x + 5, s2 = x + 10, s3 = x + 15, s4 = x + 20;
    int d0 = ((int)KECCAK_PI_DST[s0]) << 6, r0 = (int)KECCAK_RHO[s0];
    int d1 = ((int)KECCAK_PI_DST[s1]) << 6, r1 = (int)KECCAK_RHO[s1];
    int d2 = ((int)KECCAK_PI_DST[s2]) << 6, r2 = (int)KECCAK_RHO[s2];
    int d3 = ((int)KECCAK_PI_DST[s3]) << 6, r3 = (int)KECCAK_RHO[s3];
    int d4 = ((int)KECCAK_PI_DST[s4]) << 6, r4 = (int)KECCAK_RHO[s4];
    s0 <<= 6; s1 <<= 6; s2 <<= 6; s3 <<= 6; s4 <<= 6;
    for (int z = 0; z < 64; z++) {
      Vec256 d;
      v256_xor_out(&d, &C[cm + z], &C[cp + ((z + 63) & 63)]);
      v256_xor_out(&B[d0 + ((z + r0) & 63)], &A[s0 + z], &d);
      v256_xor_out(&B[d1 + ((z + r1) & 63)], &A[s1 + z], &d);
      v256_xor_out(&B[d2 + ((z + r2) & 63)], &A[s2 + z], &d);
      v256_xor_out(&B[d3 + ((z + r3) & 63)], &A[s3 + z], &d);
      v256_xor_out(&B[d4 + ((z + r4) & 63)], &A[s4 + z], &d);
    }
  }
  ops_add(cat, 12480ULL, 8960ULL);
}
static void keccak_chi_iota_out_bs256(const Vec256 B[1600], Vec256 A[1600], int r, int cat) {
  for (int y = 0; y < 5; y++) {
    int o = (y << 2) + y;
    int l0 = o << 6, l1 = (o + 1) << 6, l2 = (o + 2) << 6, l3 = (o + 3) << 6, l4 = (o + 4) << 6;
    for (int z = 0; z < 64; z++) {
      Vec256 b0 = B[l0 + z], b1 = B[l1 + z], b2 = B[l2 + z], b3 = B[l3 + z], b4 = B[l4 + z];
      for (int w = 0; w < 4; w++) {
        A[l0 + z].w[w] = b0.w[w] ^ ((~b1.w[w]) & b2.w[w]);
        A[l1 + z].w[w] = b1.w[w] ^ ((~b2.w[w]) & b3.w[w]);
        A[l2 + z].w[w] = b2.w[w] ^ ((~b3.w[w]) & b4.w[w]);
        A[l3 + z].w[w] = b3.w[w] ^ ((~b4.w[w]) & b0.w[w]);
        A[l4 + z].w[w] = b4.w[w] ^ ((~b0.w[w]) & b1.w[w]);
      }
    }
  }
  uint64_t rc = KECCAK_RC[r];
  for (int z = 0; z < 64; z++) {
    if ((rc >> z) & 1ULL) {
      A[z].w[0] = ~A[z].w[0]; A[z].w[1] = ~A[z].w[1];
      A[z].w[2] = ~A[z].w[2]; A[z].w[3] = ~A[z].w[3];
    }
  }
  ops_add(cat, 8800ULL, 8096ULL);
}
static void compute_m1_batch256(const uint64_t x_in[4], uint64_t ctr_base, Vec256 *pass_out) {
  Vec256 *A = g_ws.m1.A;
  Vec256 *B = g_ws.m1.B;
  Vec256 *C = g_ws.m1.C;
  Vec256 zvec = {{0ULL, 0ULL, 0ULL, 0ULL}};
  Vec256 ovec = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
  for (int l = 0; l < 4; l++) {
    uint64_t xv = x_in[l], sv = g_run_salt[l];
    int lb0 = l << 6, lb1 = (5 + l) << 6;
    for (int z = 0; z < 64; z++) {
      A[lb0 + z] = ((xv >> z) & 1ULL) ? ovec : zvec;
      A[lb1 + z] = ((sv >> z) & 1ULL) ? ovec : zvec;
    }
  }
  for (int z = 0; z < 8; z++)  A[(4 << 6) + z] = g_lin8[1U << z];
  for (int z = 8; z < 64; z++) A[(4 << 6) + z] = ((ctr_base >> z) & 1ULL) ? ovec : zvec;
  ops_add(OPCAT_P1, 2304ULL, 576ULL);
  /* Sparse Round-0 L (A[9..24] == 0) */
  for (int x = 0; x < 4; x++) {
    int x0 = x << 6, x1 = (x + 5) << 6, cb = x << 6;
    for (int z = 0; z < 64; z++) v256_xor_out(&C[cb + z], &A[x0 + z], &A[x1 + z]);
  }
  for (int z = 0; z < 64; z++) C[(4 << 6) + z] = A[(4 << 6) + z];
  for (int x = 0; x < 5; x++) {
    int cm = ((int)MOD5[x + 4]) << 6;
    int cp = ((int)MOD5[x + 1]) << 6;
    for (int z = 0; z < 64; z++) {
      Vec256 d;
      v256_xor_out(&d, &C[cm + z], &C[cp + ((z + 63) & 63)]);
      for (int y = 0; y < 5; y++) {
        int src = ((y << 2) + y) + x;
        int dst = ((int)KECCAK_PI_DST[src]) << 6;
        int dz  = (z + (int)KECCAK_RHO[src]) & 63;
        if (src < 9) v256_xor_out(&B[dst + dz], &A[(src << 6) + z], &d);
        else         B[dst + dz] = d;
      }
    }
  }
  ops_add(OPCAT_P1, 8384ULL, 4864ULL);
  /* Rounds 0..4 chi_iota + Rounds 1..5 fused L */
  for (int r = 0; r < 5; r++) {
    keccak_chi_iota_out_bs256(B, A, r, OPCAT_P1);
    keccak_L_fused_bs256(A, B, C, OPCAT_P1);
  }
  /* Round 5 capacity-only chi + dcap fold directly into C[0..255] (lanes 17..24: lo ^ hi) */
  {
    int l15 = 15 << 6, l16 = 16 << 6, l17 = 17 << 6, l18 = 18 << 6, l19 = 19 << 6;
    for (int z = 0; z < 32; z++) {
      int zh = z + 32;
      Vec256 b0 = B[l15+z], b1 = B[l16+z], b2 = B[l17+z], b3 = B[l18+z], b4 = B[l19+z];
      Vec256 h0 = B[l15+zh], h1 = B[l16+zh], h2 = B[l17+zh], h3 = B[l18+zh], h4 = B[l19+zh];
      for (int w = 0; w < 4; w++) {
        C[0 + z].w[w]  = (b2.w[w] ^ ((~b3.w[w]) & b4.w[w])) ^ (h2.w[w] ^ ((~h3.w[w]) & h4.w[w]));
        C[32 + z].w[w] = (b3.w[w] ^ ((~b4.w[w]) & b0.w[w])) ^ (h3.w[w] ^ ((~h4.w[w]) & h0.w[w]));
        C[64 + z].w[w] = (b4.w[w] ^ ((~b0.w[w]) & b1.w[w])) ^ (h4.w[w] ^ ((~h0.w[w]) & h1.w[w]));
      }
    }
    int l20 = 20 << 6, l21 = 21 << 6, l22 = 22 << 6, l23 = 23 << 6, l24 = 24 << 6;
    for (int z = 0; z < 32; z++) {
      int zh = z + 32;
      Vec256 b0 = B[l20+z], b1 = B[l21+z], b2 = B[l22+z], b3 = B[l23+z], b4 = B[l24+z];
      Vec256 h0 = B[l20+zh], h1 = B[l21+zh], h2 = B[l22+zh], h3 = B[l23+zh], h4 = B[l24+zh];
      for (int w = 0; w < 4; w++) {
        C[96  + z].w[w] = (b0.w[w] ^ ((~b1.w[w]) & b2.w[w])) ^ (h0.w[w] ^ ((~h1.w[w]) & h2.w[w]));
        C[128 + z].w[w] = (b1.w[w] ^ ((~b2.w[w]) & b3.w[w])) ^ (h1.w[w] ^ ((~h2.w[w]) & h3.w[w]));
        C[160 + z].w[w] = (b2.w[w] ^ ((~b3.w[w]) & b4.w[w])) ^ (h2.w[w] ^ ((~h3.w[w]) & h4.w[w]));
        C[192 + z].w[w] = (b3.w[w] ^ ((~b4.w[w]) & b0.w[w])) ^ (h3.w[w] ^ ((~h4.w[w]) & h0.w[w]));
        C[224 + z].w[w] = (b4.w[w] ^ ((~b0.w[w]) & b1.w[w])) ^ (h4.w[w] ^ ((~h0.w[w]) & h1.w[w]));
      }
    }
  }
  ops_add(OPCAT_P1, 3072ULL, 2688ULL);
  g_stats.keccak_6r += 256ULL;
  g_stats.r0_cap_checks += 256ULL;
  Vec256 alive = ovec;
  uint64_t cap_xors = 0ULL, cap_chks = 0ULL;
  for (int ci = 0; ci < g_n_cap_conds; ci++) {
    if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
    cap_chks++;
    Vec256 p = g_cap_cond_rhs[ci] ? ovec : zvec;
    for (int mw = 0; mw < 4; mw++) {
      uint64_t m = g_cap_cond_mask[ci][mw];
      int base_b = mw << 6;
      while (m) {
        int b = pure_lsb64(m); m &= m - 1ULL;
        v256_xor(&p, &C[base_b + b]);
        cap_xors++;
      }
    }
    alive.w[0] &= ~p.w[0]; alive.w[1] &= ~p.w[1];
    alive.w[2] &= ~p.w[2]; alive.w[3] &= ~p.w[3];
  }
  uint64_t w_cap = (cap_xors << 1) + (cap_chks << 1) + 2ULL;
  uint64_t s_cap = (cap_xors << 2) + (cap_chks << 4) + 16ULL;
  ops_add(OPCAT_P1, s_cap + w_cap, w_cap);
    *pass_out = alive;
}
static void compute_m1_state(const uint64_t x_in[4], uint64_t ctr, uint64_t S1[25]) {
  for (int i = 0; i < 25; i++) S1[i] = 0ULL;
  S1[0] = x_in[0]; S1[1] = x_in[1]; S1[2] = x_in[2]; S1[3] = x_in[3];
  S1[4] = ctr;
  S1[5] = g_run_salt[0]; S1[6] = g_run_salt[1]; S1[7] = g_run_salt[2]; S1[8] = g_run_salt[3];
  keccak_f1600_rounds(S1, 0, 6);
  g_stats.keccak_6r++;
  ops_add(OPCAT_P1, C6_REF_OPS + 25ULL, 0ULL);
}
static int check_s1_cap_conds(const uint64_t S1[25]) {
  g_stats.r0_cap_checks++;
  uint64_t dcap[4];
  for (int i = 0; i < 4; i++) {
    uint64_t dlo = (S1[17 + (i << 1)] ^ (S1[17 + (i << 1)] >> 32)) & 0xFFFFFFFFULL;
    uint64_t dhi = (S1[18 + (i << 1)] ^ (S1[18 + (i << 1)] >> 32)) & 0xFFFFFFFFULL;
    dcap[i] = dlo | (dhi << 32);
  }
  for (int ci = 0; ci < g_n_cap_conds; ci++) {
    uint64_t px = (dcap[0] & g_cap_cond_mask[ci][0]) ^ (dcap[1] & g_cap_cond_mask[ci][1])
          ^ (dcap[2] & g_cap_cond_mask[ci][2]) ^ (dcap[3] & g_cap_cond_mask[ci][3]);
    if ((uint8_t)pure_parity64(px) != g_cap_cond_rhs[ci]) {
      ops_add(OPCAT_P1, 32ULL + ((uint64_t)(ci + 1) << 4), 0ULL);
      return 0;
    }
  }
  ops_add(OPCAT_P1, 32ULL + ((uint64_t)g_n_cap_conds << 4), 0ULL);
  return 1;
}
static void materialize_271B_msg(const uint64_t x_st[4], uint64_t ctr,
                const uint64_t S1[25], const uint64_t A0[25],
                uint8_t msg_out[271]) {
  memset(msg_out, 0, 271);
  uint64_t b1[9] = { x_st[0], x_st[1], x_st[2], x_st[3], ctr,
           g_run_salt[0], g_run_salt[1], g_run_salt[2], g_run_salt[3] };
  for (int l = 0; l < 9; l++) {
    int off = l << 3;
    for (int b = 0; b < 8; b++) msg_out[off + b] = (uint8_t)((b1[l] >> (b << 3)) & 0xFFULL);
  }
  for (int l = 0; l < 17; l++) {
    uint64_t m2w = A0[l] ^ S1[l];
    int off = 136 + (l << 3);
    int nb = (l == 16) ? 7 : 8;
    for (int b = 0; b < nb; b++) msg_out[off + b] = (uint8_t)((m2w >> (b << 3)) & 0xFFULL);
  }
  ops_add(OPCAT_KECCAK, 650ULL, 0ULL);
}
static void canonicalize_md_mu_rref(void) {
  uint64_t scans = 0ULL, swaps_md = 0ULL, xors_md = 0ULL, swaps_mu = 0ULL, xors_mu = 0ULL;
  int pr = 0;
  for (int col = g_n_db_vars - 1; col >= 0 && pr < g_n_md; col--) {
    int cw = col >> 6;
    uint64_t cm = 1ULL << (col & 63);
    int found = -1;
    for (int r = pr; r < g_n_md; r++) {
      scans++;
      if (g_md[r][cw] & cm) { found = r; break; }
    }
    if (found < 0) continue;
    if (found != pr) {
      swaps_md++;
      for (int w = 0; w < MD_WORDS; w++) {
        uint64_t t = g_md[pr][w]; g_md[pr][w] = g_md[found][w]; g_md[found][w] = t;
      }
    }
    for (int r = 0; r < g_n_md; r++) {
      scans++;
      if (r != pr && (g_md[r][cw] & cm)) {
        xors_md++;
        Vec256 *dst = (Vec256 *)(void *)g_md[r];
        const Vec256 *src = (const Vec256 *)(const void *)g_md[pr];
        v256_xor(&dst[0], &src[0]); v256_xor(&dst[1], &src[1]);
        v256_xor(&dst[2], &src[2]); v256_xor(&dst[3], &src[3]);
      }
    }
    g_md_basic[pr] = (int16_t)col;
    pr++;
  }
  pr = 0;
  for (int col = g_n_vars - 1; col >= 0 && pr < g_n_mu; col--) {
    int cw = col >> 6;
    uint64_t cm = 1ULL << (col & 63);
    int found = -1;
    for (int r = pr; r < g_n_mu; r++) {
      scans++;
      if (g_mu[r][cw] & cm) { found = r; break; }
    }
    if (found < 0) continue;
    if (found != pr) {
      swaps_mu++;
      for (int w = 0; w < MU_WORDS; w++) {
        uint64_t t = g_mu[pr][w]; g_mu[pr][w] = g_mu[found][w]; g_mu[found][w] = t;
      }
    }
    for (int r = 0; r < g_n_mu; r++) {
      scans++;
      if (r != pr && (g_mu[r][cw] & cm)) {
        xors_mu++;
        Vec256 *dst = (Vec256 *)(void *)g_mu[r];
        const Vec256 *src = (const Vec256 *)(const void *)g_mu[pr];
        for (int k = 0; k < 8; k++) v256_xor(&dst[k], &src[k]);
      }
    }
    g_mu_basic[pr] = (int16_t)col;
    pr++;
  }
  uint64_t w_ops = (xors_md << 4) + (xors_mu << 5);
  uint64_t s_ops = ((scans << 2) + scans)
         + ((swaps_md << 5) + (swaps_md << 4) + (swaps_md << 2))
         + ((swaps_mu << 6) + (swaps_mu << 5) + (swaps_mu << 2))
         + ((xors_md << 4) + (xors_md << 2))
         + ((xors_mu << 5) + (xors_mu << 2));
  ops_add(OPCAT_P1, s_ops, w_ops);
}
static int select_best_anchor_multitry(const uint64_t x_in[4], uint64_t *ctr_cursor,
                   int K_sat, uint64_t max_confl,
                   int w2_bias_mode, U128 ops_stop,
                   ProbeSummary *best_ps_out) {
  if (!g_in_f_step_rot0) canonicalize_md_mu_rref();
  uint64_t p1_start_ops = g_ops_total.lo;
  int found_any = 0, sat_cnt = 0;
  ProbeSummary best_ps;
  best_ps.good_fams = 0; best_ps.best_delta_eff = 999;
  best_ps.best_est_cost = ~0ULL; best_ps.second_est_cost = ~0ULL;
  best_ps.best_n_orig = 0; best_ps.best_n_red = 0;
  best_ps.best_nq = 99; best_ps.best_eqs_pas = 99;
  uint64_t best_score = ~0ULL;
  uint64_t best_meas_oph = ~0ULL;
  int is_full_search = (K_sat >= 256) ? 1 : 0;
  uint64_t p1_bud = (is_full_search && g_cfg_p1_budget_ops > 0ULL) ? g_cfg_p1_budget_ops : ~0ULL;
  uint64_t p1_hard = (p1_bud < (~0ULL >> 2)) ? (p1_bud << 1) : ~0ULL;
  uint64_t tail_oph_cap = (g_cfg_est_cost_th > 0ULL && g_cfg_est_cost_th < (~0ULL >> 2))
             ? (g_cfg_est_cost_th + (g_cfg_est_cost_th >> 1)) : ~0ULL;
  uint64_t start_ctr = ctr_cursor ? *ctr_cursor : 1ULL;
  if (start_ctr == 0ULL) start_ctr = 1ULL;
  uint64_t ctr = start_ctr;
  uint64_t ctr_base = start_ctr & ~255ULL;
  uint64_t ctr_end = ctr_base + 4294967296ULL;
  int early_done = 0;
  for (; ctr_base < ctr_end && (sat_cnt < K_sat || !found_any) && !early_done && !g_ops_limit_hit; ctr_base += 256ULL) {
    if (u128_ge(g_ops_total, ops_stop)) break;
    uint64_t p1_spent = g_ops_total.lo - p1_start_ops;
    if (found_any && (p1_spent >= p1_hard || (p1_spent >= p1_bud && best_meas_oph <= tail_oph_cap))) break;
    if (!found_any && ctr_base >= (1ULL << 24)) break;
    Vec256 m1_pass;
    compute_m1_batch256(x_in, ctr_base, &m1_pass);
    if (ctr_base < start_ctr) {
      int skip = (int)(start_ctr - ctr_base);
      for (int w = 0; w < 4; w++) {
        int rem = skip - (w << 6);
        if (rem >= 64) m1_pass.w[w] = 0ULL;
        else if (rem > 0) m1_pass.w[w] &= ~((1ULL << rem) - 1ULL);
      }
    }
    ctr = ctr_base + 256ULL;
    if ((m1_pass.w[0] | m1_pass.w[1] | m1_pass.w[2] | m1_pass.w[3]) == 0ULL) continue;
    for (int pw = 0; pw < 4 && (sat_cnt < K_sat || !found_any) && !early_done && !g_ops_limit_hit; pw++) {
      uint64_t pm = m1_pass.w[pw];
      while (pm && (sat_cnt < K_sat || !found_any) && !early_done && !g_ops_limit_hit) {
        int pb = pure_lsb64(pm);
        pm &= pm - 1ULL;
        uint64_t cur_ctr = ctr_base | (uint64_t)((pw << 6) | pb);
        ctr = cur_ctr + 1ULL;
        if (u128_ge(g_ops_total, ops_stop)) break;
        p1_spent = g_ops_total.lo - p1_start_ops;
        if (found_any && (p1_spent >= p1_hard || (p1_spent >= p1_bud && best_meas_oph <= tail_oph_cap))) break;
        uint64_t S1[25];
        compute_m1_state(x_in, cur_ctr, S1);
        if (!check_s1_cap_conds(S1)) continue;
        int strict_s1 = (K_sat >= 128 && found_any) ? 1 : 0;
        int min_nf = (found_any && strict_s1) ? g_cfg_r0f_min : 120;
        int max_w0 = (found_any && strict_s1) ? (536 - g_cfg_r0f_min + 12) : (536 - g_cfg_r0f_min + 48);
        uint64_t cur_confl = (found_any && is_full_search && g_cfg_fast_confl > 0ULL && g_cfg_fast_confl < max_confl)
                 ? g_cfg_fast_confl : max_confl;
        int min_good_fams = (found_any && strict_s1 && K_sat >= 256) ? 2 : 1;
        int m_target = (K_sat >= 256) ? g_cfg_p1_msol : 1;
        if (m_target < 1) m_target = 1;
        int keep_fb = (!found_any || !strict_s1) ? 1 : 0;
        int n_sat_s1 = 0;
        int n_kept = phase1_solve_r0_batch(S1, cur_ctr, cur_confl, w2_bias_mode,
                         m_target, max_w0, keep_fb, &n_sat_s1);
        if (n_sat_s1 <= 0) continue;
        sat_cnt++;
        if (n_kept <= 0) continue;
        uint8_t pad_b = (uint8_t)((0x86ULL ^ ((S1[16] >> 56) & 0xFFULL)) & 0xFFULL);
        for (int bi = 0; bi < n_kept && !g_ops_limit_hit; bi++) {
          if (u128_ge(g_ops_total, ops_stop)) break;
          int cand_w0  = (int)g_p1_batch_w0[bi];
          int cand_dw2 = (int)g_p1_batch_dw2[bi];
          int cur_min_nf = min_nf;
          if (cand_w0 > max_w0) {
            if (found_any && strict_s1) continue;
            cur_min_nf = 120;
          }
          for (int l = 0; l < 25; l++) {
            g_cur_r0.S1[l]  = S1[l];
            g_cur_r0.dB0[l] = g_p1_batch_dB0[bi][l];
          }
          g_cur_r0.pad_b     = pad_b;
          g_cur_r0.ctr       = cur_ctr;
          g_cur_r0.w0        = cand_w0;
          g_cur_r0.n_w2      = 0;
          g_cur_r0.n_dead_w2 = cand_dw2;
          keccak_L_inv32(g_cur_r0.dB0, g_cur_r0.dA0);
          ops_add(OPCAT_P1, 2500ULL, 0ULL);
          /* Only apply rk_w2 pre-gate if explicitly tightened (g_cfg_w2rk_margin < 50);
           default 99 disables hard rk_w2 rejection since nullspace+probe8 is <0.5% of P1 ops! */
          int max_rk_minus_nf = 999;
          if (g_cfg_w2rk_margin < 50 && found_any && strict_s1 && is_full_search) {
            max_rk_minus_nf = -162;
            if (best_meas_oph < ~0ULL && best_ps.best_delta_eff <= 14) {
              int dyn_rk = best_ps.best_delta_eff - 183 + g_cfg_w2rk_margin;
              if (dyn_rk < max_rk_minus_nf) max_rk_minus_nf = dyn_rk;
            }
          }
          if (!phase2_build_base_nullspace_ex(OPCAT_P1, cur_min_nf, max_rk_minus_nf)) continue;
          uint64_t btag = (uint64_t)bi;
          PureRng prng;
          prng.s[0] = S1[0] ^ btag ^ 0x6A09E667F3BCC908ULL;
          prng.s[1] = S1[1] ^ (btag << 13) ^ 0xBB67AE8584CAA73BULL;
          prng.s[2] = S1[2] ^ 0x3C6EF372FE94F82BULL;
          prng.s[3] = S1[3] ^ 0xA54FF53A5F1D36F1ULL;
          if ((prng.s[0] | prng.s[1] | prng.s[2] | prng.s[3]) == 0ULL) prng.s[0] = 1ULL;
          ProbeSummary ps;
          g_stats.r0_probes++;
          phase2_scan_families(&prng, 8ULL, ops_stop, NULL, &ps);
          if (ps.good_fams < min_good_fams) continue;
          int max_deff_micro = 24;
          if (found_any && best_meas_oph < ~0ULL) {
            max_deff_micro = (best_ps.best_delta_eff + 3 < 19) ? (best_ps.best_delta_eff + 3) : 19;
            if (best_meas_oph <= 8000ULL && max_deff_micro > 16) max_deff_micro = 16;
          }
          uint64_t meas_oph = ~0ULL;
          int do_micro = (K_sat >= 256 && ps.good_fams >= 2 && ps.best_delta_eff <= max_deff_micro && !g_ops_limit_hit);
          if (do_micro) {
            PureRng mrng;
            mrng.s[0] = S1[0] ^ btag ^ 0xD1B54A32D192ED03ULL;
            mrng.s[1] = S1[1] ^ (btag << 13) ^ 0x94D049BB133111EBULL;
            mrng.s[2] = S1[2] ^ 0xBF58476D1CE4E5B9ULL;
            mrng.s[3] = S1[3] ^ 0x517CC1B727220A95ULL;
            if ((mrng.s[0] | mrng.s[1] | mrng.s[2] | mrng.s[3]) == 0ULL) mrng.s[0] = 1ULL;
            DfsTarget mtgt;
            memset(&mtgt, 0, sizeof(mtgt));
            mtgt.demo_mode = 2;
            mtgt.hit_limit = 8192ULL;
            mtgt.fam_hit_cap = 1024ULL;
            int prev_gap = g_cfg_max_gap_filter;
            int prev_cos = g_cfg_pas_cosets;
            int prev_try = g_cfg_n_try_pas;
            g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff);
            g_cfg_pas_cosets = 2;
            g_cfg_n_try_pas = 24;
            uint64_t op0 = g_ops_total.lo;
            phase2_scan_families(&mrng, 160ULL, ops_stop, &mtgt, NULL);
            uint64_t d_ops = g_ops_total.lo - op0;
            g_cfg_n_try_pas = prev_try;
            g_cfg_pas_cosets = prev_cos;
            g_cfg_max_gap_filter = prev_gap;
            if (mtgt.local_hits >= 8192ULL) {
              meas_oph = d_ops >> 13;
            } else if (mtgt.local_hits >= 512ULL) {
              meas_oph = div_u64_shift_bs(d_ops, mtgt.local_hits, OPCAT_P1);
              if (mtgt.local_hits < 4096ULL) meas_oph += (meas_oph >> 1);
            }
          }
          uint64_t score = (ps.good_fams >= 2 && ps.second_est_cost < ~0ULL)
                 ? ps.second_est_cost
                 : ps.best_est_cost;
          if (ps.good_fams < 6) {
            int pen_sh = 6 - ps.good_fams;
            score = (score < (~0ULL >> pen_sh)) ? (score << pen_sh) : (~0ULL - 1ULL);
          }
          int is_better = 0;
          if (!found_any) {
            is_better = 1;
          } else if (meas_oph < best_meas_oph) {
            is_better = 1;
          } else if (best_meas_oph == ~0ULL && meas_oph == ~0ULL) {
            if (ps.best_delta_eff < best_ps.best_delta_eff ||
              (ps.best_delta_eff == best_ps.best_delta_eff &&
              (score < best_score || (score == best_score && g_cur_r0.n_bfree > g_best_r0.n_bfree)))) {
              is_better = 1;
            }
          }
          if (is_better) {
            found_any = 1;
            best_score = score;
            if (meas_oph < best_meas_oph) best_meas_oph = meas_oph;
            best_ps = ps;
            g_best_r0 = g_cur_r0;
            if (K_sat >= 256 && g_cfg_est_cost_th > 0ULL && best_meas_oph < ~0ULL) {
              uint64_t cur_spent = g_ops_total.lo - p1_start_ops;
              uint64_t th_early = (g_cfg_est_cost_th >> 1) + (g_cfg_est_cost_th >> 2);
              uint64_t th_late  = g_cfg_est_cost_th + (g_cfg_est_cost_th >> 3);
              if (!is_full_search || p1_bud == ~0ULL) {
                if (best_ps.best_delta_eff <= 26 && best_meas_oph <= g_cfg_est_cost_th) { early_done = 1; break; }
              } else if (cur_spent < (p1_bud >> 2)) {
                if (best_ps.best_delta_eff <= 24 && best_meas_oph <= th_early) { early_done = 1; break; }
              } else if (cur_spent < ((p1_bud >> 1) + (p1_bud >> 3))) {
                if (best_ps.best_delta_eff <= 26 && best_meas_oph <= g_cfg_est_cost_th) { early_done = 1; break; }
              } else if (cur_spent < p1_bud) {
                if (best_ps.best_delta_eff <= 28 && best_meas_oph <= th_late) { early_done = 1; break; }
              } else {
                if (best_meas_oph <= tail_oph_cap) { early_done = 1; break; }
              }
            }
          }
        }
      }
    }
  }
  if (ctr_cursor) *ctr_cursor = ctr;
  if (best_ps_out) *best_ps_out = best_ps;
  if (!found_any || g_ops_limit_hit) return 0;
  g_cur_r0 = g_best_r0;
  return phase2_build_base_nullspace(OPCAT_P1, 120);
}
static int F_6cpC_step_ex(const uint64_t x_in[4], int demo_mode, int K_sat,
             uint64_t B_anc, int max_anc_rot, uint64_t s_cap_ops,
             uint64_t x_out[4], uint8_t msg_out[271], uint8_t dig_out[32]) {
  if (g_budget_exceeded) return 0;
  canonicalize_md_mu_rref();
  if (g_budget_exceeded) return 0;
  U128 prev_step_stop = g_ops_step_stop;
  U128 step_stop = (s_cap_ops == ~0ULL) ? g_ops_budget : u128_add64_sat(g_ops_total, s_cap_ops);
  g_ops_step_stop = u128_min(step_stop, g_ops_budget);
  ops_refresh_limit();
  uint64_t max_confl = g_cfg_max_confl;
  uint64_t ctr_cursor = 1ULL;
  int found = 0;
  for (int rot = 0; rot < max_anc_rot && !found && !g_ops_limit_hit; rot++) {
    g_cur_anc_rot = rot;
    if (rot > 0) g_stats.anc_rotations++;
    ProbeSummary best_ps;
    g_in_f_step_rot0 = (rot == 0) ? 1 : 0;
    int ok_sel = select_best_anchor_multitry(x_in, &ctr_cursor, K_sat, max_confl,
                         g_cfg_w2_bias_mode, g_ops_active_limit, &best_ps);
    g_in_f_step_rot0 = 0;
    if (!ok_sel) {
      break;
    }
    PureRng rng;
    rng.s[0] = g_cur_r0.S1[0] ^ 0x243F6A8885A308D3ULL;
    rng.s[1] = g_cur_r0.S1[1] ^ 0x13198A2E03707344ULL;
    rng.s[2] = g_cur_r0.S1[2] ^ 0xA4093822299F31D0ULL;
    rng.s[3] = g_cur_r0.S1[3] ^ 0x082EFA98EC4E6C89ULL;
    if ((rng.s[0] | rng.s[1] | rng.s[2] | rng.s[3]) == 0ULL) rng.s[0] = 1ULL;
    DfsTarget tgt;
    memset(&tgt, 0, sizeof(tgt));
    tgt.demo_mode = demo_mode;
    int prev_gap = g_cfg_max_gap_filter;
    g_cfg_max_gap_filter = (demo_mode == 1) ? 99 : compute_adaptive_gap_limit(best_ps.best_delta_eff);
    int ok_p2 = phase2_scan_families(&rng, B_anc, g_ops_active_limit, &tgt, NULL);
    g_cfg_max_gap_filter = prev_gap;
    if (ok_p2) {
      for (int l = 0; l < 4; l++) {
        uint64_t v = 0ULL;
        int off = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)tgt.dig_hit[off + b]) << (b << 3);
        x_out[l] = v;
      }
      if (msg_out) materialize_271B_msg(x_in, g_cur_r0.ctr, g_cur_r0.S1, tgt.A0_hit, msg_out);
      if (dig_out) memcpy(dig_out, tgt.dig_hit, 32);
      found = 1;
    }
  }
  if (!found && g_step_cap_hit && !g_budget_exceeded) g_stats.step_caps_hit++;
  g_cur_anc_rot = 0;
  g_ops_step_stop = prev_step_stop;
  ops_refresh_limit();
  return found;
}
typedef struct {
  int      demo_mode;
  int      prefix_bits;
  uint64_t dt_thresh;
  int      th_bits;
  uint64_t W_ckpt;
  uint64_t LRC_max;
  uint64_t max_trails;
  int      K_sat;
  uint64_t B_anc;
  int      max_anc_rot;
  uint64_t s_cap_ops;
  U128     n_budget;
} VowConfig;
static VowConfig vow_config_full(void) {
  VowConfig c;
  c.demo_mode   = 0;
  c.prefix_bits = 256;
  c.dt_thresh   = VOW_DT_FULL;
  c.th_bits     = (int)VOW_TH_BITS;
  c.W_ckpt      = VOW_W_FULL;
  c.LRC_max     = VOW_LRC_FULL;
  c.max_trails  = (uint64_t)DP_SLOTS;
  c.K_sat       = VOW_K_SAT_FULL;
  c.B_anc       = VOW_B_ANC_FULL;
  c.max_anc_rot = VOW_MAX_ANC_ROT;
  c.s_cap_ops   = VOW_S_CAP_FULL;
  c.n_budget.hi = VOW_N_BUDGET_FULL_HI;
  c.n_budget.lo = VOW_N_BUDGET_FULL_LO;
  return c;
}
#ifndef FREESTANDING_BUILD
static VowConfig vow_config_demo_prefix(int prefix_bits) {
  if (prefix_bits < 8) prefix_bits = 8;
  if (prefix_bits > 24) prefix_bits = 24;
  VowConfig c;
  c.demo_mode   = 1;
  c.prefix_bits = prefix_bits;
  c.dt_thresh   = 1ULL;
  c.th_bits     = 1;
  c.W_ckpt      = 2ULL;
  c.LRC_max     = 128ULL;
  c.max_trails  = 512ULL;
  c.K_sat       = 4;
  c.B_anc       = 512ULL;
  c.max_anc_rot = 4;
  c.s_cap_ops   = 5000000000ULL;
  c.n_budget.hi = 0ULL;
  c.n_budget.lo = 500000000000ULL;
  return c;
}
#endif
static inline void vow_project_state(const uint64_t raw[4], int prefix_bits, uint64_t out[4]) {
  if (prefix_bits >= 256) {
    out[0] = raw[0]; out[1] = raw[1]; out[2] = raw[2]; out[3] = raw[3];
  } else {
    uint64_t mask = (1ULL << prefix_bits) - 1ULL;
    uint64_t s = raw[0] & mask;
    out[0] = 0x202612106C704300ULL ^ s;
    out[1] = 0x9E3779B97F4A7C15ULL ^ (s << 21);
    out[2] = 0x94D049BB133111EBULL ^ (s << 43);
    out[3] = 0x517CC1B727220A95ULL ^ (s << 11);
  }
  ops_add(OPCAT_DP, 10ULL, 0ULL);
}
static inline void vow_start_state(uint32_t trail_id, int prefix_bits, uint64_t out[4]) {
  uint64_t raw[4];
  uint64_t tid = (uint64_t)trail_id;
  raw[0] = (0x202612105A000000ULL + tid) ^ g_dp_salt[0];
  raw[1] = (0x9E3779B97F4A7C15ULL ^ (tid << 17)) ^ g_dp_salt[1];
  raw[2] = (0x94D049BB133111EBULL ^ (tid << 33)) ^ g_dp_salt[2];
  raw[3] = (0x517CC1B727220A95ULL ^ (tid << 7)) ^ g_dp_salt[3];
  vow_project_state(raw, prefix_bits, out);
}
static inline int vow_state_eq(const uint64_t a[4], const uint64_t b[4], int prefix_bits) {
  ops_add(OPCAT_DP, 8ULL, 0ULL);
  if (prefix_bits >= 256) {
    return (a[0] == b[0] && a[1] == b[1] && a[2] == b[2] && a[3] == b[3]);
  }
  uint64_t mask = (1ULL << prefix_bits) - 1ULL;
  return ((a[0] ^ b[0]) & mask) == 0ULL;
}
static void vow_mix_dp(const uint64_t x[4], uint64_t m[4]) {
  uint64_t st[25];
  for (int i = 0; i < 25; i++) st[i] = 0ULL;
  for (int i = 0; i < 4; i++) {
    st[i] = x[i];
    st[4 + i] = g_dp_salt[i];
  }
  st[8] = 0x2026121144504D58ULL;
  keccak_f1600_rounds(st, 0, 6);
  for (int i = 0; i < 4; i++) m[i] = st[i];
  ops_add(OPCAT_DP, C6_REF_OPS + 32ULL, 0ULL);
}
static inline int vow_is_dp(const uint64_t x[4], const VowConfig *cfg) {
  uint64_t m[4];
  vow_mix_dp(x, m);
  ops_add(OPCAT_DP, 8ULL, 0ULL);
  if (cfg->prefix_bits >= 256) {
    return ((m[2] & 3ULL) == 0ULL && m[1] < cfg->dt_thresh) ? 1 : 0;
  }
  uint64_t mask = (1ULL << cfg->th_bits) - 1ULL;
  return ((m[0] & mask) < cfg->dt_thresh) ? 1 : 0;
}
static inline uint32_t vow_dp_slot_index(const uint64_t x[4]) {
  uint64_t m[4];
  vow_mix_dp(x, m);
  uint32_t sub12 = (uint32_t)(m[0] & 4095ULL);
  uint64_t s0 = m[0] >> 12;
  uint64_t s1 = m[2] >> 2;
  uint64_t s2 = m[3] >> 44;
  uint32_t hi19 = 0U;
  int got = 0;
  for (int k = 0; k < 10; k++) {
    uint32_t v5 = (uint32_t)(s0 & 31ULL);
    s0 >>= 5;
    if (v5 < 19U) { hi19 = v5; got = 1; break; }
  }
  if (!got) {
    for (int k = 0; k < 12; k++) {
      uint32_t v5 = (uint32_t)(s1 & 31ULL);
      s1 >>= 5;
      if (v5 < 19U) { hi19 = v5; got = 1; break; }
    }
  }
  if (!got) {
    for (int k = 0; k < 3; k++) {
      uint32_t v5 = (uint32_t)(s2 & 31ULL);
      s2 >>= 5;
      if (v5 < 19U) { hi19 = v5; break; }
    }
  }
  ops_add(OPCAT_DP, 28ULL, 0ULL);
  return (hi19 << 12) | sub12;
}
static inline uint64_t vow_dp_tag44(const uint64_t x[4], int prefix_bits) {
  uint64_t m[4];
  (void)prefix_bits;
  vow_mix_dp(x, m);
  return m[3] & VOW_TAG44_MASK;
}
static inline uint64_t vow_dp_pack64(uint32_t trail_id, uint64_t tag44) {
  return (((uint64_t)(trail_id & 0xFFFFFU)) << 44) | (tag44 & VOW_TAG44_MASK);
}
static int vow_step_once(const uint64_t x_in[4], const VowConfig *cfg,
            uint64_t x_out[4], uint8_t msg_out[271], uint8_t dig_out[32]) {
  uint64_t raw_out[4];
  if (!F_6cpC_step_ex(x_in, cfg->demo_mode, cfg->K_sat, cfg->B_anc, cfg->max_anc_rot,
            cfg->s_cap_ops, raw_out, msg_out, dig_out)) {
    return 0;
  }
  vow_project_state(raw_out, cfg->prefix_bits, x_out);
  return 1;
}
static int run_vow_controller_seeded(const VowConfig *cfg,
                  const uint64_t coins_run[4], const uint64_t coins_dp[4],
                  uint8_t m_a_out[271], uint8_t m_b_out[271],
                  uint8_t d_a_out[32], uint8_t d_b_out[32],
                  uint64_t *evals_out, uint64_t *la_out, uint64_t *lb_out) {
  memset(g_dp_table, 0, sizeof(g_dp_table));
  ops_add(OPCAT_INIT, (uint64_t)DP_WORDS, (uint64_t)DP_WORDS);
  draw_fresh_random256(g_run_salt, coins_run);
  draw_fresh_random256(g_dp_salt, coins_dp);
  g_ops_budget = (cfg->prefix_bits >= 256) ? u128_sub64_zero(cfg->n_budget, VOW_BUDGET_GUARD_OPS) : cfg->n_budget;
  g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL;
  ops_refresh_limit();
  uint64_t evals = 0ULL;
  uint32_t dp_filled = 0U;
  for (uint32_t tid = 1U; (uint64_t)tid <= cfg->max_trails && dp_filled < (DP_SLOTS - 1U) && !g_budget_exceeded; tid++) {
    uint64_t cur[4], nxt[4];
    vow_start_state(tid, cfg->prefix_bits, cur);
    for (int i = 0; i < 4; i++) g_vow_ckpt_x[0][i] = cur[i];
    g_vow_ckpt_s[0] = 0ULL;
    uint32_t n_ckpt = 1U;
    uint64_t ckpt_rem = cfg->W_ckpt;
    for (uint64_t len = 1ULL; len <= cfg->LRC_max && !g_budget_exceeded; len++) {
      if (!vow_step_once(cur, cfg, nxt, NULL, NULL)) break;
      evals++;
      for (int i = 0; i < 4; i++) cur[i] = nxt[i];
      if (ckpt_rem > 0ULL) ckpt_rem--;
      if (ckpt_rem == 0ULL) {
        ckpt_rem = cfg->W_ckpt;
        if (n_ckpt < VOW_J_CKPT) {
          for (int i = 0; i < 4; i++) g_vow_ckpt_x[n_ckpt][i] = cur[i];
          g_vow_ckpt_s[n_ckpt] = len;
          n_ckpt++;
        }
      }
      if (vow_is_dp(cur, cfg)) {
        uint32_t slot = vow_dp_slot_index(cur);
        uint64_t tag44 = vow_dp_tag44(cur, cfg->prefix_bits);
        for (uint32_t pr = 0U; pr < DP_SLOTS && !g_budget_exceeded; pr++) {
          ops_add(OPCAT_DP, 8ULL, 0ULL);
          g_stats.dp_probes++;
          uint64_t entry = g_dp_table[slot];
          if (entry == 0ULL) {
            if (dp_filled < (DP_SLOTS - 1U)) {
              g_dp_table[slot] = vow_dp_pack64(tid, tag44);
              ops_add(OPCAT_DP, 8ULL, 0ULL);
              dp_filled++;
              g_stats.dp_inserts++;
            }
            break;
          }
          if ((entry & VOW_TAG44_MASK) == tag44) {
            uint32_t tid_a = (uint32_t)((entry >> 44) & 0xFFFFFU);
            if (tid_a == tid) break;
            if (tid_a != 0U) {
              uint64_t xa[4], xna[4];
              vow_start_state(tid_a, cfg->prefix_bits, xa);
              uint64_t la = 0ULL;
              int matched_a = 0;
              for (uint64_t s = 1ULL; s <= cfg->LRC_max && !g_budget_exceeded; s++) {
                if (!vow_step_once(xa, cfg, xna, NULL, NULL)) break;
                evals++;
                for (int i = 0; i < 4; i++) xa[i] = xna[i];
                if (vow_state_eq(xa, cur, cfg->prefix_bits)) { la = s; matched_a = 1; break; }
              }
              if (matched_a && !g_budget_exceeded) {
                uint64_t lb = len;
                uint64_t target_a = (la > lb) ? (la - lb) : 0ULL;
                uint64_t target_b = (lb > la) ? (lb - la) : 0ULL;
                uint64_t rem = (la < lb) ? la : lb;
                uint64_t xb[4], xnb[4];
                uint32_t best_c = 0U;
                for (uint32_t c = 0U; c < n_ckpt; c++) {
                  if (g_vow_ckpt_s[c] <= target_b) best_c = c;
                }
                for (int i = 0; i < 4; i++) xb[i] = g_vow_ckpt_x[best_c][i];
                for (uint64_t s = g_vow_ckpt_s[best_c]; s < target_b && !g_budget_exceeded; s++) {
                  if (!vow_step_once(xb, cfg, xnb, NULL, NULL)) break;
                  evals++;
                  for (int i = 0; i < 4; i++) xb[i] = xnb[i];
                }
                vow_start_state(tid_a, cfg->prefix_bits, xa);
                for (uint64_t s = 0ULL; s < target_a && !g_budget_exceeded; s++) {
                  if (!vow_step_once(xa, cfg, xna, NULL, NULL)) break;
                  evals++;
                  for (int i = 0; i < 4; i++) xa[i] = xna[i];
                }
                if (!g_budget_exceeded && !vow_state_eq(xa, xb, cfg->prefix_bits)) {
                  for (uint64_t step = 0ULL; step <= rem && !g_budget_exceeded; step++) {
                    if (!vow_step_once(xa, cfg, xna, m_a_out, d_a_out)) break;
                    if (!vow_step_once(xb, cfg, xnb, m_b_out, d_b_out)) break;
                    evals += 2ULL;
                    if (vow_state_eq(xna, xnb, cfg->prefix_bits)) {
                      uint8_t chk_a[32], chk_b[32];
                      sha3_256_2block_271B_6r(m_a_out, chk_a);
                      sha3_256_2block_271B_6r(m_b_out, chk_b);
                      int diff_m  = (memcmp(m_a_out, m_b_out, 271) != 0);
                      int match_a = (memcmp(chk_a, d_a_out, 32) == 0);
                      int match_b = (memcmp(chk_b, d_b_out, 32) == 0);
                      int match_d = 1;
                      if (cfg->prefix_bits >= 256) {
                        match_d = (memcmp(chk_a, chk_b, 32) == 0);
                      } else {
                        int nbits = cfg->prefix_bits;
                        int nbytes = nbits >> 3;
                        for (int bi = 0; bi < nbytes; bi++) {
                          if (chk_a[bi] != chk_b[bi]) { match_d = 0; break; }
                        }
                        int rbits = nbits & 7;
                        if (rbits) {
                          uint8_t rmask = (uint8_t)((1U << rbits) - 1U);
                          if ((chk_a[nbytes] ^ chk_b[nbytes]) & rmask) match_d = 0;
                        }
                      }
                      if (diff_m && match_a && match_b && match_d) {
                        if (g_budget_exceeded || u128_ge(g_ops_total, cfg->n_budget)) {
                          g_budget_exceeded = 1;
                          return 0;
                        }
                        if (evals_out) *evals_out = evals;
                        if (la_out) *la_out = la;
                        if (lb_out) *lb_out = lb;
                        return 1;
                      }
                      break;
                    }
                    for (int i = 0; i < 4; i++) { xa[i] = xna[i]; xb[i] = xnb[i]; }
                  }
                }
                break; /* duplicate DP state (merged at start state): do not insert duplicate */
              }
            }
          }
          slot++;
          if (slot >= DP_SLOTS) slot = 0U;
        }
        break;
      }
    }
  }
  if (evals_out) *evals_out = evals;
  if (la_out) *la_out = 0ULL;
  if (lb_out) *lb_out = 0ULL;
  return 0;
}
/* Freestanding <= 1 MiB 256-bit Word-RAM Entry Point (collision-frontier-v5) */
int sha3_r6_vow_solve(const uint64_t coins_run[4], const uint64_t coins_dp[4],
           uint8_t msg_a[271], uint8_t msg_b[271],
           uint8_t dig_a[32], uint8_t dig_b[32]) {
  g_ops_total.lo = 0ULL;
  g_ops_total.hi = 0ULL;
  g_ops_budget.lo = ~0ULL;
  g_ops_budget.hi = ~0ULL;
  g_ops_step_stop.lo = ~0ULL;
  g_ops_step_stop.hi = ~0ULL;
  ops_refresh_limit();
  ops_add(OPCAT_INIT, (1ULL << 48), 0ULL);
  solver_init();
  VowConfig cfg = vow_config_full();
  return run_vow_controller_seeded(&cfg, coins_run, coins_dp,
                  msg_a, msg_b, dig_a, dig_b,
                  NULL, NULL, NULL);
}
#ifndef FREESTANDING_BUILD

/* ==================== 8. Host Verification, Witness Harvester & N=128 Benchmark Driver ==================== */
static double now_sec(void) {
  return (double)clock() / (double)CLOCKS_PER_SEC;
}
static void print_hex(const uint8_t *buf, int len) {
  for (int i = 0; i < len; i++) printf("%02x", buf[i]);
}
static int run_full_check(void) {
  solver_init();
  int kat_ok = verify_nist_kat_24r();
  /* 1. Pure stateless determinism test across intervened g_md / g_mu pivots */
  uint64_t rs[4] = { 0x1122334455667788ULL, 0x99AABBCCDDEEFF00ULL, 0x243F6A8885A308D3ULL, 0x13198A2E03707344ULL };
  for (int i = 0; i < 4; i++) g_run_salt[i] = rs[i];
  g_ops_budget.lo = ~0ULL; g_ops_budget.hi = ~0ULL;
  g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL;
  ops_refresh_limit();
  uint64_t xin[4]   = { 0x2026121200000001ULL, 0x9E3779B97F4A7C15ULL, 0x94D049BB133111EBULL, 0x517CC1B727220A95ULL };
  uint64_t xscr[4]  = { 0x2026121200000077ULL, 0xBF58476D1CE4E5B9ULL, 0x517CC1B727220A95ULL, 0x9E3779B97F4A7C15ULL };
  uint64_t xo1[4], xo2[4], xos[4];
  uint8_t m1[271], m2[271], ms[271], d1[32], d2[32], ds[32];
  uint64_t prev_p1_bud = g_cfg_p1_budget_ops;
  g_cfg_p1_budget_ops = 12000000ULL;
  canonicalize_md_mu_rref();
  uint64_t op_a0 = g_ops_total.lo;
  g_in_f_step_rot0 = 1;
  ProbeSummary ps_a, ps_b;
  uint64_t ctr_a = 1ULL, ctr_b = 1ULL;
  int ok_pa = select_best_anchor_multitry(xin, &ctr_a, VOW_K_SAT_FULL, g_cfg_max_confl, g_cfg_w2_bias_mode, g_ops_active_limit, &ps_a);
  g_in_f_step_rot0 = 0;
  uint64_t op_pa = g_ops_total.lo - op_a0;
  AnchorR0 best_a = g_cur_r0;
  (void)F_6cpC_step_ex(xscr, 1, 8, 256ULL, 2, ~0ULL, xos, ms, ds);
  canonicalize_md_mu_rref();
  uint64_t op_b0 = g_ops_total.lo;
  g_in_f_step_rot0 = 1;
  int ok_pb = select_best_anchor_multitry(xin, &ctr_b, VOW_K_SAT_FULL, g_cfg_max_confl, g_cfg_w2_bias_mode, g_ops_active_limit, &ps_b);
  g_in_f_step_rot0 = 0;
  uint64_t op_pb = g_ops_total.lo - op_b0;
  AnchorR0 best_b = g_cur_r0;
  g_cfg_p1_budget_ops = prev_p1_bud;
  int ok1 = F_6cpC_step_ex(xin, 1, 8, 512ULL, 4, ~0ULL, xo1, m1, d1);
  (void)F_6cpC_step_ex(xscr, 1, 8, 256ULL, 2, ~0ULL, xos, ms, ds);
  int ok2 = F_6cpC_step_ex(xin, 1, 8, 512ULL, 4, ~0ULL, xo2, m2, d2);
  int det_ok = (ok_pa == 1 && ok_pb == 1 && op_pa == op_pb && best_a.ctr == best_b.ctr && best_a.w0 == best_b.w0
       && ok1 == 1 && ok2 == 1 && memcmp(xo1, xo2, sizeof(xo1)) == 0
       && memcmp(m1, m2, 271) == 0 && memcmp(d1, d2, 32) == 0);
  /* 1B. Bit-exact 8,192-lane verification of compute_m1_batch256 vs scalar compute_m1_state + check_s1_cap_conds */
  int m1_bs_ok = 1;
  uint64_t m1_bs_hits = 0ULL;
  for (uint64_t cb = 0ULL; cb < 8192ULL && m1_bs_ok; cb += 256ULL) {
    Vec256 pm_bs;
    compute_m1_batch256(xin, cb, &pm_bs);
    for (int k = 0; k < 256; k++) {
      uint64_t s1_sc[25];
      compute_m1_state(xin, cb | (uint64_t)k, s1_sc);
      int sc_ok = check_s1_cap_conds(s1_sc);
      int bs_ok = (int)((pm_bs.w[k >> 6] >> (k & 63)) & 1ULL);
      if (sc_ok != bs_ok) { m1_bs_ok = 0; break; }
      if (bs_ok) m1_bs_hits++;
    }
  }
  if (!m1_bs_ok || m1_bs_hits == 0ULL) det_ok = 0;
  /* 2. Per-step S_CAP abort enforcement */
  uint64_t sc0 = g_stats.step_caps_hit;
  int ok_sc = F_6cpC_step_ex(xscr, 0, 64, 4096ULL, 4, 400000ULL, xos, ms, ds);
  int scap_ok = (ok_sc == 0 && g_stats.step_caps_hit > sc0);
  /* 3. Global 128-bit N_BUDGET literal zero-overshoot abort enforcement (prefix_bits=256 guard band) */
  VowConfig bcfg = vow_config_full();
  bcfg.K_sat = 8;
  bcfg.n_budget.hi = g_ops_total.hi;
  bcfg.n_budget.lo = g_ops_total.lo + VOW_BUDGET_GUARD_OPS + 1500000ULL;
  if (bcfg.n_budget.lo < g_ops_total.lo) bcfg.n_budget.hi++;
  uint64_t dp_c[4] = { 1ULL, 2ULL, 3ULL, 4ULL };
  int ok_nb = run_vow_controller_seeded(&bcfg, rs, dp_c, m1, m2, d1, d2, NULL, NULL, NULL);
  int nbud_ok = (ok_nb == 0 && g_budget_exceeded == 1 && u128_ge(bcfg.n_budget, g_ops_total));
  /* 4. Full scalar Keccak oracle verification across >= 1,024 live R0+R1+polar0 hits & 256-way 3r flushes */
  g_ops_budget.lo = ~0ULL; g_ops_budget.hi = ~0ULL;
  g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL;
  ops_refresh_limit();
  g_cfg_verify_oracle = 1;
  for (int si = 0; si < 2; si++) {
    uint64_t sx[4] = { 0x20261212AA000000ULL ^ (uint64_t)si, 0x9E3779B97F4A7C15ULL, 0x94D049BB133111EBULL, 0x517CC1B727220A95ULL };
    ProbeSummary ps;
    uint64_t ctr_cur = 1ULL;
    if (select_best_anchor_multitry(sx, &ctr_cur, 64, g_cfg_max_confl, g_cfg_w2_bias_mode, g_ops_active_limit, &ps)) {
      PureRng rng = {{ g_cur_r0.S1[0] ^ 0x243F6A8885A308D3ULL, g_cur_r0.S1[1] ^ 0x13198A2E03707344ULL,
              g_cur_r0.S1[2] ^ 0xA4093822299F31D0ULL, g_cur_r0.S1[3] ^ 0x082EFA98EC4E6C89ULL }};
      if ((rng.s[0] | rng.s[1] | rng.s[2] | rng.s[3]) == 0ULL) rng.s[0] = 1ULL;
      DfsTarget tgt; memset(&tgt, 0, sizeof(tgt));
      tgt.demo_mode = 2; tgt.hit_limit = 512ULL;
      g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff);
      phase2_scan_families(&rng, 512ULL, g_ops_active_limit, &tgt, NULL);
      g_cfg_max_gap_filter = 99;
    }
  }
  g_cfg_verify_oracle = 0;
  uint64_t bad_tot = g_stats.bad_da2 + g_stats.bad_eq8 + g_stats.bad_r2_bs256;
  printf("TRAIL_PARAMS: act=%d pas=%d db_vars=%d vars=%d cap_conds=%d md=%d mu=%d r1_eqs=%d polar0=%d\n",
     g_n_act, g_n_pas, g_n_db_vars, g_n_vars, g_n_cap_conds, g_n_md, g_n_mu, g_n_r1_eqs, g_n_polar0);
  printf("ORACLE_HITS : r01_hits=%llu r2_flushes=%llu bad=[da2=%llu eq8=%llu bs=%llu]\n",
     (unsigned long long)g_stats.hg_r01_hits, (unsigned long long)g_stats.r2_bs256_flushes,
     (unsigned long long)g_stats.bad_da2, (unsigned long long)g_stats.bad_eq8, (unsigned long long)g_stats.bad_r2_bs256);
  printf("FULL_CHECK: kat=%d det=%d scap=%d nbud=%d bad=%llu\n",
     kat_ok, det_ok, scap_ok, nbud_ok, (unsigned long long)bad_tot);
  return (kat_ok && det_ok && scap_ok && nbud_ok && bad_tot == 0ULL) ? 0 : 1;
}
static void run_bench(int n_seeds, int K_sat, uint64_t hit_limit, int seed_off,
           int r0f_min, uint64_t est_cost_th, int n_try_pas,
           int pas_cosets, uint64_t max_confl, int verify_oracle,
           const char *json_out) {
  solver_init();
  g_cfg_use_p4_flats  = 1;
  g_cfg_w2_bias_mode  = 2;
  g_cfg_verify_oracle = verify_oracle;
  g_cfg_r0f_min       = r0f_min;
  g_cfg_est_cost_th   = est_cost_th;
  g_cfg_n_try_pas     = n_try_pas;
  g_cfg_pas_cosets    = pas_cosets;
  g_cfg_max_confl     = max_confl;
  g_ops_budget.hi     = ~0ULL; g_ops_budget.lo = ~0ULL;
  g_ops_step_stop.hi  = ~0ULL; g_ops_step_stop.lo = ~0ULL;
  ops_refresh_limit();
  uint64_t rs[4] = { 0x20261212A55AA55AULL, 0x243F6A8885A308D3ULL, 0x13198A2E03707344ULL, 0xA4093822299F31D0ULL };
  for (int i = 0; i < 4; i++) g_run_salt[i] = rs[i];
  printf("BENCH: N=%d off=%d K_sat=%d hit_lim=%llu R0f>=%d C_th=%llu try_pas=%d cosets=%d confl=%llu ver=%d\n",
     n_seeds, seed_off, K_sat, (unsigned long long)hit_limit, r0f_min,
     (unsigned long long)est_cost_th, n_try_pas, pas_cosets,
     (unsigned long long)max_confl, verify_oracle);
  FILE *fp = NULL;
  if (json_out && json_out[0]) {
    fp = fopen(json_out, "w");
    if (fp) {
      fprintf(fp, "{\n  \"engine\": \"sha3_r6_vow_v3.c\",\n");
      fprintf(fp, "  \"n_seeds\": %d, \"seed_offset\": %d, \"K_sat\": %d, \"hit_limit\": %llu,\n",
          n_seeds, seed_off, K_sat, (unsigned long long)hit_limit);
      fprintf(fp, "  \"r0f_min\": %d, \"est_cost_th\": %llu, \"n_try_pas\": %d, \"pas_cosets\": %d, \"max_confl\": %llu, \"verify_oracle\": %d,\n",
          r0f_min, (unsigned long long)est_cost_th, n_try_pas, pas_cosets, (unsigned long long)max_confl, verify_oracle);
      fprintf(fp, "  \"seeds\": [\n");
    }
  }
  double sum_oph = 0.0, sum_p1 = 0.0;
  int n_ok = 0;
  double t_all0 = now_sec();
  for (int si = 0; si < n_seeds; si++) {
    uint64_t sid = (uint64_t)(seed_off + si);
    uint64_t x[4] = {
      0x20261212CC000000ULL ^ sid,
      0x9E3779B97F4A7C15ULL ^ (sid << 17),
      0x94D049BB133111EBULL ^ (sid << 33),
      0x517CC1B727220A95ULL ^ (sid << 7)
    };
    SolverStats st0 = g_stats;
    uint64_t w0[OPCAT_MAX];
    memcpy(w0, g_ops_w256_cat, sizeof(w0));
    ProbeSummary ps;
    uint64_t ctr_cur = 1ULL;
    uint64_t tot_p1_0 = g_ops_total.lo;
    double t0 = now_sec();
    int ok_anc = select_best_anchor_multitry(x, &ctr_cur, K_sat, g_cfg_max_confl,
                        g_cfg_w2_bias_mode, g_ops_active_limit, &ps);
    double t1 = now_sec();
    uint64_t p1_ops = g_ops_total.lo - tot_p1_0;
    uint64_t p1_w256 = g_ops_w256_cat[OPCAT_P1] - w0[OPCAT_P1];
    uint64_t d_sat = g_stats.r0_solves_sat - st0.r0_solves_sat;
    uint64_t d_unsat = g_stats.r0_solves_unsat - st0.r0_solves_unsat;
    if (!ok_anc) {
      printf("  seed %7llu: NO_ANCHOR (p1_ops=%llu)\n", (unsigned long long)sid, (unsigned long long)p1_ops);
      continue;
    }
    SolverStats st1 = g_stats;
    uint64_t c1[OPCAT_MAX], w1[OPCAT_MAX];
    memcpy(c1, g_ops_cat, sizeof(c1));
    memcpy(w1, g_ops_w256_cat, sizeof(w1));
    g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff);
    PureRng rng = {{ g_cur_r0.S1[0] ^ 0x243F6A8885A308D3ULL, g_cur_r0.S1[1] ^ 0x13198A2E03707344ULL,
            g_cur_r0.S1[2] ^ 0xA4093822299F31D0ULL, g_cur_r0.S1[3] ^ 0x082EFA98EC4E6C89ULL }};
    if ((rng.s[0] | rng.s[1] | rng.s[2] | rng.s[3]) == 0ULL) rng.s[0] = 1ULL;
    DfsTarget tgt;
    memset(&tgt, 0, sizeof(tgt));
    tgt.demo_mode = 2;
    tgt.hit_limit = hit_limit;
    phase2_scan_families(&rng, 8192ULL, g_ops_active_limit, &tgt, NULL);
    g_cfg_max_gap_filter = 99;
    double t2 = now_sec();
    uint64_t dh = g_stats.hg_r01_hits - st1.hg_r01_hits;
    uint64_t df = g_stats.hg_fams - st1.hg_fams;
    uint64_t df_pf = g_stats.hg_fams_pas_fail - st1.hg_fams_pas_fail;
    uint64_t df_lb = g_stats.hg_fams_lin_bad - st1.hg_fams_lin_bad;
    uint64_t df_gs = g_stats.hg_fams_gap_skip - st1.hg_fams_gap_skip;
    uint64_t dn = g_stats.hg_dfs_nodes - st1.hg_dfs_nodes;
    uint64_t dl = g_stats.hg_leaves - st1.hg_leaves;
    uint64_t r2f = g_stats.r2_bs256_flushes - st1.r2_bs256_flushes;
    uint64_t da3h = g_stats.r2_dA3_hits - st1.r2_dA3_hits;
    uint64_t fam_ops  = g_ops_cat[OPCAT_FAM]  - c1[OPCAT_FAM];
    uint64_t dfs_ops  = g_ops_cat[OPCAT_DFS]  - c1[OPCAT_DFS];
    uint64_t leaf_ops = g_ops_cat[OPCAT_LEAF] - c1[OPCAT_LEAF];
    uint64_t r2_ops   = g_ops_cat[OPCAT_R2]   - c1[OPCAT_R2];
    uint64_t p2_ops   = fam_ops + dfs_ops + leaf_ops + r2_ops;
    uint64_t p2_w256  = (g_ops_w256_cat[OPCAT_FAM]  - w1[OPCAT_FAM])
             + (g_ops_w256_cat[OPCAT_DFS]  - w1[OPCAT_DFS])
             + (g_ops_w256_cat[OPCAT_LEAF] - w1[OPCAT_LEAF])
             + (g_ops_w256_cat[OPCAT_R2]   - w1[OPCAT_R2]);
    double oph = dh ? ((double)p2_ops / (double)dh) : -1.0;
    if (dh > 0ULL) {
      n_ok++;
      sum_oph += oph;
      sum_p1  += (double)p1_ops;
    }
    printf("  seed %7llu: w0=%3d R0f=%3d Deff=%2d | fams=%4llu hits=%5llu dA3=%llu | ops/hit=%8.1f (fam=%.0f dfs=%.0f leaf=%.0f r2=%.0f) | P1=%.2fe12 (%.1fs) P2=%.1fs\n",
       (unsigned long long)sid, g_cur_r0.w0, g_cur_r0.n_bfree, ps.best_delta_eff,
       (unsigned long long)df, (unsigned long long)dh, (unsigned long long)da3h, oph,
       dh ? (double)fam_ops / (double)dh : 0.0,
       dh ? (double)dfs_ops / (double)dh : 0.0,
       dh ? (double)leaf_ops / (double)dh : 0.0,
       dh ? (double)r2_ops  / (double)dh : 0.0,
       (double)p1_ops * 1e-12, t1 - t0, t2 - t1);
    fflush(stdout);
    if (fp) {
      fprintf(fp, "%s    {\"sid\": %llu, \"ctr\": %llu, \"w0\": %d, \"r0f\": %d, \"dw2\": %d, \"deff\": %d, "
            "\"n_orig\": %d, \"n_red\": %d, \"nq\": %d, \"eqs_pas\": %d, \"est_cost\": %llu, "
            "\"p1_ops\": %llu, \"p1_w256\": %llu, \"p1_sat\": %llu, \"p1_unsat\": %llu, \"p1_ms\": %.3f, "
            "\"fams\": %llu, \"pas_fail\": %llu, \"lin_bad\": %llu, \"gap_skip\": %llu, \"nodes\": %llu, \"leaves\": %llu, "
            "\"hits\": %llu, \"r2_flushes\": %llu, \"da3_hits\": %llu, "
            "\"fam_ops\": %llu, \"dfs_ops\": %llu, \"leaf_ops\": %llu, \"r2_ops\": %llu, \"p2_ops\": %llu, \"p2_w256\": %llu, "
            "\"ops_per_hit\": %.6f, \"p2_ms\": %.3f}",
          (si > 0) ? ",\n" : "",
          (unsigned long long)sid, (unsigned long long)g_cur_r0.ctr,
          g_cur_r0.w0, g_cur_r0.n_bfree, g_cur_r0.n_dead_w2, ps.best_delta_eff,
          ps.best_n_orig, ps.best_n_red, ps.best_nq, ps.best_eqs_pas, (unsigned long long)ps.best_est_cost,
          (unsigned long long)p1_ops, (unsigned long long)p1_w256,
          (unsigned long long)d_sat, (unsigned long long)d_unsat, (t1 - t0) * 1000.0,
          (unsigned long long)df, (unsigned long long)df_pf, (unsigned long long)df_lb, (unsigned long long)df_gs,
          (unsigned long long)dn, (unsigned long long)dl,
          (unsigned long long)dh, (unsigned long long)r2f, (unsigned long long)da3h,
          (unsigned long long)fam_ops, (unsigned long long)dfs_ops, (unsigned long long)leaf_ops, (unsigned long long)r2_ops,
          (unsigned long long)p2_ops, (unsigned long long)p2_w256,
          oph, (t2 - t1) * 1000.0);
      fflush(fp);
    }
  }
  double mean_oph = n_ok ? (sum_oph / (double)n_ok) : 0.0;
  double mean_p1  = n_ok ? (sum_p1  / (double)n_ok) : 0.0;
  double r23_mult  = (double)(1ULL << (g_w2_rem_bits + 11));
  double mean_step = mean_p1 + r23_mult * mean_oph;
  printf("SUMMARY(w2_rem=%d polar0=%d pas=%d cap=%d): n_ok=%d/%d mean_p1=%.4e mean_oph=%.2f mean_step=%.6e bad=[%llu,%llu,%llu] wall=%.1fs\n",
     g_w2_rem_bits, g_n_polar0, g_n_pas, g_n_cap_conds,
     n_ok, n_seeds, mean_p1, mean_oph, mean_step,
     (unsigned long long)g_stats.bad_da2, (unsigned long long)g_stats.bad_eq8, (unsigned long long)g_stats.bad_r2_bs256,
     now_sec() - t_all0);
  if (fp) {
    fprintf(fp, "\n  ],\n  \"n_ok\": %d, \"mean_p1_ops\": %.6f, \"mean_ops_per_hit\": %.6f, \"mean_step_ops\": %.6f,\n",
        n_ok, mean_p1, mean_oph, mean_step);
    fprintf(fp, "  \"bad_da2\": %llu, \"bad_eq8\": %llu, \"bad_r2_bs256\": %llu\n}\n",
        (unsigned long long)g_stats.bad_da2, (unsigned long long)g_stats.bad_eq8, (unsigned long long)g_stats.bad_r2_bs256);
    fclose(fp);
  }
}
int main(int argc, char **argv) {
  if (argc >= 2 && strcmp(argv[1], "--kat") == 0) {
    solver_init();
    int ok = verify_nist_kat_24r();
    printf("KAT_24R: %s (act=%d pas=%d cap_conds=%d md=%d mu=%d r1_eqs=%d polar0=%d)\n",
       ok ? "PASS" : "FAIL", g_n_act, g_n_pas, g_n_cap_conds, g_n_md, g_n_mu, g_n_r1_eqs, g_n_polar0);
    return ok ? 0 : 1;
  }
  if (argc >= 2 && strcmp(argv[1], "--full-check") == 0) {
    return run_full_check();
  }
  if (argc >= 2 && strcmp(argv[1], "--demo-prefix") == 0) {
    int pbits = (argc >= 3) ? atoi(argv[2]) : 12;
    uint64_t seed = (argc >= 4) ? (uint64_t)strtoull(argv[3], NULL, 10) : 20261212ULL;
    solver_init();
    VowConfig cfg = vow_config_demo_prefix(pbits);
    uint64_t cr[4] = { 0x20261212AA110000ULL ^ seed, 0x243F6A8885A308D3ULL ^ (seed << 9),
             0x13198A2E03707344ULL, 0xA4093822299F31D0ULL };
    uint64_t cd[4] = { 0x20261212BB220000ULL ^ seed, 0x9E3779B97F4A7C15ULL ^ (seed << 13),
             0x94D049BB133111EBULL, 0x517CC1B727220A95ULL };
    uint8_t ma[271], mb[271], da[32], db[32];
    uint64_t evals = 0ULL, la = 0ULL, lb = 0ULL;
    int ok = run_vow_controller_seeded(&cfg, cr, cd, ma, mb, da, db, &evals, &la, &lb);
    printf("DEMO_PREFIX_%d: ok=%d evals=%llu la=%llu lb=%llu ops=%llu\n",
       pbits, ok, (unsigned long long)evals, (unsigned long long)la, (unsigned long long)lb,
       (unsigned long long)g_ops_total.lo);
    if (ok) {
      printf("M_A="); print_hex(ma, 271); printf("\n");
      printf("M_B="); print_hex(mb, 271); printf("\n");
      printf("D_A="); print_hex(da, 32);  printf("\n");
      printf("D_B="); print_hex(db, 32);  printf("\n");
    }
    return ok ? 0 : 1;
  }
  if (argc >= 2 && (strcmp(argv[1], "--harvest-a3") == 0 || strcmp(argv[1], "--harvest-a4") == 0)) {
    int is_a4 = (strcmp(argv[1], "--harvest-a4") == 0);
    int target_cnt = (argc >= 3) ? atoi(argv[2]) : 2;
    uint64_t seed_off = (argc >= 4) ? (uint64_t)strtoull(argv[3], NULL, 10) : 9500000ULL;
    int k_sat = (argc >= 5) ? atoi(argv[4]) : (is_a4 ? 8192 : 2048);
    uint64_t b_anc = (argc >= 6) ? (uint64_t)strtoull(argv[5], NULL, 10) : (is_a4 ? 16384ULL : 4096ULL);
    solver_init();
    uint64_t rs[4] = { 0x20261212778899AAULL, 0x243F6A8885A308D3ULL, 0x13198A2E03707344ULL, 0xA4093822299F31D0ULL };
    for (int i = 0; i < 4; i++) g_run_salt[i] = rs[i];
    int got = 0;
    for (uint64_t s = 0; got < target_cnt && s < 100000ULL; s++) {
      uint64_t sid = seed_off + s;
      uint64_t xin[4] = { 0x20261212EE000000ULL ^ sid, 0x9E3779B97F4A7C15ULL ^ (sid << 17),
                0x94D049BB133111EBULL ^ (sid << 33), 0x517CC1B727220A95ULL ^ (sid << 7) };
      uint64_t xout[4]; uint8_t msg[271], dig[32];
      int ok = F_6cpC_step_ex(xin, is_a4 ? 0 : 3, k_sat, b_anc, 1, ~0ULL, xout, msg, dig);
      if (ok) {
        got++;
        printf("WITNESS_%s #%d (sid=%llu ctr=%llu r0f=%d):\n",
           is_a4 ? "4CP_A4" : "6CP_C_A3", got, (unsigned long long)sid,
           (unsigned long long)g_cur_r0.ctr, g_cur_r0.n_bfree);
        printf("  MSG="); print_hex(msg, 271); printf("\n");
        printf("  DIG="); print_hex(dig, 32);  printf("\n");
        fflush(stdout);
      }
    }
    return (got >= target_cnt) ? 0 : 1;
  }
  if (argc >= 2 && strcmp(argv[1], "--bench") == 0) {
    int n_seeds       = (argc >= 3)  ? atoi(argv[2]) : 128;
    int K_sat         = (argc >= 4)  ? atoi(argv[3]) : VOW_K_SAT_FULL;
    uint64_t hit_lim  = (argc >= 5)  ? (uint64_t)strtoull(argv[4], NULL, 10) : 16384ULL;
    int seed_off      = (argc >= 6)  ? atoi(argv[5]) : 9500000;
    int r0f_min       = (argc >= 7)  ? atoi(argv[6]) : VOW_R0F_MIN_FULL;
    uint64_t c_th     = (argc >= 8)  ? (uint64_t)strtoull(argv[7], NULL, 10) : VOW_EST_COST_TH_FULL;
    int n_try_pas     = (argc >= 9)  ? atoi(argv[8]) : 48;
    int pas_cosets    = (argc >= 10) ? atoi(argv[9]) : 8;
    uint64_t m_confl  = (argc >= 11) ? (uint64_t)strtoull(argv[10], NULL, 10) : VOW_MAX_CONFL_FULL;
    int ver_oracle    = (argc >= 12) ? atoi(argv[11]) : 1;
    const char *j_out = (argc >= 13) ? argv[12] : NULL;
    if (argc >= 14) g_cfg_p1_msol       = atoi(argv[13]);
    if (argc >= 15) g_cfg_fast_confl    = (uint64_t)strtoull(argv[14], NULL, 10);
    if (argc >= 16) g_cfg_p1_budget_ops = (uint64_t)strtoull(argv[15], NULL, 10);
    if (argc >= 17) g_cfg_leaf_bits     = atoi(argv[16]);
    if (argc >= 18) g_cfg_nred_cap      = atoi(argv[17]);
    if (argc >= 19) g_cfg_w2rk_margin   = atoi(argv[18]);
    run_bench(n_seeds, K_sat, hit_lim, seed_off, r0f_min, c_th, n_try_pas, pas_cosets, m_confl, ver_oracle, j_out);
    return 0;
  }
  return run_full_check();
}
#endif
```
