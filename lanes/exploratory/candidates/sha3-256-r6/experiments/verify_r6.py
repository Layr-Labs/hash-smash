from __future__ import annotations
from decimal import Decimal, localcontext
import hashlib
import heapq
import json
from pathlib import Path
MASK64 = (1 << 64) - 1
MASK256 = (1 << 256) - 1
C_REF = 1626
RHO_OFFSETS = (
 0, 1, 62, 28, 27,
 36, 44, 6, 55, 20,
 3, 10, 43, 25, 39,
 41, 45, 15, 21, 8,
 18, 2, 61, 56, 14,
)
ROUND_CONSTANTS = (
 0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
 0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
)
INV_PI = {}
for _ys in range(5):
 for _xs in range(5):
  _idx = _xs + 5 * _ys
  INV_PI[(_ys, (2 * _xs + 3 * _ys) % 5)] = (_xs, _ys, _idx, RHO_OFFSETS[_idx])
def rol64(x: int, r: int) -> int:
 r &= 63
 return ((x << r) | (x >> (64 - r))) & MASK64 if r else (x & MASK64)
def pmul(a: int, b: int) -> int:
 res = 0
 for s in range(64):
  if (b >> s) & 1:
   res ^= rol64(a, s)
 return res & MASK64
def pinv(a: int) -> int:
 acc, base, e = 1, a & MASK64, 63
 while e:
  if e & 1:
   acc = pmul(acc, base)
  base = pmul(base, base)
  e >>= 1
 assert pmul(a, acc) == 1
 return acc
