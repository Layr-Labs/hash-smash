#!/usr/bin/env python3
"""Standalone organizer verifier for sha3-256-r6-exploratory (Fortress v2, 16x48b/3w, DT=1120, <=1 MiB).
Stdlib-only, zero exec/eval, canonical 0..31 table parity with Appendix B freestanding C99."""
from decimal import Decimal, localcontext
import hashlib, heapq, json, sys

MASK64 = (1 << 64) - 1
MASK256 = (1 << 256) - 1
C_REF = 1626
RHO = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
RC6 = (1,32898,9223372036854808714,9223372039002292224,32907,2147483649)
INV_PI = {(ys,(2*xs+3*ys)%5):(xs,ys,xs+5*ys,RHO[xs+5*ys]) for ys in range(5) for xs in range(5)}
PLAN = json.loads('{"seed":47544770913,"c0_sign":0,"po2":[17,12,3,24,6],"po3":[3,17,24,12,6],"po4":[3,6,12,24,17],"u_flips":[10538188389506701432,11765538748130305113,7818359566256434447,11628755520555720904],"d12_flips":13871649810873974788,"n_regs_b1":799,"out_not_bits_hex":"00040400a000000080000000000000007ffffd7f7ff3fbe7ffffffffff7fffff8c8440000008000000002030020000000800000000480000000000100000000800028000046280200800000000100000000200412b010115200804200000000000089004","c2f":[1125899906842624,0,262144,1152921505143717888,0],"d2f":[105553149820928,2918336956582626306,2234461454336,220520800845825,144115188075859968],"r1_want_hex":"030f091c11151f021407140608191916010f02100a1c1009020f0801170909180c010a17010109071f011f0e0005100e0c08121106011109031e091b18010912090402131b0e1808070517070b0a1804020e12141b1d1508110c0e140c0a12110f0b0d1510060a000c0200091506130f091e05101406100f021108081612131118020f120f030004191c13020f14141b0e121d1f18171b0c11000a1f04061f16060e0111080806080004080113081f17090719160c0b14070c1b0412130c1f1b1c111f021e0301040811171f1e0704151f1e0c0a04020c170c13130d0107030f161f100b1b0b171f050f1118081306031004020f1f0b011719041e05021f06041b071904081407130a1b0c11100903061904030d020418191a171508171102001417170d1f1c051f1f111f16061d0a1606021e191f070811191b10070408080a","r1_len_hex":"0505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505050505","r1_steps_hex":"010222615c2254220c06010222615c2054200d06010222615c2014044c22010022211c0654204c22010222635c2254224d42010222635c2254204c22010222635c2014060c06010022231c0454220c06010022211c0454204c22010222615c2214060c06010022215c2254204c22010022231c0454200d06010022231c0654224d42010222635c2014044c22010222635c2054224d42010022211c0414060c06010222615c2254224d42010222615c2054200d06010022615c2254220c06010022211c0414044c22010022231c0654200d06010022211c0654204c22010022211c0454224d42010222615c2014044c22010022231c0454220c06010222615c2054200d06010022231c0654224d42010222615c2214044c22010222635c2254200d06010222615c2054224d42010022231c0654224d42010022211c0614044c22010022231c0654204c22010222615c2214044c22010022231c0654220c06010222635c2214060c06010222615c2214044c22010222615c2214044c22010222615c2054224d42010222611c0454200d06010222635c2014060c06010022231c0454224d42010222635c2015060c06010222615c2015060c06010022231c0454224d42010022231c0454204c22010022211c0454224d42010022231c0654200d06010022231c0654204c22010022231c0654224d42010022211c0454200d06010222635c2254224d42010022231c0454200d06010222615c2254224d42010222635c2254224d42010222615c2054224d42010222615c2254220c06010022211c0654200d06010222615c2054224d42010222635c2054220c06010022211c0614044c22010222615c2254224d42010222615c2014044c22010022211c0454220c0649009252442064225d4049009250040464221c0449029252442064221c0449029252442025061c0449029210040664205c2049029212442224045c2049009210040464205c2049009252442265425d4049029250040664221c0449009250040664221c0449029212442064201d0449029212442064221c0449029210040624045c2049029252442264225d4049009210040624065c2049009250040464221c0449029210040464221c0449029250040464225d4049029252442224061c0449009250040464201c0449029210040664205c2049009212442064205c2049009250040624061c0449009210040424045c2049009252442025061c0449009250040464225d4049029250442265425d4049009212442264201d0449009212442224045c2049029252442264225d4049029252442264201c0449009252442024061c0449029250040664225d4049029212442024045c2049009250040664225d4049009212442064201d0449009252442224061c0449029250040464221c0449029252442265425d4049009252442264221c0449009212442224045c2049029252442264221c0449009252442264221c0449009210040624045c2049009250040624061c0449029250040464221c0449029252442064201c0449029250040664225d4049009210040624045c2049029212442265405c2049009212442064221c0449009252442224061c0449009250040464201c0449029250040464221c0449009210040464201d0449029212442024045c2049029252442264221c0449009252442025061c0449009252442264225d4049009210040464225c2049029250040464201c0449029210040464201d0449029252442024061c0449009252442064201c04da72210354224d424542da32210114044c204422da30210114060c060406da70210354224c204422da30210114064c200506da32210114040c060406da32210114040c044422da32210114060c044422da72210354224c220406da72210354200c044422da70210354224c200506da70210154224d404422da30210114064c200506da70210354200c044422da70210354204c224542da30210114044c200506da30210114064c204422da70210354224c204422da72210354204c220406da72210354204c200506da72210354224c224542da70210354204c200506da72210354224c200506da30210114064c224542da70210354224c220406da32210114044c224542da30210114044c204422da72210354200c060406da32210114064c224542da32210114064c204422da72210354204c200506da32210114064c204422da32210114064c204422da30210114064c204422da32210114044c220406da32210114044c220406da30210114044c224542da30210114040c044422da32210114064c224542da72210354220c044422da32210114040c044422da32210114064c224542da30210154220c044422da32210114044c220406da70210354220c060406da30210114044c224542da72210354204c200506da70210354204c200506da30210114044c220406da32210114064c200506da72210354224c220406da70210354204c204422da30210114060c044422da30210114040c060406da32210114060c044422da70210354200c060406da30210154204c224542da72210354224c200506da32210114064c224542da70210354224c204422da70210354224c200506da30210114060c044422da72210354204c200506da30210114044c2005060264490264201d0614060224490024061c0454220266490264205c2015060264490264225d4255420264490264205c2015060266490264225d4255420224490064225d4255420226490024045c2214060226490024045c2015060224490024061c0454220266490264205c2214060266490264205c2015060264490264205c2015060266490264225c2214060226490024045c2214060224490024065c2214060266490264205c2015060264490264205c2015060226490024045c2015060264490264225d4054220226490024045c2214060264490264225d4255420226490024045c2015060266490264205c2214060264490024045c2015060266490264225d4255420266490264221c0454220224490024045c2014060224490064225d4255420224490224045c2214060266490264225d4255420266490264225c2015060264490264205c2214060266490264205c2015060226490024061c0454220266490264225d4054220266490264201d0614060266490264225d4054220224490264205c2214060266490264201c0614060224490024045c2214060266490264221c0614060224490024061c0454220226490024065c2054220264490064225d4054220224490024061c0454220264490264221c0454220266490264225d4255420226490024061c0454220226490024045c2214060264490264225d4255420266490264201d0614060224490024061c0614060266490264225d4054220224490024065d6255420266490264205c2214060224490024061c0654220226490024045c2214060264490264201c0614060224490024045c2214060264490264221c0454220266490264201d0614060264490264221c0454220226490024045c2214064a289100580044202506490291041800040664224a689100580044202506490091041800040464224a6891005800442265424900910418004422240649029104180044206422490291061800442025064a2891005800040464224a2891005800442025064a2a910258004542654249009106180004062406490091061800442224064a2a910058004540642249029106180044206422490291041800040464224a68910058000406240649009104180044226542490291061800442064224a2a910258004540642249029106180004046422490091041800040464224a6891005800442224064a6891005800442025064a28910058004422240649029104180044202506490091041800442025064a689100580044226542490291041800040624064900910618004420250649029106180004046422490091061800442265424900910418004422240649029104180004062406490291041800442025064a6891025800442064224a2891025800040624064a689102580044222406490091041800442064224a2891025800442025064a289102580004062406490091061800442025064a28910258000406240649029104180044222406490291041800442265424a6891025800442025064a2891005800040464224902910418004422240649029104180004046422490291061800442265424a2891025800442224064a6891005800442025064a289102580044202506490291041800040464224a689100580044226542490091061800040624064a6891005800040624064a2891005800040624064900910618004422240649029104180044206422490091041800442265424a6891005800040464224a6891005800442265424a6a9100580004046422"}')
EXP = json.loads('{"step_ops":24827,"step_counts":{"XOR":18460,"AND":3336,"OR":2616,"NOT":415},"peak_regs":1925,"step_bytes":85103,"step_sha256":"f9c3c73af34a528fc435331e632853fb2729abd54599a486e4ae0c7e777ed71c","pref_bytes":49,"pref_sha256":"e537a267e0f9d421b0767b90665f655a77ee4eb78e58e4c417313fa9c641ef2e","ctrl_insns":1107,"ctrl_lits":10,"ctrl_bytes":9176,"ctrl_sha256":"37ae892f29bea050e05fefb3596daeedead09ea27de76b9621bbde0182e5a95b","e_scalar":1713,"output_mat_ops":3464,"pd_lanes":["ffffffff7ffffffe","0000000000000000","0000000000000000","0000000000000000"],"S":27297,"U":145584,"DT":1120,"PFN":16,"J":4000,"Tb":1324574231316091089258604005668421632,"Tb_grid":1237940039285380274899124224,"LRC":25872473489384970907587632372380000,"G":947848530531395475805525804968,"H1_MAX":31046601449310518753966795008243016,"union_lower":"0.39000000030357145203785191727672343805575577153531198647794040202702672018032373299311787674184133757669263603691657671498493982977600821976833205407126220843721762533500123723924793924573724464698115","previous_union_lower":"0.38999999973897336169498950924503345681213331315567068285387345274008468191912139628597740888373867293133185977626779356460460935327652170585014891768785747321515539733869834017914922487958446117398696"}')
def chk(c):
 if not c: raise RuntimeError("check failed")

def rol64(x, r):
 r &= 63
 return ((x << r) | (x >> (64 - r))) & MASK64 if r else (x & MASK64)

def pmul(a, b):
 res = 0
 for s in range(64):
  if (b >> s) & 1: res ^= rol64(a, s)
 return res & MASK64

def pinv(a):
 acc, base, e = 1, a & MASK64, 63
 while e:
  if e & 1: acc = pmul(acc, base)
  base = pmul(base, base); e >>= 1
 chk(pmul(a, acc) == 1)
 return acc

def perm_lanes(lanes, rounds=6):
 st = [x & MASK64 for x in lanes]
 for rc in RC6[:rounds]:
  c = [st[x]^st[x+5]^st[x+10]^st[x+15]^st[x+20] for x in range(5)]
  d = [c[(x-1)%5]^rol64(c[(x+1)%5], 1) for x in range(5)]
  b = [0]*25
  for y in range(5):
   for x in range(5):
    i = x + 5*y
    b[y + 5*((2*x+3*y)%5)] = rol64(st[i]^d[x], RHO[i])
  for y in range(5):
   for x in range(5):
    st[x+5*y] = (b[x+5*y]^((~b[(x+1)%5+5*y])&b[(x+2)%5+5*y])) & MASK64
  st[0] ^= rc
 return st

def sha3_256_r6(data):
 pad = bytearray(data); pad.append(0x06); pad.extend(bytes((-len(pad)) % 136)); pad[-1] |= 0x80
 st = [0]*25
 for off in range(0, len(pad), 136):
  blk = pad[off:off+136]
  for i in range(17): st[i] ^= int.from_bytes(blk[8*i:8*i+8], "little")
  st = perm_lanes(st, 6)
 return b"".join(st[i].to_bytes(8, "little") for i in range(4))

