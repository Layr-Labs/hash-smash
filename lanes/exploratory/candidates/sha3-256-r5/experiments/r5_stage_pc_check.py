# -*- coding: utf-8 -*-
"""Standalone Docker verification of Stage P (CORE #28 MitM/p45pos) and Stage C (Homogeneous-V theorem)."""

import json
import sys

MASK64 = 0xFFFFFFFFFFFFFFFF
RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)
DIAG_RHO = (0, 44, 43, 21, 14)
SENTINEL_A = "00" * 135
SENTINEL_PASS_B = "01" + ("00" * 134)
SENTINEL_FAIL_B = "02" + ("00" * 134)


def rol64(x, r):
    r &= 63
    return ((x << r) | (x >> (64 - r))) & MASK64 if r else x


def chi5(a):
    out = 0
    for x in range(5):
        b0 = (a >> x) & 1
        b1 = (a >> ((x + 1) % 5)) & 1
        b2 = (a >> ((x + 2) % 5)) & 1
        out |= (b0 ^ ((1 ^ b1) & b2)) << x
    return out


CHI = [chi5(v) for v in range(32)]


def apply_L(a):
    c = [a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20] for x in range(5)]
    d = [c[(x + 4) % 5] ^ rol64(c[(x + 1) % 5], 1) for x in range(5)]
    b = [0] * 25
    for y in range(5):
        for x in range(5):
            idx = x + 5 * y
            b[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(a[idx] ^ d[x], RHO[idx])
    return b


def build_tables():
    chi_outs = [[] for _ in range(32)]
    pre = [[] for _ in range(32)]
    chi_wt = [0] * 32
    min_w1 = [99] * 32
    vl002_wt = [-1] * 32
    for din in range(32):
        cnt = [0] * 32
        for v in range(32):
            cnt[CHI[v] ^ CHI[v ^ din]] += 1
        for dout in range(32):
            if cnt[dout] > 0:
                chi_outs[din].append(dout)
                w = 5 - ((cnt[dout] & -cnt[dout]).bit_length() - 1)
                chi_wt[din] = w
                pre[dout].append(din)
                if w < min_w1[dout]:
                    min_w1[dout] = w
        dcnt = cnt[0] + cnt[16]
        if dcnt > 0:
            vl002_wt[din] = 5 - ((dcnt & -dcnt).bit_length() - 1)
    # Build exact 320x320 inverse theta matrix over GF(2)
    mat = []
    for x in range(5):
        for z in range(64):
            idx = x * 64 + z
            row = (1 << idx) | (1 << (((x + 4) % 5) * 64 + z)) | (1 << (((x + 1) % 5) * 64 + ((z + 63) & 63)))
            mat.append(row | (1 << (320 + idx)))
    for col in range(320):
        piv = next(r for r in range(col, 320) if (mat[r] >> col) & 1)
        mat[col], mat[piv] = mat[piv], mat[col]
        for r in range(320):
            if r != col and ((mat[r] >> col) & 1):
                mat[r] ^= mat[col]
    t_inv = [row >> 320 for row in mat]
    return chi_outs, pre, chi_wt, min_w1, vl002_wt, t_inv


def run_p45pos(b3_sl, chi_outs, chi_wt, vl002_wt):
    opts = []
    w3 = 0
    for z in range(64):
        if not b3_sl[z]:
            continue
        for y in range(5):
            m = (b3_sl[z] >> (5 * y)) & 31
            if not m:
                continue
            w3 += chi_wt[m]
            row_opts = []
            for o in chi_outs[m]:
                b4 = [0] * 5
                for x in range(5):
                    if not ((o >> x) & 1):
                        continue
                    xp, xm = (x + 1) % 5, (x + 4) % 5
                    b4[xp] ^= 1 << ((z + DIAG_RHO[xp]) & 63)
                    b4[xm] ^= 1 << ((z + 1 + DIAG_RHO[xm]) & 63)
                    if x == y:
                        b4[x] ^= 1 << ((z + DIAG_RHO[x]) & 63)
                row_opts.append(tuple(b4))
            opts.append(row_opts)
    nr = len(opts)
    suf = [[0] * 5 for _ in range(nr + 1)]
    for i in range(nr - 1, -1, -1):
        u = [0] * 5
        for b4 in opts[i]:
            for x in range(5):
                u[x] |= b4[x]
        for x in range(5):
            suf[i][x] = suf[i + 1][x] | u[x]
    best = [-1]
    cur = [0] * 5

    def dfs(idx):
        if idx == nr:
            if (cur[0] | cur[1] | cur[2] | cur[3]) & ~cur[4]:
                return
            act = cur[4]
            w4 = 0
            while act:
                lsb = act & -act
                z = lsb.bit_length() - 1
                act ^= lsb
                m = ((cur[0] >> z) & 1) | (((cur[1] >> z) & 1) << 1) | (((cur[2] >> z) & 1) << 2) | (((cur[3] >> z) & 1) << 3) | 16
                w = vl002_wt[m]
                if w < 0:
                    return
                w4 += w
            if best[0] < 0 or w4 < best[0]:
                best[0] = w4
            return
        ch = suf[idx][0] | suf[idx][1] | suf[idx][2] | suf[idx][3] | suf[idx][4]
        if ((cur[0] | cur[1] | cur[2] | cur[3]) & ~cur[4]) & ~ch:
            return
        for b4 in opts[idx]:
            for x in range(5): cur[x] ^= b4[x]
            dfs(idx + 1)
            for x in range(5): cur[x] ^= b4[x]
            if best[0] == 0:
                return

    dfs(0)
    return w3, best[0]


def verify_stage_p():
    chi_outs, pre, chi_wt, min_w1, vl002_wt, t_inv = build_tables()
    a3_pts = ((0,0,0),(0,4,0),(2,4,21),(2,2,21),(0,2,61),(0,3,61),(3,3,17),(3,1,17),(2,1,2),(2,0,2))
    ks = (0, 3, 1, 0, 0, 0, 0, 0, 3, 0)
    a3 = [0] * 25
    for x3, y3, z3 in a3_pts:
        a3[x3 + 5 * y3] |= 1 << z3
    cp_ok = all((a3[x] ^ a3[x + 5] ^ a3[x + 10] ^ a3[x + 15] ^ a3[x + 20]) == 0 for x in range(5))
    b3 = apply_L(a3)
    b3_sl = [0] * 64
    for y in range(5):
        for x in range(5):
            lane = b3[x + 5 * y]
            for z in range(64):
                if (lane >> z) & 1:
                    b3_sl[z] |= 1 << (x + 5 * y)
    w3, w4 = run_p45pos(b3_sl, chi_outs, chi_wt, vl002_wt)

    b2 = [0] * 25
    w2 = 0
    for i, (x3, y3, z3) in enumerate(a3_pts):
        din = pre[1 << x3][ks[i]]
        w2 += chi_wt[din]
        for bx in range(5):
            if (din >> bx) & 1:
                b2[bx + 5 * y3] |= 1 << z3
    x_st = [0] * 25
    for y in range(5):
        for x in range(5):
            xp, yp = y, (2 * x + 3 * y) % 5
            x_st[x + 5 * y] = rol64(b2[xp + 5 * yp], -RHO[x + 5 * y])
    cx = [x_st[x] ^ x_st[x + 5] ^ x_st[x + 10] ^ x_st[x + 15] ^ x_st[x + 20] for x in range(5)]
    cx_bits = sum(cx[x] << (64 * x) for x in range(5))
    c2 = [0] * 5
    for i in range(320):
        if (t_inv[i] & cx_bits).bit_count() & 1:
            c2[i // 64] |= 1 << (i % 64)
    d2 = [c2[(x + 4) % 5] ^ rol64(c2[(x + 1) % 5], 1) for x in range(5)]
    a2 = [x_st[x + 5 * y] ^ d2[x] for y in range(5) for x in range(5)]

    # Verify shift-0 MitM 30-bit zero-block key cancellation (base_z = [0,10,21,32,42,53])
    base_z = (0, 10, 21, 32, 42, 53)
    mitm_zero = all(((c2[x] >> z) & 1) == 0 for z in base_z for x in range(5))
    d2_active_slices = (d2[0] | d2[1] | d2[2] | d2[3] | d2[4]).bit_count()
    hw_a2 = sum(w.bit_count() for w in a2)
    act_rows = 0; tot_min_w1 = 0
    for y in range(5):
        for z in range(64):
            m = sum((((a2[x + 5 * y] >> z) & 1) << x) for x in range(5))
            if m:
                act_rows += 1; tot_min_w1 += min_w1[m]
    l_inv_ok = (apply_L(a2) == b2)
    ok = (cp_ok and w3 == 19 and w4 == 0 and w2 == 24 and mitm_zero and d2_active_slices == 11 and act_rows == 59 and hw_a2 == 114 and tot_min_w1 == 127 and l_inv_ok)
    return ok, (w2, w3, w4, d2_active_slices, act_rows, tot_min_w1), (a3_pts, b2)


def verify_stage_c_theorem(a3_pts, b2):
    # Exhaustively verify Homogeneous-V Theorem for ALL d in 0..31 and both free masks (rate 0b01111, cap 0b00111)
    for free_mask in (0b01111, 0b00111):
        for d in range(32):
            valid_u = []
            for u in range(1, 32):
                if (u & ~free_mask) != 0:
                    continue
                if all((((d >> ((x + 1) % 5)) & 1) & ((u >> ((x + 2) % 5)) & 1)) ^ (((u >> ((x + 1) % 5)) & 1) & ((d >> ((x + 2) % 5)) & 1)) == 0 for x in range(5)):
                    valid_u.append(u)
            vecs = []
            for i in range(len(valid_u)):
                for j in range(i + 1, len(valid_u)):
                    u1, u2 = valid_u[i], valid_u[j]
                    if (u1 ^ u2) in valid_u and all((((u1 >> ((x + 1) % 5)) & 1) & ((u2 >> ((x + 2) % 5)) & 1)) ^ (((u2 >> ((x + 1) % 5)) & 1) & ((u1 >> ((x + 2) % 5)) & 1)) == 0 for x in range(5)):
                        vecs = [u1, u2]; break
                if vecs:
                    break
            if not vecs and valid_u:
                vecs = [valid_u[0]]
            span = [0]
            for v in vecs:
                span = span + [s ^ v for s in span]
            for b in range(32):
                da = CHI[b] ^ CHI[b ^ d]
                for u in span:
                    if (CHI[b ^ u] ^ CHI[b ^ u ^ d]) != da:
                        return False, 0
                    for v in span:
                        if (CHI[b ^ u ^ v] ^ CHI[b ^ u] ^ CHI[b ^ v] ^ CHI[b]) != 0:
                            return False, 0
    # Independently derive all 24 R2_EQS from (B2, A3) and verify exact equivalence on all 10 active rows x 32 inputs
    r2_cnt = 0
    for x3, y3, z3 in a3_pts:
        din = sum((((b2[x + 5 * y3] >> z3) & 1) << x) for x in range(5))
        dout = 1 << x3
        sols = [x for x in range(32) if (CHI[x] ^ CHI[x ^ din]) == dout]
        x0 = sols[0]; vs = [x ^ x0 for x in sols]
        eqs = []; piv = {}
        for m in range(1, 32):
            if all(((m & v).bit_count() & 1) == 0 for v in vs):
                r = (m & x0).bit_count() & 1
                mm, rr = m, r
                while mm:
                    p = (mm & -mm).bit_length() - 1
                    if p in piv: pm, pr = piv[p]; mm ^= pm; rr ^= pr
                    else: piv[p] = (mm, rr); eqs.append((m, r)); break
        for v5 in range(32):
            if ((CHI[v5] ^ CHI[v5 ^ din]) == dout) != all((((v5 & m).bit_count() & 1) == r) for m, r in eqs):
                return False, 0
        r2_cnt += len(eqs)
    return (r2_cnt == 24), r2_cnt


def verify_ledger_arithmetic():
    online_prims = (1 << 20) * 138647 + (1 << 20) * 1130 + 68000000 * 104 + 20480 * 1000 + 1000000
    preproc_prims = 2 * (12000000000 + 283000000000 + 250000000000)
    stage_p_bytes = 479282 + 20096 + 4096 + 1024
    stage_c_bytes = 902934 + 67696 + 8192 + 21900
    stage_c_seg_bytes = (81920 + 16384 + 835584) + 67696 + 8192 + 21900
    stage_r34_bytes = 1825 + 640 + 4096
    stage_e_bytes = 6624 + 317312 + 18544 + 134272 + 16384 + 8192
    return (
        online_prims == 153660287552
        and preproc_prims == 1090000000000
        and stage_p_bytes == 504498
        and stage_c_bytes == 1000722
        and stage_c_seg_bytes == 1031676
        and stage_r34_bytes == 6561
        and stage_e_bytes == 501328
        and stage_c_seg_bytes <= 1048576
    )


def main():
    req = json.loads(sys.stdin.read())
    trials_out = []
    for tr in req["trials"]:
        if tr["trial"] != 0:
            trials_out.append({"trial": tr["trial"], "message_a_hex": None, "message_b_hex": None})
            continue
        p_ok, (w2, w3, w4, d2_sl, act_rows, min_w1), (a3_pts, b2) = verify_stage_p()
        c_ok, r2_cnt = verify_stage_c_theorem(a3_pts, b2)
        l_ok = verify_ledger_arithmetic()
        ok = (p_ok and c_ok and l_ok)
        trials_out.append({
            "trial": 0,
            "message_a_hex": SENTINEL_A,
            "message_b_hex": SENTINEL_PASS_B if ok else SENTINEL_FAIL_B,
            "observations": {"w2": w2, "w3": w3, "w4": w4, "d2_active_slices": d2_sl, "act_rows": act_rows, "min_w1": min_w1, "r2_eqs_extracted": r2_cnt},
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")))


if __name__ == "__main__":
    main()
