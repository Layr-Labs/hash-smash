# fe_lemma.py - organizer experiment fe-lemma-g16 (own code).  It EXECUTES the counted 256-bit-vector kernel of the group front end of the G16 filing (the main scan of
# fe_group.py, proof.md Sections G1, G2 and Appendix G-B, without the hit path) on organizer-seeded chaining values and compares it with the parent's scalar definition
#   t(a0) = (Hr + 5 - F(a0)) mod 2^13,  F(a0) = a0 + k0 + h(a0) + Cc2,  hit iff t in [0,8) U [7168,7176).
# A token pair (two distinct 128-byte messages, NOT a collision) is returned for a trial only if the vector program found exactly the hits of the definition on all
# 65,536 values of every group of the trial, no lane addition crossed a lane, at most 16 vector registers were live and the executed operation count equals the closed form.
import sys, json, hashlib, struct, functools
M = 0xffffffff; MASK256 = (1 << 256) - 1
K0, K1, Cc2 = 0x428a2f98, 0x71374491, 0x7af32e15
HR = (0x4b02d320 - 8174) & M
def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)
def S1(x): return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)
def CH(x, y, z): return (x & y) ^ (~x & z & M)
def MAJ(x, y, z): return (x & y) ^ (x & z) ^ (y & z)
class Ref:                                                       # the scalar definition
    def __init__(s, cv):
        a, b, c, d, e, f, g, h = cv; s.a, s.b, s.e, s.f, s.g = a, b, e, f, g
        s.k0 = (-S0(a) - MAJ(a, b, c) - h - S1(e) - CH(e, f, g) - K0) & M; s.E0base = (d - S0(a) - MAJ(a, b, c)) & M
    def hit(s, a0):
        E0 = (a0 + s.E0base) & M; hh = (-S0(a0) - MAJ(a0, s.a, s.b) - s.g - S1(E0) - CH(E0, s.e, s.f) - K1) & M
        t = (HR + 5 - (a0 + s.k0 + hh + Cc2)) & 8191; return t < 8 or 7168 <= t < 7176
PBITS, LANEPOS, JPOS = (2, 3, 4, 5, 6, 7, 10, 11), (13, 14, 15, 16), (12, 17, 23, 24)
def spreadP(p): return sum(((p >> t) & 1) << PBITS[t] for t in range(8))
def spreadQ(j, L): return sum(((j >> t) & 1) << JPOS[t] for t in range(4)) | sum(((L >> t) & 1) << LANEPOS[t] for t in range(4))
def group_base(g): return (9 << 26) | (g[3] << 25) | (g[2] << 18) | (g[1] << 8) | g[0]       # g = (lo2, b89, g5, b25)
G16 = [(0, 1, 30, 0), (0, 1, 29, 0), (0, 1, 30, 1), (0, 1, 29, 1), (0, 1, 28, 0), (1, 1, 30, 0), (1, 1, 30, 1), (1, 1, 29, 0),
       (2, 1, 29, 0), (2, 1, 29, 1), (2, 1, 30, 0), (2, 1, 30, 1), (2, 1, 28, 0), (3, 1, 29, 0), (3, 1, 29, 1), (3, 1, 28, 0)]
def REP16(x): return sum((x & 0xFFFF) << (16 * i) for i in range(16))
def REP32(x): return sum((x & 0xFFFFFFFF) << (32 * i) for i in range(8))
def from_lanes(l): return sum((x & 0xFFFF) << (16 * i) for i, x in enumerate(l))
LC16 = sum(1 << (16 * i) for i in range(1, 16)); LC32 = sum(1 << (32 * i) for i in range(1, 8))
class VM:                                                         # counts every executed operation (loads and stores 2, branch on a word 1, compare-and-branch 2); lane additions record a carry across a lane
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
    def ld(s, v): s.n += 2; return v
    def st(s, v): s.n += 2; return v
    def br(s, c): s.n += 1; return c
    def cmpbr(s, c): s.n += 2; return c
    def bc16(s, x): s.n += 8; return REP16(x)
    def bc32(s, x): s.n += 6; return REP32(x)
    def s_(s, n=1): s.n += n                                      # n scalar word operations declared at the call site