def solve_c_from_d(dv):
 rhs = (dv[1]^rol64(dv[3],1)^rol64(dv[0],2)^rol64(dv[2],3)^rol64(dv[4],4)) & MASK64
 chk((rhs.bit_count() & 1) == 0)
 c0 = pos = val = 0
 for _ in range(63):
  nxt = (pos + 5) & 63; val ^= (rhs >> nxt) & 1
  if val: c0 |= (1 << nxt)
  pos = nxt
 c = [0]*5; c[0] = c0
 c[2] = rol64(c[0]^dv[1], 63); c[4] = rol64(c[2]^dv[3], 63)
 c[1] = rol64(c[4]^dv[0], 63); c[3] = rol64(c[1]^dv[2], 63)
 for x in range(5): chk((c[(x-1)%5]^rol64(c[(x+1)%5], 1)) == dv[x])
 return c

def build_tables():
 X = [0]*5
 for v in range(32):
  for i in range(5):
   if (v >> i) & 1: X[i] |= (1 << v)
 ALL1 = (1 << 32) - 1
 CHI = [X[i]^(((~X[(i+1)%5]) & ALL1) & X[(i+2)%5]) for i in range(5)]
 pinned = {}
 for p_in in range(32):
  best_po = {}
  for S_in in range(32):
   c_in = S_in.bit_count()
   avail = [{(p_in>>i)&1}|({((p_in>>i)&1)^1} if (S_in>>i)&1 else set()) for i in range(5)]
   easy_opts = {}
   for i in range(5):
    b, ci = (i+1)%5, (i+2)%5; oi = {}
    for pa in sorted(avail[i]):
     for pb in sorted(avail[b]):
      for pc in sorted(avail[ci]):
       if pb != pc:
        op = pa ^ (0 if pb == 1 else 1)
        if op not in oi: oi[op] = (pa, pb, pc)
    easy_opts[i] = oi
   for h in range(5):
    k, k4 = (h+2)%5, (h+1)%5
    if any(not easy_opts[i] for i in range(5) if i != h): continue
    cmodes = []
    if 1 in easy_opts[k4] and 0 in avail[k]: cmodes.append(("AND", 1, 0, 0))
    if 0 in easy_opts[k4] and 1 in avail[k]: cmodes.append(("OR", 0, 1, 1))
    for gate, nk4, nk, thp in cmodes:
     others = [i for i in range(5) if i not in (h, k4)]
     def rec_ch(io, cpo, cm):
      if io == 3:
       for pah in sorted(avail[h]):
        po = cpo | (nk4 << k4) | ((pah ^ thp) << h)
        if po not in best_po or c_in < best_po[po][0]:
         fc = dict(cm); fc[k4] = easy_opts[k4][nk4]
         best_po[po] = (c_in, "chained_gen", S_in, (h, k, k4, gate, nk, pah, fc))
       return
      ii = others[io]
      for op in (0, 1):
       if op in easy_opts[ii]: cm[ii] = easy_opts[ii][op]; rec_ch(io+1, cpo|(op<<ii), cm)
     rec_ch(0, 0, {})
   if all(easy_opts[i] for i in range(5)):
    def rec_d(i, cpo, chs):
     if i == 5:
      if cpo not in best_po or c_in < best_po[cpo][0]:
       best_po[cpo] = (c_in, "direct", S_in, tuple(chs))
      return
     for op in (0, 1):
      if op in easy_opts[i]: rec_d(i+1, cpo|(op<<i), chs+[easy_opts[i][op]])
    rec_d(0, 0, [])
  for p_tgt in range(32):
   best = None
   for po in range(32):
    if po not in best_po: continue
    c_in, mode, S_in, det = best_po[po]; S_out = po ^ p_tgt; tot = c_in + S_out.bit_count()
    if best is None or tot < best[0]: best = (tot, mode, S_in, det, S_out)
   pinned[(p_in, p_tgt)] = best
 for (p_in, p_tgt), (_, mode, S_in, det, _) in pinned.items():
  r = [X[i]^(ALL1 if (p_in>>i)&1 else 0) for i in range(5)]
  nr = [((~r[i])&ALL1) if (S_in>>i)&1 else None for i in range(5)]
  gw = lambda i, w: r[i] if ((p_in>>i)&1)==w else nr[i]
  out, opol = [0]*5, [0]*5
  if mode == "chained_gen":
   h, k, k4, gate, nk, pah, fc = det
   for i in range(5):
    if i == h: continue
    pa, pb, pc = fc[i]
    t = (gw((i+1)%5,pb)&gw((i+2)%5,pc)) if pb==1 else (gw((i+1)%5,pb)|gw((i+2)%5,pc))
    out[i] = gw(i,pa)^t; opol[i] = pa^(0 if pb==1 else 1)
   th = (gw(k,nk)&out[k4]) if gate=="AND" else (gw(k,nk)|out[k4])
   out[h] = gw(h,pah)^th; opol[h] = pah^(0 if gate=="AND" else 1)
  else:
   for i in range(5):
    pa, pb, pc = det[i]
    t = (gw((i+1)%5,pb)&gw((i+2)%5,pc)) if pb==1 else (gw((i+1)%5,pb)|gw((i+2)%5,pc))
    out[i] = gw(i,pa)^t; opol[i] = pa^(0 if pb==1 else 1)
  for i in range(5):
   w = (p_tgt>>i)&1; v = ((~out[i])&ALL1) if opol[i]!=w else out[i]
   chk((v^(ALL1 if w else 0)) == CHI[i])
 r5_good = {}
 for m in range(32):
  if all(((m>>((xp+1)%5))&1)!=((m>>((xp+2)%5))&1) for xp in range(4)):
   r5_good[m] = ("direct", None); continue
  for h in range(4):
   k, k4 = (h+2)%5, (h+1)%5
   if k4 >= 4: continue
   if not all(((m>>((xp+1)%5))&1)!=((m>>((xp+2)%5))&1) for xp in range(4) if xp!=h): continue
   opk4 = ((m>>k4)&1)^(0 if ((m>>((k4+1)%5))&1)==1 else 1)
   if opk4 == 1 and ((m>>k)&1) == 0: r5_good[m] = ("chained", (k,h,k4)); break
 r5_opt = {}
 for p_in in range(32):
  best = None
  for m, (mode, info) in r5_good.items():
   S = p_in^m; c = S.bit_count()
   if best is None or c < best[0]: best = (c, S, mode, m, info)
  r5_opt[p_in] = best
 for p_in, (_, S, mode, m, info) in r5_opt.items():
  ew = [X[i]^(ALL1 if (m>>i)&1 else 0) for i in range(5)]
  out, opol = [0]*4, [0]*4
  for xp in range(4):
   if mode=="chained" and xp==info[1]: continue
   pb = (m>>((xp+1)%5))&1
   t = (ew[(xp+1)%5]&ew[(xp+2)%5]) if pb==1 else (ew[(xp+1)%5]|ew[(xp+2)%5])
   out[xp] = ew[xp]^t; opol[xp] = ((m>>xp)&1)^(0 if pb==1 else 1)
  if mode == "chained":
   k, h, k4 = info; out[h] = ew[h]^(ew[k]&out[k4]); opol[h] = (m>>h)&1
  for xp in range(4): chk((out[xp]^(ALL1 if opol[xp] else 0)) == CHI[xp])
 return pinned, r5_opt

class Circuit:
 def __init__(self, n=256):
  self.n = n; self.ops = []; self.counts = {"XOR":0,"AND":0,"OR":0,"NOT":0}
  self.nc = {}; self.cse = {}
 def const(self, b): return ("C", b&1)
 def wconst(self, v): return [("C", (v>>b)&1) for b in range(64)]
 def inv(self, w): return (w[0], w[1]^1)
 def emit_not(self, nid):
  if nid in self.nc: return self.nc[nid]
  id_ = self.n + len(self.ops); self.ops.append(("NOT", nid)); self.counts["NOT"] += 1
  self.nc[nid] = id_; self.nc[id_] = nid; return id_
 def emit_bin(self, kind, a, b):
  if a > b: a, b = b, a
  k = (kind, a, b)
  if k in self.cse: return self.cse[k]
  id_ = self.n + len(self.ops); self.ops.append((kind, a, b)); self.counts[kind] += 1
  self.cse[k] = id_; return id_
 def xor(self, w1, w2):
  if w1[0]=="C": return ("C", w1[1]^w2[1]) if w2[0]=="C" else (w2[0], w2[1]^w1[1])
  if w2[0]=="C": return (w1[0], w1[1]^w2[1])
  if w1[0]==w2[0]: return ("C", w1[1]^w2[1])
  if w1[0] in self.nc and self.nc[w1[0]]==w2[0]: return ("C", w1[1]^w2[1]^1)
  return (self.emit_bin("XOR", w1[0], w2[0]), w1[1]^w2[1])
 def wxor(self, a, b): return [self.xor(a[i], b[i]) for i in range(64)]
 def rol(self, w, r): r &= 63; return [w[(i-r)&63] for i in range(64)]
 def anbc(self, wb, wc):
  nb = self.inv(wb)
  if (nb[0]=="C" and nb[1]==0) or (wc[0]=="C" and wc[1]==0): return ("C", 0)
  if nb[0]=="C" and nb[1]==1: return wc
  if wc[0]=="C" and wc[1]==1: return nb
  if nb[0]==wc[0]: return nb if nb[1]==wc[1] else ("C", 0)
  if nb[1]==0 and wc[1]==0: return (self.emit_bin("AND", nb[0], wc[0]), 0)
  if nb[1]==1 and wc[1]==1: return (self.emit_bin("OR", nb[0], wc[0]), 1)
  if nb[1]==1: return (self.emit_bin("AND", self.emit_not(nb[0]), wc[0]), 0)
  return (self.emit_bin("AND", nb[0], self.emit_not(wc[0])), 0)
 def chi5_u(self, row):
  pi = sum((row[i][1]<<i) for i in range(5))
  for h in range(5):
   k, k4 = (h+2)%5, (h+1)%5
   if all(((pi>>((i+1)%5))&1)!=((pi>>((i+2)%5))&1) for i in range(5) if i!=h):
    out = [None]*5
    for i in range(5):
     if i != h: out[i] = self.xor(row[i], self.anbc(row[(i+1)%5], row[(i+2)%5]))
    if out[k4][1]==1 and row[k][1]==0:
     out[h] = self.xor(row[h], (self.emit_bin("AND", row[k][0], out[k4][0]), 0)); return out
    if out[k4][1]==0 and row[k][1]==1:
     out[h] = self.xor(row[h], (self.emit_bin("OR", row[k][0], out[k4][0]), 1)); return out
  return [self.xor(row[i], self.anbc(row[(i+1)%5], row[(i+2)%5])) for i in range(5)]

def derive_st0_and_delta(seed, c0_sign=0):
 m1_blk = seed.to_bytes(8, "little") + bytes(128)
 st_m1 = perm_lanes([seed]+[0]*24, 6); cap = st_m1[17:25]
 top16 = ((st_m1[16] >> 56) ^ 0x86) & 0xFF
 d0 = [(~cap[3])&MASK64, cap[4]&MASK64, cap[0]&MASK64, cap[1]&MASK64, cap[2]&MASK64]
 if (d0[0]^d0[1]^d0[2]^d0[3]^d0[4]).bit_count() & 1: d0[4] ^= 1
 ct = solve_c_from_d(d0)
 if c0_sign: ct = [x^MASK64 for x in ct]
 def mk(dl):
  st0 = [0]*25
  for i in range(8): st0[17+i] = cap[i]
  for x in range(5): st0[x+5] = d0[x]
  st0[5] = d0[0]^MASK64; st0[4] = d0[4]; st0[14] = d0[4]^MASK64; st0[15] = d0[0]
  st0[16] = (top16 << 56) | (d0[1] & ((1<<56)-1))
  for x in range(4): st0[x] ^= (st0[x]^st0[x+5]^st0[x+10]^st0[x+15]^st0[x+20]^ct[x])
  if dl: st0[0] ^= dl; st0[10] ^= dl
  st0[4] ^= (st0[4]^st0[9]^st0[14]^st0[19]^st0[24]^ct[4])
  return st0
 a1 = perm_lanes(mk(0), 1)
 c1 = [a1[x]^a1[x+5]^a1[x+10]^a1[x+15]^a1[x+20] for x in range(5)]
 d1 = [c1[(x-1)%5]^rol64(c1[(x+1)%5], 1) for x in range(5)]
 dl = pmul(pinv(1^(1<<3)^(1<<4)), (a1[21]^d1[1]^MASK64)&MASK64)
 return m1_blk, st_m1, mk(dl), dl

