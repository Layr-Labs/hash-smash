#!/usr/bin/env python3
"""
r5live.py -- Pure-Python replica of am_r5_v16_final.c for python-message-pairs-v1.
Zero advice, zero stored differentials/subspaces: derives CORE #593, ch582 beta1, R1_REQ,
PURE_A1, R2_A2, S7(m=9), B3_ACT, and B3_CONE strictly online from FIPS 202 RHO and RC24.
Executes unselected organizer-seeded trials 0..N_LIVE-1 strictly inside CAP = 25,500
target-compression equivalents (34,552,500 WordRAM256 ops at C(5)=1,355), returning every
winning 271-byte 5-round prefix SHA3-256 collision pair for direct host verification.
"""
import hashlib
import json
import sys
CAP_COMPS = 25500
C5 = 1355
CAP_WOPS = CAP_COMPS * C5
WOP_P_FLAT = 4900000
WOP_CDCL_ENTRY = 70000
WOP_CDCL_PROP = 705
WOP_CDCL_CONF = 3400
WOP_PRE = 260000
WOP_R0 = 1300000
WOP_W2 = 700000
WOP_R1 = 850000
WOP_S7 = 320000
WOP_K0 = 200000
WOP_ES_INIT = 1750000
WOP_ES_OUT_BASE = 450000
WOP_ES_OUT_K = 28
WOP_STEP = {8: 82, 9: 90, 10: 98, 11: 106, 12: 120}
WOP_VER = 4*1355 + 26000
WOP_B4 = 9200
WOP_KV = 800
WOP_M1B = 2800
WOP_M1L = 42
CDCL_PROP_BATCH = 64
V8_M1_K = 16
V8_RELAX_FB = 45
V8_MAX_CONFS = 25
V8_MIN_D0_A = 42
V8_MIN_D0_B = 39
V8_MIN_DS = 12
N_LIVE = 8
MASK64 = (1 << 64) - 1
RHO = [0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14]
RC24 = [
 0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
 0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
 0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
 0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
 0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
 0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
def rotl64(x, r):
 r &= 63
 return ((x << r) | (x >> (64 - r))) & MASK64 if r else (x & MASK64)
def ctz(x):
 return (x & -x).bit_length() - 1
def pop(x):
 return x.bit_count()
def par(x):
 return x.bit_count() & 1
def lmap_state(A):
 C = [A[x] ^ A[x+5] ^ A[x+10] ^ A[x+15] ^ A[x+20] for x in range(5)]
 D = [C[(x+4)%5] ^ rotl64(C[(x+1)%5], 1) for x in range(5)]
 B = [0] * 25
 for y in range(5):
  for x in range(5):
   i = x + 5*y
   B[y + 5*((2*x+3*y)%5)] = rotl64(A[i] ^ D[x], RHO[i])
 return B
def chi_state(B):
 return [B[x+5*y] ^ (((~B[(x+1)%5+5*y]) & MASK64) & B[(x+2)%5+5*y]) for y in range(5) for x in range(5)]
def keccak_p(s, nr):
 s = s[:]
 for r in range(nr):
  s = chi_state(lmap_state(s))
  s[0] ^= RC24[r]
 return s
def sha3_256_r5_271(msg):
 s = [0] * 25
 for i in range(17):
  s[i] ^= int.from_bytes(msg[i*8:i*8+8], "little")
 s = keccak_p(s, 5)
 blk1 = msg[136:] + b"\x86"
 for i in range(17):
  s[i] ^= int.from_bytes(blk1[i*8:i*8+8], "little")
 s = keccak_p(s, 5)
 return b"".join(s[i].to_bytes(8, "little") for i in range(4))
def apply_theta_inv_p(P):
 v = P[:]
 for k in (0, 1, 2, 3, 4, 5, 7):
  p = (1 << k) % 5; q = (4 << k) % 5; sh = (1 << k) & 63
  v = [v[x] ^ v[(x+5-p)%5] ^ rotl64(v[(x+5-q)%5], sh) for x in range(5)]
 return [v[(x+4)%5] ^ rotl64(v[(x+1)%5], 1) for x in range(5)]
def linv_state(B):
 A = [0] * 25
 for y in range(5):
  for x in range(5):
   i = x + 5*y
   A[i] = rotl64(B[y + 5*((2*x+3*y)%5)], (64 - RHO[i]) & 63)
 P = [A[x] ^ A[x+5] ^ A[x+10] ^ A[x+15] ^ A[x+20] for x in range(5)]
 T = apply_theta_inv_p(P)
 for x in range(5):
  for y in range(5):
   A[x+5*y] ^= T[x]
 return A
CHI5 = [v ^ (((~((v>>1)|((v&1)<<4))) & 31) & ((v>>2)|((v&3)<<3))) & 31 for v in range(32)]
DDT = [[0]*32 for _ in range(32)]
vlist = [[[] for _ in range(32)] for _ in range(32)]
for d in range(1, 32):
 for v in range(32):
  dy = CHI5[v] ^ CHI5[v ^ d]
  DDT[d][dy] += 1
  vlist[dy][d].append(v)
DDT[0][0] = 32
WT_D = [0] + [5 - ctz(DDT[d][CHI5[0]^CHI5[d]]) for d in range(1, 32)]
MIN_W1 = [0] + [min(5 - ctz(len(vlist[dy][d])) for d in range(1, 32) if vlist[dy][d]) for dy in range(1, 32)]
BIT_MASK = [[sum(1<<d for d in range(32) if ((d>>x)&1)==b) for b in (0, 1)] for x in range(5)]
COMPAT_ALL = [1] + [0]*31
COMPAT_WT3 = [1] + [0]*31
VSET_WT = [[0]*32 for _ in range(32)]
VSET_B0 = [[0]*32 for _ in range(32)]
VSET_NB = [[0]*32 for _ in range(32)]
VSET_VEC = [[[] for _ in range(32)] for _ in range(32)]
VSET_ANN = [[[] for _ in range(32)] for _ in range(32)]
A1_B0 = [[0]*32 for _ in range(32)]
A1_NB = [[0]*32 for _ in range(32)]
A1_VEC = [[[] for _ in range(32)] for _ in range(32)]
FIX_BIT = [[[-1]*5 for _ in range(32)] for _ in range(32)]
A1_FIX_BIT = [[[-1]*5 for _ in range(32)] for _ in range(32)]
VSET_NB[0][0] = 5; A1_NB[0][0] = 5
VSET_VEC[0][0] = [1<<(4-k) for k in range(5)]
A1_VEC[0][0] = [1<<(4-k) for k in range(5)]
for dy in range(1, 32):
 ca = c3 = 0
 for d in range(1, 32):
  vs = vlist[dy][d]
  if not vs: continue
  ca |= 1 << d
  wt = 5 - ctz(len(vs))
  VSET_WT[dy][d] = wt
  if wt <= 3: c3 |= 1 << d
  b0 = vs[0]; ab0 = CHI5[b0]
  bor = abor = 0; band = aband = 31
  bvec = []; avec = []
  for i, v in enumerate(vs):
   cv = CHI5[v]
   bor |= v; band &= v; abor |= cv; aband &= cv
   if i == 0: continue
   u = v ^ b0
   for bv in bvec:
    if (u ^ bv) < u: u ^= bv
   if u: bvec.append(u); bvec.sort(reverse=True)
   au = cv ^ ab0
   for av in avec:
    if (au ^ av) < au: au ^= av
   if au: avec.append(au); avec.sort(reverse=True)
  for x in range(5):
   if not ((bor>>x)&1): FIX_BIT[dy][d][x] = 0
   elif (band>>x)&1: FIX_BIT[dy][d][x] = 1
   if not ((abor>>x)&1): A1_FIX_BIT[dy][d][x] = 0
   elif (aband>>x)&1: A1_FIX_BIT[dy][d][x] = 1
  VSET_B0[dy][d] = b0; VSET_NB[dy][d] = len(bvec); VSET_VEC[dy][d] = bvec
  A1_B0[dy][d] = ab0; A1_NB[dy][d] = len(avec); A1_VEC[dy][d] = avec
  piv_col = []; is_p = [0]*5; rv = bvec[:]
  for k, bv in enumerate(rv):
   hi = bv.bit_length() - 1; piv_col.append(hi); is_p[hi] = 1
  for k in range(len(rv)):
   for j in range(k):
    if (rv[j] >> piv_col[k]) & 1: rv[j] ^= rv[k]
  anns = []
  for f in range(5):
   if not is_p[f]:
    m = 1 << f
    for k, bv in enumerate(rv):
     if (bv >> f) & 1: m |= 1 << piv_col[k]
    anns.append((m, par(m & b0)))
  VSET_ANN[dy][d] = anns
 COMPAT_ALL[dy] = ca; COMPAT_WT3[dy] = c3
THETA_INV = []
tx0 = apply_theta_inv_p([1, 0, 0, 0, 0])
for x in range(5):
 t = tx0[:]
 for z in range(64):
  w = [0]*5
  for k in range(5): w[(x+k)%5] = t[k]
  THETA_INV.append(w)
  t = [((v<<1)|(v>>63)) & MASK64 for v in t]
A2B_ROW = [0]*1600; A2B_X = [0]*1600
B2A_X = [0]*25; B2A_Y = [0]*25; B2A_R = [0]*25
for ay in range(5):
 for ax in range(5):
  i = ax + 5*ay; X = ay; Y = (2*ax+3*ay)%5; rr = RHO[i]; bl = X + 5*Y
  B2A_X[bl] = ax; B2A_Y[bl] = ay; B2A_R[bl] = rr
  for az in range(64):
   a = 64*i + az; A2B_ROW[a] = Y*64 + ((az+rr)&63); A2B_X[a] = X
class Budget:
 def __init__(self, cap):
  self.cap = cap; self.p = 0; self.c = 0; self.es = 0; self.ev = 0
 def tot(self): return self.p + self.c + self.es + self.ev
 def charge(self, bucket, cost):
  if self.tot() + cost > self.cap: return False
  setattr(self, bucket, getattr(self, bucket) + cost)
  return True
class Shake256:
 def __init__(self, seed, bud, bucket):
  self.s = [0]*25; self.bud = bud; self.exhausted = False
  blk = seed + b"\x1f" + b"\x00"*(134 - len(seed)) + b"\x80"
  for i in range(17): self.s[i] ^= int.from_bytes(blk[i*8:i*8+8], "little")
  self.s = keccak_p(self.s, 24)
  setattr(bud, bucket, getattr(bud, bucket) + 6600)
  self.buf = b"".join(self.s[i].to_bytes(8, "little") for i in range(17))
  self.pos = 0
 def get_bytes(self, n, bucket):
  out = bytearray()
  while len(out) < n:
   if self.pos == 136:
    if not self.bud.charge(bucket, 6600):
     self.exhausted = True
     return bytes(out) + b"\x00"*(n - len(out))
    self.s = keccak_p(self.s, 24)
    self.buf = b"".join(self.s[i].to_bytes(8, "little") for i in range(17))
    self.pos = 0
   take = min(n - len(out), 136 - self.pos)
   out.extend(self.buf[self.pos:self.pos+take])
   self.pos += take
  return bytes(out)
 def u32(self, bucket):
  return int.from_bytes(self.get_bytes(4, bucket), "little")
def stage_p_discover():
 oe = [(ax, y1, y2, (RHO[ax+5*y2]-RHO[ax+5*y1])&63, RHO[ax+5*y1], RHO[ax+5*y2])
   for ax in range(5) for y1 in range(5) for y2 in range(5) if y1 != y2]
 by_ydz = [[[] for _ in range(64)] for _ in range(5)]
 by_y = [[] for _ in range(5)]
 for e, ed in enumerate(oe):
  by_ydz[ed[1]][ed[3]].append(e); by_y[ed[1]].append(e)
 c2 = []
 for i in range(len(oe)):
  for j in range(i+1, len(oe)):
   if oe[i][2] == oe[j][2] and oe[i][3] == oe[j][3] and oe[i][3] != 0 and len(c2) < 128:
    p1, p2 = oe[i], oe[j]
    az1 = (-p1[4])&63; az2 = (-p2[4])&63
    l1a, l1b = p1[0]+5*p1[1], p1[0]+5*p1[2]
    l2a, l2b = p2[0]+5*p2[1], p2[0]+5*p2[2]
    m1, m2 = 1<<az1, 1<<az2
    if (l1a==l2a and m1==m2) or (l1a==l2b and m1==m2) or (l1b==l2a and m1==m2) or (l1b==l2b and m1==m2):
     continue
    c2.append((p1[3], (1<<p1[1])^(1<<p2[1]), l1a, l1b, l2a, l2b, m1, m2))
 c2_bkt = [[] for _ in range(32)]
 for item in c2: c2_bkt[item[1]].append(item)
 seen = set(); best_sc = 999999; G_ALPHA3 = G_BETA2 = None
 for e0, ed0 in enumerate(oe):
  s1 = ed0[3]
  if not s1: continue
  for e1 in by_y[ed0[2]]:
   ed1 = oe[e1]
   if ed1[0] == ed0[0] and ed1[2] == ed0[1]: continue
   s2 = (s1 + ed1[3]) & 63
   if not s2 or s2 == s1: continue
   need = (-s2) & 63
   for e2 in by_ydz[ed1[2]][need]:
    if e0 >= e2: continue
    ed2 = oe[e2]
    par3 = (1<<ed0[1]) ^ (1<<ed2[2])
    if not c2_bkt[par3]: continue
    a3_3 = [0]*25; ok3 = True
    for ed, cs in ((ed0,0),(ed1,s1),(ed2,s2)):
     m = 1 << ((cs - ed[4])&63)
     la, lb = ed[0]+5*ed[1], ed[0]+5*ed[2]
     if (a3_3[la]&m) or (a3_3[lb]&m): ok3 = False; break
     a3_3[la] |= m; a3_3[lb] |= m
    if not ok3: continue
    for s3, _, l1a, l1b, l2a, l2b, m1, m2 in c2_bkt[par3]:
     if s3 == s1 or s3 == s2: continue
     if (a3_3[l1a]&m1) or (a3_3[l1b]&m1) or (a3_3[l2a]&m2) or (a3_3[l2b]&m2): continue
     a3 = a3_3[:]; a3[l1a]|=m1; a3[l1b]|=m1; a3[l2a]|=m2; a3[l2b]|=m2
     key = tuple(a3)
     if key in seen: continue
     seen.add(key)
     b3 = lmap_state(a3); w3 = 0
     for y in range(5):
      nz = b3[5*y]|b3[1+5*y]|b3[2+5*y]|b3[3+5*y]|b3[4+5*y]
      while nz:
       z = ctz(nz); nz &= nz - 1
       d = sum(((b3[x+5*y]>>z)&1)<<x for x in range(5))
       w3 += WT_D[d]
     if w3 > 19: continue
     praw = [0]*5; t0_base = 0; v_cb = []; v_t0 = []; v_pos = []
     for y in range(5):
      nz = a3[5*y]|a3[1+5*y]|a3[2+5*y]|a3[3+5*y]|a3[4+5*y]
      while nz:
       z = ctz(nz); nz &= nz - 1
       o = sum(((a3[x+5*y]>>z)&1)<<x for x in range(5))
       if pop(o) != 1: continue
       x0 = ctz(o); bl0 = x0+5*y; cb0 = B2A_X[bl0]*64 + ((z - B2A_R[bl0])&63)
       praw[cb0>>6] ^= 1 << (cb0&63); t0_base ^= THETA_INV[cb0][0]
       for xx in ((x0+4)%5, (x0+3)%5):
        bl = xx+5*y; cb = B2A_X[bl]*64 + ((z - B2A_R[bl])&63)
        v_cb.append(cb); v_t0.append(THETA_INV[cb][0]); v_pos.append((xx, y, z))
     if len(v_cb) != 20: continue
     ucb = []; vmask = [0]*5; v_bit = []
     for c in v_cb:
      if c not in ucb: ucb.append(c); vmask[c>>6] |= 1<<(c&63)
      v_bit.append(1 << ucb.index(c))
     hp_fixed = sum(pop(praw[k] & ~vmask[k]) for k in range(5))
     if hp_fixed > 8: continue
     hp_lim = 8 - hp_fixed
     p_var = sum(1<<s for s, c in enumerate(ucb) if (praw[c>>6]>>(c&63))&1)
     h_var0 = pop(p_var)
     if h_var0 > hp_lim + 4: continue
     need_drop = h_var0 - hp_lim
     dec = [k for k in range(20) if p_var & v_bit[k]]
     inc = [k for k in range(20) if not (p_var & v_bit[k])]
     cands = []
     if len(ucb) == 20:
      from itertools import combinations
      for w in range(5):
       if need_drop > w: continue
       for d_cnt in range(max(0, (need_drop + w + 1)//2), min(w, len(dec))+1):
        i_cnt = w - d_cnt
        if i_cnt > len(inc): continue
        for dc in combinations(dec, d_cnt):
         td = t0_base
         for idx in dc: td ^= v_t0[idx]
         for ic in combinations(inc, i_cnt):
          tt = td
          for idx in ic: tt ^= v_t0[idx]
          if pop(tt) <= 12 and len(cands) < 16:
           cands.append(dc + ic)
     for idxs in cands:
      b2 = a3[:]
      for idx in idxs:
       xx, yy, zz = v_pos[idx]; b2[xx+5*yy] ^= 1 << zz
      a2 = linv_state(b2); mw1 = 0
      for y in range(5):
       nz = a2[5*y]|a2[1+5*y]|a2[2+5*y]|a2[3+5*y]|a2[4+5*y]
       while nz:
        z = ctz(nz); nz &= nz - 1
        o = sum(((a2[x+5*y]>>z)&1)<<x for x in range(5))
        mw1 += MIN_W1[o]
      sc = mw1*100 + 20 + len(idxs)
      if sc < best_sc:
       best_sc = sc; G_ALPHA3 = a3; G_BETA2 = b2
 G_ALPHA2 = linv_state(G_BETA2)
 G_BETA3 = lmap_state(G_ALPHA3)
 p2_cap_r1 = [-1]*320; p2_cap_r2 = [-1]*320
 for ay in range(5):
  for ax in range(5):
   i = ax+5*ay; X = ay; Y = (2*ax+3*ay)%5; rr = RHO[i]
   for az in range(64):
    a = 64*i + az
    if a >= 1080:
     r = Y*64 + ((az+rr)&63)
     if X == 3: p2_cap_r1[ax*64+az] = r
     elif X == 4: p2_cap_r2[ax*64+az] = r
 ca3 = [((1 if (COMPAT_ALL[dy]&BIT_MASK[3][0]) else 0)|(2 if (COMPAT_ALL[dy]&BIT_MASK[3][1]) else 0)) for dy in range(32)]
 ca4 = [((1 if (COMPAT_ALL[dy]&BIT_MASK[4][0]) else 0)|(2 if (COMPAT_ALL[dy]&BIT_MASK[4][1]) else 0)) for dy in range(32)]
 base_b1 = [0]*25; vr = []
 for y in range(5):
  for z in range(64):
   o = sum(((G_ALPHA2[x+5*y]>>z)&1)<<x for x in range(5))
   if not o: continue
   mw = min(VSET_WT[o][d] for d in range(1, 32) if DDT[d][o])
   ds = [d for d in range(1, 32) if DDT[d][o] and VSET_WT[o][d] == mw]
   if len(ds) == 1:
    for x in range(5):
     if (ds[0]>>x)&1: base_b1[x+5*y] |= 1 << z
   else:
    vr.append((y, z, ds))
 nvr = len(vr)
 base_a1 = linv_state(base_b1)
 def t_of_b(b):
  U = [rotl64(b[y+5*((2*x+3*y)%5)], 64-RHO[x+5*y]) for y in range(5) for x in range(5)]
  P = [U[x]^U[x+5]^U[x+10]^U[x+15]^U[x+20] for x in range(5)]
  T = [0]*5
  for x in range(5):
   m = P[x]
   while m:
    z = ctz(m); m &= m - 1
    for k in range(5): T[k] ^= THETA_INV[x*64+z][k]
  return T
 T_base = t_of_b(base_b1)
 T_d = []; vr_da1 = []
 for y, z, ds in vr:
  td_i = []; da1_i = []
  for dv in ds:
   b = [0]*25
   for x in range(5):
    if (dv>>x)&1: b[x+5*y] |= 1 << z
   da1_i.append(linv_state(b)); td_i.append(t_of_b(b))
  T_d.append(td_i); vr_da1.append(da1_i)
 def p2_sc(p0,p1,p2,p3,p4):
  q = ((~p1)&MASK64) | p2
  np4 = (~p4)&MASK64; np3 = (~p3)&MASK64; np1 = (~p1)&MASK64; np2 = (~p2)&MASK64; np0 = (~p0)&MASK64
  g7 = (p4&p0&q) | (np4 & ((np3&q) | (p3 & ((p0&np1&np2) | (np0&p2)))))
  b15 = p4 & np3 & np0 & q
  return 3*pop(g7) - 2*pop(b15)
 p2_clist = [c for c in range(320) if p2_cap_r1[c] != -1 and p2_cap_r2[c] != -1]
 pad_w0 = 0xFF << 37
 p2_rng = 0x12345678; seen1 = set(); seen2 = set(); best_sh = -1; best_ch = [0]*nvr
 for st in range(16):
  ch = [0]*nvr
  for i in range(nvr):
   p2_rng = (p2_rng * 1664525 + 1013904223) & 0xFFFFFFFF
   rv = p2_rng >> 16; d = len(vr[i][2])
   if d == 4: ch[i] = rv & 3
   elif d == 5: ch[i] = rv % 5
   else: ch[i] = rv % d
  T = T_base[:]
  for i in range(nvr):
   for w in range(5): T[w] ^= T_d[i][ch[i]][w]
  cur_sc = p2_sc(*T); imp = True
  while imp:
   imp = False
   for i in range(nvr):
    bk = ch[i]; bs = cur_sc
    bi = [T[w]^T_d[i][ch[i]][w] for w in range(5)]
    for k in range(len(vr[i][2])):
     if k == ch[i]: continue
     sc = p2_sc(*(bi[w]^T_d[i][k][w] for w in range(5)))
     if sc > bs: bs = sc; bk = k
    if bk != ch[i]:
     T = [bi[w]^T_d[i][bk][w] for w in range(5)]; ch[i] = bk; cur_sc = bs; imp = True
   if not imp:
    k1 = tuple(ch)
    if k1 in seen1: break
    seen1.add(k1)
    for i in range(nvr):
     if imp: break
     for j in range(i+1, nvr):
      if imp: break
      bij = [T[w]^T_d[i][ch[i]][w]^T_d[j][ch[j]][w] for w in range(5)]
      ci0, cj0 = ch[i], ch[j]; bki, bkj = ci0, cj0; bs = cur_sc
      for ki in range(len(vr[i][2])):
       if ki == ci0: continue
       ti = [bij[w]^T_d[i][ki][w] for w in range(5)]
       for kj in range(len(vr[j][2])):
        if kj == cj0: continue
        sc = p2_sc(*(ti[w]^T_d[j][kj][w] for w in range(5)))
        if sc > bs: bs = sc; bki = ki; bkj = kj
      if bs > cur_sc:
       T = [bij[w]^T_d[i][bki][w]^T_d[j][bkj][w] for w in range(5)]
       ch[i] = bki; ch[j] = bkj; cur_sc = bs; imp = True
  k2 = tuple(ch)
  if k2 in seen2: continue
  seen2.add(k2)
  cur = base_a1[:]
  for i in range(nvr):
   for l in range(25): cur[l] ^= vr_da1[i][ch[i]][l]
  feas = True
  for c in p2_clist:
   r1, r2 = p2_cap_r1[c], p2_cap_r2[c]
   y1, z1, y2, z2 = r1>>6, r1&63, r2>>6, r2&63
   d1 = sum(((cur[x+5*y1]>>z1)&1)<<x for x in range(5))
   d2 = sum(((cur[x+5*y2]>>z2)&1)<<x for x in range(5))
   if not (ca3[d1] & ca4[d2]): feas = False; break
  if not feas: continue
  ex = 440
  for y in range(5):
   p0,p1,p2,p3,p4 = cur[5*y:5*y+5]
   q = ((~p1)&MASK64)|p2; np4=(~p4)&MASK64; np3=(~p3)&MASK64; np1=(~p1)&MASK64; np2=(~p2)&MASK64; np0=(~p0)&MASK64
   g7 = (p4&p0&q) | (np4 & ((np3&q) | (p3 & ((p0&np1&np2)|(np0&p2)))))
   b15 = p4 & np3 & np0 & q
   if y in (0,2,3): ex += pop(g7)
   elif y == 4: ex -= pop(b15)
   else: ex += pop((g7|b15)&pad_w0) - pop(b15)
  if ex > best_sh: best_sh = ex; best_ch = ch[:]
 G_BETA1 = base_b1[:]
 for i, (y, z, ds) in enumerate(vr):
  for x in range(5):
   if (ds[best_ch[i]]>>x)&1: G_BETA1[x+5*y] |= 1 << z
 G_ALPHA1 = linv_state(G_BETA1)
 R1_REQ = []; R1_A1 = []; PURE_A1 = []
 tpiv = {}; apiv = {}; rpiv = {}
 for y in range(5):
  for z in range(64):
   o = sum(((G_ALPHA2[x+5*y]>>z)&1)<<x for x in range(5))
   d = sum(((G_BETA1[x+5*y]>>z)&1)<<x for x in range(5))
   if not o: continue
   for m, rh in VSET_ANN[o][d]:
    R1_REQ.append((y*64+z, m, rh))
    a1w = [0]*25; tm = [0]*5; am = [0]*25
    for x in range(5):
     if (m>>x)&1:
      bl = x+5*y; ax, ay, rr = B2A_X[bl], B2A_Y[bl], B2A_R[bl]; az = (z-rr)&63
      tm[ax] ^= 1<<az; am[ax+5*ay] ^= 1<<az; a1w[ax+5*ay] ^= 1<<az
      for yy in range(5):
       a1w[((ax+4)%5)+5*yy] ^= 1<<az; a1w[((ax+1)%5)+5*yy] ^= 1<<((az+63)&63)
    rh_a1 = rh ^ (a1w[0] & 1)
    R1_A1.append(([l*64+bz for l in range(25) for bz in range(64) if (a1w[l]>>bz)&1], rh_a1))
    r2 = rh_a1; rz = True
    for w in range(4, -1, -1):
     while tm[w] and rz:
      b = ctz(tm[w]); p = w*64 + b
      if p in tpiv:
       tm = [tm[i]^tpiv[p][i] for i in range(5)]
       am = [am[i]^apiv[p][i] for i in range(25)]
       r2 ^= rpiv[p]
      else:
       tpiv[p] = tm[:]; apiv[p] = am[:]; rpiv[p] = r2; rz = False; break
     if not rz: break
    if rz:
     bits = [(l//5, bz, l%5) for l in range(25) for bz in range(64) if (am[l]>>bz)&1]
     if len(bits) == 2 and len(PURE_A1) < 32:
      PURE_A1.append((bits[0][0],bits[0][1],bits[0][2],bits[1][0],bits[1][1],bits[1][2],r2))
 R2_A2 = []; R2_TERMS = []
 for y in range(5):
  for z in range(64):
   o = sum(((G_ALPHA3[x+5*y]>>z)&1)<<x for x in range(5))
   d = sum(((G_BETA2[x+5*y]>>z)&1)<<x for x in range(5))
   if not o: continue
   for m, rh in VSET_ANN[o][d]:
    w = [0]*25
    for x in range(5):
     if (m>>x)&1:
      bl = x+5*y; ax, ay, rr = B2A_X[bl], B2A_Y[bl], B2A_R[bl]; az = (z-rr)&63
      w[ax+5*ay] ^= 1<<az
      for yy in range(5):
       w[((ax+4)%5)+5*yy] ^= 1<<az; w[((ax+1)%5)+5*yy] ^= 1<<((az+63)&63)
    rh ^= par(w[0] & RC24[1])
    R2_A2.append((w, rh))
    R2_TERMS.append([((l//5)*64+bz, l%5) for l in range(25) for bz in range(64) if (w[l]>>bz)&1])
 std_vm = [0]*32
 for xs in range(32):
  Br = [0]*5; any_b = False
  for k in range(5):
   if (xs>>k)&1:
    a, b = (k+1)%5, (k+2)%5; Br[a] |= 1<<b; Br[b] |= 1<<a; any_b = True
  if any_b:
   vm = 0
   for h in range(1, 32):
    p = ctz(h); ok = True; bp = Br[p]
    for a in range(5):
     if a == p: continue
     ra = (Br[a]^bp) if ((h>>a)&1) else Br[a]
     if (ra>>p)&1: ra ^= h
     if ra & ~(1<<p): ok = False; break
    if ok: vm |= 1 << h
   std_vm[xs] = vm
 r1_eb = []; r1_std = []
 for y in range(5):
  for z in range(64):
   o = sum(((G_ALPHA2[x+5*y]>>z)&1)<<x for x in range(5))
   d = sum(((G_BETA1[x+5*y]>>z)&1)<<x for x in range(5))
   if not o: r1_eb.append([1<<k for k in range(5)]); r1_std.append(True)
   else: r1_eb.append(VSET_VEC[o][d]); r1_std.append(False)
 row_mf = [[0]*32 for _ in range(320)]
 eq_rvm = [{} for _ in range(24)]
 for j in range(24):
  req = {}
  for r, x in R2_TERMS[j]: req[r] = req.get(r, 0) | (1 << x)
  for r, xs in req.items():
   if r1_std[r]: vm = std_vm[xs]
   else:
    eb = r1_eb[r]; nb = len(eb); Br = [0]*5; any_b = False
    for a in range(nb):
     for b in range(a+1, nb):
      if par((CHI5[eb[a]^eb[b]]^CHI5[eb[a]]^CHI5[eb[b]]) & xs):
       Br[a] |= 1<<b; Br[b] |= 1<<a; any_b = True
    if not any_b: continue
    h2m = [0]*(1<<nb)
    for m5 in range(1, 32):
     mh = sum(1<<k for k in range(nb) if par(eb[k] & m5))
     if mh: h2m[mh] |= 1 << m5
    vm = 0
    for h in range(1, 1<<nb):
     p = ctz(h); ok = True; bp = Br[p]
     for a in range(nb):
      if a == p: continue
      ra = (Br[a]^bp) if ((h>>a)&1) else Br[a]
      if (ra>>p)&1: ra ^= h
      if ra & ~(1<<p): ok = False; break
     if ok: vm |= h2m[h]
   if vm:
    eq_rvm[j][r] = vm
    u = vm
    while u: b = ctz(u); u &= u - 1; row_mf[r][b] += 1
 act_rows = [r for r in range(320) if any(r in eq_rvm[j] for j in range(24))]
 ar_idx = {r: i for i, r in enumerate(act_rows)}
 eq_info = []
 for j in range(24):
  lst = []
  for r in act_rows:
   vm = eq_rvm[j].get(r, 0)
   if not vm: continue
   bm = max((m5 for m5 in range(1, 32) if (vm>>m5)&1), key=lambda m5: (row_mf[r][m5], -m5))
   lst.append((ar_idx[r], vm, bm))
  eq_info.append(lst)
 b_cur = [(0, 0, [1]*len(act_rows))]
 for _ in range(9):
  nxt = {}; min_c = 999999
  for bmask, bcod, bsp in b_cur:
   for j in range(24):
    if (bmask >> j) & 1: continue
    nm = bmask | (1 << j)
    add = sum(1 for ri, vm, _ in eq_info[j] if not (bsp[ri] & vm))
    ncod = bcod + add
    if len(nxt) >= 4 and ncod > min_c + 2: continue
    if ncod < min_c: min_c = ncod
    if nm not in nxt or ncod < nxt[nm][0]:
     nxt[nm] = (ncod, bsp, j)
  top = sorted(nxt.items(), key=lambda kv: (kv[1][0], kv[0]))[:4]
  nb_cur = []
  for nm, (ncod, bsp, j) in top:
   sp = bsp[:]
   for ri, vm, bm in eq_info[j]:
    if sp[ri] & vm: continue
    sm = sp[ri]; nsm = sm; u = sm
    while u: b = ctz(u); u &= u - 1; nsm |= 1 << (b ^ bm)
    sp[ri] = nsm
   nb_cur.append((nm, ncod, sp))
  b_cur = nb_cur
 win_mask = b_cur[0][0]
 S7_M9_EQS = [j for j in range(24) if (win_mask>>j)&1]
 REM_EQ_ID = [j for j in range(24) if not (win_mask>>j)&1]
 wsp = [1]*len(act_rows); S7_REQ = []
 for j in S7_M9_EQS:
  for ri, vm, bm in eq_info[j]:
   if wsp[ri] & vm: continue
   sm = wsp[ri]; nsm = sm; u = sm
   while u: b = ctz(u); u &= u - 1; nsm |= 1 << (b ^ bm)
   wsp[ri] = nsm
   S7_REQ.append((act_rows[ri], bm, 0))
 B3_ACT = []
 B3_SLICES = []
 for y in range(5):
  for z in range(64):
   d = sum(((G_BETA3[x+5*y]>>z)&1)<<x for x in range(5))
   if not d: continue
   B3_ACT.append((y, z, d))
   if z not in B3_SLICES: B3_SLICES.append(z)
 ALPHA1_ROW = [sum(((G_ALPHA1[x+5*(r>>6)]>>(r&63))&1)<<x for x in range(5)) for r in range(320)]
 ROW_WT3_MASK = [COMPAT_WT3[ALPHA1_ROW[r]] for r in range(320)]
 NV = 1720
 ROW_VAR = [[0]*5 for _ in range(320)]
 VAR_ROW = [[] for _ in range(NV)]
 CAP_R1 = [-1]*320; CAP_R2 = [-1]*320; CAP_A1 = [0]*320; CAP_A2 = [0]*320
 for ay in range(5):
  for ax in range(5):
   i = ax+5*ay; X = ay; Y = (2*ax+3*ay)%5; rr = RHO[i]
   for az in range(64):
    bz = (az+rr)&63; a = 64*i+az; r = Y*64+bz; v = (640+a) if a < 1080 else (ax*64+az)
    ROW_VAR[r][X] = v; VAR_ROW[v].append((r, X))
    if a >= 1080:
     if X == 3: CAP_R1[ax*64+az] = r; CAP_A1[ax*64+az] = a
     elif X == 4: CAP_R2[ax*64+az] = r; CAP_A2[ax*64+az] = a
 XOR_VARS = []; VAR_XORS = [[] for _ in range(NV)]
 for x in range(5):
  for z in range(64):
   vs = [x*64+z, 320+((x+4)%5)*64+z, 320+((x+1)%5)*64+((z+63)&63)]
   xid = len(XOR_VARS); XOR_VARS.append(vs)
   for u in vs: VAR_XORS[u].append(xid)
 for x in range(5):
  for z in range(64):
   vs = [320+x*64+z]; nr = 0
   for y in range(5):
    a = 64*(x+5*y)+z
    if a < 1080: vs.append(640+a); nr += 1
   if nr & 1: vs.append(x*64+z)
   xid = len(XOR_VARS); XOR_VARS.append(vs)
   for u in vs: VAR_XORS[u].append(xid)
 PRE_FIX_WT3 = [[[0,0] for _ in range(5)] for _ in range(32)]
 PRE_FIX_ALL = [[[0,0] for _ in range(5)] for _ in range(32)]
 PRE_A1_WT3 = [[[0,0] for _ in range(5)] for _ in range(32)]
 PRE_A1_ALL = [[[0,0] for _ in range(5)] for _ in range(32)]
 for dy in range(32):
  for x in range(5):
   u = COMPAT_ALL[dy]
   while u:
    d = ctz(u); u &= u - 1; is3 = (COMPAT_WT3[dy]>>d)&1
    fb = FIX_BIT[dy][d][x]; ab = A1_FIX_BIT[dy][d][x]
    if fb in (0, 1):
     PRE_FIX_ALL[dy][x][fb] |= 1<<d
     if is3: PRE_FIX_WT3[dy][x][fb] |= 1<<d
    if ab in (0, 1):
     PRE_A1_ALL[dy][x][ab] |= 1<<d
     if is3: PRE_A1_WT3[dy][x][ab] |= 1<<d
 r_ord = [r for r in range(320) if ALPHA1_ROW[r]]
 r_ord.sort(key=lambda r: pop(COMPAT_WT3[ALPHA1_ROW[r]])*2 + (1 if (r>>6) in (0,2,3) else 0))
 ROW_BASE_MASK = [COMPAT_WT3[ALPHA1_ROW[r]] for r in range(320)]
 for r in r_ord[:V8_RELAX_FB]: ROW_BASE_MASK[r] = COMPAT_ALL[ALPHA1_ROW[r]]
 for r in range(320):
  if ALPHA1_ROW[r] == 0:
   for x in range(5):
    for ro, xo in VAR_ROW[ROW_VAR[r][x]]:
     if ro != r and (ROW_BASE_MASK[ro] & BIT_MASK[xo][0]) == 0:
      ROW_BASE_MASK[ro] = COMPAT_ALL[ALPHA1_ROW[ro]]
 for r1y, r1z, x1, r2y, r2z, x2, rh in PURE_A1:
  r1 = r1y*64+r1z; r2 = r2y*64+r2z
  if not ALPHA1_ROW[r1] or not ALPHA1_ROW[r2]: continue
  ok = False
  for d1 in range(32):
   if not ((ROW_BASE_MASK[r1]>>d1)&1): continue
   f1 = A1_FIX_BIT[ALPHA1_ROW[r1]][d1][x1]
   for d2 in range(32):
    if not ((ROW_BASE_MASK[r2]>>d2)&1): continue
    f2 = A1_FIX_BIT[ALPHA1_ROW[r2]][d2][x2]
    if f1 == -1 or f2 == -1 or (f1 ^ f2) == rh: ok = True; break
   if ok: break
  if not ok:
   ROW_BASE_MASK[r1] = COMPAT_ALL[ALPHA1_ROW[r1]]
   ROW_BASE_MASK[r2] = COMPAT_ALL[ALPHA1_ROW[r2]]
 CAP_LIST = [c for c in range(320) if CAP_R1[c] != -1 and CAP_R2[c] != -1]
 def rfp(r, is_a1):
  dy = ALPHA1_ROW[r]; is_w = (ROW_BASE_MASK[r] == COMPAT_WT3[dy])
  return (PRE_A1_WT3[dy] if is_w else PRE_A1_ALL[dy]) if is_a1 else (PRE_FIX_WT3[dy] if is_w else PRE_FIX_ALL[dy])
 return dict(
  R1_REQ=R1_REQ, R1_A1=R1_A1, PURE_A1=PURE_A1, R2_A2=R2_A2, R2_TERMS=R2_TERMS,
  S7_M9_EQS=S7_M9_EQS, REM_EQ_ID=REM_EQ_ID, S7_REQ=S7_REQ, B3_ACT=B3_ACT, B3_SLICES=B3_SLICES,
  ALPHA1_ROW=ALPHA1_ROW, ROW_WT3_MASK=ROW_WT3_MASK, ROW_VAR=ROW_VAR, VAR_ROW=VAR_ROW,
  XOR_VARS=XOR_VARS, VAR_XORS=VAR_XORS, CAP_R1=CAP_R1, CAP_R2=CAP_R2, CAP_A1=CAP_A1, CAP_A2=CAP_A2,
  CAP_LIST=CAP_LIST, ROW_BASE_MASK=ROW_BASE_MASK,
  ROW_FIX_P=[rfp(r, False) for r in range(320)],
  ROW_A1_FIX_P=[rfp(r, True) for r in range(320)],
  PRE_FIX_WT3=PRE_FIX_WT3,
 )
def solve_trial(seed_bytes, P):
 bud = Budget(CAP_WOPS); bud.p = WOP_P_FLAT
 sh = Shake256(seed_bytes, bud, "p")
 m0_base = sh.get_bytes(136, "p")
 cands = []
 CAP_LIST = P["CAP_LIST"]; CAP_R1 = P["CAP_R1"]; CAP_R2 = P["CAP_R2"]
 CAP_A1 = P["CAP_A1"]; CAP_A2 = P["CAP_A2"]; ROW_WT3_MASK = P["ROW_WT3_MASK"]; ROW_FIX_P = P["ROW_FIX_P"]
 for i in range(V8_M1_K):
  m0 = bytearray(m0_base); m0[0] ^= i & 0xFF; m0[1] ^= (i >> 8) & 0xFF; m0 = bytes(m0)
  s1 = [int.from_bytes(m0[k*8:k*8+8], "little") for k in range(17)] + [0]*8
  if not bud.charge("p", C5): break
  s1 = keccak_p(s1, 5)
  s1[16] ^= 0x86 << 56
  if not bud.charge("p", WOP_M1B + len(CAP_LIST)*WOP_M1L): break
  sc = 0
  for c in CAP_LIST:
   r1, r2, a1, a2 = CAP_R1[c], CAP_R2[c], CAP_A1[c], CAP_A2[c]
   cp = ((s1[a1>>6]>>(a1&63)) ^ (s1[a2>>6]>>(a2&63))) & 1
   m1 = ROW_WT3_MASK[r1] & BIT_MASK[3][0]; m2 = ROW_WT3_MASK[r2] & BIT_MASK[4][0]
   if not m1 or not m2: continue
   f1 = 0 if (m1 & ROW_FIX_P[r1][3][0]) == m1 else (1 if (m1 & ROW_FIX_P[r1][3][1]) == m1 else -1)
   f2 = 0 if (m2 & ROW_FIX_P[r2][4][0]) == m2 else (1 if (m2 & ROW_FIX_P[r2][4][1]) == m2 else -1)
   sc += (-5 if (f1 != -1 and f2 != -1 and (f1 ^ f2) != cp) else 1)
  cands.append((sc, i, m0, s1))
 cands.sort(key=lambda t: (-t[0], t[1]))
 ROW_VAR = P["ROW_VAR"]; VAR_ROW = P["VAR_ROW"]; XOR_VARS = P["XOR_VARS"]; VAR_XORS = P["VAR_XORS"]
 ALPHA1_ROW = P["ALPHA1_ROW"]; ROW_A1_FIX_P = P["ROW_A1_FIX_P"]; PURE_A1 = P["PURE_A1"]
 ROW_BASE_MASK = P["ROW_BASE_MASK"]; R1_A1 = P["R1_A1"]; R1_REQ = P["R1_REQ"]
 S7_REQ = P["S7_REQ"]; S7_M9_EQS = P["S7_M9_EQS"]; REM_EQ_ID = P["REM_EQ_ID"]
 R2_A2 = P["R2_A2"]; R2_TERMS = P["R2_TERMS"]; B3_ACT = P["B3_ACT"]; B3_SLICES = P["B3_SLICES"]
 NV = 1720
 def cdcl_solve(s1):
  if not bud.charge("c", WOP_CDCL_ENTRY + WOP_CDCL_PROP * CDCL_PROP_BATCH): return None, -2
  ROW_LINKS = [[] for _ in range(320)]
  for c in CAP_LIST:
   r1, r2, a1, a2 = CAP_R1[c], CAP_R2[c], CAP_A1[c], CAP_A2[c]
   cp = ((s1[a1>>6]>>(a1&63)) ^ (s1[a2>>6]>>(a2&63))) & 1
   ROW_LINKS[r1].append((r2, 3, 4, 0, cp))
   ROW_LINKS[r2].append((r1, 4, 3, 0, cp))
  for y1, z1, x1, y2, z2, x2, rh in PURE_A1:
   r1, r2 = y1*64+z1, y2*64+z2
   ROW_LINKS[r1].append((r2, x1, x2, 1, rh))
   ROW_LINKS[r2].append((r1, x2, x1, 1, rh))
  val = [-1]*NV; cur_dom = ROW_BASE_MASK[:]
  lvl = [0]*NV; rt = [0]*NV; rid = [0]*NV; tpos = [0]*NV
  trail = []; tlim = []; dundo = []; dlim = []
  xst = [len(XOR_VARS[i])<<1 for i in range(len(XOR_VARS))]
  clauses = []; watches = [[] for _ in range(2*NV)]
  vsids = [(16384 if len(VAR_ROW[v])==2 else 4096) if v < 320 else (2048 if v >= 640 else 0) for v in range(NV)]
  in_heap = [v < 320 or v >= 640 for v in range(NV)]
  import heapq
  hp = [(-vsids[v], v) for v in range(NV) if in_heap[v]]; heapq.heapify(hp)
  qhead = 0; dlevel = 0; batch = 0; confs = 0; cfail = False; conf_lits = []; bump_inc = 64
  def assign(v, b, rtype, r_id):
   nonlocal batch, cfail
   if val[v] != -1: return val[v] == b
   val[v] = b; lvl[v] = dlevel; rt[v] = rtype; rid[v] = r_id; tpos[v] = len(trail); trail.append(v)
   batch += 1
   if (batch & (CDCL_PROP_BATCH - 1)) == 0:
    if not bud.charge("c", WOP_CDCL_PROP * CDCL_PROP_BATCH): cfail = True
   for r, x in VAR_ROW[v]:
    old = cur_dom[r]; nw = old & BIT_MASK[x][b]
    if nw != old: dundo.append((r, old)); cur_dom[r] = nw
   for xid in VAR_XORS[v]:
    xst[xid] = (xst[xid] - 2) ^ b
   return True
  def check_row(r):
   nonlocal conf_lits
   m = cur_dom[r]; rv = ROW_VAR[r]
   if not m:
    conf_lits = [(u<<1)|(val[u]^1) for u in rv if val[u] != -1]; return False
   lks = ROW_LINKS[r]
   if not lks:
    for x in range(5):
     u = rv[x]
     if val[u] == -1:
      if not (m & BIT_MASK[x][1]): assign(u, 0, 2, r)
      elif not (m & BIT_MASK[x][0]): assign(u, 1, 2, r)
    return True
   me = m
   for li, (ro, mx, ox, is_a1, rhs) in enumerate(lks):
    mo = cur_dom[ro]
    if not mo:
     conf_lits = [(u<<1)|(val[u]^1) for u in ROW_VAR[ro] if val[u] != -1]; return False
    fpo = (ROW_A1_FIX_P if is_a1 else ROW_FIX_P)[ro][ox]
    ob = 0 if (mo & fpo[0]) == mo else (1 if (mo & fpo[1]) == mo else -1)
    if ob < 0: continue
    nb = ob ^ rhs; fpm = (ROW_A1_FIX_P if is_a1 else ROW_FIX_P)[r][mx]
    if (m & fpm[nb]) == m: continue
    me &= ~fpm[nb ^ 1]
    if not me:
     cl = []; seen = set()
     for u in rv:
      if val[u] != -1:
       lit = (u<<1)|(val[u]^1)
       if lit not in seen: seen.add(lit); cl.append(lit)
     for lj in range(li+1):
      for u in ROW_VAR[lks[lj][0]]:
       if val[u] != -1:
        lit = (u<<1)|(val[u]^1)
        if lit not in seen: seen.add(lit); cl.append(lit)
     conf_lits = cl; return False
   for x in range(5):
    u = rv[x]
    if val[u] == -1:
     b = 0 if not (me & BIT_MASK[x][1]) else (1 if not (me & BIT_MASK[x][0]) else -1)
     if b != -1: assign(u, b, 2 if not (m & BIT_MASK[x][b^1]) else 3, r)
   return True
  def propagate():
   nonlocal qhead, conf_lits
   while qhead < len(trail):
    v = trail[qhead]; qhead += 1; fl = (v<<1)|(val[v]^1)
    wl = watches[fl]; i = 0
    while i < len(wl):
     cid = wl[i]; ls = clauses[cid]
     if ls[0] == fl: ls[0], ls[1] = ls[1], ls[0]
     l0 = ls[0]
     if val[l0>>1] == (l0&1): i += 1; continue
     moved = False
     for j in range(2, len(ls)):
      lj = ls[j]
      if val[lj>>1] != ((lj&1)^1):
       ls[1] = lj; ls[j] = fl; wl[i] = wl[-1]; wl.pop(); watches[lj].append(cid); moved = True; break
     if moved: continue
     i += 1
     if val[l0>>1] == -1: assign(l0>>1, l0&1, 4, cid)
     else: conf_lits = ls[:]; return False
    for xid in VAR_XORS[v]:
     xs = xst[xid]
     if xs >= 4: continue
     xv = XOR_VARS[xid]
     if xs < 2:
      if xs: conf_lits = [(u<<1)|(val[u]^1) for u in xv]; return False
     else:
      p = xs & 1
      for u in xv:
       if val[u] == -1: assign(u, p, 1, xid); break
    for r, _ in VAR_ROW[v]:
     if not check_row(r): return False
     mr = cur_dom[r]
     for ro, mx, ox, is_a1, rhs in ROW_LINKS[r]:
      fp = (ROW_A1_FIX_P if is_a1 else ROW_FIX_P)[r][mx]
      mb = 0 if (mr & fp[0]) == mr else (1 if (mr & fp[1]) == mr else -1)
      if mb < 0: continue
      mro = cur_dom[ro]; fpo = (ROW_A1_FIX_P if is_a1 else ROW_FIX_P)[ro][ox]
      if mro and (mro & fpo[mb ^ rhs]) == mro: continue
      if not check_row(ro): return False
   return True
  def fill_reason(v):
   t = rt[v]; r_id = rid[v]; mp = tpos[v]; out = []
   if t == 1: return [(u<<1)|(val[u]^1) for u in XOR_VARS[r_id] if u != v and tpos[u] < mp]
   elif t == 2: return [(u<<1)|(val[u]^1) for u in ROW_VAR[r_id] if u != v and val[u] != -1 and tpos[u] < mp]
   elif t == 3:
    seen = set()
    for u in ROW_VAR[r_id]:
     if u != v and val[u] != -1 and tpos[u] < mp:
      lit = (u<<1)|(val[u]^1)
      if lit not in seen: seen.add(lit); out.append(lit)
    for ro, *_ in ROW_LINKS[r_id]:
     for u in ROW_VAR[ro]:
      if u != v and val[u] != -1 and tpos[u] < mp:
       lit = (u<<1)|(val[u]^1)
       if lit not in seen: seen.add(lit); out.append(lit)
    return out
   elif t == 4: return [lit for lit in clauses[r_id] if (lit>>1) != v]
   return out
  def backtrack(tlv):
   nonlocal dlevel, qhead
   while dlevel > tlv:
    dlevel -= 1; lim = tlim.pop(); dl = dlim.pop()
    while len(trail) > lim:
     v = trail.pop(); bv = val[v]; val[v] = -1
     for xid in VAR_XORS[v]: xst[xid] = (xst[xid] + 2) ^ bv
     if v < 320 or v >= 640:
      in_heap[v] = True; heapq.heappush(hp, (-vsids[v], v))
    while len(dundo) > dl:
     r, old = dundo.pop(); cur_dom[r] = old
   qhead = len(trail)
  def pick_pol(v, tie):
   if not VAR_ROW[v]: return tie
   s0 = s1p = 0
   for r, x in VAR_ROW[v]:
    m = cur_dom[r]; m3 = m & ROW_WT3_MASK[r]
    for b in (0, 1):
     mb3 = m3 & BIT_MASK[x][b]; mb = m & BIT_MASK[x][b]
     sc = (100 + pop(mb3)*10) if mb3 else pop(mb)
     if b == 0: s0 += sc
     else: s1p += sc
   if s0 > s1p: return 0
   if s1p > s0: return 1
   return 0 if v < 320 else tie
  for r in range(320):
   if not check_row(r): return None, 0
  if not propagate(): return None, 0
  rbits = 0; rleft = 0
  while True:
   if not propagate():
    if cfail or not bud.charge("c", WOP_CDCL_CONF): return None, -2
    confs += 1
    if dlevel == 0: return None, 0
    if confs >= V8_MAX_CONFS: return None, -1
    seen = set(); learned = [0]; cur_cnt = 0
    for lit in conf_lits:
     v = lit >> 1
     if v not in seen and lvl[v] > 0:
      seen.add(v); vsids[v] += bump_inc
      if lvl[v] == dlevel: cur_cnt += 1
      else: learned.append(lit)
    idx = len(trail) - 1; p = -1
    while cur_cnt > 0:
     while trail[idx] not in seen: idx -= 1
     p = trail[idx]; idx -= 1; seen.remove(p); cur_cnt -= 1
     if cur_cnt == 0: break
     for lit in fill_reason(p):
      v = lit >> 1
      if v not in seen and lvl[v] > 0:
       seen.add(v); vsids[v] += bump_inc
       if lvl[v] == dlevel: cur_cnt += 1
       else: learned.append(lit)
    learned[0] = (p<<1)|(val[p]^1)
    bt_lv = 0; max_i = 1
    for i in range(1, len(learned)):
     lv = lvl[learned[i]>>1]
     if lv > bt_lv: bt_lv = lv; max_i = i
    if len(learned) > 1: learned[1], learned[max_i] = learned[max_i], learned[1]
    backtrack(bt_lv)
    cid = len(clauses); clauses.append(learned)
    if len(learned) >= 2: watches[learned[0]].append(cid); watches[learned[1]].append(cid)
    assign(learned[0]>>1, learned[0]&1, 0 if len(learned)==1 else 4, cid)
    bump_inc += (bump_inc >> 4) + 1
    if bump_inc > (1 << 24):
     vsids = [x >> 12 for x in vsids]; bump_inc = max(1, bump_inc >> 12)
    continue
   if cfail: return None, -2
   best_v = -1
   while hp:
    neg_sc, v = heapq.heappop(hp)
    if val[v] == -1:
     if -neg_sc != vsids[v]: heapq.heappush(hp, (-vsids[v], v)); continue
     best_v = v; break
   if best_v == -1: return val, 1
   if rleft == 0:
    rbits = sh.u32("c"); rleft = 32
    if sh.exhausted: return None, -2
   pol = pick_pol(best_v, rbits & 1); rbits >>= 1; rleft -= 1
   dlim.append(len(dundo)); tlim.append(len(trail)); dlevel += 1
   assign(best_v, pol, 0, -1)
 for mi, (_, _, m0, s1) in enumerate(cands):
  if bud.tot() + WOP_PRE + WOP_R0 + WOP_W2 + WOP_R1 + WOP_S7 + WOP_K0 > bud.cap: break
  val, rc = cdcl_solve(s1)
  if rc == -2: break
  if rc != 1: continue
  dB0_row = [0]*320; G_DB0 = [0]*25
  for r in range(320):
   d = 0
   for x in range(5):
    if val[ROW_VAR[r][x]]: d |= 1<<x; G_DB0[x+5*(r>>6)] |= 1<<(r&63)
   dB0_row[r] = d
  if not bud.charge("c", WOP_PRE): break
  off = [0]*320; nf = 0
  for r in range(320): off[r] = nf; nf += A1_NB[ALPHA1_ROW[r]][dB0_row[r]]
  pmat = []
  for bits, rhs in R1_A1:
   row = 0; rh = rhs
   for b in bits:
    l, z = b>>6, b&63; y, x = l//5, l%5; r = y*64+z; dy = ALPHA1_ROW[r]; d = dB0_row[r]
    rh ^= (A1_B0[dy][d]>>x)&1; ro = off[r]
    for k, v in enumerate(A1_VEC[dy][d]):
     if (v>>x)&1: row ^= 1 << (ro + k)
   if rh: row |= 1 << nf
   pmat.append(row)
  pre_ok = True; rmask = (1<<nf) - 1
  for e in range(len(pmat)):
   x = pmat[e] & rmask
   if not x:
    if (pmat[e] >> nf) & 1: pre_ok = False; break
    continue
   pb = x & -x
   for i in range(e+1, len(pmat)):
    if pmat[i] & pb: pmat[i] ^= pmat[e]
  if not pre_ok: continue
  if not bud.charge("c", WOP_R0): break
  loc_off = [0]*320; loc_vr = []; loc_vi = []; B0_BASE = [0]*25; nf = 0
  for r in range(320):
   dy = ALPHA1_ROW[r]; d = dB0_row[r]; loc_off[r] = nf
   b0 = VSET_B0[dy][d]; y, z = r>>6, r&63
   for x in range(5):
    if (b0>>x)&1: B0_BASE[x+5*y] |= 1<<z
   for k in range(VSET_NB[dy][d]):
    loc_vr.append(r); loc_vi.append(k); nf += 1
  if nf > 890: continue
  def xa0(a):
   r = A2B_ROW[a]; x = A2B_X[a]; dy = ALPHA1_ROW[r]; d = dB0_row[r]
   rh = (VSET_B0[dy][d]>>x)&1; m = 0; ro = loc_off[r]
   for k, v in enumerate(VSET_VEC[dy][d]):
    if (v>>x)&1: m ^= 1 << (ro + k)
   return m, rh
  eqs = []
  for ax in range(5):
   for az in range(64):
    a1 = 64*(ax+15)+az; a2 = 64*(ax+20)+az
    if a1 < 1080: continue
    rh = ((s1[a1>>6]>>(a1&63)) ^ (s1[a2>>6]>>(a2&63))) & 1
    m1, r1 = xa0(a1); m2, r2 = xa0(a2); rh ^= r1 ^ r2; m = m1 ^ m2
    if rh: m |= 1<<nf
    eqs.append(m)
  for ax in range(5):
   xm, xp = (ax+4)%5, (ax+1)%5
   for az in range(64):
    zm = (az+63)&63
    rh = ((s1[ax+20]>>az)^(s1[xm+20]>>az)^(s1[xp+20]>>zm)) & 1
    m, r0 = xa0(64*(ax+20)+az); rh ^= r0
    for y in range(4):
     m1, r1 = xa0(64*(xm+5*y)+az); m2, r2 = xa0(64*(xp+5*y)+zm)
     m ^= m1 ^ m2; rh ^= r1 ^ r2
    if rh: m |= 1<<nf
    eqs.append(m)
  pivs = {}; r0_ok = True; rmask = (1<<nf) - 1
  for e in range(len(eqs)):
   x = eqs[e] & rmask
   if not x:
    if (eqs[e] >> nf) & 1: r0_ok = False; break
    continue
   pc = ctz(x); pb = 1 << pc; pivs[pc] = e
   re = eqs[e]
   for i in range(len(eqs)):
    if i != e and (eqs[i] & pb): eqs[i] ^= re
  if not r0_ok: continue
  for pc, e in pivs.items():
   if (eqs[e] >> nf) & 1:
    r = loc_vr[pc]; y, z = r>>6, r&63; v5 = VSET_VEC[ALPHA1_ROW[r]][dB0_row[r]][loc_vi[pc]]
    for x in range(5):
     if (v5>>x)&1: B0_BASE[x+5*y] ^= 1<<z
  V0_B0 = []; free_cols = [f for f in range(nf) if f not in pivs][:300]
  free_id = {f: i for i, f in enumerate(free_cols)}
  for f in free_cols:
   vec = [0]*25; rf = loc_vr[f]; yf, zf = rf>>6, rf&63; v5 = VSET_VEC[ALPHA1_ROW[rf]][dB0_row[rf]][loc_vi[f]]
   for x in range(5):
    if (v5>>x)&1: vec[x+5*yf] ^= 1<<zf
   V0_B0.append(vec)
  for pc, e in pivs.items():
   r = loc_vr[pc]; rl = 5*(r>>6); zb = 1<<(r&63); v5 = VSET_VEC[ALPHA1_ROW[r]][dB0_row[r]][loc_vi[pc]]
   m = eqs[e] & rmask & ~(1<<pc)
   while m:
    f = ctz(m); m &= m - 1; d = free_id.get(f)
    if d is not None:
     for x in range(5):
      if (v5>>x)&1: V0_B0[d][rl+x] ^= zb
  if not bud.charge("c", WOP_W2): break
  U_COSET = []
  for r in range(320):
   dy = ALPHA1_ROW[r]; d = dB0_row[r]
   if dy != 0 and VSET_WT[dy][d] >= 3: continue
   y, z = r>>6, r&63; rl = 5*y
   while True:
    pm = [sum(1<<i for i, v in enumerate(V0_B0) if (v[rl+x]>>z)&1) for x in range(5)]
    nz = pm[0]|pm[1]|pm[2]|pm[3]|pm[4]
    if not nz: break
    sp = []; u = nz
    while u and len(sp) < 5:
     b = ctz(u); u &= u - 1
     p = sum(1<<x for x in range(5) if (pm[x]>>b)&1)
     uu = p
     for sv in sp:
      if (uu^sv) < uu: uu ^= sv
     if uu: sp.append(uu); sp.sort(reverse=True)
    if len(sp) < 2: break
    if all((CHI5[sp[a]^sp[b]]^CHI5[sp[a]]^CHI5[sp[b]]^CHI5[0]) == 0 for a in range(len(sp)) for b in range(a+1, len(sp))):
     break
    bm = -1
    for m5 in range(1, 32):
     ker = []; fo = -1
     for sv in sp:
      if par(sv & m5):
       if fo == -1: fo = sv
       else: ker.append(sv ^ fo)
      else: ker.append(sv)
     if fo == -1: continue
     if all((CHI5[ker[a]^ker[b]]^CHI5[ker[a]]^CHI5[ker[b]]^CHI5[0]) == 0 for a in range(len(ker)) for b in range(a+1, len(ker))):
      bm = m5; break
    if bm == -1:
     for m5 in range(1, 32):
      if any(par(sv & m5) for sv in sp): bm = m5; break
    hit = 0
    for x in range(5):
     if (bm>>x)&1: hit ^= pm[x]
    if not hit: break
    piv = ctz(hit); pv = V0_B0[piv]; hit &= ~(1<<piv)
    while hit:
     i = ctz(hit); hit &= hit - 1
     V0_B0[i] = [V0_B0[i][l]^pv[l] for l in range(25)]
    if len(U_COSET) < 96: U_COSET.append(pv)
    V0_B0[piv] = V0_B0[-1]; V0_B0.pop()
  saved_B0 = [v[:] for v in V0_B0]; saved_b0 = B0_BASE[:]
  def solve_lin(B0, B1, b0, b1, reqs, use_cur):
   K = len(B1); mat = []
   for r, m5, rhs in reqs:
    y, z = r>>6, r&63; row = 0
    for i in range(K):
     bv = 0
     for x in range(5):
      if (m5>>x)&1: bv ^= (B1[i][x+5*y]>>z)&1
     if bv: row |= 1<<i
    c = 0
    if not use_cur:
     bv = 0
     for x in range(5):
      if (m5>>x)&1: bv ^= (b1[x+5*y]>>z)&1
     c = rhs ^ bv
    if c: row |= 1<<K
    mat.append(row)
   pivs = {}; km = (1<<K) - 1
   for e in range(len(mat)):
    x = mat[e] & km
    if not x:
     if (mat[e] >> K) & 1: return None, None, None, None
     continue
    pc = ctz(x); pb = 1<<pc; pivs[pc] = e; re = mat[e]
    for i in range(len(mat)):
     if i != e and (mat[i] & pb): mat[i] ^= re
   nb0, nb1 = b0[:], b1[:]
   for pc, e in pivs.items():
    if (mat[e] >> K) & 1:
     nb0 = [nb0[l]^B0[pc][l] for l in range(25)]
     nb1 = [nb1[l]^B1[pc][l] for l in range(25)]
   fcs = [f for f in range(K) if f not in pivs]
   nB0 = [B0[f][:] for f in fcs]; nB1 = [B1[f][:] for f in fcs]
   for di, f in enumerate(fcs):
    fb = 1<<f
    for pc, e in pivs.items():
     if mat[e] & fb:
      nB0[di] = [nB0[di][l]^B0[pc][l] for l in range(25)]
      nB1[di] = [nB1[di][l]^B1[pc][l] for l in range(25)]
   return nB0, nB1, nb0, nb1
  k1_res = None
  for ct in range(3):
   if not bud.charge("c", WOP_R1): k1_res = -2; break
   if ct > 0:
    if not U_COSET: break
    V0_B0 = [v[:] for v in saved_B0]; B0_BASE = saved_b0[:]
    for uvec in U_COSET:
     if sh.u32("c") & 1: B0_BASE = [B0_BASE[l]^uvec[l] for l in range(25)]
    if sh.exhausted: k1_res = -2; break
   a1b = chi_state(B0_BASE); a1b[0] ^= RC24[0]; B1_BASE = lmap_state(a1b); a1b[0] ^= RC24[0]
   V0_B1 = []
   for vi in V0_B0:
    t = [B0_BASE[l]^vi[l] for l in range(25)]
    a1v = chi_state(t); a1v = [a1v[l]^a1b[l] for l in range(25)]
    V0_B1.append(lmap_state(a1v))
   res = solve_lin(V0_B0, V0_B1, B0_BASE, B1_BASE, R1_REQ, False)
   if res[0] is not None: k1_res = res; break
  if k1_res == -2: break
  if k1_res is None: continue
  if not bud.charge("c", WOP_S7): break
  nB0, nB1, nb0, nb1 = solve_lin(*k1_res, S7_REQ, True)
  if nB0 is None: continue
  if not bud.charge("c", WOP_K0): break
  k2 = len(nB1); a2b = chi_state(nb1); mat = []
  for j in S7_M9_EQS:
   w, rhs = R2_A2[j]; c0 = par(sum(a2b[l]&w[l] for l in range(25))) ^ rhs
   acc = 0
   for l in range(25): acc ^= a2b[l] & w[l]
   c0 = par(acc) ^ rhs; row = 0
   for i in range(k2):
    bv = 0
    for r, x in R2_TERMS[j]:
     y, z = r>>6, r&63; x1, x2 = (x+1)%5, (x+2)%5
     b01, b02 = (nb1[x1+5*y]>>z)&1, (nb1[x2+5*y]>>z)&1
     vx, v1, v2 = (nB1[i][x+5*y]>>z)&1, (nB1[i][x1+5*y]>>z)&1, (nB1[i][x2+5*y]>>z)&1
     bv ^= vx ^ (b02 & v1) ^ ((1 ^ b01) & v2)
    if bv: row |= 1<<i
   if c0: row |= 1<<k2
   mat.append(row)
  pivs = {}; km = (1<<k2) - 1; k0_ok = True
  for e in range(9):
   x = mat[e] & km
   if not x:
    if (mat[e] >> k2) & 1: k0_ok = False; break
    continue
   pc = ctz(x); pb = 1<<pc; pivs[pc] = e; re = mat[e]
   for i in range(9):
    if i != e and (mat[i] & pb): mat[i] ^= re
  if not k0_ok: continue
  K0_b0, K0_b1 = nb0[:], nb1[:]
  for pc, e in pivs.items():
   if (mat[e] >> k2) & 1:
    K0_b0 = [K0_b0[l]^nB0[pc][l] for l in range(25)]
    K0_b1 = [K0_b1[l]^nB1[pc][l] for l in range(25)]
  fcs = [f for f in range(k2) if f not in pivs][:63]
  K0_B0 = [nB0[f][:] for f in fcs]; K0_B1 = [nB1[f][:] for f in fcs]
  for di, f in enumerate(fcs):
   fb = 1<<f
   for pc, e in pivs.items():
    if mat[e] & fb:
     K0_B0[di] = [K0_B0[di][l]^nB0[pc][l] for l in range(25)]
     K0_B1[di] = [K0_B1[di][l]^nB1[pc][l] for l in range(25)]
  for b in range(1600):
   if (G_DB0[b>>6]>>(b&63))&1:
    piv = next((i for i in range(len(K0_B0)) if (K0_B0[i][b>>6]>>(b&63))&1), -1)
    if piv != -1:
     if (K0_b0[b>>6]>>(b&63))&1:
      K0_b0 = [K0_b0[l]^K0_b0[piv][l] for l in range(25)] if False else [K0_b0[l]^K0_B0[piv][l] for l in range(25)]
      K0_b1 = [K0_b1[l]^K0_B1[piv][l] for l in range(25)]
     for i in range(len(K0_B0)):
      if i != piv and ((K0_B0[i][b>>6]>>(b&63))&1):
       K0_B0[i] = [K0_B0[i][l]^K0_B0[piv][l] for l in range(25)]
       K0_B1[i] = [K0_B1[i][l]^K0_B1[piv][l] for l in range(25)]
     K0_B0[piv] = K0_B0[-1]; K0_B0.pop(); K0_B1[piv] = K0_B1[-1]; K0_B1.pop()
     break
  d0 = len(K0_B0)
  if d0 < (V8_MIN_D0_A if mi < 3 else V8_MIN_D0_B): continue
  if d0 < 34 or not bud.charge("es", WOP_ES_INIT): return None, bud.tot()
  Q_K0 = [[0]*d0 for _ in range(15)]; LIN_K0 = [0]*15; C0_K0 = [0]*15
  for qi, j in enumerate(REM_EQ_ID):
   c0 = R2_A2[j][1]; lin = 0
   for r, x in R2_TERMS[j]:
    y, z = r>>6, r&63; x1, x2 = (x+1)%5, (x+2)%5
    b0x, b01, b02 = (K0_b1[x+5*y]>>z)&1, (K0_b1[x1+5*y]>>z)&1, (K0_b1[x2+5*y]>>z)&1
    c0 ^= b0x ^ ((1^b01)&b02)
    mm0 = sum(1<<i for i in range(d0) if (K0_B1[i][x+5*y]>>z)&1)
    m1 = sum(1<<i for i in range(d0) if (K0_B1[i][(x+1)%5+5*y]>>z)&1)
    m2 = sum(1<<i for i in range(d0) if (K0_B1[i][(x+2)%5+5*y]>>z)&1)
    lin ^= mm0 ^ (m1 if b02 else 0) ^ (m2 if not b01 else 0) ^ (m1 & m2)
    u = m1
    while u: i = ctz(u); u &= u - 1; Q_K0[qi][i] ^= m2 & ~(1<<i)
    u = m2
    while u: i = ctz(u); u &= u - 1; Q_K0[qi][i] ^= m1 & ~(1<<i)
   C0_K0[qi] = c0; LIN_K0[qi] = lin
  def brank(M):
   pv = []
   for v in M:
    for p in pv:
     if (v^p) < v: v ^= p
    if v: pv.append(v); pv.sort(reverse=True)
   return len(pv)
  q_ord = sorted(range(15), key=lambda i: (brank(Q_K0[i]), i))
  chosen_r = 0; F_vec = []; best_wph = 1 << 62
  r_max = 7 if d0 >= 52 else (6 if d0 >= 46 else 5)
  r_min = 4 if d0 >= 44 else 3
  for try_r in range(r_max, r_min - 1, -1):
   C = [1<<i for i in range(d0)]
   M = [Q_K0[q_ord[t]][:] for t in range(try_r)]
   avail = (1<<d0) - 1; ftmp = []
   while avail and len(ftmp) < 48:
    best_ci = -1; best_loss = 999; ac = avail
    while ac:
     ci = ctz(ac); ac &= ac - 1; pv = []
     for t in range(try_r):
      x = M[t][ci] & avail
      for p in pv:
       if (x^p) < x: x ^= p
      if x:
       pv.append(x)
       if len(pv) >= best_loss: break
       pv.sort(reverse=True)
     if len(pv) < best_loss:
      best_loss = len(pv); best_ci = ci
      if best_loss == 0: break
    ftmp.append(C[best_ci]); avail &= ~(1<<best_ci)
    bm = [M[t][best_ci] & avail for t in range(try_r)]
    for t in range(try_r):
     if not avail: break
     rtm = bm[t] & avail
     if not rtm: continue
     piv = ctz(rtm); pb = 1<<piv; pv = C[piv]; elim = rtm & ~pb
     p_rows = [M[s][piv] & avail for s in range(try_r)]
     avail &= ~pb; u = elim
     while u:
      ci = ctz(u); u &= u - 1; C[ci] ^= pv
      for s in range(try_r): M[s][ci] ^= p_rows[s]
     for s in range(try_r):
      if bm[s] & pb: bm[s] ^= elim
      bm[s] &= avail
     ai = avail
     while ai:
      i = ctz(ai); ai &= ai - 1
      for s in range(try_r):
       if M[s][i] & pb: M[s][i] ^= elim
   ds_t = min(24, len(ftmp) - try_r); er_t = 15 - try_r
   if ds_t < V8_MIN_DS: continue
   sw = WOP_STEP[max(8, min(12, er_t))]
   fph = (sw << (er_t - 8)) if er_t >= 8 else (sw >> (8 - er_t))
   oc = WOP_ES_OUT_BASE + (er_t * ds_t * ds_t) * WOP_ES_OUT_K
   ehl = ds_t - er_t
   if ehl < 5 and ds_t < 16: continue
   tph = fph + ((oc >> ehl) if ehl >= 0 else (oc << (-ehl)))
   if tph < best_wph: best_wph = tph; chosen_r = try_r; F_vec = ftmp
   if ehl >= 9 and er_t <= 8: break
  if not chosen_r: return None, bud.tot()
  e_rem = 15 - chosen_r; F_dim = len(F_vec)
  f_ech = []; f_piv = []
  for fv in F_vec:
   v = fv
   for k, fp in enumerate(f_piv):
    if (v>>fp)&1: v ^= f_ech[k]
   f_piv.append(ctz(v)); f_ech.append(v)
  OUT_vec = [1<<i for i in range(d0) if i not in f_piv][:48]; out_dim = len(OUT_vec)
  QF_mat = [[0]*F_dim for _ in range(15)]; QF_lin = [0]*15; XOF = [[0]*out_dim for _ in range(15)]
  for t in range(15):
   qi = q_ord[t]
   for fi, fv in enumerate(F_vec):
    wf = 0; qv = C0_K0[qi] ^ par(LIN_K0[qi] & fv); u = fv
    while u:
     i = ctz(u); u &= u - 1; row = Q_K0[qi][i]; wf ^= row; qv ^= par(row & u)
    if qv ^ C0_K0[qi]: QF_lin[t] |= 1<<fi
    if t >= chosen_r:
     for fj in range(fi+1, F_dim):
      if par(wf & F_vec[fj]): QF_mat[t][fi] |= 1<<fj; QF_mat[t][fj] |= 1<<fi
    fb = 1<<fi
    for o, ov in enumerate(OUT_vec):
     if wf & ov: XOF[t][o] |= fb
  def eval_q(qi, v):
   r = C0_K0[qi] ^ par(LIN_K0[qi] & v); u = v
   while u:
    i = ctz(u); u &= u - 1; r ^= par(Q_K0[qi][i] & u)
   return r
  step_wops = WOP_STEP[max(8, min(12, e_rem))]
  max_outer = 1 << min(20, out_dim)
  def verify_k0(kv):
   if not bud.charge("ev", 220 + pop(kv)*280 + WOP_VER): return None
   b0A = K0_b0[:]; u = kv
   while u:
    idx = ctz(u); u &= u - 1; b0A = [b0A[l]^K0_B0[idx][l] for l in range(25)]
   b0B = [b0A[l]^G_DB0[l] for l in range(25)]
   a0A = linv_state(b0A); a0B = linv_state(b0B)
   b1A = bytearray(135); b1B = bytearray(135)
   for i in range(135):
    b1A[i] = ((a0A[i>>3] ^ s1[i>>3]) >> ((i&7)*8)) & 0xFF
    b1B[i] = ((a0B[i>>3] ^ s1[i>>3]) >> ((i&7)*8)) & 0xFF
   mA = m0 + bytes(b1A); mB = m0 + bytes(b1B)
   if mA != mB and sha3_256_r5_271(mA) == sha3_256_r5_271(mB): return (mA, mB)
   return None
  def test_b256(hits_vs, S_b1, S_B1, S_k0, x0, ds):
   nh = len(hits_vs)
   if nh == 0: return None
   if nh < 48:
    buf = []
    for vs in hits_vs:
     if not bud.charge("ev", 150 + pop(vs)*200): return None
     b1 = S_b1[:]; kv = x0; u = vs
     while u:
      i = ctz(u); u &= u - 1; kv ^= S_k0[i]; b1 = [b1[l]^S_B1[i][l] for l in range(25)]
     buf.append((b1, kv))
     if len(buf) == 4:
      if not bud.charge("ev", WOP_B4): return None
      for bb, bk in buf:
       a2 = chi_state(bb); a2[0] ^= RC24[1]; b2 = lmap_state(a2); a3 = chi_state(b2); a3[0] ^= RC24[2]
       C3 = [a3[x]^a3[x+5]^a3[x+10]^a3[x+15]^a3[x+20] for x in range(5)]
       D3 = [C3[(x+4)%5]^rotl64(C3[(x+1)%5],1) for x in range(5)]
       sp = {z: 0 for z in B3_SLICES}
       for y, z, d in B3_ACT:
        r5 = 0
        for x in range(5):
         bl = x+5*y; ax, ay, rr = B2A_X[bl], B2A_Y[bl], B2A_R[bl]
         r5 |= (((a3[ax+5*ay]^D3[ax])>>((z-rr)&63))&1)<<x
        sp[z] ^= CHI5[r5]^CHI5[r5^d]
       if not any(sp.values()):
        res = verify_k0(bk)
        if res: return res
      buf = []
    if buf and bud.charge("ev", WOP_B4):
     for bb, bk in buf:
      a2 = chi_state(bb); a2[0] ^= RC24[1]; b2 = lmap_state(a2); a3 = chi_state(b2); a3[0] ^= RC24[2]
      C3 = [a3[x]^a3[x+5]^a3[x+10]^a3[x+15]^a3[x+20] for x in range(5)]
      D3 = [C3[(x+4)%5]^rotl64(C3[(x+1)%5],1) for x in range(5)]
      sp = {z: 0 for z in B3_SLICES}
      for y, z, d in B3_ACT:
       r5 = 0
       for x in range(5):
        bl = x+5*y; ax, ay, rr = B2A_X[bl], B2A_Y[bl], B2A_R[bl]
        r5 |= (((a3[ax+5*ay]^D3[ax])>>((z-rr)&63))&1)<<x
       sp[z] ^= CHI5[r5]^CHI5[r5^d]
      if not any(sp.values()):
       res = verify_k0(bk)
       if res: return res
    return None
   if ds <= 19: ng = 2; gs = [ds//2, ds - ds//2]
   else: ng = 3; gs = [ds//3, (ds - ds//3)//2, ds - ds//3 - (ds - ds//3)//2]
   gtot = sum(1<<g for g in gs)
   bcost = ((gtot - ng)*9 + ng*3 + 1600*(4*ng + 1) + 800 + 6500 + 979*2
      + 3200 + 414*36 + 64 + 75*22 + 9*130 + 4*30 + 256 + 160 + nh*5 + 64)
   if not bud.charge("ev", bcost): return None
   M_ALL = (1 << nh) - 1
   U = [0]*ds
   for h, vs in enumerate(hits_vs):
    u = vs; hb = 1 << h
    while u: U[ctz(u)] |= hb; u &= u - 1
   B1 = []
   for l in range(25):
    sb_c = S_b1[l]
    w = [0]*64
    for j in range(ds):
     m = S_B1[j][l]; uj = U[j]
     while m: z = ctz(m); m &= m - 1; w[z] ^= uj
    if sb_c:
     m = sb_c
     while m: z = ctz(m); m &= m - 1; w[z] ^= M_ALL
    B1.append(w)
   A2 = [[(B1[x+5*y][z] ^ ((M_ALL ^ B1[(x+1)%5+5*y][z]) & B1[(x+2)%5+5*y][z])) for z in range(64)] for y in range(5) for x in range(5)]
   for z in range(64):
    if (RC24[1]>>z)&1: A2[0][z] ^= M_ALL
   C2 = [[A2[x][z]^A2[x+5][z]^A2[x+10][z]^A2[x+15][z]^A2[x+20][z] for z in range(64)] for x in range(5)]
   D2 = [[C2[(x+4)%5][z]^C2[(x+1)%5][(z-1)&63] for z in range(64)] for x in range(5)]
   B2 = [None]*25
   for y in range(5):
    for x in range(5):
     i = x+5*y; rr = RHO[i]
     B2[y+5*((2*x+3*y)%5)] = [A2[i][(z-rr)&63] ^ D2[x][(z-rr)&63] for z in range(64)]
   A3 = [[(B2[x+5*y][z] ^ ((M_ALL ^ B2[(x+1)%5+5*y][z]) & B2[(x+2)%5+5*y][z])) for z in range(64)] for y in range(5) for x in range(5)]
   for z in range(64):
    if (RC24[2]>>z)&1: A3[0][z] ^= M_ALL
   C3 = [[A3[x][z]^A3[x+5][z]^A3[x+10][z]^A3[x+15][z]^A3[x+20][z] for z in range(64)] for x in range(5)]
   D3 = [[C3[(x+4)%5][z]^C3[(x+1)%5][(z-1)&63] for z in range(64)] for x in range(5)]
   sl = {z: [0]*5 for z in B3_SLICES}
   for y, z, d in B3_ACT:
    b3 = [0]*5
    for x in range(5):
     bl = x+5*y; ax, ay, rr = B2A_X[bl], B2A_Y[bl], B2A_R[bl]; az = (z-rr)&63
     b3[x] = A3[ax+5*ay][az] ^ D3[ax][az]
    for x in range(5):
     x1, x2 = (x+1)%5, (x+2)%5; dx, dx1, dx2 = (d>>x)&1, (d>>x1)&1, (d>>x2)&1
     if not (dx or dx1 or dx2): continue
     v1, v2 = b3[x1], b3[x2]
     c0 = (M_ALL ^ v1) & v2
     c1 = (v1 if dx1 else (M_ALL ^ v1)) & ((M_ALL ^ v2) if dx2 else v2)
     sl[z][x] ^= (M_ALL if dx else 0) ^ c0 ^ c1
   any_m = 0
   for arr in sl.values():
    for v in arr: any_m |= v
   sv = M_ALL & ~any_m
   while sv:
    if not bud.charge("ev", WOP_KV): return None
    h = ctz(sv); sv &= sv - 1; vs = hits_vs[h]; kv = x0; u = vs
    while u: kv ^= S_k0[ctz(u)]; u &= u - 1
    res = verify_k0(kv)
    if res: return res
   return None
  LANE_BIT = [sum(1<<l for l in range(256) if (l>>b)&1) for b in range(8)]
  M256 = (1 << 256) - 1
  for octr in range(max_outer):
   if bud.tot() + WOP_ES_OUT_BASE > bud.cap: break
   x = 0; om = octr
   while om: x ^= OUT_vec[ctz(om)]; om &= om - 1
   A = []; brhs = []
   for t in range(chosen_r):
    row = QF_lin[t]; om = octr
    while om: row ^= XOF[t][ctz(om)]; om &= om - 1
    A.append(row); brhs.append(eval_q(q_ord[t], x))
   piv_c = []; piv_r = []; is_p = set(); ok = True
   for t in range(chosen_r):
    if not A[t]:
     if brhs[t]: ok = False; break
     continue
    pc = ctz(A[t]); is_p.add(pc); piv_c.append(pc); piv_r.append(t)
    for j in range(chosen_r):
     if j != t and ((A[j]>>pc)&1): A[j] ^= A[t]; brhs[j] ^= brhs[t]
   if not ok:
    if not bud.charge("es", 400): break
    continue
   y0_f = sum(1<<piv_c[k] for k in range(len(piv_c)) if brhs[piv_r[k]])
   S_f = []
   for f in range(F_dim):
    if f in is_p or len(S_f) >= 24: continue
    sf = 1<<f
    for k in range(len(piv_c)):
     if (A[piv_r[k]]>>f)&1: sf |= 1<<piv_c[k]
    S_f.append(sf)
   ds = len(S_f)
   if ds < 8:
    if not bud.charge("es", 400): break
    continue
   x0 = x; u = y0_f
   while u: x0 ^= F_vec[ctz(u)]; u &= u - 1
   S_k0 = []
   for sf in S_f:
    v = 0; u = sf
    while u: v ^= F_vec[ctz(u)]; u &= u - 1
    S_k0.append(v)
   QS_B = []; QS_L = []; QS_C = []
   for e in range(e_rem):
    t = chosen_r + e; qi = q_ord[t]; lx = QF_lin[t]; om = octr
    while om: lx ^= XOF[t][ctz(om)]; om &= om - 1
    xf = lx; yv = y0_f; qy = 0
    while yv: fi = ctz(yv); yv &= yv - 1; qy ^= par(QF_mat[t][fi] & yv); xf ^= QF_mat[t][fi]
    QS_C.append(eval_q(qi, x) ^ par(lx & y0_f) ^ qy)
    lin = 0; bm = [0]*ds
    for i in range(ds):
     wf = 0; sf = S_f[i]; qsf = 0
     while sf: fi = ctz(sf); sf &= sf - 1; qsf ^= par(QF_mat[t][fi] & sf); wf ^= QF_mat[t][fi]
     if par(xf & S_f[i]) ^ qsf: lin |= 1<<i
     for j in range(i+1, ds):
      if par(wf & S_f[j]): bm[i] |= 1<<j; bm[j] |= 1<<i
    QS_L.append(lin); QS_B.append(bm)
   if not bud.charge("es", WOP_ES_OUT_BASE + (e_rem * ds * ds) * WOP_ES_OUT_K): break
   S_b1 = K0_b1[:]; u = x0
   while u: i = ctz(u); u &= u - 1; S_b1 = [S_b1[l]^K0_B1[i][l] for l in range(25)]
   S_B1 = []
   for sk in S_k0:
    vb = [0]*25; u = sk
    while u: i = ctz(u); u &= u - 1; vb = [vb[l]^K0_B1[i][l] for l in range(25)]
    S_B1.append(vb)
   n_hi = min(16, ds - 8)
   val_e = []; cross_m = []
   for e in range(e_rem):
    v = M256 if QS_C[e] else 0
    for b in range(8):
     if (QS_L[e]>>b)&1: v ^= LANE_BIT[b]
    for a in range(8):
     for b in range(a+1, 8):
      if (QS_B[e][a]>>b)&1: v ^= LANE_BIT[a] & LANE_BIT[b]
    val_e.append(v); cm = []
    for k in range(n_hi):
     c = M256 if ((QS_L[e]>>(8+k))&1) else 0
     bk = QS_B[e][8+k] & 0xFF
     while bk: c ^= LANE_BIT[ctz(bk)]; bk &= bk - 1
     cm.append(c)
    cross_m.append(cm)
   B_hi = [[0]*n_hi for _ in range(n_hi)]; d1_sc = [0]*n_hi
   for e in range(e_rem):
    for k in range(n_hi):
     for j in range(n_hi):
      if (QS_B[e][8+k]>>(8+j))&1: B_hi[k][j] |= 1<<e
   nsteps = 1<<n_hi; cur_hi = 0; hits_vs = []
   for step in range(nsteps):
    if not bud.charge("ev", step_wops):
     res = test_b256(hits_vs, S_b1, S_B1, S_k0, x0, ds)
     return res, bud.tot()
    or_v = 0
    for v in val_e: or_v |= v
    hm = M256 & ~or_v
    while hm:
     l = ctz(hm); hm &= hm - 1
     vs_h = (cur_hi << 8) | l
     if not bud.charge("ev", 12 + pop(vs_h)*12):
      res = test_b256(hits_vs, S_b1, S_B1, S_k0, x0, ds)
      return res, bud.tot()
     hits_vs.append(vs_h)
     if len(hits_vs) == 256:
      res = test_b256(hits_vs, S_b1, S_B1, S_k0, x0, ds)
      hits_vs = []
      if res: return res, bud.tot()
    if step + 1 < nsteps:
     k = ctz(step + 1); sm = d1_sc[k]
     for e in range(e_rem):
      val_e[e] ^= cross_m[e][k] ^ (M256 if ((sm>>e)&1) else 0)
     for j in range(n_hi): d1_sc[j] ^= B_hi[j][k]
     cur_hi ^= 1 << k
   res = test_b256(hits_vs, S_b1, S_B1, S_k0, x0, ds)
   if res: return res, bud.tot()
  return None, bud.tot()
 return None, bud.tot()
def main():
 req = json.loads(sys.stdin.read())
 P = stage_p_discover()
 out_trials = []
 for item in req["trials"]:
  idx = item["trial"]
  if idx < N_LIVE:
   seed = bytes.fromhex(item["seed"])
   res, wops = solve_trial(seed, P)
   if res is not None:
    mA, mB = res
    out_trials.append({
     "trial": idx, "message_a_hex": mA.hex(), "message_b_hex": mB.hex(),
     "observations": {"charged_wops": wops, "overrun": wops > CAP_WOPS}
    })
   else:
    out_trials.append({
     "trial": idx, "message_a_hex": None, "message_b_hex": None,
     "observations": {"charged_wops": wops, "overrun": wops > CAP_WOPS}
    })
  else:
   out_trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None})
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