def perm_lanes(lanes: list[int], rounds: int = 6) -> list[int]:
 st = [x & MASK64 for x in lanes]
 for rc in ROUND_CONSTANTS[:rounds]:
  c = [st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20] for x in range(5)]
  d = [c[(x - 1) % 5] ^ rol64(c[(x + 1) % 5], 1) for x in range(5)]
  b = [0] * 25
  for y in range(5):
   for x in range(5):
    idx = x + 5 * y
    b[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(st[idx] ^ d[x], RHO_OFFSETS[idx])
  for y in range(5):
   for x in range(5):
    st[x + 5 * y] = (b[x + 5 * y] ^ ((~b[(x + 1) % 5 + 5 * y]) & b[(x + 2) % 5 + 5 * y])) & MASK64
  st[0] ^= rc
 return st
def sha3_256_r6(data: bytes) -> bytes:
 padded = bytearray(data)
 padded.append(0x06)
 padded.extend(bytes((-len(padded)) % 136))
 padded[-1] |= 0x80
 st = [0] * 25
 for off in range(0, len(padded), 136):
  blk = padded[off:off + 136]
  for i in range(17):
   st[i] ^= int.from_bytes(blk[8 * i:8 * i + 8], "little")
  st = perm_lanes(st, 6)
 return b"".join(st[i].to_bytes(8, "little") for i in range(4))
def solve_c_from_d(d_vec: list[int]) -> list[int]:
 rhs = (d_vec[1] ^ rol64(d_vec[3], 1) ^ rol64(d_vec[0], 2) ^ rol64(d_vec[2], 3) ^ rol64(d_vec[4], 4)) & MASK64
 assert (rhs.bit_count() & 1) == 0
 c0, pos, val = 0, 0, 0
 for _ in range(63):
  nxt = (pos + 5) & 63
  val ^= (rhs >> nxt) & 1
  if val:
   c0 |= (1 << nxt)
  pos = nxt
 c = [0] * 5
 c[0] = c0
 c[2] = rol64(c[0] ^ d_vec[1], 63)
 c[4] = rol64(c[2] ^ d_vec[3], 63)
 c[1] = rol64(c[4] ^ d_vec[0], 63)
 c[3] = rol64(c[1] ^ d_vec[2], 63)
 for x in range(5):
  assert (c[(x - 1) % 5] ^ rol64(c[(x + 1) % 5], 1)) == d_vec[x]
 return c
def build_tables():
 X = [0] * 5
 for v in range(32):
  for i in range(5):
   if (v >> i) & 1:
    X[i] |= (1 << v)
 ALL1 = (1 << 32) - 1
 CHI = [X[i] ^ (((~X[(i + 1) % 5]) & ALL1) & X[(i + 2) % 5]) for i in range(5)]
 pinned = {}
 for p_in in range(32):
  best_po = {}
  for S_in in range(32):
   c_in = S_in.bit_count()
   avail = [{(p_in >> i) & 1} | ({((p_in >> i) & 1) ^ 1} if (S_in >> i) & 1 else set()) for i in range(5)]
   for h in range(5):
    k = (h + 2) % 5
    k4 = (h + 1) % 5
    easy_opts = {}
    ok = True
    for i in range(5):
     if i == h:
      continue
     b, c_i = (i + 1) % 5, (i + 2) % 5
     opts_i = {}
     for pa in avail[i]:
      for pb in avail[b]:
       for pc in avail[c_i]:
        if pb != pc:
         tp = 0 if pb == 1 else 1
         op = pa ^ tp
         if op not in opts_i:
          opts_i[op] = (pa, pb, pc)
     if not opts_i:
      ok = False
      break
     easy_opts[i] = opts_i
    if not ok:
     continue
    cmodes = []
    if 1 in easy_opts[k4] and 0 in avail[k]:
     cmodes.append(("AND", 1, 0, 0))
    if 0 in easy_opts[k4] and 1 in avail[k]:
     cmodes.append(("OR", 0, 1, 1))
    for gate, need_k4, need_k, th_pol in cmodes:
     others = [i for i in range(5) if i not in (h, k4)]
     def rec_ch(idx_o, cur_po, ch_map):
      if idx_o == 3:
       for pa_h in avail[h]:
        po = cur_po | (need_k4 << k4) | ((pa_h ^ th_pol) << h)
        if po not in best_po or c_in < best_po[po][0]:
         fc = dict(ch_map)
         fc[k4] = easy_opts[k4][need_k4]
         best_po[po] = (c_in, "chained_gen", S_in, (h, k, k4, gate, need_k, pa_h, fc))
       return
      ii = others[idx_o]
      for op, ch in easy_opts[ii].items():
       ch_map[ii] = ch
       rec_ch(idx_o + 1, cur_po | (op << ii), ch_map)
     rec_ch(0, 0, {})
   per_i = []
   ok = True
   for i in range(5):
    b, c_i = (i + 1) % 5, (i + 2) % 5
    opts_i = {}
    for pa in avail[i]:
     for pb in avail[b]:
      for pc in avail[c_i]:
       if pb != pc:
        tp = 0 if pb == 1 else 1
        op = pa ^ tp
        if op not in opts_i:
         opts_i[op] = (pa, pb, pc)
    if not opts_i:
     ok = False
     break
    per_i.append(opts_i)
   if ok:
    def rec_d(i, cur_po, chs):
     if i == 5:
      if cur_po not in best_po or c_in < best_po[cur_po][0]:
       best_po[cur_po] = (c_in, "direct", S_in, tuple(chs))
      return
     for op, ch in per_i[i].items():
      rec_d(i + 1, cur_po | (op << i), chs + [ch])
    rec_d(0, 0, [])
  for p_tgt in range(32):
   best = None
   for po, (c_in, mode, S_in, det) in best_po.items():
    S_out = po ^ p_tgt
    tot = c_in + S_out.bit_count()
    if best is None or tot < best[0]:
     best = (tot, mode, S_in, det, S_out)
   pinned[(p_in, p_tgt)] = best
 for (p_in, p_tgt), (_, mode, S_in, det, S_out) in pinned.items():
  r = [X[i] ^ (ALL1 if ((p_in >> i) & 1) else 0) for i in range(5)]
  nr = [((~r[i]) & ALL1) if ((S_in >> i) & 1) else None for i in range(5)]
  def gw(i, want):
   return r[i] if ((p_in >> i) & 1) == want else nr[i]
  out = [0] * 5
  opol = [0] * 5
  if mode == "chained_gen":
   h, k, k4, gate, need_k, pa_h, fc = det
   for i in range(5):
    if i == h:
     continue
    pa, pb, pc = fc[i]
    t = (gw((i + 1) % 5, pb) & gw((i + 2) % 5, pc)) if pb == 1 else (gw((i + 1) % 5, pb) | gw((i + 2) % 5, pc))
    tp = 0 if pb == 1 else 1
    out[i] = gw(i, pa) ^ t
    opol[i] = pa ^ tp
   if gate == "AND":
    th = gw(k, need_k) & out[k4]
    thp = 0
   else:
    th = gw(k, need_k) | out[k4]
    thp = 1
   out[h] = gw(h, pa_h) ^ th
   opol[h] = pa_h ^ thp
  else:
   for i in range(5):
    pa, pb, pc = det[i]
    t = (gw((i + 1) % 5, pb) & gw((i + 2) % 5, pc)) if pb == 1 else (gw((i + 1) % 5, pb) | gw((i + 2) % 5, pc))
    tp = 0 if pb == 1 else 1
    out[i] = gw(i, pa) ^ t
    opol[i] = pa ^ tp
  for i in range(5):
   want = (p_tgt >> i) & 1
   val = ((~out[i]) & ALL1) if opol[i] != want else out[i]
   assert (val ^ (ALL1 if want else 0)) == CHI[i]
 r5_good = {}
 for m in range(32):
  if all(((m >> ((xp + 1) % 5)) & 1) != ((m >> ((xp + 2) % 5)) & 1) for xp in range(4)):
   r5_good[m] = ("direct", None)
   continue
  for h in range(4):
   k = (h + 2) % 5
   k4 = (h + 1) % 5
   if k4 >= 4:
    continue
   if not all(((m >> ((xp + 1) % 5)) & 1) != ((m >> ((xp + 2) % 5)) & 1) for xp in range(4) if xp != h):
    continue
   p_k4_in = (m >> k4) & 1
   pb_k4 = (m >> ((k4 + 1) % 5)) & 1
   tp_k4 = 0 if pb_k4 == 1 else 1
   op_k4 = p_k4_in ^ tp_k4
   if op_k4 == 1 and ((m >> k) & 1) == 0:
    r5_good[m] = ("chained", (k, h, k4))
    break
 r5_opt = {}
 for p_in in range(32):
  best = None
  for m, (mode, info) in r5_good.items():
   S = p_in ^ m
   c = S.bit_count()
   if best is None or c < best[0]:
    best = (c, S, mode, m, info)
  r5_opt[p_in] = best
 for p_in, (_, S, mode, m, info) in r5_opt.items():
  r = [X[i] ^ (ALL1 if ((p_in >> i) & 1) else 0) for i in range(5)]
  ew = [((~r[i]) & ALL1) if ((S >> i) & 1) else r[i] for i in range(5)]
  out = [0] * 4
  opol = [0] * 4
  if mode == "direct":
   for xp in range(4):
    pb = (m >> ((xp + 1) % 5)) & 1
    t = (ew[(xp + 1) % 5] & ew[(xp + 2) % 5]) if pb == 1 else (ew[(xp + 1) % 5] | ew[(xp + 2) % 5])
    out[xp] = ew[xp] ^ t
    opol[xp] = ((m >> xp) & 1) ^ (0 if pb == 1 else 1)
  else:
   k, h, k4 = info
   for xp in range(4):
    if xp == h:
     continue
    pb = (m >> ((xp + 1) % 5)) & 1
    t = (ew[(xp + 1) % 5] & ew[(xp + 2) % 5]) if pb == 1 else (ew[(xp + 1) % 5] | ew[(xp + 2) % 5])
    out[xp] = ew[xp] ^ t
    opol[xp] = ((m >> xp) & 1) ^ (0 if pb == 1 else 1)
   th = ew[k] & out[k4]
   out[h] = ew[h] ^ th
   opol[h] = ((m >> h) & 1) ^ 0
  for xp in range(4):
   assert (out[xp] ^ (ALL1 if opol[xp] else 0)) == CHI[xp]
 return pinned, r5_opt
class Circuit:
 def __init__(self, n_inputs: int = 256):
  self.n_inputs = n_inputs
  self.ops: list[tuple] = []
  self.counts = {"XOR": 0, "AND": 0, "OR": 0, "NOT": 0}
  self.not_cache: dict[int, int] = {}
  self.cse: dict[tuple, int] = {}
 def const(self, bit: int) -> tuple:
  return ("C", bit & 1)
 def word_const(self, val: int) -> list[tuple]:
  return [("C", (val >> b) & 1) for b in range(64)]
 def invert_wire(self, w: tuple) -> tuple:
  return ("C", w[1] ^ 1) if w[0] == "C" else (w[0], w[1] ^ 1)
 def emit_not(self, node_id: int) -> int:
  if node_id in self.not_cache:
   return self.not_cache[node_id]
  nid = self.n_inputs + len(self.ops)
  self.ops.append(("NOT", node_id))
  self.counts["NOT"] += 1
  self.not_cache[node_id] = nid
  self.not_cache[nid] = node_id
  return nid
 def emit_bin(self, kind: str, a: int, b: int) -> int:
  if a > b:
   a, b = b, a
  key = (kind, a, b)
  if key in self.cse:
   return self.cse[key]
  nid = self.n_inputs + len(self.ops)
  self.ops.append((kind, a, b))
  self.counts[kind] += 1
  self.cse[key] = nid
  return nid
 def xor(self, w1: tuple, w2: tuple) -> tuple:
  if w1[0] == "C":
   return ("C", w1[1] ^ w2[1]) if w2[0] == "C" else (w2[0], w2[1] ^ w1[1])
  if w2[0] == "C":
   return (w1[0], w1[1] ^ w2[1])
  if w1[0] == w2[0]:
   return ("C", w1[1] ^ w2[1])
  if w1[0] in self.not_cache and self.not_cache[w1[0]] == w2[0]:
   return ("C", w1[1] ^ w2[1] ^ 1)
  return (self.emit_bin("XOR", w1[0], w2[0]), w1[1] ^ w2[1])
 def wxor(self, a: list[tuple], b: list[tuple]) -> list[tuple]:
  return [self.xor(a[i], b[i]) for i in range(64)]
 def rol(self, w: list[tuple], r: int) -> list[tuple]:
  r &= 63
  return [w[(i - r) & 63] for i in range(64)]
 def and_not_b_c(self, wb: tuple, wc: tuple) -> tuple:
  nb = self.invert_wire(wb)
  if (nb[0] == "C" and nb[1] == 0) or (wc[0] == "C" and wc[1] == 0):
   return ("C", 0)
  if nb[0] == "C" and nb[1] == 1:
   return wc
  if wc[0] == "C" and wc[1] == 1:
   return nb
  if nb[0] == wc[0]:
   return nb if nb[1] == wc[1] else ("C", 0)
  if nb[1] == 0 and wc[1] == 0:
   return (self.emit_bin("AND", nb[0], wc[0]), 0)
  if nb[1] == 1 and wc[1] == 1:
   return (self.emit_bin("OR", nb[0], wc[0]), 1)
  if nb[1] == 1:
   return (self.emit_bin("AND", self.emit_not(nb[0]), wc[0]), 0)
  return (self.emit_bin("AND", nb[0], self.emit_not(wc[0])), 0)
 def chi5_row_unchained(self, row: list[tuple]) -> list[tuple]:
  p_in = sum((row[i][1] << i) for i in range(5))
  for h in range(5):
   k = (h + 2) % 5
   k4 = (h + 1) % 5
   if all(((p_in >> ((i + 1) % 5)) & 1) != ((p_in >> ((i + 2) % 5)) & 1) for i in range(5) if i != h):
    out = [None] * 5
    for i in range(5):
     if i == h:
      continue
     out[i] = self.xor(row[i], self.and_not_b_c(row[(i + 1) % 5], row[(i + 2) % 5]))
    if out[k4][1] == 1 and row[k][1] == 0:
     out[h] = self.xor(row[h], (self.emit_bin("AND", row[k][0], out[k4][0]), 0))
     return out
    if out[k4][1] == 0 and row[k][1] == 1:
     out[h] = self.xor(row[h], (self.emit_bin("OR", row[k][0], out[k4][0]), 1))
     return out
  return [self.xor(row[i], self.and_not_b_c(row[(i + 1) % 5], row[(i + 2) % 5])) for i in range(5)]
def derive_st0_and_delta(seed: int, c0_sign: int = 0):
 m1_blk = seed.to_bytes(8, "little") + bytes(128)
 st_m1 = perm_lanes([seed] + [0] * 24, rounds=6)
 cap = st_m1[17:25]
 top16 = ((st_m1[16] >> 56) ^ 0x86) & 0xFF
 d0_vec = [(~cap[3]) & MASK64, cap[4] & MASK64, cap[0] & MASK64, cap[1] & MASK64, cap[2] & MASK64]
 if (d0_vec[0] ^ d0_vec[1] ^ d0_vec[2] ^ d0_vec[3] ^ d0_vec[4]).bit_count() & 1:
  d0_vec[4] ^= 1
 c_target = solve_c_from_d(d0_vec)
 if c0_sign:
  c_target = [x ^ MASK64 for x in c_target]
 def make_st0(delta: int) -> list[int]:
  st0 = [0] * 25
  for i in range(8):
   st0[17 + i] = cap[i]
  for x in range(5):
   st0[x + 5] = d0_vec[x]
  st0[5] = d0_vec[0] ^ MASK64
  st0[4] = d0_vec[4]
  st0[14] = d0_vec[4] ^ MASK64
  st0[15] = d0_vec[0]
  st0[16] = (top16 << 56) | (d0_vec[1] & ((1 << 56) - 1))
  for x in range(4):
   cur = st0[x] ^ st0[x + 5] ^ st0[x + 10] ^ st0[x + 15] ^ st0[x + 20]
   st0[x] ^= (cur ^ c_target[x])
  if delta:
   st0[0] ^= delta
   st0[10] ^= delta
  cur4 = st0[4] ^ st0[9] ^ st0[14] ^ st0[19] ^ st0[24]
  st0[4] ^= (cur4 ^ c_target[4])
  return st0
 st0_base = make_st0(0)
 a1_base = perm_lanes(st0_base, rounds=1)
 c1_b = [a1_base[x] ^ a1_base[x + 5] ^ a1_base[x + 10] ^ a1_base[x + 15] ^ a1_base[x + 20] for x in range(5)]
 d1_b = [c1_b[(x - 1) % 5] ^ rol64(c1_b[(x + 1) % 5], 1) for x in range(5)]
 want_flip = (a1_base[21] ^ d1_b[1] ^ MASK64) & MASK64
 delta = pmul(pinv(1 ^ (1 << 3) ^ (1 << 4)), want_flip)
 st0 = make_st0(delta)
 return m1_blk, st_m1, st0, delta
def embed_2block_msg(u_lanes: list[int], m1_blk: bytes, st_m1: list[int], st0: list[int], u_flips: list[int]) -> bytes:
 w0, v1, v2, v3 = [u_lanes[k] ^ u_flips[k] for k in range(4)]
 t23w = rol64(w0, 3) ^ rol64(v2, 43) ^ rol64(v3, 25)
 c12 = t23w ^ rol64(v1, 10)
 u0 = rol64(v1, 1) ^ rol64(v2, 62) ^ rol64(v3, 28) ^ t23w ^ rol64(c12, 1)
 st = list(st0)
 st[0] ^= u0
 st[10] ^= w0
 st[15] ^= (u0 ^ w0)
 st[1] ^= v1
 st[11] ^= v1
 st[2] ^= v2
 st[12] ^= v2
 st[3] ^= v3
 st[13] ^= v3
 m2_lanes = [st[i] ^ st_m1[i] for i in range(17)]
 assert (m2_lanes[16] >> 56) == 0x86
 return m1_blk + b"".join(x.to_bytes(8, "little") for x in m2_lanes)[:135]
def emit_step_program(plan: dict, pinned_tbl: dict, r5_opt: dict) -> dict:
 m1_blk, st_m1, st0, delta = derive_st0_and_delta(plan["seed"], plan["c0_sign"])
 u_flips = plan["u_flips"]
 d12_flips = plan["d12_flips"]
 out_not_int = int.from_bytes(bytes.fromhex(plan["out_not_bits_hex"]), "little")
 a2_want = plan["a2_want"]
 c2f = plan["c2f"]
 d2f = plan["d2f"]
 po2 = plan["po2"]
 po3 = plan["po3"]
 po4 = plan["po4"]
 c0_chk = [st0[x] ^ st0[x + 5] ^ st0[x + 10] ^ st0[x + 15] ^ st0[x + 20] for x in range(5)]
 d0_chk = [c0_chk[(x - 1) % 5] ^ rol64(c0_chk[(x + 1) % 5], 1) for x in range(5)]
 b0_const = [0] * 25
 for y in range(5):
  for x in range(5):
   idx = x + 5 * y
   b0_const[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(st0[idx] ^ d0_chk[x], RHO_OFFSETS[idx])
 a1_0 = perm_lanes(st0, rounds=1)
 c1_0 = [a1_0[x] ^ a1_0[x + 5] ^ a1_0[x + 10] ^ a1_0[x + 15] ^ a1_0[x + 20] for x in range(5)]
 c = Circuit(256)
 w0_w = [(b, (u_flips[0] >> b) & 1) for b in range(64)]
 v1_w = [(64 + b, (u_flips[1] >> b) & 1) for b in range(64)]
 v2_w = [(128 + b, (u_flips[2] >> b) & 1) for b in range(64)]
 v3_w = [(192 + b, (u_flips[3] >> b) & 1) for b in range(64)]
 a1_0_1_var = c.wxor(c.rol(v3_w, 28), c.rol(w0_w, 3))
 a1_0_2_var = c.wxor(c.rol(v1_w, 1), c.rol(v3_w, 25))
 sum_01_02 = c.wxor(a1_0_1_var, a1_0_2_var)
 t_23w = c.wxor(c.wxor(c.rol(w0_w, 3), c.rol(v3_w, 25)), c.rol(v2_w, 43))
 c1_2_var = c.wxor(t_23w, c.rol(v1_w, 10))
 a1_0_0_var = c.wxor(c.wxor(sum_01_02, c.rol(v2_w, 62)), c.rol(c1_2_var, 1))
 u0_w = c.wxor(a1_0_0_var, c.rol(v2_w, 43))
 u0_xor_w0 = c.wxor(u0_w, w0_w)
 a1_lanes = [c.word_const(a1_0[i]) for i in range(25)]
 def set_a1(xp, yp, vw):
  idx = xp + 5 * yp
  a1_lanes[idx] = c.wxor(vw, c.word_const(a1_0[idx]))
 def mask_const(w, m_int):
  return [w[b] if ((m_int >> b) & 1) else c.const(0) for b in range(64)]
 set_a1(0, 0, a1_0_0_var); set_a1(0, 1, a1_0_1_var); set_a1(0, 2, a1_0_2_var); set_a1(0, 4, c.rol(v2_w, 62))
 set_a1(1, 0, mask_const(c.rol(v2_w, 43), b0_const[3]))
 set_a1(1, 1, mask_const(c.rol(w0_w, 3), b0_const[8]))
 set_a1(1, 2, mask_const(c.rol(v3_w, 25), b0_const[13]))
 set_a1(1, 3, mask_const(c.rol(v1_w, 10), b0_const[18]))
 set_a1(2, 0, c.rol(v2_w, 43)); set_a1(2, 1, c.rol(w0_w, 3)); set_a1(2, 2, c.rol(v3_w, 25)); set_a1(2, 3, c.rol(v1_w, 10))
 if b0_const[24]:
  set_a1(2, 4, mask_const(c.rol(u0_xor_w0, 41), b0_const[24]))
 set_a1(3, 0, mask_const(u0_w, (~b0_const[4]) & MASK64))
 set_a1(3, 1, mask_const(c.rol(v3_w, 28), (~b0_const[9]) & MASK64))
 set_a1(3, 2, mask_const(c.rol(v1_w, 1), (~b0_const[14]) & MASK64))
 set_a1(3, 4, c.wxor(c.rol(u0_xor_w0, 41), mask_const(c.rol(v2_w, 62), (~b0_const[24]) & MASK64)))
 C1 = [None] * 5
 C1[2] = c.wxor(c1_2_var, c.word_const(c1_0[2]))
 C1[0] = c.wxor(c.rol(c1_2_var, 1), c.word_const(c1_0[0]))
 for x in (1, 3, 4):
  col = a1_lanes[x]
  for y in range(1, 5):
   col = c.wxor(col, a1_lanes[x + 5 * y])
  C1[x] = col
 D1 = [c.wxor(C1[(x - 1) % 5], c.rol(C1[(x + 1) % 5], 1)) for x in range(5)]
 if d12_flips:
  d12 = list(D1[2])
  for z in range(64):
   if (d12_flips >> z) & 1 and d12[z][0] != "C":
    d12[z] = (c.emit_not(d12[z][0]), d12[z][1] ^ 1)
  D1[2] = d12
 B1 = [None] * 25
 for y in range(5):
  for x in range(5):
   idx = x + 5 * y
   B1[y + 5 * ((2 * x + 3 * y) % 5)] = c.rol(c.wxor(a1_lanes[idx], D1[x]), RHO_OFFSETS[idx])
 seen_rids = {}
 ri_list = []
 for lane in range(25):
  for z in range(64):
   w = B1[lane][z]
   if w[0] != "C" and w[0] not in seen_rids:
    seen_rids[w[0]] = len(ri_list)
    ri_list.append(w[0])
 assert len(ri_list) == plan["n_regs_b1"]
 for ri, rid in enumerate(ri_list):
  if (out_not_int >> ri) & 1:
   c.emit_not(rid)
 def get_wire_pol(w, wp):
  if w[0] == "C":
   return w if w[1] == wp else None
  if w[1] == wp:
   return w
  if w[0] in c.not_cache:
   return (c.not_cache[w[0]], wp)
  return None
 def emit_xor_want(w1, w2, wp):
  if w1[0] == "C":
   if w2[0] == "C":
    return ("C", w1[1] ^ w2[1])
   r = get_wire_pol(w2, wp ^ w1[1])
   return (r[0], r[1] ^ w1[1]) if r is not None else c.xor(w1, w2)
  if w2[0] == "C":
   r = get_wire_pol(w1, wp ^ w2[1])
   return (r[0], r[1] ^ w2[1]) if r is not None else c.xor(w1, w2)
  if w1[0] == w2[0]:
   return ("C", w1[1] ^ w2[1])
  for p1 in (0, 1):
   r1 = get_wire_pol(w1, p1)
   r2 = get_wire_pol(w2, wp ^ p1)
   if r1 is not None and r2 is not None:
    return (c.emit_bin("XOR", r1[0], r2[0]), wp)
  return c.xor(w1, w2)
 rc1 = ROUND_CONSTANTS[1]
 st2 = [[None] * 64 for _ in range(25)]
 for z in range(64):
  for y in range(5):
   for xp in range(5):
    lane = xp + 5 * y
    b_lane = ((xp + 1) % 5) + 5 * y
    c_lane = ((xp + 2) % 5) + 5 * y
    rc1_b = ((rc1 >> z) & 1) if lane == 0 else 0
    want_a2 = ((a2_want[lane] >> z) & 1) ^ rc1_b
    wa, wb, wc = B1[lane][z], B1[b_lane][z], B1[c_lane][z]
    nb = ("C", wb[1] ^ 1) if wb[0] == "C" else (wb[0], wb[1] ^ 1)
    if (nb[0] == "C" and nb[1] == 0) or (wc[0] == "C" and wc[1] == 0):
     r = get_wire_pol(wa, want_a2)
     w_out = r if r is not None else wa
    elif nb[0] == "C" and nb[1] == 1:
     w_out = emit_xor_want(wa, wc, want_a2)
    elif wc[0] == "C" and wc[1] == 1:
     w_out = emit_xor_want(wa, c.invert_wire(wb), want_a2)
    elif nb[0] == wc[0]:
     w_out = emit_xor_want(wa, c.invert_wire(wb), want_a2) if nb[1] == wc[1] else (get_wire_pol(wa, want_a2) or wa)
    else:
     chosen = None
     for pb, pc, gate, tp in [(1, 0, "AND", 0), (0, 1, "OR", 1)]:
      rb = get_wire_pol(wb, pb)
      rc_w = get_wire_pol(wc, pc)
      if rb is None or rc_w is None:
       continue
      if wa[0] == "C":
       if (wa[1] ^ tp) == want_a2 or chosen is None:
        chosen = ((wa[1] ^ tp) == want_a2, gate, rb, rc_w, tp, wa)
      else:
       ra_w = get_wire_pol(wa, want_a2 ^ tp)
       if ra_w is not None:
        chosen = (True, gate, rb, rc_w, tp, ra_w)
        break
       if chosen is None:
        chosen = (False, gate, rb, rc_w, tp, wa)
     _, gate, rb, rc_w, tp, ra = chosen
     w_out = c.xor(ra, (c.emit_bin(gate, rb[0], rc_w[0]), tp))
    if rc1_b:
     w_out = c.invert_wire(w_out)
    want_f = (a2_want[lane] >> z) & 1
    if w_out[0] != "C" and w_out[1] != want_f:
     w_out = (c.emit_not(w_out[0]), want_f)
    st2[lane][z] = w_out
 def emit_pinned_row(row, p_tgt):
  p_in = sum((row[i][1] << i) for i in range(5))
  _, mode, S_in, det, _ = pinned_tbl[(p_in, p_tgt)]
  for i in range(5):
   if (S_in >> i) & 1:
    c.emit_not(row[i][0])
  def gw(i, wp):
   return row[i] if row[i][1] == wp else (c.not_cache[row[i][0]], wp)
  out = [None] * 5
  if mode == "chained_gen":
   h, k, k4, gate, need_k, pa_h, fc = det
   for i in range(5):
    if i == h:
     continue
    pa, pb, pc = fc[i]
    wa, wb, wc = gw(i, pa), gw((i + 1) % 5, pb), gw((i + 2) % 5, pc)
    t = (c.emit_bin("AND", wb[0], wc[0]), 0) if pb == 1 else (c.emit_bin("OR", wb[0], wc[0]), 1)
    out[i] = c.xor(wa, t)
   wk, wh = gw(k, need_k), gw(h, pa_h)
   th = (c.emit_bin("AND", wk[0], out[k4][0]), 0) if gate == "AND" else (c.emit_bin("OR", wk[0], out[k4][0]), 1)
   out[h] = c.xor(wh, th)
  else:
   for i in range(5):
    pa, pb, pc = det[i]
    wa, wb, wc = gw(i, pa), gw((i + 1) % 5, pb), gw((i + 2) % 5, pc)
    t = (c.emit_bin("AND", wb[0], wc[0]), 0) if pb == 1 else (c.emit_bin("OR", wb[0], wc[0]), 1)
    out[i] = c.xor(wa, t)
  for i in range(5):
   want = (p_tgt >> i) & 1
   if out[i][0] != "C" and out[i][1] != want:
    out[i] = (c.emit_not(out[i][0]), want)
  return out
 def emit_round_od(state_a, r, cf, df, row_tgts, pinned_rc_mask=0, po_targets=None):
  C_l = [[None] * 64 for _ in range(5)]
  D_l = [[None] * 64 for _ in range(5)]
  for z in range(64):
   for x in range(5):
    w = state_a[x][z]
    for y in range(1, 5):
     w = c.xor(w, state_a[x + 5 * y][z])
    if cf and ((cf[x] >> z) & 1) and w[0] != "C":
     w = (c.emit_not(w[0]), w[1] ^ 1)
    C_l[x][z] = w
   if z >= 1:
    zm = z - 1
    for x in range(5):
     w = c.xor(C_l[(x - 1) % 5][z], C_l[(x + 1) % 5][zm])
     if df and ((df[x] >> z) & 1) and w[0] != "C":
      w = (c.emit_not(w[0]), w[1] ^ 1)
     D_l[x][z] = w
  for x in range(5):
   w = c.xor(C_l[(x - 1) % 5][0], C_l[(x + 1) % 5][63])
   if df and ((df[x] >> 0) & 1) and w[0] != "C":
    w = (c.emit_not(w[0]), w[1] ^ 1)
   D_l[x][0] = w
  st_next = [[None] * 64 for _ in range(25)]
  for z in range(64):
   for y in range(5):
    row = []
    for xp in range(5):
     x_s, _, idx_s, rho = INV_PI[(xp, y)]
     z_s = (z - rho) & 63
     row.append(c.xor(state_a[idx_s][z_s], D_l[x_s][z_s]))
    if row_tgts is not None:
     res = emit_pinned_row(row, row_tgts[y][z])
    elif y == 0 and ((pinned_rc_mask >> z) & 1):
     res = emit_pinned_row(row, po_targets[0] ^ 1)
    else:
     res = c.chi5_row_unchained(row)
    for xp in range(5):
     st_next[xp + 5 * y][z] = res[xp]
  rc = ROUND_CONSTANTS[r]
  st_next[0] = [c.invert_wire(st_next[0][z]) if ((rc >> z) & 1) else st_next[0][z] for z in range(64)]
  return st_next
 rc2 = ROUND_CONSTANTS[2]
 row_tgts = [[po2[y] ^ (1 if (y == 0 and ((rc2 >> z) & 1)) else 0) for z in range(64)] for y in range(5)]
 st3 = emit_round_od(st2, 2, c2f, d2f, row_tgts=row_tgts)
 st4 = emit_round_od(st3, 3, None, None, None, pinned_rc_mask=ROUND_CONSTANTS[3], po_targets=po3)
 st5 = emit_round_od(st4, 4, None, None, None, pinned_rc_mask=ROUND_CONSTANTS[4], po_targets=po4)
 a_pols = [sum(((1 if st5[i][z][1] else 0) << z) for z in range(64)) for i in range(25)]
 c_pol = [a_pols[x] ^ a_pols[x + 5] ^ a_pols[x + 10] ^ a_pols[x + 15] ^ a_pols[x + 20] for x in range(5)]
 d_pol = [c_pol[(x - 1) % 5] ^ rol64(c_pol[(x + 1) % 5], 1) for x in range(5)]
 def eval_r5(cf, df):
  ed = [d_pol[x] ^ df[x] ^ cf[(x - 1) % 5] ^ rol64(cf[(x + 1) % 5], 1) for x in range(5)]
  b0 = [rol64(a_pols[x + 5 * x] ^ ed[x], RHO_OFFSETS[x + 5 * x]) for x in range(5)]
  cost = sum(v.bit_count() for v in cf) + sum(v.bit_count() for v in df)
  for z in range(64):
   m = (((b0[0] >> z) & 1) | (((b0[1] >> z) & 1) << 1) | (((b0[2] >> z) & 1) << 2)
    | (((b0[3] >> z) & 1) << 3) | (((b0[4] >> z) & 1) << 4))
   cost += r5_opt[m][0]
  return cost
 best_cf, best_df = [0] * 5, [0] * 5
 best_c = eval_r5(best_cf, best_df)
 for cm in range(32):
  cf = [MASK64 if ((cm >> x) & 1) else 0 for x in range(5)]
  for dm in range(32):
   if (cm.bit_count() + dm.bit_count()) * 64 >= best_c:
    continue
   df = [MASK64 if ((dm >> x) & 1) else 0 for x in range(5)]
   sc = eval_r5(cf, df)
   if sc < best_c:
    best_c, best_cf, best_df = sc, list(cf), list(df)
 C5 = [[None] * 64 for _ in range(5)]
 for z in range(64):
  for x in range(5):
   w = st5[x][z]
   for y in range(1, 5):
    w = c.xor(w, st5[x + 5 * y][z])
   if (best_cf[x] >> z) & 1 and w[0] != "C":
    w = (c.emit_not(w[0]), w[1] ^ 1)
   C5[x][z] = w
 D5 = [[None] * 64 for _ in range(5)]
 for z in range(64):
  zm = (z - 1) & 63
  for x in range(5):
   w = c.xor(C5[(x - 1) % 5][z], C5[(x + 1) % 5][zm])
   if (best_df[x] >> z) & 1 and w[0] != "C":
    w = (c.emit_not(w[0]), w[1] ^ 1)
   D5[x][z] = w
 out_lanes = [[None] * 64 for _ in range(4)]
 for z in range(64):
  row = []
  for xp in range(5):
   idx_s = xp + 5 * xp
   z_s = (z - RHO_OFFSETS[idx_s]) & 63
   row.append(c.xor(st5[idx_s][z_s], D5[xp][z_s]))
  p_in = sum((row[xp][1] << xp) for xp in range(5))
  _, S, mode, m, info = r5_opt[p_in]
  for xp in range(5):
   if (S >> xp) & 1 and row[xp][0] != "C":
    c.emit_not(row[xp][0])
  def gw(i, want):
   return row[i] if row[i][1] == want else (c.not_cache[row[i][0]], want)
  ew = [gw(i, (m >> i) & 1) for i in range(5)]
  if mode == "direct":
   for xp in range(4):
    out_lanes[xp][z] = c.xor(ew[xp], c.and_not_b_c(ew[(xp + 1) % 5], ew[(xp + 2) % 5]))
  else:
   k, h, k4 = info
   for xp in range(4):
    if xp == h:
     continue
    out_lanes[xp][z] = c.xor(ew[xp], c.and_not_b_c(ew[(xp + 1) % 5], ew[(xp + 2) % 5]))
   t_h = (c.emit_bin("AND", ew[k][0], out_lanes[k4][z][0]), 0)
   out_lanes[h][z] = (c.emit_bin("XOR", ew[h][0], t_h[0]), 1)
 rc5 = ROUND_CONSTANTS[5]
 out_lanes[0] = [c.invert_wire(out_lanes[0][z]) if ((rc5 >> z) & 1) else out_lanes[0][z] for z in range(64)]
 out_wires = [out_lanes[lane][b] for lane in range(4) for b in range(64)]
 n_ops = len(c.ops)
 nn = 256 + n_ops
 out_node_to_j = {w[0]: j for j, w in enumerate(out_wires)}
 assert len(out_node_to_j) == 256
 min_out_idx = min(nid - 256 for nid in out_node_to_j)
 last_use = [-1] * nn
 for idx, op in enumerate(c.ops):
  if op[0] == "NOT":
   last_use[op[1]] = idx
  else:
   last_use[op[1]] = idx
   last_use[op[2]] = idx
 for w in out_wires:
  last_use[w[0]] = n_ops
 reg_of = [-1] * nn
 for i in range(256):
  reg_of[i] = i
 free_low, free_high = [], []
 next_fresh = 256
 def push_free(r):
  heapq.heappush(free_low if r < 256 else free_high, r)
 def pop_free(allow_low):
  nonlocal next_fresh
  if allow_low and free_low:
   return heapq.heappop(free_low)
  if free_high:
   return heapq.heappop(free_high)
  r = next_fresh
  next_fresh += 1
  return r
 in_place = rec_14 = rec_25 = rec_36 = 0
 reg_ops = []
 for idx, op in enumerate(c.ops):
  dst = 256 + idx
  is_out = dst in out_node_to_j
  allow_low = (not is_out) and (last_use[dst] < min_out_idx)
  kind = op[0]
  if kind == "NOT":
   a = op[1]; ra = reg_of[a]; dead_a = (last_use[a] == idx)
   if is_out:
    r_dst = out_node_to_j[dst]
    if dead_a: push_free(ra)
    if r_dst == ra: in_place += 1; rec_14 += 1
    else: rec_25 += 1
   elif dead_a and (allow_low or ra >= 256):
    r_dst = ra; in_place += 1; rec_14 += 1
   else:
    r_dst = pop_free(allow_low)
    if dead_a: push_free(ra)
    rec_25 += 1
   reg_ops.append(("NOT", r_dst, ra))
  else:
   a, b = op[1], op[2]; ra, rb = reg_of[a], reg_of[b]
   dead_a = (last_use[a] == idx); dead_b = (last_use[b] == idx)
   if is_out:
    r_dst = out_node_to_j[dst]
    if dead_a: push_free(ra)
    if dead_b and rb != ra: push_free(rb)
    if r_dst == ra:
     in_place += 1; rec_25 += 1; reg_ops.append((kind, r_dst, ra, rb))
    elif r_dst == rb:
     in_place += 1; rec_25 += 1; reg_ops.append((kind, r_dst, rb, ra))
    else:
     rec_36 += 1; reg_ops.append((kind, r_dst, ra, rb))
   elif dead_a and (allow_low or ra >= 256):
    r_dst = ra; in_place += 1; rec_25 += 1
    reg_ops.append((kind, r_dst, ra, rb))
    if dead_b and rb != ra: push_free(rb)
   elif dead_b and (allow_low or rb >= 256):
    r_dst = rb; in_place += 1; rec_25 += 1
    reg_ops.append((kind, r_dst, rb, ra))
    if dead_a and ra != rb: push_free(ra)
   else:
    r_dst = pop_free(allow_low)
    if dead_a: push_free(ra)
    if dead_b and rb != ra: push_free(rb)
    rec_36 += 1; reg_ops.append((kind, r_dst, ra, rb))
  reg_of[dst] = r_dst
 pd_lanes = [0, 0, 0, 0]
 for j, (_, pol) in enumerate(out_wires):
  if pol:
   pd_lanes[j >> 6] |= (1 << (j & 63))
 return {
  "m1_blk": m1_blk, "st_m1": st_m1, "st0": st0, "delta": delta,
  "u_flips": u_flips, "pd_lanes": pd_lanes,
  "ops_count": n_ops, "counts": dict(c.counts),
  "peak_regs": next_fresh, "in_place": in_place,
  "rec_14": rec_14, "rec_25": rec_25, "rec_36": rec_36,
  "reg_ops": reg_ops,
 }
OP2CODE = {"XOR": 0, "AND": 1, "OR": 2, "NOT": 3}
CODE2OP = ("XOR", "AND", "OR", "NOT")
def encode_hcode_11(reg_ops: list[tuple]) -> bytes:
 buf = 0
 nbits = 0
 out = bytearray()
 for rop in reg_ops:
  kind = rop[0]
  code = OP2CODE[kind]
  if kind == "NOT":
   rd, ra = rop[1], rop[2]
   if not (0 <= rd < 2048 and 0 <= ra < 2048):
    raise ValueError("11-bit register out of range")
   if rd == ra:
    rec = code | 4 | (rd << 3)
    w = 14
   else:
    rec = code | (rd << 3) | (ra << 14)
    w = 25
  else:
   rd, ra, rb = rop[1], rop[2], rop[3]
   if not (0 <= rd < 2048 and 0 <= ra < 2048 and 0 <= rb < 2048):
    raise ValueError("11-bit register out of range")
   if rd == rb and rd != ra:
    ra, rb = rb, ra
   if rd == ra:
    rec = code | 4 | (rd << 3) | (rb << 14)
    w = 25
   else:
    rec = code | (rd << 3) | (ra << 14) | (rb << 25)
    w = 36
  buf |= (rec << nbits)
  nbits += w
  while nbits >= 8:
   out.append(buf & 0xFF)
   buf >>= 8
   nbits -= 8
 if nbits:
  out.append(buf & 0xFF)
 return bytes(out)
def decode_hcode_11(blob: bytes, n_ops: int) -> list[tuple]:
 val = int.from_bytes(blob, "little")
 pos = 0
 ops = []
 for _ in range(n_ops):
  hdr = (val >> pos) & 7
  pos += 3
  kind = CODE2OP[hdr & 3]
  inp = (hdr >> 2) & 1
  if kind == "NOT":
   rd = (val >> pos) & 2047; pos += 11
   if inp:
    ra = rd
   else:
    ra = (val >> pos) & 2047; pos += 11
   ops.append(("NOT", rd, ra))
  else:
   rd = (val >> pos) & 2047; pos += 11
   if inp:
    ra = rd
    rb = (val >> pos) & 2047; pos += 11
   else:
    ra = (val >> pos) & 2047; pos += 11
    rb = (val >> pos) & 2047; pos += 11
   ops.append((kind, rd, ra, rb))
 return ops
def emit_prefilter_ops(dest_reg: int = 1929) -> list[tuple]:
 ops = [("OR", dest_reg, 240, 241)]
 for plane in range(242, 256):
  ops.append(("OR", dest_reg, dest_reg, plane))
 return ops
def run_bitsliced(reg_ops: list[tuple], regs: list[int]) -> None:
 for rop in reg_ops:
  k = rop[0]
  if k == "XOR":
   regs[rop[1]] = regs[rop[2]] ^ regs[rop[3]]
  elif k == "AND":
   regs[rop[1]] = regs[rop[2]] & regs[rop[3]]
  elif k == "OR":
   regs[rop[1]] = regs[rop[2]] | regs[rop[3]]
  else:
   regs[rop[1]] = regs[rop[2]] ^ MASK256
OPCODES = [
 "HALT", "MOV", "ADD", "SUB", "AND", "OR", "XOR", "NOT",
 "SHL", "SHR", "EQ", "NE", "ULT",
 "LOAD", "STORE", "BEQ", "BNE", "BLT", "JMP",
 "CALL_LINK", "RET_LINK", "RAND", "RUN_STEP", "RUN_PREF", "PERM",
 "LDI", "ADDI", "SUBI", "SHLI", "SHRI", "ANDI", "NOP",
]
assert len(OPCODES) == 32
OP_ID = {name: i for i, name in enumerate(OPCODES)}
R_ZERO  = 1925
R_REM   = 1926
R_HITS1 = 1927
R_HITS3 = 1928
R_PREF  = 1929
R_NEXT  = 1930
R_RHO   = 1931
R_LINK  = 1932
R_LINK2 = 1933
R_A0    = 1934
R_T0    = 1935
R_T1    = 1936
R_T2    = 1937
R_T3    = 1938
R_T4    = 1939
H_R0, H_R1, H_R2, H_R3, H_R4, H_R5, H_R6, H_R7 = 256, 257, 258, 259, 260, 261, 262, 263
H_R8, H_R9, H_R10, H_R11, H_R12, H_R13, H_R14, H_R15 = 264, 265, 266, 267, 268, 269, 270, 271
H_R16, H_R17, H_R18, H_R19 = 272, 273, 274, 275
DECLARED_REGS = 1940
ADDR_ST0 = 0
ADDR_STM1 = 7
ADDR_UFLIPS = 14
ADDR_PD = 15
ADDR_KECCAK_BUF = 16
ADDR_WALKS = 23
ADDR_SCRATCH = 279
ADDR_TABLE = 535
DATA_IMAGE_WORDS = 23
class Native8Asm:
 def __init__(self):
  self.insns: list[tuple] = []
  self.labels: dict[str, int] = {}
  self.lits: list[int] = []
  self.lit_map: dict[int, int] = {}
 def lit(self, val: int) -> int:
  val &= MASK256
  if val not in self.lit_map:
   self.lit_map[val] = len(self.lits)
   self.lits.append(val)
  return self.lit_map[val]
 def label(self, name: str):
  assert name not in self.labels
  self.labels[name] = len(self.insns)
 def emit(self, op: str, rd: int = 0, ra: int = 0, rb: int = 0, imm=0, is_lit: int = 0):
  assert op in OP_ID
  self.insns.append((op, rd, ra, rb, imm, is_lit))
 def ldi(self, rd: int, val: int):
  val &= MASK256
  if val < (1 << 25):
   self.emit("LDI", rd, 0, 0, val, 0)
  else:
   idx = self.lit(val)
   self.emit("LDI", rd, 0, 0, idx, 1)
 def assemble(self) -> tuple[bytes, list[tuple], list[int]]:
  resolved = []
  out = bytearray()
  for op, rd, ra, rb, imm, is_lit in self.insns:
   if isinstance(imm, str):
    imm_v = self.labels[imm]
   else:
    imm_v = int(imm)
   if not (0 <= rd < 2048 and 0 <= ra < 2048 and 0 <= rb < 2048 and 0 <= imm_v < (1 << 25)):
    raise ValueError(f"native8 field overflow: {(op, rd, ra, rb, imm_v)}")
   word = (OP_ID[op] | (is_lit << 5) | (rd << 6) | (ra << 17) | (rb << 28) | (imm_v << 39))
   out.extend(word.to_bytes(8, "little"))
   resolved.append((op, rd, ra, rb, imm_v, is_lit))
  for lv in self.lits:
   out.extend(lv.to_bytes(32, "little"))
  return bytes(out), resolved, list(self.lits)
def decode_native8(blob: bytes, n_insns: int, n_lits: int) -> tuple[list[tuple], list[int]]:
 assert len(blob) == 8 * n_insns + 32 * n_lits
 insns = []
 for i in range(n_insns):
  w = int.from_bytes(blob[8 * i:8 * i + 8], "little")
  op = OPCODES[w & 31]
  is_lit = (w >> 5) & 1
  rd = (w >> 6) & 2047
  ra = (w >> 17) & 2047
  rb = (w >> 28) & 2047
  imm = (w >> 39) & ((1 << 25) - 1)
  insns.append((op, rd, ra, rb, imm, is_lit))
 lits = [int.from_bytes(blob[8 * n_insns + 32 * i:8 * n_insns + 32 * (i + 1)], "little") for i in range(n_lits)]
 return insns, lits
def build_controller(*, S: int, U: int, DT: int, Tb: int, LRC: int, G: int, H1_ABORT: int, H3_ABORT: int) -> dict:
 assert U == 5 * S
 a = Native8Asm()
 MASK64_L = MASK64
 MASK50_L = (1 << 50) - 1
 MASK51_L = (1 << 51) - 1
 MASK128_L = (1 << 128) - 1
 a.label("start")
 a.ldi(R_ZERO, 0)
 a.ldi(R_REM, Tb)
 a.ldi(R_HITS1, 0)
 a.ldi(R_HITS3, 0)
 a.ldi(R_NEXT, 256)
 a.emit("RAND", R_RHO)
 a.ldi(H_R0, ADDR_TABLE)
 a.ldi(H_R1, ADDR_TABLE + S)
 a.label("zero_tbl_loop")
 a.emit("BEQ", 0, H_R0, H_R1, "zero_tbl_done")
 a.emit("STORE", R_ZERO, H_R0, 0, 0)
 a.emit("ADDI", H_R0, H_R0, 0, 1)
 a.emit("JMP", 0, 0, 0, "zero_tbl_loop")
 a.label("zero_tbl_done")
 a.ldi(H_R0, 0)
 a.ldi(H_R1, 256)
 a.label("zero_scr_loop")
 a.emit("BEQ", 0, H_R0, H_R1, "zero_scr_done")
 a.emit("STORE", R_ZERO, H_R0, 0, ADDR_SCRATCH)
 a.emit("ADDI", H_R0, H_R0, 0, 1)
 a.emit("JMP", 0, 0, 0, "zero_scr_loop")
 a.label("zero_scr_done")
 a.ldi(H_R0, 0)
 a.ldi(H_R1, 256)
 a.label("init_walks_loop")
 a.emit("BEQ", 0, H_R0, H_R1, "init_walks_done")
 a.emit("SHLI", H_R2, H_R0, 0, 128)
 a.emit("STORE", H_R2, H_R0, 0, ADDR_WALKS)
 a.emit("ADD", H_R3, R_RHO, H_R0)
 a.ldi(H_R4, 1)
 a.emit("SHL", H_R4, H_R4, H_R0)
 a.ldi(H_R5, 0)
 a.label("init_scat_loop")
 a.emit("BEQ", 0, H_R5, H_R1, "init_scat_done")
 a.emit("ANDI", H_R6, H_R3, 0, 1)
 a.emit("BEQ", 0, H_R6, R_ZERO, "init_scat_skip")
 a.emit("LOAD", H_R7, H_R5, 0, ADDR_SCRATCH)
 a.emit("OR", H_R7, H_R7, H_R4)
 a.emit("STORE", H_R7, H_R5, 0, ADDR_SCRATCH)
 a.label("init_scat_skip")
 a.emit("SHRI", H_R3, H_R3, 0, 1)
 a.emit("ADDI", H_R5, H_R5, 0, 1)
 a.emit("JMP", 0, 0, 0, "init_scat_loop")
 a.label("init_scat_done")
 a.emit("ADDI", H_R0, H_R0, 0, 1)
 a.emit("JMP", 0, 0, 0, "init_walks_loop")
 a.label("init_walks_done")
 a.emit("CALL_LINK", R_LINK, 0, 0, "load_planes")
 a.label("main_loop")
 a.emit("RUN_STEP")
 a.emit("RUN_PREF")
 a.emit("NOT", R_T0, R_PREF)
 a.emit("BNE", 0, R_T0, R_ZERO, "hit_handler")
 a.label("main_next")
 a.emit("SUBI", R_REM, R_REM, 0, 1)
 a.emit("BNE", 0, R_REM, R_ZERO, "main_loop")
 a.label("halt_limit")
 a.ldi(R_A0, 0)
 a.emit("HALT")
 a.label("hit_handler")
 a.emit("ADDI", R_HITS1, R_HITS1, 0, 1)
 a.ldi(R_T1, H1_ABORT)
 a.emit("BEQ", 0, R_HITS1, R_T1, "halt_hit1_abort")
 a.emit("OR", R_T0, R_PREF, 146)
 for plane in range(147, 240):
  a.emit("OR", R_T0, R_T0, plane)
 a.emit("NOT", R_T1, R_T0)
 a.emit("BEQ", 0, R_T1, R_ZERO, "main_next")
 a.label("dp_cand_handler")
 a.emit("ADDI", R_HITS3, R_HITS3, 0, 1)
 a.ldi(H_R0, H3_ABORT)
 a.emit("BEQ", 0, R_HITS3, H_R0, "halt_hit3_abort")
 a.emit("CALL_LINK", R_LINK, 0, 0, "store_planes")
 a.ldi(H_R0, 0)
 a.ldi(H_R1, 256)
 a.label("lane_scan_loop")
 a.emit("BEQ", 0, H_R0, H_R1, "lane_scan_done")
 a.emit("SHR", H_R2, R_T1, H_R0)
 a.emit("ANDI", H_R2, H_R2, 0, 1)
 a.emit("BEQ", 0, H_R2, R_ZERO, "lane_scan_next")
 a.ldi(H_R3, 0)
 a.ldi(H_R4, 0)
 a.label("gather_loop")
 a.emit("BEQ", 0, H_R4, H_R1, "gather_done")
 a.emit("LOAD", H_R5, H_R4, 0, ADDR_SCRATCH)
 a.emit("SHR", H_R5, H_R5, H_R0)
 a.emit("ANDI", H_R5, H_R5, 0, 1)
 a.emit("SHL", H_R5, H_R5, H_R4)
 a.emit("OR", H_R3, H_R3, H_R5)
 a.emit("ADDI", H_R4, H_R4, 0, 1)
 a.emit("JMP", 0, 0, 0, "gather_loop")
 a.label("gather_done")
 a.emit("SHRI", H_R4, H_R3, 0, 135)
 a.ldi(H_R5, DT)
 a.emit("ULT", H_R6, H_R4, H_R5)
 a.emit("BEQ", 0, H_R6, R_ZERO, "lane_scan_next")
 a.ldi(H_R5, MASK50_L)
 a.emit("AND", H_R7, H_R3, H_R5)
 a.ldi(H_R6, 1 << 50)
 a.emit("OR", H_R8, H_R7, H_R6)
 a.ldi(H_R9, 0)
 a.ldi(H_R10, S)
 a.ldi(H_R11, MASK51_L)
 a.label("probe_word_loop")
 a.emit("BEQ", 0, H_R9, H_R10, "probe_no_match")
 a.emit("LOAD", H_R12, H_R9, 0, ADDR_TABLE)
 a.emit("BEQ", 0, H_R12, R_ZERO, "probe_word_next")
 for sl in range(5):
  a.emit("AND", H_R13, H_R12, H_R11)
  a.emit("BEQ", 0, H_R13, H_R8, f"probe_match_s{sl}")
  if sl < 4:
   a.emit("SHRI", H_R12, H_R12, 0, 51)
 a.label("probe_word_next")
 a.emit("ADDI", H_R9, H_R9, 0, 1)
 a.emit("JMP", 0, 0, 0, "probe_word_loop")
 for sl in range(5):
  a.label(f"probe_match_s{sl}")
  a.emit("ADD", H_R14, H_R9, H_R9)
  a.emit("ADD", H_R14, H_R14, H_R14)
  a.emit("ADD", H_R14, H_R14, H_R9)
  if sl > 0:
   a.emit("ADDI", H_R14, H_R14, 0, sl)
  a.emit("JMP", 0, 0, 0, "replay_start")
 a.label("probe_no_match")
 a.emit("LOAD", H_R9, H_R0, 0, ADDR_WALKS)
 a.emit("SHRI", H_R9, H_R9, 0, 128)
 a.ldi(H_R10, 0)
 a.emit("MOV", H_R11, H_R9)
 for bit in range(17, -1, -1):
  a.ldi(H_R12, 5 << bit)
  a.emit("ULT", H_R13, H_R11, H_R12)
  a.emit("BNE", 0, H_R13, R_ZERO, f"div5_skip_{bit}")
  a.emit("SUB", H_R11, H_R11, H_R12)
  a.ldi(H_R13, 1 << bit)
  a.emit("OR", H_R10, H_R10, H_R13)
  a.label(f"div5_skip_{bit}")
 a.emit("SHLI", H_R12, H_R11, 0, 5)
 a.emit("SHLI", H_R13, H_R11, 0, 4)
 a.emit("ADD", H_R12, H_R12, H_R13)
 a.emit("ADD", H_R13, H_R11, H_R11)
 a.emit("ADD", H_R12, H_R12, H_R13)
 a.emit("ADD", H_R12, H_R12, H_R11)
 a.emit("SHL", H_R13, H_R8, H_R12)
 a.emit("LOAD", H_R14, H_R10, 0, ADDR_TABLE)
 a.emit("OR", H_R14, H_R14, H_R13)
 a.emit("STORE", H_R14, H_R10, 0, ADDR_TABLE)
 a.ldi(H_R10, U)
 a.emit("BEQ", 0, R_NEXT, H_R10, "halt_table_full")
 a.ldi(H_R10, Tb + 1)
 a.emit("SUB", H_R10, H_R10, R_REM)
 a.emit("SHLI", H_R11, R_NEXT, 0, 128)
 a.emit("OR", H_R11, H_R11, H_R10)
 a.emit("STORE", H_R11, H_R0, 0, ADDR_WALKS)
 a.emit("ADD", H_R12, R_RHO, R_NEXT)
 a.emit("ADDI", R_NEXT, R_NEXT, 0, 1)
 a.ldi(H_R13, 1)
 a.emit("SHL", H_R13, H_R13, H_R0)
 a.emit("NOT", H_R14, H_R13)
 a.ldi(H_R4, 0)
 a.label("scat_loop")
 a.emit("BEQ", 0, H_R4, H_R1, "scat_done")
 a.emit("LOAD", H_R5, H_R4, 0, ADDR_SCRATCH)
 a.emit("AND", H_R5, H_R5, H_R14)
 a.emit("ANDI", H_R6, H_R12, 0, 1)
 a.emit("BEQ", 0, H_R6, R_ZERO, "scat_zero")
 a.emit("OR", H_R5, H_R5, H_R13)
 a.label("scat_zero")
 a.emit("STORE", H_R5, H_R4, 0, ADDR_SCRATCH)
 a.emit("SHRI", H_R12, H_R12, 0, 1)
 a.emit("ADDI", H_R4, H_R4, 0, 1)
 a.emit("JMP", 0, 0, 0, "scat_loop")
 a.label("scat_done")
 a.label("lane_scan_next")
 a.emit("ADDI", H_R0, H_R0, 0, 1)
 a.emit("JMP", 0, 0, 0, "lane_scan_loop")
 a.label("lane_scan_done")
 a.emit("CALL_LINK", R_LINK, 0, 0, "load_planes")
 a.emit("JMP", 0, 0, 0, "main_next")
 a.label("replay_start")
 a.emit("LOAD", H_R1, H_R0, 0, ADDR_WALKS)
 a.emit("SHRI", H_R15, H_R1, 0, 128)
 a.ldi(H_R2, MASK128_L)
 a.emit("AND", H_R16, H_R1, H_R2)
 a.ldi(H_R2, Tb + 1)
 a.emit("SUB", H_R2, H_R2, R_REM)
 a.emit("SUB", H_R16, H_R2, H_R16)
 a.ldi(H_R2, LRC)
 a.emit("ULT", H_R4, H_R2, H_R16)
 a.emit("BNE", 0, H_R4, R_ZERO, "halt_replay_refuse")
 a.emit("BEQ", 0, H_R14, H_R15, "halt_replay_refuse")
 a.emit("ADD", H_R5, R_RHO, H_R14)
 a.ldi(H_R6, 0)
 a.ldi(H_R7, 0)
 a.ldi(H_R8, 0)
 a.ldi(H_R9, G)
 a.ldi(H_R10, LRC)
 a.label("rep_a_loop")
 a.emit("BNE", 0, H_R7, R_ZERO, "rep_a_nock")
 a.emit("STORE", H_R5, H_R8, 0, ADDR_TABLE)
 a.emit("ADDI", H_R8, H_R8, 0, 1)
 a.emit("MOV", H_R7, H_R9)
 a.label("rep_a_nock")
 a.emit("BEQ", 0, H_R6, H_R10, "halt_replay_refuse")
 a.emit("MOV", R_A0, H_R5)
 a.emit("CALL_LINK", R_LINK2, 0, 0, "evalF")
 a.emit("MOV", H_R5, R_A0)
 a.emit("ADDI", H_R6, H_R6, 0, 1)
 a.emit("SUBI", H_R7, H_R7, 0, 1)
 a.emit("BNE", 0, H_R5, H_R3, "rep_a_loop")
 a.emit("ADD", H_R17, R_RHO, H_R15)
 a.emit("ULT", H_R4, H_R6, H_R16)
 a.emit("BNE", 0, H_R4, R_ZERO, "rep_b_longer")
 a.emit("SUB", H_R11, H_R6, H_R16)
 a.ldi(H_R12, 0)
 a.label("rep_ck_div")
 a.emit("ULT", H_R4, H_R11, H_R9)
 a.emit("BNE", 0, H_R4, R_ZERO, "rep_ck_found")
 a.emit("SUB", H_R11, H_R11, H_R9)
 a.emit("ADDI", H_R12, H_R12, 0, 1)
 a.emit("JMP", 0, 0, 0, "rep_ck_div")
 a.label("rep_ck_found")
 a.emit("LOAD", H_R5, H_R12, 0, ADDR_TABLE)
 a.label("rep_a_rem_loop")
 a.emit("BEQ", 0, H_R11, R_ZERO, "rep_aligned")
 a.emit("MOV", R_A0, H_R5)
 a.emit("CALL_LINK", R_LINK2, 0, 0, "evalF")
 a.emit("MOV", H_R5, R_A0)
 a.emit("SUBI", H_R11, H_R11, 0, 1)
 a.emit("JMP", 0, 0, 0, "rep_a_rem_loop")
 a.label("rep_b_longer")
 a.emit("ADD", H_R5, R_RHO, H_R14)
 a.emit("SUB", H_R11, H_R16, H_R6)
 a.label("rep_b_adv_loop")
 a.emit("BEQ", 0, H_R11, R_ZERO, "rep_aligned")
 a.emit("MOV", R_A0, H_R17)
 a.emit("CALL_LINK", R_LINK2, 0, 0, "evalF")
 a.emit("MOV", H_R17, R_A0)
 a.emit("SUBI", H_R11, H_R11, 0, 1)
 a.emit("JMP", 0, 0, 0, "rep_b_adv_loop")
 a.label("rep_aligned")
 a.emit("BEQ", 0, H_R5, H_R17, "halt_replay_refuse")
 a.emit("MOV", H_R18, H_R6)
 a.emit("ULT", H_R4, H_R6, H_R16)
 a.emit("BNE", 0, H_R4, R_ZERO, "rep_apos_zero")
 a.emit("SUB", H_R18, H_R6, H_R16)
 a.emit("JMP", 0, 0, 0, "rep_seg_init")
 a.label("rep_apos_zero")
 a.ldi(H_R18, 0)
 a.label("rep_seg_init")
 a.emit("MOV", H_R12, H_R5)
 a.emit("MOV", H_R13, H_R17)
 a.ldi(H_R11, 0)
 a.ldi(H_R14, 0)
 a.label("rep_nextck_loop")
 a.emit("ADD", H_R14, H_R14, H_R9)
 a.emit("ADDI", H_R11, H_R11, 0, 1)
 a.emit("ULT", H_R4, H_R18, H_R14)
 a.emit("BEQ", 0, H_R4, R_ZERO, "rep_nextck_loop")
 a.label("rep_seg_scan")
 a.emit("ULT", H_R4, H_R6, H_R14)
 a.emit("BNE", 0, H_R4, R_ZERO, "rep_seg_last")
 a.emit("SUB", H_R7, H_R14, H_R18)
 a.label("rep_b_block_loop")
 a.emit("BEQ", 0, H_R7, R_ZERO, "rep_b_block_done")
 a.emit("MOV", R_A0, H_R17)
 a.emit("CALL_LINK", R_LINK2, 0, 0, "evalF")
 a.emit("MOV", H_R17, R_A0)
 a.emit("SUBI", H_R7, H_R7, 0, 1)
 a.emit("JMP", 0, 0, 0, "rep_b_block_loop")
 a.label("rep_b_block_done")
 a.emit("LOAD", H_R5, H_R11, 0, ADDR_TABLE)
 a.emit("BEQ", 0, H_R5, H_R17, "rep_lockstep")
 a.emit("MOV", H_R12, H_R5)
 a.emit("MOV", H_R13, H_R17)
 a.emit("MOV", H_R18, H_R14)
 a.emit("ADD", H_R14, H_R14, H_R9)
 a.emit("ADDI", H_R11, H_R11, 0, 1)
 a.emit("JMP", 0, 0, 0, "rep_seg_scan")
 a.label("rep_seg_last")
 a.label("rep_lockstep")
 a.ldi(H_R7, 0)
 a.label("rep_ls_loop")
 a.emit("MOV", R_A0, H_R12)
 a.emit("CALL_LINK", R_LINK2, 0, 0, "evalF")
 a.emit("MOV", H_R14, R_A0)
 a.emit("MOV", R_A0, H_R13)
 a.emit("CALL_LINK", R_LINK2, 0, 0, "evalF")
 a.emit("MOV", H_R15, R_A0)
 a.emit("BEQ", 0, H_R14, H_R15, "rep_found")
 a.emit("MOV", H_R12, H_R14)
 a.emit("MOV", H_R13, H_R15)
 a.emit("ADDI", H_R7, H_R7, 0, 1)
 a.emit("ULT", H_R4, H_R7, H_R9)
 a.emit("BNE", 0, H_R4, R_ZERO, "rep_ls_loop")
 a.emit("JMP", 0, 0, 0, "halt_replay_refuse")
 a.label("rep_found")
 a.emit("BEQ", 0, H_R12, H_R13, "halt_replay_refuse")
 a.emit("STORE", H_R12, R_ZERO, 0, ADDR_SCRATCH)
 a.emit("STORE", H_R13, R_ZERO, 0, ADDR_SCRATCH + 1)
 a.ldi(R_A0, 1)
 a.emit("HALT")
 a.label("halt_hit1_abort")
 a.ldi(R_A0, 2)
 a.emit("HALT")
 a.label("halt_hit3_abort")
 a.ldi(R_A0, 3)
 a.emit("HALT")
 a.label("halt_table_full")
 a.ldi(R_A0, 4)
 a.emit("HALT")
 a.label("halt_replay_refuse")
 a.ldi(R_A0, 5)
 a.emit("HALT")
 a.label("store_planes")
 for p in range(256):
  a.emit("STORE", p, R_ZERO, 0, ADDR_SCRATCH + p)
 a.emit("RET_LINK", 0, R_LINK)
 a.label("load_planes")
 for p in range(256):
  a.emit("LOAD", p, R_ZERO, 0, ADDR_SCRATCH + p)
 a.emit("RET_LINK", 0, R_LINK)
 E0, E1, E2, E3, E4, E5, E6, E7 = 280, 281, 282, 283, 284, 285, 286, 287
 E8, E9, E10, E11 = 288, 289, 290, 291
 a.label("evalF")
 evalf_start = len(a.insns)
 a.emit("LOAD", E0, R_ZERO, 0, ADDR_UFLIPS)
 a.emit("XOR", E0, R_A0, E0)
 a.ldi(E8, MASK64_L)
 a.emit("AND", E1, E0, E8)
 a.emit("SHRI", E2, E0, 0, 64);  a.emit("AND", E2, E2, E8)
 a.emit("SHRI", E3, E0, 0, 128); a.emit("AND", E3, E3, E8)
 a.emit("SHRI", E4, E0, 0, 192)
 def emit_rol64(rd, ra, r):
  a.emit("SHLI", R_T3, ra, 0, r)
  a.emit("SHRI", R_T4, ra, 0, 64 - r)
  a.emit("OR", rd, R_T3, R_T4)
  a.emit("AND", rd, rd, E8)
 emit_rol64(E5, E1, 3)
 emit_rol64(E6, E3, 43)
 a.emit("XOR", E5, E5, E6)
 emit_rol64(E6, E4, 25)
 a.emit("XOR", E5, E5, E6)
 emit_rol64(E6, E2, 10)
 a.emit("XOR", E6, E5, E6)
 emit_rol64(E7, E2, 1)
 emit_rol64(E9, E3, 62)
 a.emit("XOR", E7, E7, E9)
 emit_rol64(E9, E4, 28)
 a.emit("XOR", E7, E7, E9)
 a.emit("XOR", E7, E7, E5)
 emit_rol64(E9, E6, 1)
 a.emit("XOR", E7, E7, E9)
 a.emit("XOR", E10, E7, E1)
 a.emit("SHLI", E9, E2, 0, 64);   a.emit("OR", E11, E7, E9)
 a.emit("SHLI", E9, E3, 0, 128);  a.emit("OR", E11, E11, E9)
 a.emit("SHLI", E9, E4, 0, 192);  a.emit("OR", E11, E11, E9)
 a.emit("LOAD", E9, R_ZERO, 0, ADDR_ST0 + 0)
 a.emit("XOR", E9, E9, E11)
 a.emit("STORE", E9, R_ZERO, 0, ADDR_KECCAK_BUF + 0)
 a.emit("LOAD", E9, R_ZERO, 0, ADDR_ST0 + 1)
 a.emit("STORE", E9, R_ZERO, 0, ADDR_KECCAK_BUF + 1)
 a.emit("SHLI", E11, E1, 0, 128)
 a.emit("SHLI", E9, E2, 0, 192);  a.emit("OR", E11, E11, E9)
 a.emit("LOAD", E9, R_ZERO, 0, ADDR_ST0 + 2)
 a.emit("XOR", E9, E9, E11)
 a.emit("STORE", E9, R_ZERO, 0, ADDR_KECCAK_BUF + 2)
 a.emit("SHLI", E9, E4, 0, 64);   a.emit("OR", E11, E3, E9)
 a.emit("SHLI", E9, E10, 0, 192); a.emit("OR", E11, E11, E9)
 a.emit("LOAD", E9, R_ZERO, 0, ADDR_ST0 + 3)
 a.emit("XOR", E9, E9, E11)
 a.emit("STORE", E9, R_ZERO, 0, ADDR_KECCAK_BUF + 3)
 for wi in (4, 5, 6):
  a.emit("LOAD", E9, R_ZERO, 0, ADDR_ST0 + wi)
  a.emit("STORE", E9, R_ZERO, 0, ADDR_KECCAK_BUF + wi)
 a.emit("PERM", 0, R_ZERO, 0, ADDR_KECCAK_BUF)
 a.emit("LOAD", R_A0, R_ZERO, 0, ADDR_KECCAK_BUF)
 a.emit("LOAD", E9, R_ZERO, 0, ADDR_PD)
 a.emit("XOR", R_A0, R_A0, E9)
 a.emit("RET_LINK", 0, R_LINK2)
 evalf_end = len(a.insns)
 blob, resolved, lits = a.assemble()
 evalf_non_perm = evalf_end - evalf_start - 1
 return {
  "blob": blob, "insns": resolved, "lits": lits, "labels": dict(a.labels),
  "n_insns": len(resolved), "n_lits": len(lits), "bytes": len(blob),
  "sha256": hashlib.sha256(blob).hexdigest(),
  "evalf_non_perm_ops": evalf_non_perm, "e_scalar": C_REF + evalf_non_perm + 1,
 }
def run_vm(ctrl: dict, step_ops: list[tuple], pref_ops: list[tuple], mem: dict[int, int],
  *, rho_override: int | None = None, rem_override: int | None = None,
  pc_start: int = 0, regs_init: dict[int, int] | None = None,
  max_steps: int = 5_000_000) -> dict:
 insns = ctrl["insns"]
 lits = ctrl["lits"]
 regs = [0] * DECLARED_REGS
 if regs_init:
  for k, v in regs_init.items():
   regs[k] = v & MASK256
 pc = pc_start
 ops_charged = 0
 step_calls = 0
 perm_calls = 0
 for _ in range(max_steps):
  op, rd, ra, rb, imm, is_lit = insns[pc]
  pc += 1
  if op == "HALT":
   ops_charged += 1
   return {"status": regs[R_A0], "regs": regs, "mem": mem,
     "ops": ops_charged, "step_calls": step_calls, "perm_calls": perm_calls, "pc": pc - 1}
  elif op == "MOV":
   regs[rd] = regs[ra]; ops_charged += 1
  elif op == "LDI":
   regs[rd] = lits[imm] if is_lit else imm; ops_charged += 1
  elif op == "ADD":
   regs[rd] = (regs[ra] + regs[rb]) & MASK256; ops_charged += 1
  elif op == "ADDI":
   regs[rd] = (regs[ra] + imm) & MASK256; ops_charged += 1
  elif op == "SUB":
   regs[rd] = (regs[ra] - regs[rb]) & MASK256; ops_charged += 1
  elif op == "SUBI":
   regs[rd] = (regs[ra] - imm) & MASK256; ops_charged += 1
  elif op == "AND":
   regs[rd] = regs[ra] & regs[rb]; ops_charged += 1
  elif op == "ANDI":
   regs[rd] = regs[ra] & imm; ops_charged += 1
  elif op == "OR":
   regs[rd] = regs[ra] | regs[rb]; ops_charged += 1
  elif op == "XOR":
   regs[rd] = regs[ra] ^ regs[rb]; ops_charged += 1
  elif op == "NOT":
   regs[rd] = regs[ra] ^ MASK256; ops_charged += 1
  elif op == "SHL":
   sh = regs[rb]; regs[rd] = ((regs[ra] << sh) & MASK256) if sh < 256 else 0; ops_charged += 1
  elif op == "SHLI":
   regs[rd] = ((regs[ra] << imm) & MASK256) if imm < 256 else 0; ops_charged += 1
  elif op == "SHR":
   sh = regs[rb]; regs[rd] = (regs[ra] >> sh) if sh < 256 else 0; ops_charged += 1
  elif op == "SHRI":
   regs[rd] = (regs[ra] >> imm) if imm < 256 else 0; ops_charged += 1
  elif op == "NOP":
   ops_charged += 1
  elif op == "EQ":
   regs[rd] = 1 if regs[ra] == regs[rb] else 0; ops_charged += 1
  elif op == "NE":
   regs[rd] = 1 if regs[ra] != regs[rb] else 0; ops_charged += 1
  elif op == "ULT":
   regs[rd] = 1 if regs[ra] < regs[rb] else 0; ops_charged += 1
  elif op == "LOAD":
   regs[rd] = mem.get(regs[ra] + imm, 0); ops_charged += 1
  elif op == "STORE":
   mem[regs[ra] + imm] = regs[rd]; ops_charged += 1
  elif op == "BEQ":
   ops_charged += 1
   if regs[ra] == regs[rb]: pc = imm
  elif op == "BNE":
   ops_charged += 1
   if regs[ra] != regs[rb]: pc = imm
  elif op == "BLT":
   ops_charged += 1
   if regs[ra] < regs[rb]: pc = imm
  elif op == "JMP":
   ops_charged += 1; pc = imm
  elif op == "CALL_LINK":
   regs[rd] = pc; pc = imm; ops_charged += 1
  elif op == "RET_LINK":
   pc = regs[ra]; ops_charged += 1
  elif op == "RAND":
   regs[rd] = (rho_override if rho_override is not None else 0x123456789ABCDEF0) & MASK256
   ops_charged += 1
   if rem_override is not None:
    regs[R_REM] = rem_override
  elif op == "RUN_STEP":
   run_bitsliced(step_ops, regs)
   ops_charged += len(step_ops); step_calls += 1
  elif op == "RUN_PREF":
   run_bitsliced(pref_ops, regs)
   ops_charged += len(pref_ops)
  elif op == "PERM":
   base = regs[ra] + imm
   lanes = []
   for wi in range(7):
    w = mem.get(base + wi, 0)
    for k in range(4):
     if len(lanes) < 25:
      lanes.append((w >> (64 * k)) & MASK64)
   lanes = perm_lanes(lanes, rounds=6)
   for wi in range(7):
    w = 0
    for k in range(4):
     idx = 4 * wi + k
     if idx < 25:
      w |= (lanes[idx] << (64 * k))
    mem[base + wi] = w
   ops_charged += C_REF; perm_calls += 1
  else:
   raise RuntimeError(f"Unknown op {op}")
 raise RuntimeError("VM step limit exceeded")
def init_data_mem(step_info: dict) -> dict[int, int]:
 mem = {}
 for base, lanes in ((ADDR_ST0, step_info["st0"]), (ADDR_STM1, step_info["st_m1"])):
  for wi in range(7):
   w = 0
   for k in range(4):
    idx = 4 * wi + k
    if idx < 25:
     w |= (lanes[idx] << (64 * k))
   mem[base + wi] = w
 mem[ADDR_UFLIPS] = sum((step_info["u_flips"][k] << (64 * k)) for k in range(4))
 mem[ADDR_PD] = sum((step_info["pd_lanes"][k] << (64 * k)) for k in range(4))
 return mem
import sys
PLAN = {"a2_want":[4481061014650128094,5314094244707316339,7911088526265915330,762339593461150913,3576050646700566748,7660626264506360244,12845561722338612408,2119464486547935696,6492922866610427333,13375737129913402254,14650498415677734146,12844471137035720121,14320891426235754063,14392295138575213432,3577035925604369806,13740127842712815356,12844998775774844344,14895136692571112463,16458330519252386104,16670057255039302337,1333557246336579309,7924054403529473666,13333149803135818674,7273542280326038328,5499159724409172593],"bm3":[9,20,10,5,18],"bm4":[9,18,5,10,20],"c0_sign":0,"c2f":[0,0,72057594037936128,4611686018427453824,83886080],"ci":11,"d12_flips":2305913382290899712,"d2f":[4503599627370496,158329808617472,0,1130297953619968,4224],"n_regs_b1":803,"out_not_bits_hex":"0000100100cc00020000000000000400dbffbffffffdffedffffffffffffffffa70000000000000000008a08022000000010060000000042100042000008002004010003241008c440000c0000004060820073a20089921879c82006000080000000489804","po2":[17,12,3,24,6],"po3":[3,17,24,12,6],"po4":[3,6,12,24,17],"seed":4233557967,"u_flips":[4275975460923642265,5647256785881840976,5774882567015335603,15739555151469542474]}
EXPECTED = {"DT":1054,"G":1033143683145824371044260797233,"H1_MAX":33423019721713138873134197973713672,"H3_MAX":143361310720,"J":4000,"LRC":28249247728256275777463222978740000,"PFN":16,"S":27344,"Tb":1324483104073919213845808131336044544,"Tb_grid":1237940039285380274899124224,"U":136720,"ctrl_bytes":8984,"ctrl_insns":1079,"ctrl_lits":11,"ctrl_sha256":"d798392f3db20d7e7dc0d554060aa8f36671f0fe615ae5fcf727a1cdb12d7a61","e_scalar":1710,"pd_lanes":["ffffffff7ffffffe","0000000000000000","0000000000000000","0000000000000000"],"peak_regs":1925,"pref_bytes":49,"pref_ops":15,"pref_sha256":"e537a267e0f9d421b0767b90665f655a77ee4eb78e58e4c417313fa9c641ef2e","previous_union_lower":"0.38999999956963557138335968995434874786829457606199555870908191618533003069802591676863988047814237319179194968453668265752241960934199005357088813056228937686399641562762130792085652195479874005724309","step_bytes":85329,"step_counts":{"AND":3440,"NOT":447,"OR":2512,"XOR":18466},"step_ops":24865,"step_sha256":"d7aa0974aa1225beb12be3c330ca3d38b9cf8abed163cfbd34392b3d59a9d5bd","total_N":33059042178859087598027305056389160887771,"union_lower":"0.39000000013386731667895858279648071956363200287660050607287976643702117337480319830541126795447539411198488081187036457747230630489834406947996367558458078102149903672273566536846746361087595897184907"}
def compute_appendix_a_200(
 *,
 Tb: int,
 S: int,
 U: int,
 DT: int,
 LRC: int,
 J: int,
 PFN: int,
 H1_MAX: int,
 H3_MAX: int,
 key_bits: int = 50,
 theta_den_bits: int = 121,
) -> dict:
 assert LRC % J == 0
 W = LRC // J
 L = 256
 with localcontext() as ctx:
  ctx.prec = 200
  M = Decimal(1 << 256)
  E = Decimal(L * Tb)
  theta = Decimal(DT) / Decimal(1 << theta_den_bits)
  q = Decimal(1) - theta
  ln_q = q.ln()
  r = (Decimal(W) * ln_q).exp()
  one_minus_r = Decimal(1) - r
  two_M = Decimal(2) * M
  q_pow = Decimal(1)
  pcov = Decimal(0)
  for j in range(1, J + 1):
   mass = q_pow * one_minus_r
   nj = Decimal(L) * (Decimal(Tb) - Decimal(j * W))
   if nj > 1:
    x = nj * (nj - 1) / two_M
    pcov += mass * (Decimal(1) - (-x).exp())
   q_pow *= r
  mu = E * theta
  k = Decimal(U - L)
  assert k > mu
  f2 = (-mu + k * (Decimal(1) + (mu / k).ln())).exp()
  f3 = Decimal(U) / (theta * theta * M)
  f4_start = Decimal(2 * U) * (E + 4) / M
  f4_start_cap = Decimal(1) / Decimal(1 << 90)
  assert f4_start <= f4_start_cap
  f4_alias = Decimal(U * U) / Decimal(1 << (key_bits + 1))
  p_hit_exact = Decimal(1) - (Decimal(1) - Decimal(1) / Decimal(1 << PFN)) ** L
  p_hit_up = Decimal(L) / Decimal(1 << PFN)
  assert p_hit_exact < p_hit_up
  mu1 = Decimal(Tb) * p_hit_up
  thresh1 = (H1_MAX + 1) - LRC
  assert Decimal(thresh1) > mu1
  delta1 = (Decimal(thresh1) - mu1) / mu1
  assert delta1 > Decimal(1) / Decimal(1 << 20)
  exp1 = -mu1 * delta1 * delta1 / (Decimal(2) + delta1)
  assert exp1 < Decimal(-1000) * Decimal(2).ln()
  f5a = Decimal(1) / Decimal(1 << 1000)
  K3_LIM = H3_MAX // U
  mu3 = E / Decimal(1 << 110)
  assert Decimal(K3_LIM + 1) > mu3
  k3 = Decimal(K3_LIM + 1)
  exp3 = -mu3 + k3 * (Decimal(1) + (mu3 / k3).ln())
  assert exp3 < Decimal(-1000) * Decimal(2).ln()
  f5b = Decimal(1) / Decimal(1 << 1000)
  f5 = f5a + f5b
  q_lrc = (Decimal(LRC) * ln_q).exp()
  g6 = q_lrc * (Decimal(1) + Decimal(LRC) * theta)
  coinc_up = Decimal(1) - (-(E * E) / two_M - (E * E * E) / (Decimal(3) * M * M)).exp()
  cond_inf = (Decimal(1) - E / M) ** (-U)
  f6 = Decimal(2) * g6 * coinc_up * cond_inf
  cond_start = Decimal(U) * E / M
  cond_part = E * E * theta / two_M
  cond_dp = Decimal(U * U) / (Decimal(2) * theta * M)
  cond_delta = cond_start + cond_part + cond_dp
  cond_ratio = cond_inf / (Decimal(1) - cond_delta)
  assert cond_delta < Decimal(1) / Decimal(1 << 109)
  assert cond_ratio <= Decimal(1) + Decimal(1) / Decimal(1 << 108)
  fl = (Decimal(1) / Decimal(1 << 108)) * (Decimal(1) + f6)
  num_rnd = Decimal(1) / Decimal(1 << 60)
  def dn(x: Decimal) -> Decimal:
   return x.next_minus()
  def up(x: Decimal) -> Decimal:
   return x.next_plus()
  computed = pcov - f2 - f3 - f4_start_cap - f4_alias - f5 - f6 - fl - num_rnd
  union_lower = dn(pcov) - up(f2) - up(f3) - up(f4_start_cap) - up(f4_alias) - up(f5) - up(f6) - up(fl) - up(num_rnd)
  return {"union_lower": str(union_lower), "preconditions": {
   "table_has_initial_walks": U > L, "available_gt_mean": bool(k > mu),
   "bins_cover_replay_cap": (J * W == LRC), "replay_cap_below_deadline": (LRC < Tb),
   "dp_partition_nonempty": (0 < DT < (1 << theta_den_bits)),
   "evaluation_fraction_le_half": bool(E / M <= Decimal("0.5")),
   "conditioning_delta_lt_2^-109": bool(cond_delta < Decimal(1) / Decimal(1 << 109)),
   "conditioning_ratio_le_1_plus_2^-108": bool(cond_ratio <= Decimal(1) + Decimal(1) / Decimal(1 << 108)),
   "start_replay_bound_le_2^-90": bool(f4_start <= f4_start_cap),
   "fresh_step_probability_lt_2^-8": bool(p_hit_exact < p_hit_up),
   "hit_threshold_equals_abort_minus_lrc": (thresh1 == (H1_MAX + 1) - LRC),
   "fresh_hit_threshold_gt_mean": bool(Decimal(thresh1) > mu1),
   "fresh_hit_delta_gt_2^-20": bool(delta1 > Decimal(1) / Decimal(1 << 20)),
   "stage3_threshold_gt_mean": bool(Decimal(K3_LIM + 1) > mu3),
  }}
def test_field_boundaries() -> None:
 blob_ok = encode_hcode_11([("XOR", 2047, 2047, 0), ("NOT", 2047, 2047), ("AND", 0, 2047, 1)])
 assert decode_hcode_11(blob_ok, 3) == [("XOR", 2047, 2047, 0), ("NOT", 2047, 2047), ("AND", 0, 2047, 1)]
 for bad in ([("XOR", 2048, 0, 1)], [("NOT", 0, 2048)]):
  try:
   encode_hcode_11(bad)
   raise AssertionError("Expected 11-bit overflow")
  except ValueError:
   pass
 asm_ok = Native8Asm()
 asm_ok.emit("ADDI", 2047, 2047, 0, (1 << 25) - 1)
 b, ins, _ = asm_ok.assemble()
 assert decode_native8(b, 1, 0)[0][0] == ("ADDI", 2047, 2047, 0, (1 << 25) - 1, 0)
 for bad_args in (("ADDI", 2048, 0, 0, 1), ("ADDI", 0, 0, 0, 1 << 25)):
  asm_bad = Native8Asm()
  asm_bad.emit(*bad_args)
  try:
   asm_bad.assemble()
   raise AssertionError("Expected native8 overflow")
  except ValueError:
   pass
def run_all_checks(run_cert: bool) -> dict:
 test_field_boundaries()
 pinned_tbl, r5_opt = build_tables()
 info = emit_step_program(PLAN, pinned_tbl, r5_opt)
 assert info["ops_count"] == EXPECTED["step_ops"]
 assert info["counts"] == EXPECTED["step_counts"]
 assert info["peak_regs"] == EXPECTED["peak_regs"]
 assert [f"{x:016x}" for x in info["pd_lanes"]] == EXPECTED["pd_lanes"]
 blob_step = encode_hcode_11(info["reg_ops"])
 assert len(blob_step) == EXPECTED["step_bytes"]
 assert hashlib.sha256(blob_step).hexdigest() == EXPECTED["step_sha256"]
 dec_step = decode_hcode_11(blob_step, info["ops_count"])
 assert dec_step == info["reg_ops"]
 pref_ops = emit_prefilter_ops(R_PREF)
 blob_pref = encode_hcode_11(pref_ops)
 assert len(blob_pref) == EXPECTED["pref_bytes"]
 assert hashlib.sha256(blob_pref).hexdigest() == EXPECTED["pref_sha256"]
 dec_pref = decode_hcode_11(blob_pref, len(pref_ops))
 assert dec_pref == pref_ops
 ctrl = build_controller(
  S=EXPECTED["S"], U=EXPECTED["U"], DT=EXPECTED["DT"], Tb=EXPECTED["Tb"],
  LRC=EXPECTED["LRC"], G=EXPECTED["G"],
  H1_ABORT=EXPECTED["H1_MAX"] + 1, H3_ABORT=EXPECTED["H3_MAX"] + 1,
 )
 assert ctrl["n_insns"] == EXPECTED["ctrl_insns"]
 assert ctrl["n_lits"] == EXPECTED["ctrl_lits"]
 assert ctrl["bytes"] == EXPECTED["ctrl_bytes"]
 assert ctrl["sha256"] == EXPECTED["ctrl_sha256"]
 assert ctrl["e_scalar"] == EXPECTED["e_scalar"]
 dec_insns, dec_lits = decode_native8(ctrl["blob"], ctrl["n_insns"], ctrl["n_lits"])
 assert dec_insns == ctrl["insns"] and dec_lits == ctrl["lits"]
 mem_base = init_data_mem(info)
 pd_int = mem_base[ADDR_PD]
 halt_pc = ctrl["labels"]["halt_limit"] + 1
 for tv in (0, 1, 0x0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef):
  r = run_vm(ctrl, dec_step, dec_pref, dict(mem_base),
    pc_start=ctrl["labels"]["evalF"], regs_init={R_A0: tv, R_LINK2: halt_pc})
  ul = [(tv >> (64 * k)) & MASK64 for k in range(4)]
  msg = embed_2block_msg(ul, info["m1_blk"], info["st_m1"], info["st0"], info["u_flips"])
  assert (r["regs"][R_A0] ^ pd_int) == int.from_bytes(sha3_256_r6(msg), "little")
 regs = [0] * DECLARED_REGS
 test_u = [(0x55aa33cc00ff11ee * (l + 1)) & MASK256 for l in range(256)]
 for l in range(256):
  for p in range(256):
   if (test_u[l] >> p) & 1:
    regs[p] |= (1 << l)
 run_bitsliced(dec_step, regs)
 run_bitsliced(dec_step, regs)
 for l in (0, 5, 128, 255):
  got2 = sum((((regs[p] >> l) & 1) << p) for p in range(256))
  u = test_u[l]
  for _ in range(2):
   ul = [(u >> (64 * k)) & MASK64 for k in range(4)]
   m = embed_2block_msg(ul, info["m1_blk"], info["st_m1"], info["st0"], info["u_flips"])
   u = int.from_bytes(sha3_256_r6(m), "little") ^ pd_int
  assert got2 == u
 ctrl_sm = build_controller(S=8, U=40, DT=EXPECTED["DT"], Tb=3, LRC=20, G=3, H1_ABORT=5, H3_ABORT=5)
 r_lim = run_vm(ctrl_sm, dec_step, dec_pref, init_data_mem(info), rho_override=0x424242)
 assert r_lim["status"] == 0 and r_lim["step_calls"] == 3
 for sl in range(5):
  tid = 5 * 2 + sl
  key = (0x123456789abc + sl) & ((1 << 50) - 1)
  slot_val = (1 << 50) | key
  mem_s = init_data_mem(info)
  mem_s[ADDR_TABLE + 2] = slot_val << (51 * sl)
  mem_s[ADDR_WALKS + 0] = (99 << 128) | 0
  r_pr = run_vm(
   ctrl_sm, dec_step, dec_pref, mem_s,
   pc_start=ctrl_sm["labels"]["probe_no_match"] - 47,
   regs_init={H_R0: 0, H_R3: key, H_R8: slot_val, R_REM: 0},
  ) if False else run_vm(
   ctrl_sm, dec_step, dec_pref, mem_s,
   pc_start=ctrl_sm["labels"]["probe_word_loop"],
   regs_init={H_R0: 0, H_R3: key, H_R8: slot_val, H_R9: 0, H_R10: 8, H_R11: (1 << 51) - 1, R_REM: 0, R_RHO: 7},
  )
  assert r_pr["status"] == 5 and r_pr["regs"][H_R14] == tid
 mem_ref = init_data_mem(info)
 mem_ref[ADDR_WALKS + 0] = (10 << 128) | 0
 ctrl_ref = build_controller(S=8, U=40, DT=EXPECTED["DT"], Tb=50, LRC=20, G=3, H1_ABORT=5, H3_ABORT=5)
 r_ref = run_vm(
  ctrl_ref, dec_step, dec_pref, mem_ref,
  pc_start=ctrl_ref["labels"]["replay_start"],
  regs_init={H_R0: 0, H_R14: 1, H_R3: 123, R_REM: 1},
 )
 assert r_ref["status"] == 5 and r_ref["perm_calls"] == 0
 r_h1 = run_vm(ctrl_sm, dec_step, dec_pref, init_data_mem(info),
    pc_start=ctrl_sm["labels"]["hit_handler"], regs_init={R_HITS1: 4})
 assert r_h1["status"] == 2
 r_h3 = run_vm(ctrl_sm, dec_step, dec_pref, init_data_mem(info),
    pc_start=ctrl_sm["labels"]["dp_cand_handler"], regs_init={R_HITS3: 4})
 assert r_h3["status"] == 3
 cert_ok = 0
 if run_cert:
  cert = compute_appendix_a_200(
   Tb=EXPECTED["Tb"], S=EXPECTED["S"], U=EXPECTED["U"], DT=EXPECTED["DT"],
   LRC=EXPECTED["LRC"], J=EXPECTED["J"], PFN=EXPECTED["PFN"],
   H1_MAX=EXPECTED["H1_MAX"], H3_MAX=EXPECTED["H3_MAX"],
  )
  assert cert["union_lower"] == EXPECTED["union_lower"]
  assert Decimal(cert["union_lower"]) >= Decimal("0.39")
  assert all(cert["preconditions"].values())
  cert_prev = compute_appendix_a_200(
   Tb=EXPECTED["Tb"] - EXPECTED["Tb_grid"], S=EXPECTED["S"], U=EXPECTED["U"],
   DT=EXPECTED["DT"], LRC=EXPECTED["LRC"], J=EXPECTED["J"], PFN=EXPECTED["PFN"],
   H1_MAX=((EXPECTED["Tb"] - EXPECTED["Tb_grid"]) // 256) + ((EXPECTED["Tb"] - EXPECTED["Tb_grid"]) >> 27) + EXPECTED["LRC"] + 1000,
   H3_MAX=EXPECTED["H3_MAX"],
  )
  assert cert_prev["union_lower"] == EXPECTED["previous_union_lower"]
  assert Decimal(cert_prev["union_lower"]) < Decimal("0.39")
  cert_ok = 1
 return {
  "step_ops": info["ops_count"],
  "peak_regs": info["peak_regs"],
  "step_bytes": len(blob_step),
  "ctrl_bytes": ctrl["bytes"],
  "cert_checked": cert_ok,
  "info": info,
 }
def find_projected_pair(seed_hex: str, mask_bytes: bytes, info: dict) -> tuple[bytes, bytes]:
 base = int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest(), "little")
 seen: dict[bytes, bytes] = {}
 for ctr in range(1 << 16):
  u = (base + ctr) & MASK256
  ul = [(u >> (64 * k)) & MASK64 for k in range(4)]
  msg = embed_2block_msg(ul, info["m1_blk"], info["st_m1"], info["st0"], info["u_flips"])
  dig = sha3_256_r6(msg)
  proj = bytes(d & m for d, m in zip(dig, mask_bytes))
  if proj in seen and seen[proj] != msg:
   return seen[proj], msg
  seen[proj] = msg
 raise RuntimeError("No projected pair found")
def main() -> None:
 req = json.loads(sys.stdin.read())
 run_cert = (req.get("experiment_id") == "success-certificate")
 res = run_all_checks(run_cert=run_cert)
 mask_bytes = bytes.fromhex(req["event"]["mask_hex"])
 msg_a, msg_b = find_projected_pair(req["trials"][0]["seed"], mask_bytes, res["info"])
 a_hex, b_hex = msg_a.hex(), msg_b.hex()
 obs = {
  "step_ops": res["step_ops"],
  "peak_regs": res["peak_regs"],
  "step_bytes": res["step_bytes"],
  "ctrl_bytes": res["ctrl_bytes"],
  "cert_checked": res["cert_checked"],
 }
 out = {
  "schema_version": 1,
  "trials": [
   {"trial": t["trial"], "message_a_hex": a_hex, "message_b_hex": b_hex, "observations": obs}
   for t in req["trials"]
  ],
 }
 sys.stdout.write(json.dumps(out, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
