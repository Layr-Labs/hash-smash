# fe_lemma.py - organizer experiments fe-lemma-g16 and fb-swar-r38 of this filing (own code; the experiment id selects the part): the counted vector main scan of the subgroup front end
# (fe_group.py, proof.md Section G2) against the scalar window predicate, and the counted first-block program (Section G2b) against the scalar compression.  A token pair (two distinct
# 128-byte messages, NOT a collision) is returned for a trial only if every check of its part passed, including the executed operation count equal to the closed form.
import sys, json, hashlib, struct, functools
M = 0xffffffff; MASK256 = (1 << 256) - 1
K0, K1, Cc2 = 0x428a2f98, 0x71374491, 0x7af32e15
HR = (0x4b02d320 - 8174) & M
def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)
def S1(x): return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)
def CH(x, y, z): return (x & y) ^ (~x & z & M)
def MAJ(x, y, z): return (x & y) ^ (x & z) ^ (y & z)
class Ref:
    def __init__(s, cv):
        a, b, c, d, e, f, g, h = cv; s.a, s.b, s.e, s.f, s.g = a, b, e, f, g
        s.k0 = (-S0(a) - MAJ(a, b, c) - h - S1(e) - CH(e, f, g) - K0) & M; s.E0base = (d - S0(a) - MAJ(a, b, c)) & M
    def hit(s, a0):
        E0 = (a0 + s.E0base) & M; hh = (-S0(a0) - MAJ(a0, s.a, s.b) - s.g - S1(E0) - CH(E0, s.e, s.f) - K1) & M
        t = (HR + 5 - (a0 + s.k0 + hh + Cc2)) & 8191; return t < 8 or 7168 <= t < 7176
PL, PV, LANEPOS, JPOS = (2, 3, 4, 5), (7, 10, 11), (13, 14, 15, 16), (12, 17, 23, 24)
def spreadL(s): return sum(((s >> t) & 1) << PL[t] for t in range(4))
def spreadV(i): return sum(((i >> t) & 1) << PV[t] for t in range(3))
def spreadP(p): return spreadL(p & 15) | spreadV(p >> 4)
def spreadQ(j, L): return sum(((j >> t) & 1) << JPOS[t] for t in range(4)) | sum(((L >> t) & 1) << LANEPOS[t] for t in range(4))
def group_base(g): return (9 << 26) | (g[3] << 25) | (g[2] << 18) | (g[1] << 8) | (g[4] << 6) | g[0]
G16 = [(0, 1, 28, 0), (2, 1, 28, 0), (3, 1, 28, 0), (3, 1, 29, 0), (2, 1, 29, 0), (1, 1, 29, 0), (0, 1, 29, 0), (0, 1, 30, 0), (1, 1, 30, 0), (2, 1, 30, 0), (2, 1, 30, 1), (1, 1, 30, 1), (0, 1, 30, 1), (0, 1, 29, 1), (2, 1, 29, 1), (3, 1, 29, 1)]
SG32 = [g + (b,) for g in G16 for b in (0, 1)]
def REP16(x): return sum((x & 0xFFFF) << (16 * i) for i in range(16))
def REP32(x): return sum((x & 0xFFFFFFFF) << (32 * i) for i in range(8))
def from_lanes(l): return sum((x & 0xFFFF) << (16 * i) for i, x in enumerate(l))
LC16 = sum(1 << (16 * i) for i in range(1, 16)); LC32 = sum(1 << (32 * i) for i in range(1, 8))
class VM:
    def __init__(s): s.n = 0; s.lane_bad = 0
    def _l(s, t, a, b, lc): s.n += 1; s.lane_bad += (t < 0) or (t >> 256 != 0) or ((t ^ a ^ b) & lc != 0); return t & MASK256
    def add16(s, a, b): return s._l(a + b, a, b, LC16)
    def sub16(s, a, b): return s._l(a - b, a, b, LC16)
    def add32(s, a, b): return s._l(a + b, a, b, LC32)
    def xor(s, a, b): s.n += 1; return a ^ b
    def and_(s, a, b): s.n += 1; return a & b
    def or_(s, a, b): s.n += 1; return a | b
    def shl(s, a, n): s.n += 1; return (a << n) & MASK256
    def shr(s, a, n): s.n += 1; return a >> n
    def rot16(s, a): s.n += 1; return ((a << 16) | (a >> 240)) & MASK256
    def ldp(s, v): s.n += 1; return v
    def stp(s, v): s.n += 1; return v
    def br(s, c): s.n += 1; return c
    def cmpbr(s, c): s.n += 2; return c
    def bc16(s, x): s.n += 8; return REP16(x)
    def bc32(s, x): s.n += 6; return REP32(x)
    def s_(s, n=1): s.n += n