def embed_2block_msg(ul, m1_blk, st_m1, st0, uf):
 w0, v1, v2, v3 = [ul[k]^uf[k] for k in range(4)]
 t23 = rol64(w0,3)^rol64(v2,43)^rol64(v3,25); c12 = t23^rol64(v1,10)
 u0 = rol64(v1,1)^rol64(v2,62)^rol64(v3,28)^t23^rol64(c12,1)
 st = list(st0)
 st[0]^=u0; st[10]^=w0; st[15]^=(u0^w0); st[1]^=v1; st[11]^=v1; st[2]^=v2; st[12]^=v2; st[3]^=v3; st[13]^=v3
 m2 = [st[i]^st_m1[i] for i in range(17)]
 chk((m2[16] >> 56) == 0x86)
 return m1_blk + b"".join(x.to_bytes(8, "little") for x in m2)[:135]

def emit_step_program(plan, ptbl, r5_opt):
 m1_blk, st_m1, st0, dl = derive_st0_and_delta(plan["seed"], plan["c0_sign"])
 uf, d12f = plan["u_flips"], plan["d12_flips"]
 oni = int.from_bytes(bytes.fromhex(plan["out_not_bits_hex"]), "little")
 c2f, d2f, po2, po3, po4 = plan["c2f"], plan["d2f"], plan["po2"], plan["po3"], plan["po4"]
 r1_want = bytes.fromhex(plan["r1_want_hex"]); r1_len = bytes.fromhex(plan["r1_len_hex"]); r1_sb = bytes.fromhex(plan["r1_steps_hex"])
 c0 = [st0[x]^st0[x+5]^st0[x+10]^st0[x+15]^st0[x+20] for x in range(5)]
 d0 = [c0[(x-1)%5]^rol64(c0[(x+1)%5],1) for x in range(5)]
 b0 = [0]*25
 for y in range(5):
  for x in range(5): i = x+5*y; b0[y+5*((2*x+3*y)%5)] = rol64(st0[i]^d0[x], RHO[i])
 a1_0 = perm_lanes(st0, 1); c1_0 = [a1_0[x]^a1_0[x+5]^a1_0[x+10]^a1_0[x+15]^a1_0[x+20] for x in range(5)]
 c = Circuit(256)
 w0 = [(b,(uf[0]>>b)&1) for b in range(64)]; v1 = [(64+b,(uf[1]>>b)&1) for b in range(64)]
 v2 = [(128+b,(uf[2]>>b)&1) for b in range(64)]; v3 = [(192+b,(uf[3]>>b)&1) for b in range(64)]
 a101 = c.wxor(c.rol(v3,28), c.rol(w0,3)); a102 = c.wxor(c.rol(v1,1), c.rol(v3,25))
 s012 = c.wxor(a101, a102)
 t23 = c.wxor(c.wxor(c.rol(w0,3), c.rol(v3,25)), c.rol(v2,43))
 c12v = c.wxor(t23, c.rol(v1,10))
 a100 = c.wxor(c.wxor(s012, c.rol(v2,62)), c.rol(c12v,1))
 u0w = c.wxor(a100, c.rol(v2,43)); u0w0 = c.wxor(u0w, w0)
 a1l = [c.wconst(a1_0[i]) for i in range(25)]
 def sa1(xp, yp, vw): i = xp+5*yp; a1l[i] = c.wxor(vw, c.wconst(a1_0[i]))
 def mc(w, m): return [w[b] if ((m>>b)&1) else c.const(0) for b in range(64)]
 sa1(0,0,a100); sa1(0,1,a101); sa1(0,2,a102); sa1(0,4,c.rol(v2,62))
 sa1(1,0,mc(c.rol(v2,43),b0[3])); sa1(1,1,mc(c.rol(w0,3),b0[8]))
 sa1(1,2,mc(c.rol(v3,25),b0[13])); sa1(1,3,mc(c.rol(v1,10),b0[18]))
 sa1(2,0,c.rol(v2,43)); sa1(2,1,c.rol(w0,3)); sa1(2,2,c.rol(v3,25)); sa1(2,3,c.rol(v1,10))
 if b0[24]: sa1(2,4,mc(c.rol(u0w0,41),b0[24]))
 sa1(3,0,mc(u0w,(~b0[4])&MASK64)); sa1(3,1,mc(c.rol(v3,28),(~b0[9])&MASK64))
 sa1(3,2,mc(c.rol(v1,1),(~b0[14])&MASK64))
 sa1(3,4,c.wxor(c.rol(u0w0,41), mc(c.rol(v2,62),(~b0[24])&MASK64)))
 C1 = [None]*5; C1[2] = c.wxor(c12v, c.wconst(c1_0[2])); C1[0] = c.wxor(c.rol(c12v,1), c.wconst(c1_0[0]))
 for x in (1,3,4):
  col = a1l[x]
  for y in range(1,5): col = c.wxor(col, a1l[x+5*y])
  C1[x] = col
 D1 = [c.wxor(C1[(x-1)%5], c.rol(C1[(x+1)%5],1)) for x in range(5)]
 if d12f:
  d12 = list(D1[2])
  for z in range(64):
   if ((d12f>>z)&1) and d12[z][0]!="C": d12[z] = (c.emit_not(d12[z][0]), d12[z][1]^1)
  D1[2] = d12
 B1 = [None]*25
 for y in range(5):
  for x in range(5): i = x+5*y; B1[y+5*((2*x+3*y)%5)] = c.rol(c.wxor(a1l[i], D1[x]), RHO[i])
 seen, ril = {}, []
 for l in range(25):
  for z in range(64):
   w = B1[l][z]
   if w[0]!="C" and w[0] not in seen: seen[w[0]] = len(ril); ril.append(w[0])
 chk(len(ril) == plan["n_regs_b1"])
 for ri, rid in enumerate(ril):
  if (oni >> ri) & 1: c.emit_not(rid)
 # Exhaustively truth-table verify + emit all 320 Round-1 CHI4_BOTH micro-recipes (10,240 checks)
 ALL1 = (1 << 32) - 1
 XT = [sum((1<<v) for v in range(32) if (v>>i)&1) for i in range(5)]
 rc1 = RC6[1]; st2 = [[None]*64 for _ in range(25)]; r1_pos = 0
 for y in range(5):
  for z in range(64):
   rz = y*64 + z; wpo = r1_want[rz]; nst = r1_len[rz]; row = [B1[x+5*y][z] for x in range(5)]
   in_tt = [(ALL1 if row[x][1] else 0) if row[x][0]=="C" else XT[x] for x in range(5)]
   chi_tt = [in_tt[x]^(((~in_tt[(x+1)%5])&ALL1)&in_tt[(x+2)%5]) for x in range(5)]
   gi = lambda pos, wp: row[pos] if row[pos][1]==wp else (c.nc[row[pos][0]], wp)
   gt = lambda pos, wp: in_tt[pos] ^ (ALL1 if wp else 0)
   ym_w = {}; ym_t = {}
   for _ in range(nst):
    w = int.from_bytes(r1_sb[2*r1_pos:2*r1_pos+2], "little"); r1_pos += 1
    sk = w&7; a = (w>>3)&7; b1 = (w>>6)&7; b2 = (w>>9)&1; b3 = (w>>10)&7; b4 = (w>>13)&7
    if sk == 0:
     ym_w[(a, b1)] = ("C", b1); ym_t[(a, b1)] = 0
    elif sk == 1:
     ww = gi(b1, b2); op = b2 ^ b3
     ym_w[(a, op)] = (ww[0], op); ym_t[(a, op)] = gt(b1, b2)
    elif sk == 2:
     p2 = (b4>>1)&1; fl = b4&1; op = b2^p2^fl
     w1, w2 = gi(b1, b2), gi(b3, p2)
     ym_w[(a, op)] = (c.emit_bin("XOR", w1[0], w2[0]), op); ym_t[(a, op)] = gt(b1, b2) ^ gt(b3, p2)
    elif sk == 3:
     for pol in (0, 1):
      if (a, pol) in ym_w and ym_w[(a, pol)][0] != "C":
       ym_w[(a, pol^1)] = (c.emit_not(ym_w[(a, pol)][0]), pol^1); ym_t[(a, pol^1)] = (~ym_t[(a, pol)]) & ALL1; break
    elif sk == 4:
     wb, wc = gi((a+1)%5, b3), gi((a+2)%5, b4); g = "OR" if b1 else "AND"
     tr = c.emit_bin(g, wb[0], wc[0]); tb = (gt((a+1)%5, b3)|gt((a+2)%5, b4)) if b1 else (gt((a+1)%5, b3)&gt((a+2)%5, b4))
     op = b2 ^ (1 if b1 else 0)
     if row[a][0] == "C": ym_w[(a, op)] = (tr, op); ym_t[(a, op)] = tb
     else: wa = gi(a, b2); ym_w[(a, op)] = (c.emit_bin("XOR", wa[0], tr), op); ym_t[(a, op)] = gt(a, b2) ^ tb
    else:
     pc = (b4>>1)&1; dmid = b4&1; bi = (a+1)%5
     if dmid and (bi, b3) not in ym_w:
      ym_w[(bi, b3)] = (c.emit_not(ym_w[(bi, b3^1)][0]), b3); ym_t[(bi, b3)] = (~ym_t[(bi, b3^1)]) & ALL1
     wb, wc = ym_w[(bi, b3)], gi((a+2)%5, pc); g = "OR" if b1 else "AND"
     tr = c.emit_bin(g, wb[0], wc[0]); tb = (ym_t[(bi, b3)]|gt((a+2)%5, pc)) if b1 else (ym_t[(bi, b3)]&gt((a+2)%5, pc))
     op = b2 ^ (1 if b1 else 0)
     if row[a][0] == "C": ym_w[(a, op)] = (tr, op); ym_t[(a, op)] = tb
     else: wa = gi(a, b2); ym_w[(a, op)] = (c.emit_bin("XOR", wa[0], tr), op); ym_t[(a, op)] = gt(a, b2) ^ tb
   rc1b = ((rc1>>z)&1) if y==0 else 0
   for x in range(5):
    wp = (wpo>>x)&1
    if (x, wp) in ym_w: wo, vt = ym_w[(x, wp)], ym_t[(x, wp)]
    else: wo, vt = (c.emit_not(ym_w[(x, wp^1)][0]), wp), ((~ym_t[(x, wp^1)]) & ALL1)
    chk((vt ^ (ALL1 if wp else 0)) == chi_tt[x])
    if x == 0 and rc1b: wo = c.inv(wo)
    st2[x+5*y][z] = wo
 def epr(row, ptgt):
  pi = sum((row[i][1]<<i) for i in range(5))
  _, mode, Sin, det, _ = ptbl[(pi, ptgt)]
  for i in range(5):
   if (Sin>>i)&1: c.emit_not(row[i][0])
  gw = lambda i, wp: row[i] if row[i][1]==wp else (c.nc[row[i][0]], wp)
  out = [None]*5
  if mode == "chained_gen":
   h, k, k4, gate, nk, pah, fc = det
   for i in range(5):
    if i == h: continue
    pa, pb, pc = fc[i]; wa, wb, wc = gw(i,pa), gw((i+1)%5,pb), gw((i+2)%5,pc)
    t = (c.emit_bin("AND", wb[0], wc[0]), 0) if pb==1 else (c.emit_bin("OR", wb[0], wc[0]), 1)
    out[i] = c.xor(wa, t)
   wk, wh = gw(k, nk), gw(h, pah)
   th = (c.emit_bin("AND", wk[0], out[k4][0]), 0) if gate=="AND" else (c.emit_bin("OR", wk[0], out[k4][0]), 1)
   out[h] = c.xor(wh, th)
  else:
   for i in range(5):
    pa, pb, pc = det[i]; wa, wb, wc = gw(i,pa), gw((i+1)%5,pb), gw((i+2)%5,pc)
    t = (c.emit_bin("AND", wb[0], wc[0]), 0) if pb==1 else (c.emit_bin("OR", wb[0], wc[0]), 1)
    out[i] = c.xor(wa, t)
  for i in range(5):
   w = (ptgt>>i)&1
   if out[i][0]!="C" and out[i][1]!=w: out[i] = (c.emit_not(out[i][0]), w)
  return out
 def erod(sa, r, cf, df, rt, prm=0, pot=None):
  Cl, Dl = [[None]*64 for _ in range(5)], [[None]*64 for _ in range(5)]
  for z in range(64):
   for x in range(5):
    w = sa[x][z]
    for y in range(1,5): w = c.xor(w, sa[x+5*y][z])
    if cf and ((cf[x]>>z)&1) and w[0]!="C": w = (c.emit_not(w[0]), w[1]^1)
    Cl[x][z] = w
   if z >= 1:
    for x in range(5):
     w = c.xor(Cl[(x-1)%5][z], Cl[(x+1)%5][z-1])
     if df and ((df[x]>>z)&1) and w[0]!="C": w = (c.emit_not(w[0]), w[1]^1)
     Dl[x][z] = w
  for x in range(5):
   w = c.xor(Cl[(x-1)%5][0], Cl[(x+1)%5][63])
   if df and (df[x]&1) and w[0]!="C": w = (c.emit_not(w[0]), w[1]^1)
   Dl[x][0] = w
  sn = [[None]*64 for _ in range(25)]
  for z in range(64):
   for y in range(5):
    row = []
    for xp in range(5):
     xs, _, idxs, rho = INV_PI[(xp, y)]; zs = (z-rho)&63
     row.append(c.xor(sa[idxs][zs], Dl[xs][zs]))
    if rt is not None: res = epr(row, rt[y][z])
    elif y==0 and ((prm>>z)&1): res = epr(row, pot[0]^1)
    else: res = c.chi5_u(row)
    for xp in range(5): sn[xp+5*y][z] = res[xp]
  rc = RC6[r]
  sn[0] = [c.inv(sn[0][z]) if ((rc>>z)&1) else sn[0][z] for z in range(64)]
  return sn
 rc2 = RC6[2]
 rt2 = [[po2[y]^(1 if (y==0 and ((rc2>>z)&1)) else 0) for z in range(64)] for y in range(5)]
 st3 = erod(st2, 2, c2f, d2f, rt2)
 st4 = erod(st3, 3, None, None, None, RC6[3], po3)
 st5 = erod(st4, 4, None, None, None, RC6[4], po4)
 ap = [sum(((1 if st5[i][z][1] else 0)<<z) for z in range(64)) for i in range(25)]
 cp = [ap[x]^ap[x+5]^ap[x+10]^ap[x+15]^ap[x+20] for x in range(5)]
 dp = [cp[(x-1)%5]^rol64(cp[(x+1)%5],1) for x in range(5)]
 def er5(cf, df):
  ed = [dp[x]^df[x]^cf[(x-1)%5]^rol64(cf[(x+1)%5],1) for x in range(5)]
  b0p = [rol64(ap[x+5*x]^ed[x], RHO[x+5*x]) for x in range(5)]
  cost = sum(v.bit_count() for v in cf) + sum(v.bit_count() for v in df)
  for z in range(64):
   m = (((b0p[0]>>z)&1)|(((b0p[1]>>z)&1)<<1)|(((b0p[2]>>z)&1)<<2)|(((b0p[3]>>z)&1)<<3)|(((b0p[4]>>z)&1)<<4))
   cost += r5_opt[m][0]
  return cost
 bcf, bdf = [0]*5, [0]*5; bc = er5(bcf, bdf)
 for cm in range(32):
  cf = [MASK64 if ((cm>>x)&1) else 0 for x in range(5)]
  for dm in range(32):
   if (cm.bit_count()+dm.bit_count())*64 >= bc: continue
   df = [MASK64 if ((dm>>x)&1) else 0 for x in range(5)]
   sc = er5(cf, df)
   if sc < bc: bc, bcf, bdf = sc, list(cf), list(df)
 C5, D5 = [[None]*64 for _ in range(5)], [[None]*64 for _ in range(5)]
 for z in range(64):
  for x in range(5):
   w = st5[x][z]
   for y in range(1,5): w = c.xor(w, st5[x+5*y][z])
   if ((bcf[x]>>z)&1) and w[0]!="C": w = (c.emit_not(w[0]), w[1]^1)
   C5[x][z] = w
 for z in range(64):
  zm = (z-1)&63
  for x in range(5):
   w = c.xor(C5[(x-1)%5][z], C5[(x+1)%5][zm])
   if ((bdf[x]>>z)&1) and w[0]!="C": w = (c.emit_not(w[0]), w[1]^1)
   D5[x][z] = w
 ol = [[None]*64 for _ in range(4)]
 for z in range(64):
  row = [c.xor(st5[xp+5*xp][(z-RHO[xp+5*xp])&63], D5[xp][(z-RHO[xp+5*xp])&63]) for xp in range(5)]
  pi = sum((row[xp][1]<<xp) for xp in range(5))
  _, S, mode, m, info = r5_opt[pi]
  for xp in range(5):
   if ((S>>xp)&1) and row[xp][0]!="C": c.emit_not(row[xp][0])
  ew = [row[i] if row[i][1]==((m>>i)&1) else (c.nc[row[i][0]], (m>>i)&1) for i in range(5)]
  for xp in range(4):
   if mode=="chained" and xp==info[1]: continue
   ol[xp][z] = c.xor(ew[xp], c.anbc(ew[(xp+1)%5], ew[(xp+2)%5]))
  if mode == "chained":
   k, h, k4 = info; th = (c.emit_bin("AND", ew[k][0], ol[k4][z][0]), 0)
   ol[h][z] = (c.emit_bin("XOR", ew[h][0], th[0]), 1)
 rc5 = RC6[5]; ol[0] = [c.inv(ol[0][z]) if ((rc5>>z)&1) else ol[0][z] for z in range(64)]
 ow = [ol[l][b] for l in range(4) for b in range(64)]
 n_ops = len(c.ops); nn = 256 + n_ops; out_map = {w[0]: j for j, w in enumerate(ow)}
 chk(len(out_map) == 256)
 min_out = min(nid - 256 for nid in out_map)
 lu = [-1]*nn
 for idx, op in enumerate(c.ops):
  lu[op[1]] = idx
  if op[0] != "NOT": lu[op[2]] = idx
 for w in ow: lu[w[0]] = n_ops
 ro = [-1]*nn
 for i in range(256): ro[i] = i
 fl, fh, nf = [], [], 256
 pf = lambda r: heapq.heappush(fl if r < 256 else fh, r)
 def gf(al):
  nonlocal nf
  if al and fl: return heapq.heappop(fl)
  if fh: return heapq.heappop(fh)
  r = nf; nf += 1; return r
 reg_ops = []
 for idx, op in enumerate(c.ops):
  dst = 256 + idx; is_out = dst in out_map; al = (not is_out) and (lu[dst] < min_out); kind = op[0]
  if kind == "NOT":
   a = op[1]; ra = ro[a]; da = (lu[a] == idx)
   if is_out:
    rd = out_map[dst]
    if da: pf(ra)
   elif da and (al or ra >= 256): rd = ra
   else:
    rd = gf(al)
    if da: pf(ra)
   reg_ops.append(("NOT", rd, ra))
  else:
   a, b = op[1], op[2]; ra, rb = ro[a], ro[b]; da, db = (lu[a]==idx), (lu[b]==idx)
   if is_out:
    rd = out_map[dst]
    if da: pf(ra)
    if db and rb != ra: pf(rb)
    reg_ops.append((kind, rd, rb, ra) if (rd == rb and rd != ra) else (kind, rd, ra, rb))
   elif da and (al or ra >= 256):
    rd = ra; reg_ops.append((kind, rd, ra, rb))
    if db and rb != ra: pf(rb)
   elif db and (al or rb >= 256):
    rd = rb; reg_ops.append((kind, rd, rb, ra))
    if da and ra != rb: pf(ra)
   else:
    rd = gf(al)
    if da: pf(ra)
    if db and rb != ra: pf(rb)
    reg_ops.append((kind, rd, ra, rb))
  ro[dst] = rd
 pd = [0]*4
 for j, (_, pol) in enumerate(ow):
  if pol: pd[j>>6] |= (1<<(j&63))
 return {"m1_blk":m1_blk,"st_m1":st_m1,"st0":st0,"u_flips":uf,"pd_lanes":pd,"ops_count":n_ops,"counts":dict(c.counts),"peak_regs":nf,"reg_ops":reg_ops}