class RF:                                                         # register file: at most 16 live 256-bit registers
    def __init__(s, vm): s.vm = vm; s.r = {}; s.peak = 0
    def put(s, d, v): s.r[d] = v; s.peak = max(s.peak, len(s.r))
    def ld(s, d, v): s.put(d, s.vm.ld(v))
    def op(s, f, d, *a): s.put(d, f(*[s.r[x] for x in a]))
    def free(s, *names):
        for x in names: del s.r[x]
def s0img(b): return S0(1 << b) & 8191
def slot_L(r): return (r >> 1) + 8 * (r & 1)
ONE16, M12, M6, MASKW, C7FFF, NZALL = REP16(1), REP16(0xFFF), REP16(0x3F), REP16(0x1BF8), REP16(0x7FFF), REP16(0x8000)
M20_32, M7_32, M12_32 = REP32(0xFFFFF), REP32(0x7F), REP32(0xFFF)
SPP = [from_lanes([spreadP(16 * i + t) for t in range(16)]) for i in range(16)]
SPS0 = [from_lanes([S0(spreadP(16 * i + t)) & 8191 for t in range(16)]) for i in range(16)]
SPPT = [spreadP(p) for p in range(256)]
SL = [slot_L(r) for r in range(16)]
JSP = [sum(((j >> t) & 1) << JPOS[t] for t in range(4)) for j in range(16)]
JVC = [[(c + (j & 1) + (((j >> 1) & 1) << 5) + (((j >> 2) & 1) << 11) + (((j >> 3) & 1) << 12)) for c in range(2)] for j in range(16)]
JIMG = [functools.reduce(lambda x, y: x ^ y, [s0img(JPOS[t]) for t in range(4) if (j >> t) & 1], 0) for j in range(16)]
ULO = from_lanes([functools.reduce(lambda x, y: x ^ y, [s0img(LANEPOS[t]) for t in range(4) if (slot_L(r) >> t) & 1], 0) for r in range(16)])
SLOV = [sum((((m + 8 * h) << 1) & 0xFFFFFFFF) << (32 * m) for m in range(8)) for h in range(2)]
CVS_OPS = 64
def cv_scalars(vm, cv):
    a, b, c, d, e, f, g, h = cv; ref = Ref(cv); vm.s_(CVS_OPS)                        # 64 scalar operations (itemised in proof Section G2)
    E0b = ref.E0base; KF = (ref.k0 + Cc2 - g - K1) & M; pp = a & b
    return dict(ref=ref, E0base=E0b, elo=E0b & 0xFFF, mjc=pp & 0xFFF, abx=(a ^ b) & 0xFFF, f12=f & 0xFFF, ef12=(e ^ f) & 0xFFF, T0=(HR + 5 - KF) & 8191,
                ab12=(pp >> 12) & 1, abx12=((a ^ b) >> 12) & 1, f12b=(f >> 12) & 1, ef12b=((e ^ f) >> 12) & 1, e12=(E0b >> 12) & 1)