class RF:
    def __init__(s, vm): s.vm = vm; s.r = {}; s.peak = 0
    def put(s, d, v): s.r[d] = v; s.peak = max(s.peak, len(s.r))
    def ld(s, d, v): s.put(d, s.vm.ld(v))
    def ldp(s, d, v): s.put(d, s.vm.ldp(v))
    def op(s, f, d, *a): s.put(d, f(*[s.r[x] for x in a]))
    def free(s, *names):
        for x in names: del s.r[x]
def s0img(b): return S0(1 << b) & 8191
def slot_L(r): return (r >> 1) + 8 * (r & 1)
def imgx(ps, v): return functools.reduce(lambda x, y: x ^ y, [s0img(ps[t]) for t in range(len(ps)) if (v >> t) & 1], 0)
ONE16, M12, M6, MASKW, C8000 = REP16(1), REP16(0xFFF), REP16(0x3F), REP16(0x1BF8), REP16(0x8000)
ISEL = from_lanes(range(16))
M20_32, M7_32, M12_32 = REP32(0xFFFFF), REP32(0x7F), REP32(0xFFF)
NV = 8; MASK59 = 0x3E0; MREST = 0x1C1F
SPP = [from_lanes([spreadP(16 * i + t) for t in range(16)]) for i in range(NV)]
SPPT = [spreadP(p) for p in range(16 * NV)]
CI = [REP16(imgx(PV, i)) for i in range(NV)]
VL = from_lanes([imgx(PL, s) for s in range(16)])
SL = [slot_L(r) for r in range(16)]
JSP = [sum(((j >> t) & 1) << JPOS[t] for t in range(4)) for j in range(16)]
JVC = [[(c + (j & 1) + (((j >> 1) & 1) << 5) + (((j >> 2) & 1) << 11) + (((j >> 3) & 1) << 12)) for c in range(2)] for j in range(16)]
JIMG = [imgx(JPOS, j) for j in range(16)]
ULO = from_lanes([imgx(LANEPOS, slot_L(r)) for r in range(16)])
SLOV = [sum((((m + 8 * h) << 1) & 0xFFFFFFFF) << (32 * m) for m in range(8)) for h in range(2)]
CVS_OPS = 94
def cv_scalars(vm, cv):
    a, b, c, d, e, f, g, h = cv; ref = Ref(cv); vm.s_(CVS_OPS)
    E0b = ref.E0base; KF = (ref.k0 + Cc2 - g - K1) & M; pp = a & b
    return dict(ref=ref, E0base=E0b, elo=E0b & 0xFFF, mjc=pp & 0xFFF, abx=(a ^ b) & 0xFFF, f12=f & 0xFFF, ef12=(e ^ f) & 0xFFF, T0=(HR + 5 + 0x400 - KF) & 8191,
                ab12=(pp >> 12) & 1, abx12=((a ^ b) >> 12) & 1, f12b=(f >> 12) & 1, ef12b=((e ^ f) >> 12) & 1, e12=(E0b >> 12) & 1)