OP2C = {"XOR":0,"AND":1,"OR":2,"NOT":3}; C2OP = ("XOR","AND","OR","NOT")
def encode_hcode_11(rops):
 buf = nb = 0; out = bytearray()
 for r in rops:
  k = r[0]; c = OP2C[k]
  if k == "NOT":
   rd, ra = r[1], r[2]
   if not (0<=rd<2048 and 0<=ra<2048): raise ValueError("11-bit overflow")
   rec, w = (c|4|(rd<<3), 14) if rd==ra else (c|(rd<<3)|(ra<<14), 25)
  else:
   rd, ra, rb = r[1], r[2], r[3]
   if not (0<=rd<2048 and 0<=ra<2048 and 0<=rb<2048): raise ValueError("11-bit overflow")
   if rd==rb and rd!=ra: ra, rb = rb, ra
   rec, w = (c|4|(rd<<3)|(rb<<14), 25) if rd==ra else (c|(rd<<3)|(ra<<14)|(rb<<25), 36)
  buf |= (rec << nb); nb += w
  while nb >= 8: out.append(buf & 0xFF); buf >>= 8; nb -= 8
 if nb: out.append(buf & 0xFF)
 return bytes(out)

def decode_hcode_11(blob, n_ops):
 val = int.from_bytes(blob, "little"); pos = 0; out = []
 for _ in range(n_ops):
  h = (val >> pos) & 7; pos += 3; k = C2OP[h&3]; ip = (h>>2)&1
  rd = (val >> pos) & 2047; pos += 11
  if k == "NOT":
   ra = rd if ip else ((val >> pos) & 2047)
   if not ip: pos += 11
   out.append(("NOT", rd, ra))
  else:
   if ip: ra = rd; rb = (val >> pos) & 2047; pos += 11
   else: ra = (val >> pos) & 2047; pos += 11; rb = (val >> pos) & 2047; pos += 11
   out.append((k, rd, ra, rb))
 return out

def emit_pref(dr=1929):
 return [("OR", dr, 240, 241)] + [("OR", dr, dr, p) for p in range(242, 256)]

def run_bitsliced(rops, regs):
 for r in rops:
  k = r[0]
  if k=="XOR": regs[r[1]] = regs[r[2]] ^ regs[r[3]]
  elif k=="AND": regs[r[1]] = regs[r[2]] & regs[r[3]]
  elif k=="OR": regs[r[1]] = regs[r[2]] | regs[r[3]]
  else: regs[r[1]] = (~regs[r[2]]) & MASK256

