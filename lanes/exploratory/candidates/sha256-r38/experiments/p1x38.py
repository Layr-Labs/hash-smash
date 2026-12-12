"""Exact GF(2) Maj_18 Pass-1 pre-ranker + ClusterKey24-M4 collapse verification for sha256-r38 / Goldzweig Table 5.
Pure Python 3.12 stdlib, no OS randomness, no wall clock, no file I/O. Every trial returns null message pairs by design.
Exports one experiment: gz38-table5-4u-upper-q18 (stdin: {"experiment_id","trials":[{"trial","seed"}...]})."""
import sys,json,zlib,hashlib
M32=0xFFFFFFFF
M64=(1<<64)-1
K38=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786)
CA=(0x3baa4a73,0xef43ece6,0xac72c958,0xb1b7ffd2,0x3d429e3b,0x93dbdd23,0x88f2acf8,0x959ea855,0x9871db5e,0x6a30e20f,0xdad82f20)
CAP13=0xd2793d21
CE=(0x3e71c24f,0x90bb4940,0x20f2af44,0x1e38fd64,0xe66f7c72,0xa994479e,0xc21a9d0d)
CEP13=0x86580f08
A_DIFF=0xf8010000
DE14=0xfffdf000
DE16=0xffdffe24
DE17=0xf77ffe00
GZ_PAIR=(0x5BDE5962,0x9B3A6D8A)
CLUSTER6=((0x371175F0,0xEFFE0500),(0xC3DA9562,0xDA700492),(0x671535D2,0x3BEACDD8),(0xD3DD5E40,0x1A32CAC0),(0xE35D9942,0xFAE28CC0),(0xEF1E3EF2,0x3AAAA7C0))
# Native C++ (p1x, NS=16) bit-exact reference: (a14,a15,n_live,sum_cnt,crc32 of sorted "c16:cnt," list)
CPP_REF=((0x5BDE5962,0x9B3A6D8A,714,370147328,2243291333),(0xDFC699C2,0x2A34A042,693,426639360,3237217904),(0x6FC652C0,0x0E64CA40,986,543031296,3730748494))
def rotr(x,n):return((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return(x&y)^((~x&M32)&z)
def maj(x,y,z):return(x&y)^(x&z)^(y&z)
def proj_m4(c):return(c&1)|(((c>>4)&3)<<1)|(((c>>8)&3)<<3)|(((c>>11)&0x7FFFF)<<5)
def proj_m2(c):return((c>>4)&3)|(((c>>8)&3)<<2)|(((c>>11)&0x7FFFF)<<4)
S1R=[0]*32
for j in range(32):
 col=S1(1<<j)
 for b in range(32):
  if(col>>b)&1:S1R[b]|=1<<j
def dxpats(de,mx):
 out=[]
 def rec(bit,cin,dx,fm,fv,u):
  if bit==32:
   out.append((dx,fm,fv));return
  di=(de>>bit)&1
  ndx=dx|((di^cin)<<bit)
  if di==cin:rec(bit+1,di,ndx,fm,fv,u)
  else:
   pc=(de>>(bit+1))&1 if bit<31 else 0
   rec(bit+1,pc,ndx,fm|(1<<bit),fv|(pc<<bit),u)
   if u<mx:
    ac=1-pc
    rec(bit+1,ac,ndx,fm|(1<<bit),fv|(ac<<bit),u+1)
 rec(0,0,0,0,0,0)
 return out
def solve(eqs):
 pm=[0]*32;pr=[0]*32;hp=[False]*32
 for m,r in eqs:
  while m:
   lb=(m&-m).bit_length()-1
   if hp[lb]:m^=pm[lb];r^=pr[lb]
   else:pm[lb]=m;pr[lb]=r;hp[lb]=True;break
  if m==0 and r!=0:return None
 for p in range(31,-1,-1):
  if not hp[p]:continue
  for q in range(p):
   if hp[q]and(pm[q]>>p)&1:pm[q]^=pm[p];pr[q]^=pr[p]
 x0=0
 for p in range(32):
  if hp[p]and pr[p]:x0|=1<<p
 basis=[]
 for f in range(32):
  if not hp[f]:
   v=1<<f
   for p in range(32):
    if hp[p]and(pm[p]>>f)&1:v|=1<<p
   basis.append(v)
 return x0,basis
DX16=dxpats(DE16,1);DX17=dxpats(DE17,0)
def xorshift_ops(sr):
 sr^=(sr<<13)&M64;sr^=sr>>7;sr^=(sr<<17)&M64
 return sr,sr>>32
def step18(a15,a15p,a16,a16p,e15,e15p,e16,e16p,cd,NS):
 if(~(a16p^a15p)&~(a16^a15)&M32)&(a16p^a16):return 0
 chd=(e16^e16p)|(e15^e15p)
 mf=mv=0
 for b in range(32):
  x=(a16>>b)&1;y=(a15>>b)&1;xp=(a16p>>b)&1;yp=(a15p>>b)&1
  if xp!=yp and x==y:mf|=1<<b;mv|=x<<b
  elif xp==yp and x!=y:mf|=1<<b;mv|=xp<<b
 tot=0
 for dx,fm,fv in DX17:
  yx=S1(dx);fch=chd&~fm&M32
  fb=[b for b in range(32)if(fch>>b)&1]
  if len(fb)>7:continue
  fmf=fm|fch
  for ci in range(1<<len(fb)):
   xr=fv
   for k,b in enumerate(fb):
    if(ci>>k)&1:xr|=1<<b
   xpr=xr^dx
   rn=(-(DE14+(ch(xpr,e16p,e15p)-ch(xr,e16,e15))))&M32
   diff=(yx-rn)&M32
   if diff&1:continue
   v0=diff>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&M32:continue
    eqs=[];m=fmf
    while m:
     b=(m&-m).bit_length()-1;m&=m-1;eqs.append((1<<b,(xr>>b)&1))
    ym=yx
    while ym:
     b=(ym&-ym).bit_length()-1;ym&=ym-1;eqs.append((S1R[b],(v>>b)&1))
    sol=solve(eqs)
    if sol is None:continue
    x0,basis=sol;nb=len(basis)
    sr=(0x517cc1b727220a95^x0^((cd<<13)&M64))&M64
    if sr==0:sr=1
    hits=0
    for _ in range(NS):
     sr,r=xorshift_ops(sr)
     e17=x0;mk=r&((1<<nb)-1)
     while mk:
      k=(mk&-mk).bit_length()-1;mk&=mk-1;e17^=basis[k]
     if((e17+cd)&M32&mf)==mv:hits+=1
    tot+=(hits<<nb)//NS
 return tot
def kpi(a14,a15):
 a10,a11,a12,a13=CA[7],CA[8],CA[9],CA[10]
 e10,e11,e12,e13=CE[3],CE[4],CE[5],CE[6]
 ce14=(a10-S0(a13)-maj(a13,a12,a11))&M32
 e14=(a14+ce14)&M32;e14p=e14^0x21000
 w14=(e14-a10-e10-S1(e13)-ch(e13,e12,e11)-K38[14])&M32
 e15=(a15+a11-S0(a14)-maj(a14,a13,a12))&M32
 e15p=e15^0x200;a15p=(a15+A_DIFF)&M32
 p16=(a12+e12+S1(e15)+ch(e15,e14,e13)+K38[16]+s1(w14))&M32
 q16=(p16-a12+S0(a15)+maj(a15,a14,a13))&M32
 qmp=(q16-p16)&M32
 da13=(CAP13-a13)&M32;de13=(CEP13-e13)&M32;b27=(e15>>27)&1
 found=set()
 for dx,fm,fv in DX16:
  if(fm&(1<<27))and((fv>>27)&1)!=b27:continue
  yx=S1(dx);fch=0x21200&~fm&M32
  fb=[b for b in range(32)if(fch>>b)&1]
  fmf=fm|(1<<27)|fch
  for ci in range(1<<len(fb)):
   xr=fv|(b27<<27)
   for k,b in enumerate(fb):
    if(ci>>k)&1:xr|=1<<b
   xpr=xr^dx
   dch=(ch(xpr,e15p,e14p)-ch(xr,e15,e14))&M32
   diff=(yx-((DE17-da13-de13-dch)&M32))&M32
   if diff&1:continue
   v0=diff>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&M32:continue
    eqs=[];m=fmf
    while m:
     b=(m&-m).bit_length()-1;m&=m-1;eqs.append((1<<b,(xr>>b)&1))
    ym=yx
    while ym:
     b=(ym&-ym).bit_length()-1;ym&=ym-1;eqs.append((S1R[b],(v>>b)&1))
    sol=solve(eqs)
    if sol is None or len(sol[1])>18:continue
    x0,basis=sol;x=x0
    for g in range(1<<len(basis)):
     if g:x^=basis[(g&-g).bit_length()-1]
     a16=(x+qmp)&M32;a16p=(a16+4)&M32
     d17=(S0(a16p)-S0(a16)+maj(a16p,a15p,a14)-maj(a16,a15,a14))&M32
     if((da13-d17)&M32)==DE17:
      xp=(x+DE16)&M32
      if((da13+de13+S1(xp)-S1(x)+ch(xp,e15p,e14p)-ch(x,e15,e14))&M32)==DE17:found.add((x-p16)&M32)
 return sorted(found),(a14,a15,e14,e15,e15p,a15p,p16,q16)
def entries(a14,a15,NS):
 cs,(a14,a15,e14,e15,e15p,a15p,p16,q16)=kpi(a14,a15)
 a13,e13=CA[10],CE[6]
 out=[]
 for c16 in cs:
  e16=(p16+c16)&M32;a16=(q16+c16)&M32
  ce17=(a13+e13+S1(e16)+ch(e16,e15,e14)+K38[17])&M32
  ca17=(ce17-a13+S0(a16)+maj(a16,a15,a14))&M32
  a16p=(a16+4)&M32;e16p=(e16+DE16)&M32
  cnt=step18(a15,a15p,a16,a16p,e15,e15p,e16,e16p,(ca17-ce17)&M32,NS)
  if cnt:out.append((c16,cnt,(a15,a15p,a16,a16p,e15,e15p,e16,e16p,(ce17-ca17)&M32)))
 return out
def heldout(st,rng,n):
 a15,a15p,a16,a16p,e15,e15p,e16,e16p,dce=st
 dp=a16p^a15p;du=a16^a15
 if(~dp&~du&(a16p^a16))&M32:return 0.0
 mm=dp^du;mv=(dp&~du&a16)|(~dp&du&a16p)
 inv=M32^mm;h=0
 for r in rng.u32s(n):
  e17=(((r&inv)|mv)+dce)&M32;e17p=(e17+DE17)&M32
  if((DE14+S1(e17p)-S1(e17)+ch(e17p,e16p,e15p)-ch(e17,e16,e15))&M32)==0:h+=1
 return(h/n)*2.0**-bin(mm).count("1")
class Rng:
 def __init__(self,tag,seed):
  self.s=int.from_bytes(hashlib.shake_256(f"{tag}:{seed}".encode()).digest(8),"big")|1
 def u32s(self,n):
  out=[];s=self.s
  for _ in range(n):
   s=(s+0x9e3779b97f4a7c15)&M64;z=s
   z=((z^(z>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64
   out.append((z^(z>>31))&M32)
  self.s=s
  return out
def run_upper_q18_experiment(req):
 eid=req["experiment_id"]
 par_ok=par_ent=0
 for a14,a15,nl,sc,crc in CPP_REF:
  e=sorted((c,n)for c,n,_ in entries(a14,a15,16))
  txt=",".join("%08x:%d"%(c,n)for c,n in e)
  par_ent+=len(e)
  par_ok+=int(len(e)==nl and sum(n for _,n in e)==sc and zlib.crc32(txt.encode())==crc)
 pairs=[GZ_PAIR]+list(CLUSTER6)
 TOPN=24
 ranked=[];unranked=[];gz_c16=0;n_live=0;m4_recs=0;m2_recs=0;msb2_free=0;msb2_tot=0
 for pi,(a14,a15)in enumerate(pairs):
  e=entries(a14,a15,128)
  n_live+=len(e)
  cset={c for c,_,_ in e}
  for c in cset:
   msb2_tot+=2
   msb2_free+=int((c^0x40000000)in cset)+int((c^0x80000000)in cset)
  s_m4={proj_m4(c)for c in cset};s_m2={proj_m2(c)for c in cset}
  m4_recs+=len(s_m4);m2_recs+=len(s_m2)
  if pi==0:gz_c16=int(0x00B50618 in cset)
  e.sort(key=lambda t:(-t[1],t[0]))
  ranked.extend(t[2]for t in e[:TOPN])
  step=max(1,len(e)//TOPN)
  unranked.extend(t[2]for t in e[::step][:TOPN])
 col_ratio=round(n_live/m4_recs,3)if m4_recs else 0.0
 bit0_extra=m4_recs-m2_recs
 msb2_rate=round(msb2_free/msb2_tot,5)if msb2_tot else 0.0
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=Rng(f"{eid}:ho:{t}",seed)
   qr=[heldout(st,rng,1024)for st in ranked]
   qu=[heldout(st,rng,256)for st in unranked]
   mr=sum(qr)/len(qr);mu=sum(qu)/len(qu)
   obs={"cpp_parity_pairs_ok":par_ok,"cpp_parity_entries":par_ent,"pairs_audited":len(pairs),"live_entries_ranked":n_live,"gz_c16_recovered":gz_c16,"xorshift_ops_per_draw":7,"m4_cluster_records":m4_recs,"m4_collapse_ratio":col_ratio,"m4_bit0_extra_records":bit0_extra,"msb30_31_free_rate":msb2_rate,"ranked_entries_audited":len(ranked),"heldout_draws_per_trial":1024*len(ranked)+256*len(unranked),"heldout_q18_ranked_e6":round(mr*1e6,3),"heldout_q18_unranked_e6":round(mu*1e6,3),"ranked_over_unranked":round(mr/mu,3)if mu>0 else 0.0}
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  else:
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None})
 return out
def main():
 if len(sys.argv)>1 and sys.argv[1]=="--self-test":
  r=run_upper_q18_experiment({"experiment_id":"gz38-table5-4u-upper-q18","trials":[{"trial":i,"seed":200+i}for i in range(8)]})
  sys.stdout.write(json.dumps({"upper_q18":r},separators=(",",":"))+"\n");return 0
 req=json.loads(sys.stdin.read())
 if req["experiment_id"]!="gz38-table5-4u-upper-q18":raise ValueError("unknown experiment_id")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":run_upper_q18_experiment(req)},separators=(",",":"))+"\n")
 return 0
if __name__=="__main__":
 raise SystemExit(main())