def build_P(vm, sc, g, U0g):
    Bg = group_base(g); BgLow = Bg & 0xFFF; rf = RF(vm)
    for nm, val in (('ELO', sc['elo']), ('MJC', sc['mjc']), ('ABX', sc['abx']), ('F12', sc['f12']), ('EF12', sc['ef12']), ('T0', sc['T0'])): rf.put(nm, vm.bc16(val))
    vm.s_(13); S0B = S0(BgLow) & 8191; K59 = (S0B ^ U0g) & MASK59; Brest = S0B & MREST
    for nm, val in (('BGV', BgLow), ('NBG', 8192 - BgLow), ('K59', K59)): rf.put(nm, vm.bc16(val))
    rf.ldp('M12', M12); rf.ldp('ONE', ONE16); rf.ldp('M6', M6)
    NaP = []; U1P = []; CVc = []; passes = [[], []]; cnt0 = cnt1 = 0
    for i in range(NV):
        vm.s_(3); rf.ldp('spp', SPP[i])
        rf.op(vm.add16, 'lw', 'spp', 'BGV'); rf.op(vm.sub16, 'nl', 'NBG', 'spp'); rf.free('spp')
        rf.op(vm.add16, 'na', 'T0', 'nl'); rf.free('nl'); rf.op(vm.add16, 'tt', 'lw', 'ELO')
        rf.op(vm.and_, 'mj', 'ABX', 'lw'); rf.free('lw'); rf.op(vm.add16, 'mj', 'MJC', 'mj'); rf.op(vm.add16, 'na', 'na', 'mj'); rf.free('mj')
        rf.op(vm.and_, 'e', 'tt', 'M12'); rf.op(lambda a: vm.shr(a, 12), 'cv', 'tt'); rf.free('tt'); rf.op(vm.and_, 'cv', 'cv', 'ONE')
        cvv = rf.r['cv']; vm.cmpbr(cvv != 0); vm.cmpbr(cvv != ONE16); vm.s_(2)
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
    vm.s_(16); s1 = NV - cnt1; ov = cnt0 - s1
    ok = passes[0] == list(range(cnt0)) and passes[1] == list(range(s1, NV)) and ov in (0, 1)
    return dict(NaP=NaP, U1P=U1P, VSB=VSB, CVc=CVc, passes=passes, mstar=(s1 if ov == 1 else None), peak=rf.peak, ok=ok)
def build_Q(vm, sc, g):
    Bg = group_base(g); Hg = Bg & ~0xFFF & M; rf = RF(vm); vm.s_(14)
    H12 = ((Hg + (sc['E0base'] & ~0xFFF)) & M) >> 12; U0g = S0(Hg) & 8191; U0r = U0g & MREST; QNB = [[None, None] for _ in range(2)]
    for c in range(2):
        for j0 in range(2):
            vm.s_(10); aq = j0 ^ sc['ab12'] ^ (sc['abx12'] & j0) ^ sc['f12b'] ^ (sc['ef12b'] & (sc['e12'] ^ c ^ j0)); QNB[c][j0] = 'QN%d%d' % (c, j0); rf.put(QNB[c][j0], vm.bc16(4096 * aq))
    for nm, val in (('M20', M20_32), ('M7', M7_32), ('M12', M12_32), ('ULO', ULO), ('SL0', SLOV[0]), ('SL1', SLOV[1])): rf.ldp(nm, val)
    Q0 = []; Q1 = [[None, None] for _ in range(16)]
    for j in range(16):
        vm.s_(3); vm.ldp(JIMG[j]); vm.s_(1); rf.put('t', vm.bc16(U0r ^ JIMG[j])); rf.op(vm.xor, 't', 't', 'ULO'); Q0.append(vm.stp(rf.r['t'])); rf.free('t')
        for c in range(2):
            vm.ldp(JVC[j][c]); vm.s_(2); rf.put('bv', vm.bc32((H12 + JVC[j][c]) & 0xFFFFF))
            for h in range(2):
                rf.op(vm.add32, 'V', 'bv', 'SL%d' % h); rf.op(vm.and_, 'V', 'V', 'M20'); rf.op(vm.and_, 'x', 'V', 'M7'); rf.op(lambda a: vm.shl(a, 6), 'x', 'x')
                rf.op(vm.and_, 'y', 'V', 'M12'); rf.op(lambda a: vm.shl(a, 1), 'y', 'y'); rf.op(lambda a: vm.shr(a, 13), 'z', 'V'); rf.op(vm.and_, 'z', 'z', 'M7'); rf.free('V')
                rf.op(vm.xor, 'x', 'x', 'y'); rf.op(vm.xor, 'h%d' % h, 'x', 'z'); rf.free('x', 'y', 'z')
            rf.free('bv'); rf.op(lambda a: vm.shl(a, 16), 'h1', 'h1'); rf.op(vm.or_, 'h0', 'h0', 'h1'); rf.op(vm.xor, 'h0', 'h0', QNB[c][j & 1]); Q1[j][c] = vm.stp(rf.r['h0']); rf.free('h0', 'h1')
    return dict(Q0=Q0, Q1=Q1, U0g=U0g, peak=rf.peak)