OPCODES = ["HALT","MOV","ADD","SUB","AND","OR","XOR","NOT","SHL","SHR","EQ","NE","ULT","LOAD","STORE","BEQ","BNE","BLT","JMP","CALL_LINK","RET_LINK","RAND","RUN_STEP","RUN_PREF","PERM","LDI","ADDI","SUBI","SHLI","SHRI","ANDI","NOP"]
OP_ID = {n:i for i,n in enumerate(OPCODES)}
DECL_REGS = 1940
R_ZERO,R_REM,R_HITS1,R_PREF,R_NEXT,R_RHO,R_LINK,R_LINK2,R_A0,R_T0,R_T1,R_T2,R_T3,R_T4 = 1925,1926,1927,1929,1930,1931,1932,1933,1934,1935,1936,1937,1938,1939
H_R0,H_R1,H_R2,H_R3,H_R4,H_R5,H_R6,H_R7,H_R8,H_R9,H_R10,H_R11,H_R12,H_R13,H_R14,H_R15,H_R16,H_R17,H_R18,H_R19 = range(256, 276)
H_W0,H_W1,H_W2 = 276, 277, 278
ADDR_ST0,ADDR_STM1,ADDR_UFLIPS,ADDR_PD,ADDR_KBUF,ADDR_WALKS,ADDR_SCR,ADDR_TBL = 0,7,14,15,16,23,279,535

class N8Asm:
 def __init__(self): self.insns=[]; self.labels={}; self.lits=[]; self.lmap={}
 def lit(self, v):
  v &= MASK256
  if v not in self.lmap: self.lmap[v]=len(self.lits); self.lits.append(v)
  return self.lmap[v]
 def label(self, n): chk(n not in self.labels); self.labels[n] = len(self.insns)
 def emit(self, op, rd=0, ra=0, rb=0, imm=0, il=0): self.insns.append((op,rd,ra,rb,imm,il))
 def ldi(self, rd, v):
  v &= MASK256
  if v < (1<<25): self.emit("LDI", rd, 0, 0, v, 0)
  else: self.emit("LDI", rd, 0, 0, self.lit(v), 1)
 def assemble(self):
  res = []; out = bytearray()
  for op, rd, ra, rb, imm, il in self.insns:
   iv = self.labels[imm] if isinstance(imm, str) else int(imm)
   if not (0<=rd<2048 and 0<=ra<2048 and 0<=rb<2048 and 0<=iv<(1<<25)): raise ValueError("native8 overflow")
   w = OP_ID[op]|(il<<5)|(rd<<6)|(ra<<17)|(rb<<28)|(iv<<39)
   out.extend(w.to_bytes(8, "little")); res.append((op,rd,ra,rb,iv,il))
  for lv in self.lits: out.extend(lv.to_bytes(32, "little"))
  return bytes(out), res, list(self.lits)

def decode_native8(blob, ni, nl):
 chk(len(blob) == 8*ni + 32*nl)
 insns = []
 for i in range(ni):
  w = int.from_bytes(blob[8*i:8*i+8], "little")
  insns.append((OPCODES[w&31],(w>>6)&2047,(w>>17)&2047,(w>>28)&2047,(w>>39)&((1<<25)-1),(w>>5)&1))
 lits = [int.from_bytes(blob[8*ni+32*i:8*ni+32*(i+1)], "little") for i in range(nl)]
 return insns, lits