def build_P(vm, sc, BgLow):
    rf = RF(vm)
    for nm, val in (('ELO', sc['elo']), ('MJC', sc['mjc']), ('ABX', sc['abx']), ('F12', sc['f12']), ('EF12', sc['ef12']), ('T0', sc['T0'])): rf.put(nm, vm.bc16(val))
    vm.s_(10)
    for nm, val in (('BGV', BgLow), ('NBG', 8192 - BgLow), ('S0BG', S0(BgLow) & 8191)): rf.put(nm, vm.bc16(val))
    rf.ld('M12', M12); rf.ld('ONE', ONE16)
    NaP = []; U0P = []; U1P = []; CVc = []; passes = [[], []]; cnt0 = cnt1 = 0
    for i in range(16):
        vm.s_(3); rf.ld('spp', SPP[i])
        rf.op(vm.add16, 'lw', 'spp', 'BGV'); rf.op(vm.sub16, 'nl', 'NBG', 'spp'); rf.free('spp')
        rf.op(vm.add16, 'na', 'T0', 'nl'); rf.free('nl'); rf.op(vm.add16, 'tt', 'lw', 'ELO')
        rf.op(vm.and_, 'mj', 'ABX', 'lw'); rf.free('lw'); rf.op(vm.add16, 'mj', 'MJC', 'mj'); rf.op(vm.add16, 'na', 'na', 'mj'); rf.free('mj')
        rf.op(vm.and_, 'e', 'tt', 'M12'); rf.op(lambda a: vm.shr(a, 12), 'cv', 'tt'); rf.free('tt'); rf.op(vm.and_, 'cv', 'cv', 'ONE')
        cvv = rf.r['cv']; vm.cmpbr(cvv != 0); vm.cmpbr(cvv != ONE16); vm.s_(2)
        if cvv != 0: passes[1].append(i); cnt1 += 1
        if cvv != ONE16: passes[0].append(i); cnt0 += 1
        CVc.append(vm.st(cvv)); rf.free('cv')
        rf.op(vm.and_, 'ch', 'e', 'EF12'); rf.op(vm.xor, 'ch', 'ch', 'F12'); rf.op(vm.add16, 'na', 'na', 'ch'); rf.free('ch')
        NaP.append(vm.st(rf.r['na'])); rf.free('na'); rf.ld('M6', M6)
        rf.op(lambda a: vm.shr(a, 6), 'a', 'e'); rf.op(vm.and_, 'a', 'a', 'M6'); rf.op(lambda a: vm.shr(a, 11), 'b', 'e'); rf.op(vm.and_, 'b', 'b', 'ONE')
        rf.op(vm.xor, 'a', 'a', 'b'); rf.free('b'); rf.op(vm.and_, 'c', 'e', 'M6'); rf.free('e', 'M6'); rf.op(lambda a: vm.shl(a, 7), 'c', 'c'); rf.op(vm.xor, 'a', 'a', 'c'); rf.free('c')
        U1P.append(vm.st(rf.r['a'])); rf.free('a'); rf.ld('u', SPS0[i]); rf.op(vm.xor, 'u', 'u', 'S0BG'); U0P.append(vm.st(rf.r['u'])); rf.free('u')
    vm.s_(6); s1 = 16 - cnt1; ov = cnt0 - s1
    ok = passes[0] == list(range(cnt0)) and passes[1] == list(range(s1, 16)) and ov in (0, 1)       # the class is monotone in p
    return dict(NaP=NaP, U0P=U0P, U1P=U1P, CVc=CVc, passes=passes, mstar=(s1 if ov == 1 else None), peak=rf.peak, ok=ok)