KU = 8; BLOCKS = (6, 4, 2, 1); PASS_SETUP = 8
def partition(n):
    out = []
    for r in BLOCKS:
        while n >= r: out.append(r); n -= r
    return out
def scan_group(vm, sc, g, P, Q, hits):
    """Main scan of one subgroup (hit decoding is not counted here: the hit path is not part of this experiment)."""
    Bg = group_base(g); rf = RF(vm); rf.ldp('MASKW', MASKW); rf.ldp('C8000', C8000); rf.ldp('ISEL', ISEL); mstar = P['mstar']
    for c in range(2):
        vm.s_(PASS_SETUP); L = P['passes'][c]; pos = 0
        for r in partition(len(L)):
            blk = L[pos:pos + r]; pos += r; vm.s_(4); rf.ldp('vsb', P['VSB'])
            for v, i in enumerate(blk): rf.ldp('u1_%d' % v, P['U1P'][i]); rf.ldp('na%d' % v, P['NaP'][i])
            vm.s_(3 * r)
            for j in range(16):
                vm.s_(4); rf.ldp('q0', Q['Q0'][j]); rf.ldp('q1', Q['Q1'][j][c])
                for k in range(16):
                    if k % KU == 0: vm.s_(3)
                    rf.op(vm.xor, 'w1', 'vsb', 'q0')
                    for v in range(r):
                        rf.op(vm.add16, 't', 'na%d' % v, 'w1'); rf.op(vm.xor, 'x', 'u1_%d' % v, 'q1'); rf.op(vm.add16, 't', 't', 'x')
                        rf.op(vm.and_, 't', 't', 'MASKW'); rf.op(vm.sub16, 'n%d' % v, 'C8000', 't'); rf.free('x', 't')
                    rf.free('w1')
                    if r > 1:
                        rf.op(vm.or_, 'a', 'n0', 'n1')
                        for v in range(2, r): rf.op(vm.or_, 'a', 'a', 'n%d' % v)
                    else: rf.put('a', rf.r['n0'])
                    rf.op(vm.and_, 'a', 'a', 'C8000')
                    fired = vm.br(rf.r['a'] != 0); rf.free('a')
                    if fired:
                        for v, i in enumerate(blk):
                            m = rf.r['n%d' % v] & C8000
                            for s in range(16):
                                if (m >> (16 * s + 15)) & 1 and (i != mstar or ((P['CVc'][i] >> (16 * s)) & 1) == c):
                                    hits.append(Bg | SPPT[16 * i + s] | JSP[j] | (SL[(s - k) % 16] << 13))
                    rf.op(vm.rot16, 'q0', 'q0'); rf.op(vm.rot16, 'q1', 'q1')
                rf.free(*[x for x in list(rf.r) if x.startswith('n') and not x.startswith('na')])
            rf.free(*[x for x in list(rf.r) if x.startswith(('u1_', 'na', 'q0', 'q1', 'vsb'))])
    vm.cmpbr(True); vm.s_(1)
    return max(rf.peak, Q['peak'])