def build_controller(*, S, U, Tb, LRC, G, H1_ABORT):
 chk(S % 3 == 0 and U == (S // 3) * 16)
 a = N8Asm(); M47, M48, M128 = (1<<47)-1, (1<<48)-1, (1<<128)-1
 a.label("start")
 a.ldi(R_ZERO,0); a.ldi(R_REM,Tb); a.ldi(R_HITS1,0); a.ldi(R_NEXT,256); a.emit("RAND",R_RHO)
 a.ldi(H_R0,ADDR_TBL); a.ldi(H_R1,ADDR_TBL+S)
 a.label("zero_tbl_loop"); a.emit("BEQ",0,H_R0,H_R1,"zero_tbl_done"); a.emit("STORE",R_ZERO,H_R0,0,0); a.emit("ADDI",H_R0,H_R0,0,1); a.emit("JMP",0,0,0,"zero_tbl_loop"); a.label("zero_tbl_done")
 a.ldi(H_R0,0); a.ldi(H_R1,256)
 a.label("zero_scr_loop"); a.emit("BEQ",0,H_R0,H_R1,"zero_scr_done"); a.emit("STORE",R_ZERO,H_R0,0,ADDR_SCR); a.emit("ADDI",H_R0,H_R0,0,1); a.emit("JMP",0,0,0,"zero_scr_loop"); a.label("zero_scr_done")
 a.ldi(H_R0,0); a.ldi(H_R1,256)
 a.label("init_walks_loop"); a.emit("BEQ",0,H_R0,H_R1,"init_walks_done")
 a.emit("SHLI",H_R2,H_R0,0,128); a.emit("STORE",H_R2,H_R0,0,ADDR_WALKS); a.emit("ADD",H_R3,R_RHO,H_R0)
 a.ldi(H_R4,1); a.emit("SHL",H_R4,H_R4,H_R0); a.ldi(H_R5,0)
 a.label("init_scat_loop"); a.emit("BEQ",0,H_R5,H_R1,"init_scat_done"); a.emit("ANDI",H_R6,H_R3,0,1); a.emit("BEQ",0,H_R6,R_ZERO,"init_scat_skip")
 a.emit("LOAD",H_R7,H_R5,0,ADDR_SCR); a.emit("OR",H_R7,H_R7,H_R4); a.emit("STORE",H_R7,H_R5,0,ADDR_SCR)
 a.label("init_scat_skip"); a.emit("SHRI",H_R3,H_R3,0,1); a.emit("ADDI",H_R5,H_R5,0,1); a.emit("JMP",0,0,0,"init_scat_loop")
 a.label("init_scat_done"); a.emit("ADDI",H_R0,H_R0,0,1); a.emit("JMP",0,0,0,"init_walks_loop")
 a.label("init_walks_done"); a.emit("CALL_LINK",R_LINK,0,0,"load_planes")
 a.label("main_loop"); a.emit("RUN_STEP"); a.emit("RUN_PREF"); a.emit("NOT",R_T0,R_PREF); a.emit("BNE",0,R_T0,R_ZERO,"hit_handler")
 a.label("main_next"); a.emit("SUBI",R_REM,R_REM,0,1); a.emit("BNE",0,R_REM,R_ZERO,"main_loop")
 a.label("halt_limit"); a.ldi(R_A0,0); a.emit("HALT")
 a.label("hit_handler"); a.emit("ADDI",R_HITS1,R_HITS1,0,1); a.ldi(R_T1,H1_ABORT); a.emit("BEQ",0,R_HITS1,R_T1,"halt_hit1_abort")
 a.emit("OR",R_T0,R_PREF,146)
 for p in range(147, 240): a.emit("OR",R_T0,R_T0,p)
 a.emit("AND",R_T2,140,141); a.emit("OR",R_T2,R_T2,142); a.emit("OR",R_T2,R_T2,143); a.emit("OR",R_T2,R_T2,144); a.emit("AND",R_T2,R_T2,145); a.emit("OR",R_T0,R_T0,R_T2)
 a.emit("NOT",R_T1,R_T0); a.emit("BEQ",0,R_T1,R_ZERO,"main_next")
 a.label("dp_handler"); a.emit("CALL_LINK",R_LINK,0,0,"store_planes"); a.ldi(H_R0,0); a.ldi(H_R1,256)
 a.label("lane_scan_loop"); a.emit("BEQ",0,H_R0,H_R1,"lane_scan_done"); a.emit("SHR",H_R2,R_T1,H_R0); a.emit("ANDI",H_R2,H_R2,0,1); a.emit("BEQ",0,H_R2,R_ZERO,"lane_scan_next")
 a.ldi(H_R3,0); a.ldi(H_R4,0)
 a.label("gather_loop"); a.emit("BEQ",0,H_R4,H_R1,"gather_done"); a.emit("LOAD",H_R5,H_R4,0,ADDR_SCR); a.emit("SHR",H_R5,H_R5,H_R0); a.emit("ANDI",H_R5,H_R5,0,1); a.emit("SHL",H_R5,H_R5,H_R4); a.emit("OR",H_R3,H_R3,H_R5); a.emit("ADDI",H_R4,H_R4,0,1); a.emit("JMP",0,0,0,"gather_loop")
 a.label("gather_done"); a.ldi(H_R5,M47); a.emit("AND",H_R7,H_R3,H_R5); a.ldi(H_R6,1<<47); a.emit("OR",H_R8,H_R7,H_R6)
 a.ldi(H_R9,0); a.ldi(H_R10,S); a.ldi(H_R11,M48); a.ldi(H_R19,0)
 a.label("probe_grp_loop"); a.emit("BEQ",0,H_R9,H_R10,"probe_no_match")
 a.emit("LOAD",H_W0,H_R9,0,ADDR_TBL+0); a.emit("LOAD",H_W1,H_R9,0,ADDR_TBL+1); a.emit("LOAD",H_W2,H_R9,0,ADDR_TBL+2)
 a.emit("OR",H_R12,H_W0,H_W1); a.emit("OR",H_R12,H_R12,H_W2); a.emit("BEQ",0,H_R12,R_ZERO,"probe_grp_next")
 for sl in range(5):
  a.emit("AND",H_R13,H_W0,H_R11); a.emit("BEQ",0,H_R13,H_R8,f"probe_match_s{sl}"); a.emit("SHRI",H_W0,H_W0,0,48)
 a.emit("SHLI",H_R13,H_W1,0,16); a.emit("OR",H_R13,H_W0,H_R13); a.emit("AND",H_R13,H_R13,H_R11); a.emit("BEQ",0,H_R13,H_R8,"probe_match_s5"); a.emit("SHRI",H_W1,H_W1,0,32)
 for sl in range(6, 10):
  a.emit("AND",H_R13,H_W1,H_R11); a.emit("BEQ",0,H_R13,H_R8,f"probe_match_s{sl}"); a.emit("SHRI",H_W1,H_W1,0,48)
 a.emit("SHLI",H_R13,H_W2,0,32); a.emit("OR",H_R13,H_W1,H_R13); a.emit("AND",H_R13,H_R13,H_R11); a.emit("BEQ",0,H_R13,H_R8,"probe_match_s10"); a.emit("SHRI",H_W2,H_W2,0,16)
 for sl in range(11, 16):
  a.emit("AND",H_R13,H_W2,H_R11); a.emit("BEQ",0,H_R13,H_R8,f"probe_match_s{sl}")
  if sl < 15: a.emit("SHRI",H_W2,H_W2,0,48)
 a.label("probe_grp_next"); a.emit("ADDI",H_R9,H_R9,0,3); a.emit("ADDI",H_R19,H_R19,0,16); a.emit("JMP",0,0,0,"probe_grp_loop")
 for sl in range(16):
  a.label(f"probe_match_s{sl}")
  if sl == 0: a.emit("MOV",H_R14,H_R19)
  else: a.emit("ADDI",H_R14,H_R19,0,sl)
  a.emit("JMP",0,0,0,"replay_start")
 a.label("probe_no_match"); a.emit("LOAD",H_R9,H_R0,0,ADDR_WALKS); a.emit("SHRI",H_R9,H_R9,0,128)
 a.emit("SHRI",H_R10,H_R9,0,4); a.emit("ADD",H_R12,H_R10,H_R10); a.emit("ADD",H_R10,H_R12,H_R10)
 a.emit("ANDI",H_R11,H_R9,0,15); a.emit("SHLI",H_R12,H_R11,0,5); a.emit("SHLI",H_R13,H_R11,0,4); a.emit("ADD",H_R12,H_R12,H_R13)
 a.ldi(H_R13,5); a.emit("ULT",H_R14,H_R11,H_R13); a.emit("BNE",0,H_R14,R_ZERO,"ins_w0"); a.emit("BEQ",0,H_R11,H_R13,"ins_s5")
 a.ldi(H_R13,10); a.emit("ULT",H_R14,H_R11,H_R13); a.emit("BNE",0,H_R14,R_ZERO,"ins_w1"); a.emit("BEQ",0,H_R11,H_R13,"ins_s10")
 a.emit("SUBI",H_R12,H_R12,0,512); a.emit("SHL",H_R13,H_R8,H_R12); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+2); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+2); a.emit("JMP",0,0,0,"ins_done")
 a.label("ins_w0"); a.emit("SHL",H_R13,H_R8,H_R12); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+0); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+0); a.emit("JMP",0,0,0,"ins_done")
 a.label("ins_s5"); a.emit("SHLI",H_R13,H_R8,0,240); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+0); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+0)
 a.emit("SHRI",H_R13,H_R8,0,16); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+1); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+1); a.emit("JMP",0,0,0,"ins_done")
 a.label("ins_w1"); a.emit("SUBI",H_R12,H_R12,0,256); a.emit("SHL",H_R13,H_R8,H_R12); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+1); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+1); a.emit("JMP",0,0,0,"ins_done")
 a.label("ins_s10"); a.emit("SHLI",H_R13,H_R8,0,224); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+1); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+1)
 a.emit("SHRI",H_R13,H_R8,0,32); a.emit("LOAD",H_R14,H_R10,0,ADDR_TBL+2); a.emit("OR",H_R14,H_R14,H_R13); a.emit("STORE",H_R14,H_R10,0,ADDR_TBL+2)
 a.label("ins_done"); a.ldi(H_R10,U); a.emit("BEQ",0,R_NEXT,H_R10,"halt_table_full")
 a.ldi(H_R10,Tb+1); a.emit("SUB",H_R10,H_R10,R_REM); a.emit("SHLI",H_R11,R_NEXT,0,128); a.emit("OR",H_R11,H_R11,H_R10); a.emit("STORE",H_R11,H_R0,0,ADDR_WALKS)
 a.emit("ADD",H_R12,R_RHO,R_NEXT); a.emit("ADDI",R_NEXT,R_NEXT,0,1); a.ldi(H_R13,1); a.emit("SHL",H_R13,H_R13,H_R0); a.emit("NOT",H_R14,H_R13); a.ldi(H_R4,0)
 a.label("scat_loop"); a.emit("BEQ",0,H_R4,H_R1,"scat_done"); a.emit("LOAD",H_R5,H_R4,0,ADDR_SCR); a.emit("AND",H_R5,H_R5,H_R14); a.emit("ANDI",H_R6,H_R12,0,1); a.emit("BEQ",0,H_R6,R_ZERO,"scat_zero"); a.emit("OR",H_R5,H_R5,H_R13)
 a.label("scat_zero"); a.emit("STORE",H_R5,H_R4,0,ADDR_SCR); a.emit("SHRI",H_R12,H_R12,0,1); a.emit("ADDI",H_R4,H_R4,0,1); a.emit("JMP",0,0,0,"scat_loop")
 a.label("scat_done"); a.label("lane_scan_next"); a.emit("ADDI",H_R0,H_R0,0,1); a.emit("JMP",0,0,0,"lane_scan_loop")
 a.label("lane_scan_done"); a.emit("CALL_LINK",R_LINK,0,0,"load_planes"); a.emit("JMP",0,0,0,"main_next")
 a.label("replay_start"); a.emit("LOAD",H_R1,H_R0,0,ADDR_WALKS); a.emit("SHRI",H_R15,H_R1,0,128); a.ldi(H_R2,M128); a.emit("AND",H_R16,H_R1,H_R2)
 a.ldi(H_R2,Tb+1); a.emit("SUB",H_R2,H_R2,R_REM); a.emit("SUB",H_R16,H_R2,H_R16); a.ldi(H_R2,LRC); a.emit("ULT",H_R4,H_R2,H_R16); a.emit("BNE",0,H_R4,R_ZERO,"halt_replay_refuse")
 a.emit("BEQ",0,H_R14,H_R15,"halt_replay_refuse"); a.emit("ADD",H_R5,R_RHO,H_R14); a.ldi(H_R6,0); a.ldi(H_R7,0); a.ldi(H_R8,0); a.ldi(H_R9,G); a.ldi(H_R10,LRC)
 a.label("rep_a_loop"); a.emit("BNE",0,H_R7,R_ZERO,"rep_a_nock"); a.emit("STORE",H_R5,H_R8,0,ADDR_TBL); a.emit("ADDI",H_R8,H_R8,0,1); a.emit("MOV",H_R7,H_R9)
 a.label("rep_a_nock"); a.emit("BEQ",0,H_R6,H_R10,"halt_replay_refuse"); a.emit("MOV",R_A0,H_R5); a.emit("CALL_LINK",R_LINK2,0,0,"evalF"); a.emit("MOV",H_R5,R_A0)
 a.emit("ADDI",H_R6,H_R6,0,1); a.emit("SUBI",H_R7,H_R7,0,1); a.emit("BNE",0,H_R5,H_R3,"rep_a_loop")
 a.emit("ADD",H_R17,R_RHO,H_R15); a.emit("ULT",H_R4,H_R6,H_R16); a.emit("BNE",0,H_R4,R_ZERO,"rep_b_longer")
 a.emit("SUB",H_R11,H_R6,H_R16); a.ldi(H_R12,0)
 a.label("rep_ck_div"); a.emit("ULT",H_R4,H_R11,H_R9); a.emit("BNE",0,H_R4,R_ZERO,"rep_ck_found"); a.emit("SUB",H_R11,H_R11,H_R9); a.emit("ADDI",H_R12,H_R12,0,1); a.emit("JMP",0,0,0,"rep_ck_div")
 a.label("rep_ck_found"); a.emit("LOAD",H_R5,H_R12,0,ADDR_TBL)
 a.label("rep_a_rem_loop"); a.emit("BEQ",0,H_R11,R_ZERO,"rep_aligned"); a.emit("MOV",R_A0,H_R5); a.emit("CALL_LINK",R_LINK2,0,0,"evalF"); a.emit("MOV",H_R5,R_A0); a.emit("SUBI",H_R11,H_R11,0,1); a.emit("JMP",0,0,0,"rep_a_rem_loop")
 a.label("rep_b_longer"); a.emit("ADD",H_R5,R_RHO,H_R14); a.emit("SUB",H_R11,H_R16,H_R6)
 a.label("rep_b_adv_loop"); a.emit("BEQ",0,H_R11,R_ZERO,"rep_aligned"); a.emit("MOV",R_A0,H_R17); a.emit("CALL_LINK",R_LINK2,0,0,"evalF"); a.emit("MOV",H_R17,R_A0); a.emit("SUBI",H_R11,H_R11,0,1); a.emit("JMP",0,0,0,"rep_b_adv_loop")
 a.label("rep_aligned"); a.emit("BEQ",0,H_R5,H_R17,"halt_replay_refuse"); a.emit("MOV",H_R18,H_R6); a.emit("ULT",H_R4,H_R6,H_R16); a.emit("BNE",0,H_R4,R_ZERO,"rep_apos_zero"); a.emit("SUB",H_R18,H_R6,H_R16); a.emit("JMP",0,0,0,"rep_seg_init")
 a.label("rep_apos_zero"); a.ldi(H_R18,0)
 a.label("rep_seg_init"); a.emit("MOV",H_R12,H_R5); a.emit("MOV",H_R13,H_R17); a.ldi(H_R11,0); a.ldi(H_R14,0)
 a.label("rep_nextck_loop"); a.emit("ADD",H_R14,H_R14,H_R9); a.emit("ADDI",H_R11,H_R11,0,1); a.emit("ULT",H_R4,H_R18,H_R14); a.emit("BEQ",0,H_R4,R_ZERO,"rep_nextck_loop")
 a.label("rep_seg_scan"); a.emit("ULT",H_R4,H_R6,H_R14); a.emit("BNE",0,H_R4,R_ZERO,"rep_seg_last"); a.emit("SUB",H_R7,H_R14,H_R18)
 a.label("rep_b_block_loop"); a.emit("BEQ",0,H_R7,R_ZERO,"rep_b_block_done"); a.emit("MOV",R_A0,H_R17); a.emit("CALL_LINK",R_LINK2,0,0,"evalF"); a.emit("MOV",H_R17,R_A0); a.emit("SUBI",H_R7,H_R7,0,1); a.emit("JMP",0,0,0,"rep_b_block_loop")
 a.label("rep_b_block_done"); a.emit("LOAD",H_R5,H_R11,0,ADDR_TBL); a.emit("BEQ",0,H_R5,H_R17,"rep_lockstep"); a.emit("MOV",H_R12,H_R5); a.emit("MOV",H_R13,H_R17); a.emit("MOV",H_R18,H_R14); a.emit("ADD",H_R14,H_R14,H_R9); a.emit("ADDI",H_R11,H_R11,0,1); a.emit("JMP",0,0,0,"rep_seg_scan")
 a.label("rep_seg_last"); a.label("rep_lockstep"); a.ldi(H_R7,0)
 a.label("rep_ls_loop"); a.emit("MOV",R_A0,H_R12); a.emit("CALL_LINK",R_LINK2,0,0,"evalF"); a.emit("MOV",H_R14,R_A0); a.emit("MOV",R_A0,H_R13); a.emit("CALL_LINK",R_LINK2,0,0,"evalF"); a.emit("MOV",H_R15,R_A0)
 a.emit("BEQ",0,H_R14,H_R15,"rep_found"); a.emit("MOV",H_R12,H_R14); a.emit("MOV",H_R13,H_R15); a.emit("ADDI",H_R7,H_R7,0,1); a.emit("ULT",H_R4,H_R7,H_R9); a.emit("BNE",0,H_R4,R_ZERO,"rep_ls_loop"); a.emit("JMP",0,0,0,"halt_replay_refuse")
 a.label("rep_found"); a.emit("BEQ",0,H_R12,H_R13,"halt_replay_refuse"); a.emit("STORE",H_R12,R_ZERO,0,ADDR_SCR); a.emit("STORE",H_R13,R_ZERO,0,ADDR_SCR+1)
 a.emit("MOV",R_A0,H_R12); a.emit("CALL_LINK",R_LINK2,0,0,"embed_state")
 for wi in range(5): a.emit("LOAD",H_R4,R_ZERO,0,ADDR_KBUF+wi); a.emit("LOAD",H_R5,R_ZERO,0,ADDR_STM1+wi); a.emit("XOR",H_R4,H_R4,H_R5); a.emit("STORE",H_R4,R_ZERO,0,ADDR_SCR+2+wi)
 a.emit("PERM",0,R_ZERO,0,ADDR_KBUF); a.emit("LOAD",H_R14,R_ZERO,0,ADDR_KBUF)
 a.emit("MOV",R_A0,H_R13); a.emit("CALL_LINK",R_LINK2,0,0,"embed_state")
 for wi in range(5): a.emit("LOAD",H_R4,R_ZERO,0,ADDR_KBUF+wi); a.emit("LOAD",H_R5,R_ZERO,0,ADDR_STM1+wi); a.emit("XOR",H_R4,H_R4,H_R5); a.emit("STORE",H_R4,R_ZERO,0,ADDR_SCR+7+wi)
 a.emit("PERM",0,R_ZERO,0,ADDR_KBUF); a.emit("LOAD",H_R15,R_ZERO,0,ADDR_KBUF)
 a.emit("BNE",0,H_R14,H_R15,"halt_replay_refuse"); a.ldi(R_A0,1); a.emit("HALT")
 a.label("halt_hit1_abort"); a.ldi(R_A0,2); a.emit("HALT")
 a.label("halt_table_full"); a.ldi(R_A0,4); a.emit("HALT")
 a.label("halt_replay_refuse"); a.ldi(R_A0,5); a.emit("HALT")
 a.label("store_planes")
 for p in range(256): a.emit("STORE",p,R_ZERO,0,ADDR_SCR+p)
 a.emit("RET_LINK",0,R_LINK)
 a.label("load_planes")
 for p in range(256): a.emit("LOAD",p,R_ZERO,0,ADDR_SCR+p)
 a.emit("RET_LINK",0,R_LINK)
 E0,E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11 = range(280, 292)
 a.label("embed_state"); emb0 = len(a.insns)
 a.emit("LOAD",E0,R_ZERO,0,ADDR_UFLIPS); a.emit("XOR",E0,R_A0,E0); a.ldi(E8,MASK64)
 a.emit("AND",E1,E0,E8); a.emit("SHRI",E2,E0,0,64); a.emit("AND",E2,E2,E8); a.emit("SHRI",E3,E0,0,128); a.emit("AND",E3,E3,E8); a.emit("SHRI",E4,E0,0,192)
 def r64(rd, ra, r): a.emit("SHLI",R_T3,ra,0,r); a.emit("SHRI",R_T4,ra,0,64-r); a.emit("OR",rd,R_T3,R_T4); a.emit("AND",rd,rd,E8)
 r64(E5,E1,3); r64(E6,E3,43); a.emit("XOR",E5,E5,E6); r64(E6,E4,25); a.emit("XOR",E5,E5,E6); r64(E6,E2,10); a.emit("XOR",E6,E5,E6)
 r64(E7,E2,1); r64(E9,E3,62); a.emit("XOR",E7,E7,E9); r64(E9,E4,28); a.emit("XOR",E7,E7,E9); a.emit("XOR",E7,E7,E5); r64(E9,E6,1); a.emit("XOR",E7,E7,E9); a.emit("XOR",E10,E7,E1)
 a.emit("SHLI",E9,E2,0,64); a.emit("OR",E11,E7,E9); a.emit("SHLI",E9,E3,0,128); a.emit("OR",E11,E11,E9); a.emit("SHLI",E9,E4,0,192); a.emit("OR",E11,E11,E9)
 a.emit("LOAD",E9,R_ZERO,0,ADDR_ST0); a.emit("XOR",E9,E9,E11); a.emit("STORE",E9,R_ZERO,0,ADDR_KBUF)
 a.emit("LOAD",E9,R_ZERO,0,ADDR_ST0+1); a.emit("STORE",E9,R_ZERO,0,ADDR_KBUF+1)
 a.emit("SHLI",E11,E1,0,128); a.emit("SHLI",E9,E2,0,192); a.emit("OR",E11,E11,E9); a.emit("LOAD",E9,R_ZERO,0,ADDR_ST0+2); a.emit("XOR",E9,E9,E11); a.emit("STORE",E9,R_ZERO,0,ADDR_KBUF+2)
 a.emit("SHLI",E9,E4,0,64); a.emit("OR",E11,E3,E9); a.emit("SHLI",E9,E10,0,192); a.emit("OR",E11,E11,E9); a.emit("LOAD",E9,R_ZERO,0,ADDR_ST0+3); a.emit("XOR",E9,E9,E11); a.emit("STORE",E9,R_ZERO,0,ADDR_KBUF+3)
 for wi in (4,5,6): a.emit("LOAD",E9,R_ZERO,0,ADDR_ST0+wi); a.emit("STORE",E9,R_ZERO,0,ADDR_KBUF+wi)
 a.emit("RET_LINK",0,R_LINK2); emb1 = len(a.insns)
 a.label("evalF"); ev0 = len(a.insns)
 a.emit("MOV",H_R19,R_LINK2); a.emit("CALL_LINK",R_LINK2,0,0,"embed_state"); a.emit("PERM",0,R_ZERO,0,ADDR_KBUF)
 a.emit("LOAD",R_A0,R_ZERO,0,ADDR_KBUF); a.emit("LOAD",E9,R_ZERO,0,ADDR_PD); a.emit("XOR",R_A0,R_A0,E9); a.emit("RET_LINK",0,H_R19); ev1 = len(a.insns)
 blob, resolved, lits = a.assemble()
 e_sc = C_REF + (emb1 - emb0) + (ev1 - ev0 - 1) + 1
 out_mat = 3 + 2*(2 + (emb1 - emb0) + 20 + C_REF + 1) + 3
 return {"blob":blob,"insns":resolved,"lits":lits,"labels":dict(a.labels),"n_insns":len(resolved),"n_lits":len(lits),"bytes":len(blob),"sha256":hashlib.sha256(blob).hexdigest(),"e_scalar":e_sc,"output_mat_ops":out_mat}