def build_Q(vm, sc, g):
    Bg = group_base(g); Hg = Bg & ~0xFFF & M; rf = RF(vm); vm.s_(13)
    H12 = ((Hg + (sc['E0base'] & ~0xFFF)) & M) >> 12; U0g = S0(Hg) & 8191; QNB = [[None, None] for _ in range(2)]
    for c in range(2):
        for j0 in range(2):
            vm.s_(10); aq = j0 ^ sc['ab12'] ^ (sc['abx12'] & j0) ^ sc['f12b'] ^ (sc['ef12b'] & (sc['e12'] ^ c ^ j0)); QNB[c][j0] = vm.st(vm.bc16((0x400 + 4096 * aq) & 8191))
    for nm, val in (('M20', M20_32), ('M7', M7_32), ('M12', M12_32), ('ULO', ULO), ('SL0', SLOV[0]), ('SL1', SLOV[1])): rf.ld(nm, val)
    Q0 = []; Q1 = [[None, None] for _ in range(16)]
    for j in range(16):
        vm.s_(3); vm.ld(JIMG[j]); vm.s_(1); rf.put('t', vm.bc16(U0g ^ JIMG[j])); rf.op(vm.xor, 't', 't', 'ULO'); Q0.append(vm.st(rf.r['t'])); rf.free('t')
        for c in range(2):
            vm.ld(JVC[j][c]); vm.s_(2); rf.put('bv', vm.bc32((H12 + JVC[j][c]) & 0xFFFFF))
            for h in range(2):
                rf.op(vm.add32, 'V', 'bv', 'SL%d' % h); rf.op(vm.and_, 'V', 'V', 'M20'); rf.op(vm.and_, 'x', 'V', 'M7'); rf.op(lambda a: vm.shl(a, 6), 'x', 'x')
                rf.op(vm.and_, 'y', 'V', 'M12'); rf.op(lambda a: vm.shl(a, 1), 'y', 'y'); rf.op(lambda a: vm.shr(a, 13), 'z', 'V'); rf.op(vm.and_, 'z', 'z', 'M7'); rf.free('V')
                rf.op(vm.xor, 'x', 'x', 'y'); rf.op(vm.xor, 'h%d' % h, 'x', 'z'); rf.free('x', 'y', 'z')
            rf.free('bv'); rf.op(lambda a: vm.shl(a, 16), 'h1', 'h1'); rf.op(vm.or_, 'h0', 'h0', 'h1'); Q1[j][c] = vm.st(rf.r['h0']); rf.free('h0', 'h1')
    return dict(QNB=QNB, Q0=Q0, Q1=Q1, peak=rf.peak)
def scan_group(vm, sc, g, P, hits):
    """Main scan of one group (hit decoding is not counted here: the hit path is not part of this experiment)."""
    Bg = group_base(g); Q = build_Q(vm, sc, g); rf = RF(vm); rf.ld('MASKW', MASKW); rf.ld('C7FFF', C7FFF); rf.ld('NZALL', NZALL); mstar = P['mstar']
    for c in range(2):
        vm.s_(4); L = P['passes'][c]
        for b0 in range(0, len(L), 2):
            blk = L[b0:b0 + 2]; vm.s_(4)
            for v, i in enumerate(blk): rf.ld('p0_%d' % v, P['U0P'][i]); rf.ld('p1_%d' % v, P['U1P'][i])
            for j in range(16):
                vm.s_(4); rf.ld('qn', Q['QNB'][c][j & 1]); rf.ld('q0', Q['Q0'][j]); rf.ld('q1', Q['Q1'][j][c])
                for v, i in enumerate(blk): rf.ld('t', P['NaP'][i]); rf.op(vm.add16, 'z%d' % v, 't', 'qn')
                rf.free('t', 'qn')
                for k in range(16):
                    if k: rf.op(vm.rot16, 'q0', 'q0'); rf.op(vm.rot16, 'q1', 'q1')
                    for v in range(len(blk)):
                        rf.op(vm.xor, 'x', 'p0_%d' % v, 'q0'); rf.op(vm.add16, 't', 'z%d' % v, 'x'); rf.op(vm.xor, 'x', 'p1_%d' % v, 'q1'); rf.op(vm.add16, 't', 't', 'x')
                        rf.op(vm.and_, 't', 't', 'MASKW'); rf.op(vm.add16, 'n%d' % v, 't', 'C7FFF'); rf.free('x', 't')       # bit 15 of a lane is 0 iff the lane is a hit
                    if len(blk) == 2: rf.op(vm.and_, 'a', 'n0', 'n1')
                    else: rf.put('a', rf.r['n0'])
                    rf.op(vm.and_, 'a', 'a', 'NZALL'); rf.op(vm.xor, 'a', 'a', 'NZALL')
                    fired = vm.br(rf.r['a'] != 0); rf.free('a')
                    if fired:                                                    # decoding of the hit lanes: plain code, not counted
                        for v, i in enumerate(blk):
                            m = (rf.r['n%d' % v] ^ NZALL) & NZALL
                            for s in range(16):
                                if (m >> (16 * s + 15)) & 1 and (i != mstar or ((P['CVc'][i] >> (16 * s)) & 1) == c):
                                    hits.append(Bg | SPPT[16 * i + s] | JSP[j] | (SL[(s - k) % 16] << 13))
                rf.free(*[x for x in list(rf.r) if x.startswith(('z', 'n'))])
            vm.cmpbr(True); vm.s_(1)
            rf.free(*[x for x in list(rf.r) if x.startswith(('p0_', 'p1_', 'q0', 'q1'))])
    return max(rf.peak, Q['peak'])