def block_cost(r):
    per_j = 4 + 2 + 16 * (6 * r + 2) + 32 + 3 * (16 // KU)
    return 4 + 1 + 2 * r + 3 * r + 16 * per_j
PB_OPS, QB_OPS = 411, 1388; GROUP_FIXED = 12 + 2 * PASS_SETUP + 3 + 3
def passes_of(BgLow, elo):
    cl = [[1 if (BgLow + SPPT[16 * i + t] + elo) >= 4096 else 0 for t in range(16)] for i in range(NV)]
    return [i for i in range(NV) if not all(cl[i])], [i for i in range(NV) if any(cl[i])]
def main_ops(sc, groups):
    tot = CVS_OPS; hseen = None
    for g in groups:
        BgLow = group_base(g) & 0xFFF; Hg = group_base(g) & ~0xFFF & M
        tot += PB_OPS
        if Hg != hseen: tot += QB_OPS; hseen = Hg
        tot += GROUP_FIXED + sum(block_cost(r) for p in passes_of(BgLow, sc['elo']) for r in partition(len(p)))
    return tot
def check(cv, groups):
    """The production path of the main scan over `groups` (Q sides shared between neighbouring subgroups of equal Hg) against the definition on all 32,768 values per subgroup."""
    vm = VM(); sc = cv_scalars(vm, cv); hits = []; peak = 0; HgQ = None; Q = None; ref = sc['ref']; want = []
    for g in groups:
        Hg = group_base(g) & ~0xFFF & M; vm.s_(12)
        if Hg != HgQ: Q = build_Q(vm, sc, g); HgQ = Hg
        P = build_P(vm, sc, g, Q['U0g'])
        if not P['ok']: return dict(ok=0)
        peak = max(peak, P['peak'], scan_group(vm, sc, g, P, Q, hits)); Bg = group_base(g)
        want += [a for a in (Bg | SPPT[p] | spreadQ(j, L) for p in range(16 * NV) for j in range(16) for L in range(16)) if ref.hit(a)]
    same = sorted(hits) == sorted(want) and len(set(hits)) == len(hits)
    return dict(ok=int(same and vm.lane_bad == 0 and peak <= 32 and vm.n == main_ops(sc, groups)), hits=len(hits), ref_hits=len(want), same=int(same), ops=vm.n, formula=main_ops(sc, groups), lane_bad=vm.lane_bad, peak=peak)
def words(label, n): return list(struct.unpack('<%dI' % n, hashlib.shake_256(label.encode()).digest(4 * n)))
def cv_with_elo(w, elo):
    a, b, c = w[0], w[1], w[2]; E0 = ((w[3] & ~0xFFF) | elo) & M; return [a, b, c, (E0 + S0(a) + MAJ(a, b, c)) & M] + list(w[4:8])
PLAN = [(None, [SG32[7]]), (('elo', 4095), [SG32[11]]), (('p', 50), [SG32[17]]), (('p', 80), [SG32[25]]), (('p', 96), [SG32[29]]), (None, SG32[4:12])]
def pick(w, spec, g):
    if spec is None: return w
    elo = spec[1] if spec[0] == 'elo' else 4096 - (group_base(g) & 0xFFF) - SPPT[spec[1]]; return cv_with_elo(w, elo)
def run_fe(req):
    out = []
    for tr in req['trials']:
        t = tr['trial']; rec = dict(trial=t, message_a_hex=None, message_b_hex=None)
        if t < len(PLAN):
            w = words('%s|%s|cv' % (req['experiment_id'], tr['seed']), 8); spec, groups = PLAN[t]; cv = pick(w, spec, groups[0])
            try: res = check(cv, groups)
            except Exception as ex: res = dict(ok=0, error=type(ex).__name__)
            rec['observations'] = {k: v for k, v in res.items() if k != 'error'}
            if res.get('ok') == 1:
                m0 = struct.pack('>16I', *(w + w)); x1 = struct.pack('>16I', *([res['hits'], res['ops']] + w[:6] + w)); x2 = struct.pack('>16I', *([res['hits'] ^ 1, res['ops']] + w[:6] + w))
                rec['message_a_hex'] = (m0 + x1).hex(); rec['message_b_hex'] = (m0 + x2).hex()
        out.append(rec)
    return dict(schema_version=1, trials=out)
M32 = 0xFFFFFFFF; M256 = MASK256
def REP(x): return sum((x & (2**64 - 1)) << (64 * i) for i in range(4))
SC = sum(1 << (64 * i) for i in range(1, 4)); CLEAN = REP(M32)
K = [0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7,
     0xc19bf174, 0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147,
     0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb]
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
class VM64:
    def __init__(s, rng): s.n = 0; s.rng = rng; s.bad = 0
    def add(s, a, b): t = a + b; s.bad += (t >> 256 != 0) or ((t ^ a ^ b) & SC != 0); s.n += 1; return t & M256
    def xor(s, a, b): s.n += 1; return a ^ b
    def and_(s, a, b): s.n += 1; return a & b
    def or_(s, a, b): s.n += 1; return a | b
    def shl(s, a, k): s.n += 1; return (a << k) & M256
    def shr(s, a, k): s.n += 1; return a >> k
    def mov(s, a): s.n += 1; return a
    def ld(s, v): s.n += 2; return v
    def st(s, v): s.n += 2; return v
    def rnd(s): s.n += 1; return s.rng()
    def cmpbr(s, c): s.n += 2; return c
    def ctl(s, n): s.n += n
def sigma(rf, vm, d, x, a, b, c, plain=False):
    assert rf.r[x] & ~CLEAN == 0
    rf.op(lambda v: vm.shl(v, 32), 'y', x); rf.op(vm.or_, 'y', 'y', x); rf.op(lambda v: vm.shr(v, a), d, 'y'); rf.op(lambda v: vm.shr(v, b), 'u', 'y'); rf.op(vm.xor, d, d, 'u')
    rf.op(lambda v: vm.shr(v, c), 'u', x if plain else 'y'); rf.op(vm.xor, d, d, 'u'); rf.free('y', 'u'); rf.op(vm.and_, d, d, 'M')
KV = [REP(k) for k in K]; IVV = [REP(x) for x in IV]; CC = dict(IV0=REP(IV[0]), C62=REP(62), C12=REP(12), K63=REP(2**63 - 1), TOP=REP(2**63))
def step(rf, vm):
    sigma(rf, vm, 's1', 'e', 6, 11, 25); rf.op(vm.xor, 'ch', 'f', 'g'); rf.op(vm.and_, 'ch', 'ch', 'e'); rf.op(vm.xor, 'ch', 'ch', 'g')
    rf.op(vm.add, 't1', 'h', 's1'); rf.free('s1'); rf.op(vm.add, 'ch', 'ch', 'kw'); rf.free('kw'); rf.op(vm.add, 't1', 't1', 'ch'); rf.free('ch')
    sigma(rf, vm, 's0', 'a', 2, 13, 22); rf.op(vm.and_, 'm1', 'a', 'b'); rf.op(vm.or_, 'm2', 'a', 'b'); rf.op(vm.and_, 'm2', 'm2', 'c'); rf.op(vm.or_, 'm1', 'm1', 'm2'); rf.free('m2')
    rf.op(vm.add, 't2', 's0', 'm1'); rf.free('s0', 'm1')
    for d, s in (('h', 'g'), ('g', 'f'), ('f', 'e')): rf.op(vm.mov, d, s)
    rf.op(vm.add, 'e', 't1', 'd'); rf.op(vm.and_, 'e', 'e', 'M')
    for d, s in (('d', 'c'), ('c', 'b'), ('b', 'a')): rf.op(vm.mov, d, s)
    rf.op(vm.add, 'a', 't1', 't2'); rf.free('t1', 't2'); rf.op(vm.and_, 'a', 'a', 'M')
def batch(vm, W, fs):
    rf = RF(vm); rf.ld('M', CLEAN)
    for nm, x in zip('abcdefgh', IVV): rf.ld(nm, x)
    vm.ctl(2)
    for t in range(38):
        vm.ctl(3)
        if t < 16: rf.put('w', vm.rnd()); rf.op(vm.and_, 'w', 'w', 'M'); W[t] = vm.st(rf.r['w'])
        else:
            for nm, k in (('w2', 2), ('w7', 7), ('w15', 15), ('w16', 16)): rf.ld(nm, W[t - k])
            sigma(rf, vm, 'p1', 'w2', 17, 19, 10, True); rf.free('w2'); sigma(rf, vm, 'p0', 'w15', 7, 18, 3, True); rf.free('w15')
            rf.op(vm.add, 'w', 'p1', 'w7'); rf.free('p1', 'w7'); rf.op(vm.add, 'p0', 'p0', 'w16'); rf.free('w16'); rf.op(vm.add, 'w', 'w', 'p0'); rf.free('p0')
            rf.op(vm.and_, 'w', 'w', 'M'); W[t] = vm.st(rf.r['w'])
        rf.ld('kk', KV[t]); rf.op(vm.add, 'kw', 'w', 'kk'); rf.free('w', 'kk'); step(rf, vm)
    for i, nm in enumerate('abcdefgh'): fs[i] = vm.st(rf.r[nm])
    rf.free('b', 'c', 'd', 'e', 'f', 'g', 'h')
    for nm in CC: rf.ld(nm, CC[nm])
    rf.op(vm.add, 'c0', 'a', 'IV0'); rf.op(lambda v: vm.shr(v, 24), 'c0', 'c0'); rf.op(vm.and_, 'c0', 'c0', 'C62'); rf.op(vm.xor, 'c0', 'c0', 'C12')
    rf.op(vm.add, 'c0', 'c0', 'K63'); rf.op(vm.and_, 'c0', 'c0', 'TOP')
    vm.cmpbr(rf.r['c0'] != CC['TOP']); return rf.r['c0'], rf.peak
def ref38(m16):
    W = list(m16)
    for i in range(16, 38): W.append((ror(W[i-2], 17) ^ ror(W[i-2], 19) ^ (W[i-2] >> 10)) + W[i-7] + (ror(W[i-15], 7) ^ ror(W[i-15], 18) ^ (W[i-15] >> 3)) + W[i-16] & M32)
    a, b, c, d, e, f, g, h = IV
    for i in range(38):
        t1 = (h + (ror(e, 6) ^ ror(e, 11) ^ ror(e, 25)) + ((e & f) ^ (~e & g & M32)) + K[i] + W[i]) & M32; t2 = ((ror(a, 2) ^ ror(a, 13) ^ ror(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) & M32
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    return [(x + y) & M32 for x, y in zip(IV, [a, b, c, d, e, f, g, h])]
def lane(x, l): return (x >> (64 * l)) & M32
def trial(label, nb):
    kept = bad = 0; ws0 = None
    for b in range(nb):
        st = [0]
        def rng(): d = hashlib.shake_256(('%s|%d|%d' % (label, b, st[0])).encode()).digest(32); st[0] += 1; return int.from_bytes(d, 'little')
        vm = VM64(rng); W = [0] * 38; fs = [0] * 8; z, peak = batch(vm, W, fs)
        bad += vm.bad + (vm.n != 2412) + (peak > 16); ws = [W[t] for t in range(16)]
        for l in range(4):
            m16 = [lane(w, l) for w in ws]; cv = ref38(m16)
            bad += [(lane(fs[i], l) + IV[i]) & M32 for i in range(8)] != cv
            isk = ((cv[0] >> 24) & 62) == 12; kept += isk; bad += isk != (((z >> (64 * l + 63)) & 1) == 0)
            if ws0 is None: ws0 = m16
    return dict(ok=int(bad == 0), batches=nb, blocks=4 * nb, kept=kept, ops_per_batch=2412, bad=bad), ws0
def run_fb(req):
    out = []
    for tr in req['trials']:
        t = tr['trial']; rec = dict(trial=t, message_a_hex=None, message_b_hex=None)
        if t < 6:
            res, m16 = trial('%s|%s' % (req['experiment_id'], tr['seed']), 40); rec['observations'] = res
            if res['ok']:
                m0 = struct.pack('>16I', *m16); x1 = struct.pack('>16I', *([res['blocks'], res['kept']] + m16[:14])); x2 = struct.pack('>16I', *([res['blocks'] ^ 1, res['kept']] + m16[:14]))
                rec['message_a_hex'] = (m0 + x1).hex(); rec['message_b_hex'] = (m0 + x2).hex()
        out.append(rec)
    return dict(schema_version=1, trials=out)
def run_request(req): return run_fb(req) if 'fb-swar' in req['experiment_id'] else run_fe(req)
if __name__ == '__main__': sys.stdout.write(json.dumps(run_request(json.load(sys.stdin))))