def run_vm(ctrl, step_ops, pref_ops, mem, *, rho_override=None, pc_start=0, regs_init=None, evalf_override=None, stop_at=None, max_steps=4000000):
 regs = [0]*DECL_REGS
 if regs_init:
  for k, v in regs_init.items(): regs[k] = v & MASK256
 insns, lits = ctrl["insns"], ctrl["lits"]
 ev_pc = ctrl["labels"]["evalF"]; rf_pc = ctrl["labels"]["rep_found"]
 pc = pc_start; sc = pc_cnt = ops = 0; done = False
 while ops < max_steps:
  if stop_at is not None and pc in stop_at: done = True; break
  if evalf_override is not None and pc == ev_pc:
   regs[R_A0] = evalf_override(regs[R_A0]) & MASK256; pc = regs[R_LINK2]; ops += 1; continue
  if evalf_override is not None and pc == rf_pc:
   if regs[H_R12] == regs[H_R13]: pc = ctrl["labels"]["halt_replay_refuse"]; continue
   mem[ADDR_SCR] = regs[H_R12]; mem[ADDR_SCR+1] = regs[H_R13]; regs[R_A0] = 1; done = True; break
  op, rd, ra, rb, imm, il = insns[pc]; pc += 1; ops += 1
  if op=="HALT": done = True; break
  elif op=="MOV": regs[rd] = regs[ra]
  elif op=="ADD": regs[rd] = (regs[ra]+regs[rb]) & MASK256
  elif op=="SUB": regs[rd] = (regs[ra]-regs[rb]) & MASK256
  elif op=="AND": regs[rd] = regs[ra] & regs[rb]
  elif op=="OR": regs[rd] = regs[ra] | regs[rb]
  elif op=="XOR": regs[rd] = regs[ra] ^ regs[rb]
  elif op=="NOT": regs[rd] = (~regs[ra]) & MASK256
  elif op=="SHL": regs[rd] = (regs[ra] << (regs[rb]&255)) & MASK256
  elif op=="SHR": regs[rd] = regs[ra] >> (regs[rb]&255)
  elif op=="ULT": regs[rd] = 1 if regs[ra] < regs[rb] else 0
  elif op=="LOAD": regs[rd] = mem.get(regs[ra]+imm, 0)
  elif op=="STORE": mem[regs[ra]+imm] = regs[rd]
  elif op=="BEQ":
   if regs[ra]==regs[rb]: pc = imm
  elif op=="BNE":
   if regs[ra]!=regs[rb]: pc = imm
  elif op=="JMP": pc = imm
  elif op=="CALL_LINK": regs[rd] = pc; pc = imm
  elif op=="RET_LINK": pc = regs[ra]
  elif op=="RAND": regs[rd] = (rho_override if rho_override is not None else 0x1337) & MASK256
  elif op=="RUN_STEP": run_bitsliced(step_ops, regs); sc += 1
  elif op=="RUN_PREF": run_bitsliced(pref_ops, regs)
  elif op=="PERM":
   base = regs[ra]+imm; lanes = []
   for wi in range(7):
    w = mem.get(base+wi, 0)
    for k in range(4):
     if len(lanes) < 25: lanes.append((w>>(64*k))&MASK64)
   out_l = perm_lanes(lanes, 6)
   for wi in range(7):
    w = 0
    for k in range(4):
     idx = 4*wi + k
     if idx < 25: w |= (out_l[idx] << (64*k))
    mem[base+wi] = w
   pc_cnt += 1
  elif op=="LDI": regs[rd] = lits[imm] if il else imm
  elif op=="ADDI": regs[rd] = (regs[ra]+imm) & MASK256
  elif op=="SUBI": regs[rd] = (regs[ra]-imm) & MASK256
  elif op=="SHLI": regs[rd] = (regs[ra]<<imm) & MASK256
  elif op=="SHRI": regs[rd] = regs[ra]>>imm
  elif op=="ANDI": regs[rd] = regs[ra] & imm
  else: raise RuntimeError(f"bad op {op}")
 chk(done)
 return {"status":regs[R_A0],"pc":pc,"regs":regs,"mem":mem,"step_calls":sc,"perm_calls":pc_cnt}

def init_data_mem(info):
 mem = {}
 for base, arr in ((ADDR_ST0, info["st0"]), (ADDR_STM1, info["st_m1"])):
  for wi in range(7):
   w = 0
   for k in range(4):
    idx = 4*wi + k
    if idx < 25: w |= (arr[idx] << (64*k))
   mem[base+wi] = w
 mem[ADDR_UFLIPS] = sum((info["u_flips"][k] << (64*k)) for k in range(4))
 mem[ADDR_PD] = sum((info["pd_lanes"][k] << (64*k)) for k in range(4))
 return mem