def block_cost(L):
    per_k = 16 if L == 2 else 9; per_j = 4 + 6 + 3 * L + 16 * per_k + 15 * 2
    return 4 + 3 + 4 * L + 16 * per_j
PB_OPS, QB_OPS = 812, 1465; GROUP_FIXED = 12 + 8 + 6 + QB_OPS
def passes_of(BgLow, elo):
    cl = [[1 if (BgLow + SPPT[16 * i + t] + elo) >= 4096 else 0 for t in range(16)] for i in range(16)]
    return [i for i in range(16) if not all(cl[i])], [i for i in range(16) if any(cl[i])]
def main_ops(sc, groups):
    tot = CVS_OPS; seen = None
    for g in groups:
        BgLow = group_base(g) & 0xFFF
        if BgLow != seen: tot += PB_OPS; seen = BgLow
        tot += GROUP_FIXED + sum((len(p) // 2) * block_cost(2) + (len(p) % 2) * block_cost(1) for p in passes_of(BgLow, sc['elo']))
    return tot
def check(cv, groups):
    """The production path of the main scan over `groups` (P sides shared between neighbouring groups of equal BgLow) against the definition on all 65,536 values per group."""
    vm = VM(); sc = cv_scalars(vm, cv); hits = []; peak = 0; BgLowP = None; P = None; ref = sc['ref']; want = []
    for g in groups:
        BgLow = group_base(g) & 0xFFF; vm.s_(12)
        if BgLow != BgLowP: P = build_P(vm, sc, BgLow); BgLowP = BgLow; peak = max(peak, P['peak'])
        if not P['ok']: return dict(ok=0)
        peak = max(peak, scan_group(vm, sc, g, P, hits)); Bg = group_base(g)
        want += [a for a in (Bg | SPPT[p] | spreadQ(j, L) for p in range(256) for j in range(16) for L in range(16)) if ref.hit(a)]
    same = sorted(hits) == sorted(want) and len(set(hits)) == len(hits)
    return dict(ok=int(same and vm.lane_bad == 0 and peak <= 16 and vm.n == main_ops(sc, groups)), hits=len(hits), ref_hits=len(want), same=int(same), ops=vm.n, formula=main_ops(sc, groups), lane_bad=vm.lane_bad, peak=peak)
def words(label, n): return list(struct.unpack('<%dI' % n, hashlib.shake_256(label.encode()).digest(4 * n)))
def cv_with_elo(w, elo):                                           # organizer-seeded chaining value with E0base mod 2^12 = elo (d is solved for it)
    a, b, c = w[0], w[1], w[2]; E0 = ((w[3] & ~0xFFF) | elo) & M; return [a, b, c, (E0 + S0(a) + MAJ(a, b, c)) & M] + list(w[4:8])
# trials 0..4 (one group each): a seed value; an edge value elo = 4095; the class boundary at p* = 100 (a mixed vector, 17 vectors) and at p* = 80 (odd passes); a seed value of another BgLow;
# trial 5: the production path over four groups (two P sides, each shared by two groups)
PLAN = [(None, [G16[3]]), (('elo', 4095), [G16[5]]), (('p', 100), [G16[8]]), (('p', 80), [G16[12]]), (None, [G16[14]]), (None, G16[3:7])]
def pick(w, spec, g):
    if spec is None: return w
    elo = spec[1] if spec[0] == 'elo' else 4096 - (group_base(g) & 0xFFF) - SPPT[spec[1]]; return cv_with_elo(w, elo)
def run_request(req):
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
if __name__ == '__main__': sys.stdout.write(json.dumps(run_request(json.load(sys.stdin))))