def compute_cert_200(*, Tb, S, U, DT, LRC, J, PFN, H1_MAX):
 chk(S % 3 == 0 and U == (S // 3) * 16 and DT == 1120 and LRC % J == 0)
 W = LRC // J
 with localcontext() as ctx:
  ctx.prec = 200
  one, two = Decimal(1), Decimal(2); M = Decimal(1<<256); twoM = two*M; L = Decimal(256)
  Tb_d, E, U_d = Decimal(Tb), L*Decimal(Tb), Decimal(U)
  th = Decimal(DT) / Decimal(1<<121); q = one - th; lnq = q.ln(); W_d, LRC_d = Decimal(W), Decimal(LRC)
  r = (W_d*lnq).exp(); omr = one - r; qp = one; pcov = Decimal(0)
  for j in range(1, J+1):
   nj = L*(Tb_d - Decimal(j)*W_d); pcov += qp*omr*(one - (-(nj*(nj-one)/twoM)).exp()); qp *= r
  mu, k = E*th, U_d - L; pre_f2 = (k > mu)
  f2 = (-mu + k*(one + (mu/k).ln())).exp() if pre_f2 else one
  f3 = U_d / (th*th*M)
  start_rep = two*U_d*(E+Decimal(4))/M; b_2m90 = one/Decimal(1<<90); alias = (U_d*U_d)/Decimal(1<<48)
  p1 = one - (one - one/Decimal(1<<PFN))**256; mu1 = Tb_d/L; d1 = (Decimal(H1_MAX+1-LRC)/mu1) - one
  exp1 = -mu1*d1*d1/(two+d1); f5 = one/Decimal(1<<1000)
  qlrc = (LRC_d*lnq).exp(); g6 = qlrc*(one + LRC_d*th)
  c_up = one - (-(E*E)/twoM - (E*E*E)/(Decimal(3)*M*M)).exp()
  em = E/M; dfac = (one - em)**(-U); f6 = two*g6*c_up*dfac
  dc = U_d*E/M + (E*E*th)/twoM + (U_d*U_d)/(two*th*M); Rv = dfac/(one - dc)
  flem = (one/Decimal(1<<108))*(one + f6); fnum = one/Decimal(1<<60)
  sub_hi = f2.next_plus()+f3.next_plus()+b_2m90.next_plus()+alias.next_plus()+f5.next_plus()+f6.next_plus()+flem.next_plus()+fnum.next_plus()
  ulo = (pcov.next_minus() - sub_hi).next_minus()
  pre = all([S%3==0 and U==(S//3)*16, DT==1120, J*W==LRC, th*M>=one, (one-th)*M>=one, em<=Decimal("0.5"), pre_f2,
             start_rep<=b_2m90, p1<one/L, d1>one/Decimal(1<<20), exp1<-Decimal(1000)*two.ln(),
             dc<one/Decimal(1<<109), Rv<=one+one/Decimal(1<<108), Decimal(64*J+256)*Decimal("1e-140")<one/Decimal(1<<200)])
  return str(ulo), pre

def test_boundaries():
 chk(len(encode_hcode_11([("XOR", 2047, 2047, 0)])) > 0)
 for bad in ([("XOR", 2048, 0, 1)], [("NOT", 0, 2048)]):
  try: encode_hcode_11(bad); raise AssertionError("expected overflow")
  except ValueError: pass
 for bad_a in (("LDI", 2048, 0, 0, 0, 0), ("LDI", 0, 0, 0, 1<<25, 0)):
  am = N8Asm(); am.emit(*bad_a)
  try: am.assemble(); raise AssertionError("expected overflow")
  except ValueError: pass

def run_all_checks(run_cert):
 test_boundaries()
 ptbl, r5_opt = build_tables()
 info = emit_step_program(PLAN, ptbl, r5_opt)
 chk(info["ops_count"] == EXP["step_ops"] and info["counts"] == EXP["step_counts"] and info["peak_regs"] == EXP["peak_regs"])
 chk([f"{x:016x}" for x in info["pd_lanes"]] == EXP["pd_lanes"])
 b_step = encode_hcode_11(info["reg_ops"])
 chk(len(b_step) == EXP["step_bytes"] and hashlib.sha256(b_step).hexdigest() == EXP["step_sha256"])
 d_step = decode_hcode_11(b_step, info["ops_count"]); chk(d_step == info["reg_ops"])
 p_ops = emit_pref(R_PREF); b_pref = encode_hcode_11(p_ops)
 chk(len(b_pref) == EXP["pref_bytes"] and hashlib.sha256(b_pref).hexdigest() == EXP["pref_sha256"])
 d_pref = decode_hcode_11(b_pref, len(p_ops)); chk(d_pref == p_ops)
 ctrl = build_controller(S=EXP["S"], U=EXP["U"], Tb=EXP["Tb"], LRC=EXP["LRC"], G=EXP["G"], H1_ABORT=EXP["H1_MAX"]+1)
 chk(ctrl["n_insns"]==EXP["ctrl_insns"] and ctrl["n_lits"]==EXP["ctrl_lits"] and ctrl["bytes"]==EXP["ctrl_bytes"])
 chk(ctrl["sha256"]==EXP["ctrl_sha256"] and ctrl["e_scalar"]==EXP["e_scalar"] and ctrl["output_mat_ops"]==EXP["output_mat_ops"])
 di, dl = decode_native8(ctrl["blob"], ctrl["n_insns"], ctrl["n_lits"])
 chk(di == ctrl["insns"] and dl == ctrl["lits"])
 mem_base = init_data_mem(info); pd_int = mem_base[ADDR_PD]; hpc = ctrl["labels"]["halt_limit"] + 1
 # 1. Scalar evalF + output_message materialization parity vs FIPS 202 sha3_256_r6
 for tv in (0, 1, 0x0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef):
  r = run_vm(ctrl, d_step, d_pref, dict(mem_base), pc_start=ctrl["labels"]["evalF"], regs_init={R_A0:tv, R_LINK2:hpc})
  ul = [(tv>>(64*k))&MASK64 for k in range(4)]
  msg = embed_2block_msg(ul, info["m1_blk"], info["st_m1"], info["st0"], info["u_flips"])
  chk((r["regs"][R_A0]^pd_int) == int.from_bytes(sha3_256_r6(msg), "little"))
  re = run_vm(ctrl, d_step, d_pref, dict(mem_base), pc_start=ctrl["labels"]["embed_state"], regs_init={R_A0:tv, R_LINK2:hpc})
  m2_mat = b"".join(((re["mem"][ADDR_KBUF+wi]^mem_base[ADDR_STM1+wi]).to_bytes(32, "little")) for wi in range(5))[:135]
  chk((info["m1_blk"] + m2_mat) == msg)
 # 2. 1,024 / 1,024 bit-sliced lanes (4 independent 256-lane batches x 2 chained steps) vs FIPS 202
 for batch in range(4):
  regs = [0]*DECL_REGS
  tu = [int.from_bytes(hashlib.sha256(f"b{batch}:l{l}".encode()).digest(), "little") for l in range(256)]
  for l in range(256):
   for p in range(256):
    if (tu[l] >> p) & 1: regs[p] |= (1 << l)
  run_bitsliced(d_step, regs); run_bitsliced(d_step, regs)
  for l in range(256):
   got = sum((((regs[p]>>l)&1)<<p) for p in range(256))
   u = tu[l]
   for _ in range(2):
    ul = [(u>>(64*k))&MASK64 for k in range(4)]
    u = int.from_bytes(sha3_256_r6(embed_2block_msg(ul, info["m1_blk"], info["st_m1"], info["st0"], info["u_flips"])), "little") ^ pd_int
   chk(got == u)
 # 3. Exact DT=1120 bit-sliced boundary (1119 -> dp_handler, 1120 -> main_next), all 16 16x48b/3w insert+probe slots (incl. straddlers 5 & 10), H1_ABORT, replay refusal, remaining=3 limit HALT
 c_sm = build_controller(S=6, U=32, Tb=3, LRC=20, G=3, H1_ABORT=5)
 rl = run_vm(c_sm, d_step, d_pref, init_data_mem(info), rho_override=0x424242)
 chk(rl["status"] == 0 and rl["step_calls"] == 3)
 for topv, want_pc in ((0, c_sm["labels"]["dp_handler"]), (1119, c_sm["labels"]["dp_handler"]), (1120, c_sm["labels"]["main_next"]), (1121, c_sm["labels"]["main_next"]), (2047, c_sm["labels"]["main_next"])):
  ri = {p: (MASK256 ^ 1) | ((topv >> (p - 135)) & 1) for p in range(135, 256)}
  ri[R_PREF] = MASK256 ^ 1
  rt = run_vm(c_sm, d_step, d_pref, init_data_mem(info), pc_start=c_sm["labels"]["hit_handler"], regs_init=ri,
              stop_at={c_sm["labels"]["dp_handler"], c_sm["labels"]["main_next"]})
  chk(rt["pc"] == want_pc)
  chk((rt["regs"][R_T1] & 1) == (1 if topv < 1120 else 0))
 # Insert all 16 slots in group 1 (tids 16..31) via actual controller insert path, then probe every slot 0..15!
 m16 = init_data_mem(info)
 for sl in range(16):
  tid = 16 + sl; key = (0x2468ace1357 + sl) & ((1<<47)-1); sv = (1<<47)|key
  m16[ADDR_WALKS] = (tid << 128)
  ri = {H_R0:0, H_R1:256, H_R8:sv, R_NEXT:20, R_REM:2, R_RHO:7}
  rv = run_vm(c_sm, d_step, d_pref, m16, pc_start=c_sm["labels"]["probe_no_match"], regs_init=ri, stop_at={c_sm["labels"]["ins_done"]})
  chk(rv["pc"] == c_sm["labels"]["ins_done"])
 for sl in range(16):
  tid = 16 + sl; key = (0x2468ace1357 + sl) & ((1<<47)-1); sv = (1<<47)|key
  ms = dict(m16); ms[ADDR_WALKS] = (99<<128)
  rp = run_vm(c_sm, d_step, d_pref, ms, pc_start=c_sm["labels"]["probe_grp_loop"],
              regs_init={H_R0:0,H_R3:key,H_R8:sv,H_R9:0,H_R10:6,H_R11:(1<<48)-1,H_R19:0,R_REM:0,R_RHO:7})
  chk(rp["status"] == 5 and rp["regs"][H_R14] == tid)
 c_ref = build_controller(S=6, U=32, Tb=50, LRC=20, G=3, H1_ABORT=5)
 mr = init_data_mem(info); mr[ADDR_WALKS] = (10<<128)
 rr = run_vm(c_ref, d_step, d_pref, mr, pc_start=c_ref["labels"]["replay_start"], regs_init={H_R0:0,H_R14:1,H_R3:123,R_REM:1})
 chk(rr["status"] == 5 and rr["perm_calls"] == 0)
 chk(run_vm(c_sm, d_step, d_pref, init_data_mem(info), pc_start=c_sm["labels"]["hit_handler"], regs_init={R_HITS1:4})["status"] == 2)
 # 4. Direct FULL REPLAY SUCCESS tests for BOTH len_a > len_b (11 vs 8) and len_b > len_a (7 vs 12) with G=3!
 for la, lb, m_tail in ((11, 8, 4), (7, 12, 4)):
  rho_t = 1000; ta, tb = 1, 2
  pa_chain = [rho_t + ta] + [2000 + i for i in range(1, la - m_tail)]
  pb_chain = [rho_t + tb] + [3000 + i for i in range(1, lb - m_tail)]
  tail = [5000 + i for i in range(m_tail + 1)]
  fmap = {}
  for i in range(len(pa_chain)-1): fmap[pa_chain[i]] = pa_chain[i+1]
  fmap[pa_chain[-1]] = tail[0]
  for i in range(len(pb_chain)-1): fmap[pb_chain[i]] = pb_chain[i+1]
  fmap[pb_chain[-1]] = tail[0]
  for i in range(m_tail): fmap[tail[i]] = tail[i+1]
  m_ok = init_data_mem(info); m_ok[ADDR_WALKS] = (tb << 128) | 0
  r_ok = run_vm(c_ref, d_step, d_pref, m_ok, pc_start=c_ref["labels"]["replay_start"],
                regs_init={H_R0:0, H_R14:ta, H_R3:tail[-1], R_REM:50+1-lb, R_RHO:rho_t},
                evalf_override=lambda x, fm=fmap: fm[x])
  chk(r_ok["status"] == 1)
  ua, ub = r_ok["mem"][ADDR_SCR], r_ok["mem"][ADDR_SCR+1]
  chk(ua != ub and fmap[ua] == fmap[ub] == tail[0] and {ua, ub} == {pa_chain[-1], pb_chain[-1]})
 # 5. 200-digit outward-rounded Appendix A certificate
 cert_ok = 0
 if run_cert:
  ulo, pre = compute_cert_200(Tb=EXP["Tb"],S=EXP["S"],U=EXP["U"],DT=EXP["DT"],LRC=EXP["LRC"],J=EXP["J"],PFN=EXP["PFN"],H1_MAX=EXP["H1_MAX"])
  chk(ulo == EXP["union_lower"] and Decimal(ulo) >= Decimal("0.39") and pre)
  Tbp = EXP["Tb"] - EXP["Tb_grid"]
  H1p = (Tbp // 256) + (Tbp >> 27) + EXP["LRC"] + 1000
  ulop, _ = compute_cert_200(Tb=Tbp,S=EXP["S"],U=EXP["U"],DT=EXP["DT"],LRC=EXP["LRC"],J=EXP["J"],PFN=EXP["PFN"],H1_MAX=H1p)
  chk(ulop == EXP["previous_union_lower"] and Decimal(ulop) < Decimal("0.39"))
  cert_ok = 1
 return {"step_ops":info["ops_count"],"peak_regs":info["peak_regs"],"step_bytes":len(b_step),"ctrl_bytes":ctrl["bytes"],"cert_checked":cert_ok,"info":info}

def find_projected_pair(trial_id, seed_hex, mask_bytes, info, used_pairs):
 base = int.from_bytes(hashlib.sha256(f"{trial_id}:{seed_hex}".encode("ascii")).digest(), "little")
 seen = {}
 for ctr in range(1 << 16):
  u = (base + ctr) & MASK256
  ul = [(u>>(64*k))&MASK64 for k in range(4)]
  msg = embed_2block_msg(ul, info["m1_blk"], info["st_m1"], info["st0"], info["u_flips"])
  dig = sha3_256_r6(msg)
  proj = bytes(d & m for d, m in zip(dig, mask_bytes))
  if proj in seen and seen[proj] != msg:
   pair = (seen[proj], msg) if seen[proj] < msg else (msg, seen[proj])
   if pair not in used_pairs:
    used_pairs.add(pair); return pair
  seen[proj] = msg
 raise RuntimeError("No distinct projected pair found")

def main():
 req = json.loads(sys.stdin.read())
 res = run_all_checks(run_cert=(req.get("experiment_id") == "success-certificate"))
 mask_bytes = bytes.fromhex(req["event"]["mask_hex"])
 obs = {"step_ops":res["step_ops"],"peak_regs":res["peak_regs"],"step_bytes":res["step_bytes"],"ctrl_bytes":res["ctrl_bytes"],"cert_checked":res["cert_checked"]}
 used = set(); trials_out = []
 for t in req["trials"]:
  ma, mb = find_projected_pair(t["trial"], t["seed"], mask_bytes, res["info"], used)
  trials_out.append({"trial":t["trial"],"message_a_hex":ma.hex(),"message_b_hex":mb.hex(),"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
 main()
