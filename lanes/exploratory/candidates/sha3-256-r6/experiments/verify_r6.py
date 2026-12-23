"""Standalone stdlib-only verifier for sha3-256-r6-exploratory v5 (103.24835, self-charging <=1 MiB C99 VOW engine)."""
import hashlib
import json
import math
import random
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1
RC = (0x1,0x8082,0x800000000000808A,0x8000000080008000,0x808B,0x80000001,0x8000000080008081,0x8000000000008009,0x8A,0x88,0x80008009,0x8000000A,0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008)
RHO = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI = (0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
PI_SRC = tuple(PI.index(d) for d in range(25))
NIST_24R_EMPTY = "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a"
NIST_24R_ABC = "3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532"
def _w(ab):
 return ab[0] + ("0" * 128) + ab[1]
DP_PREFIX_BITS = 12
DP_EVALS = 95
DP_M1_HEX = _w(('544a706c10122620157cca55b879379eeb113113bbe99a9495aa6827b7c17c51213f250000000000682924ab12122620d3d8f1ef8a6a3f24447370032e8a1913d0319f29223809a4', '7da4855e0f9175eca6f96b6fb3e8f2f2ac3eea54fc25a3903d8159b326f35aa0e639facfae7731c204bb0dc1ddec4c18c970f192a24ff7899778028f185f53789a4e32b8c916027bbe7070c76f4ce027454833b3e9afd8fe4a8be826e74182238b4eec5ac05675061897e440eed7c5c215a6924de6087fe5a83ab597410f1f86c7220f402dbea4'))
DP_M2_HEX = _w(('2e4a706c10122620157c8a5ab879379eeb113113bb399994957a6b27b7c17c51a3f8000000000000682924ab12122620d3d8f1ef8a6a3f24447370032e8a1913d0319f29223809a4', '9c857d3d94eb30ce339186eb0faf6d39e51f59614354b0c927c18a96bb883c131978650d42ddc98072b820148b9396a8fdbb001198eb05bc10185dc211d73476e025677da064f25844e75ab0c9e297a06ae5b6cd3cb286aaa6b2321bbdb49a15cebbac0633bee2b82f3424ddfe9090f2a0b4051c7f8071305457780c08de39a2e02603fdcc97c1'))
V5_A3_WITNESSES = tuple((_w(ab), d, s, c) for ab, d, s, c in ((('50b095ee12122620157cea1f9278379eeb1131131b29fb959522fa6db7c17c51bf84dd1200000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '9c9dc4135c3d0b3c178fab2de027ecc4b82e145e1e34d126dd1e24ec3266427f1df7799e801c564614c82532a46de1533fc2b7f2d3ba31e96d686e476aea6d8b1a0bc9bbfcde369d3395154fe7f25fab0acb4ec97b8bc9eb7d81060523587c89734f07fb8aa0dd0729c7b859d41da43b5ad436669965c3eb651dad37b977afc67c4a0d3418112f'), '17e61685abd8e49a6910a143417fdea59a4539719d0f4acc3c26ec6708436f23', 9810000, 316507327), (('51b095ee12122620157ce81f9278379eeb1131131929fb951522fa6db7c17c51fc630c0000000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', 'e3e99b3c5973799751ace7e4b9d7ac23c958cf50e8d94b3bf237f6e30f51d885da62a965e8279ca31e550b9bab9ac8d1dca6359c1c09eb01e3e5a39a51bc5e5ae5a0ef4b40d2007c1fa853085010138aa78e5d061d0d064366fc55c65249f80f97804fdfec7611b6b5d7e8fd1033ad8adbaeb812dc1c0d3ec9e899cb7c270c89573f7efbedd7ac'), '0229fa31fd818ae989316052fdbc7a9f739427d44d9a3d3c50fa6013edabb274', 9810001, 812028), (('52b095ee12122620157cee1f9278379eeb1131131f29fb959523fa6db7c17c51a70a4c0e00000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '037a30bc2386fea3f86ba809d1112ed177f38e718ca050bb2c118ea72c04d55624728e3a4f7988c5a5bf5a56ef2938d1c42031bc3227142fcd3c140c35663213112102b79a3d21323537f6fdd16753472fac4500fbfd2c3b8db78fdddc5953dbb656b4b6bf105b10a0c58371e2f601a69d89a5c7635996de844a34b297600e28130d233114a259'), 'd2c3642e0a8b71c316bd4d06a27ae1c958b4204c8fead92e3917ea20c95b7716', 9810002, 239864487), (('53b095ee12122620157cec1f9278379eeb1131131d29fb951523fa6db7c17c51f5bcf70800000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', 'd2c1bcdce62955c3df46d47e6f40d917975ed6780c4989fa9eb615d33bf25add150c4a47c9e259be6431c9b003a64a510ef385a1621309f69ab39c48211c8b3e0c9f730354b553f38f0cb3b0a14b96a027fde948083402b1e6d94f814384b869785504ba7222beb7b168e1839eeb6b2e15222529537d6da28661f5d4cf6a0071034cd13971b4e6'), 'bf240cf915e5ba4bed1cc41272488ca3a0f03fda95c2ae78db2fe5e697ae08db', 9810003, 150453493)))
A4_PRODUCTION_WITNESSES = tuple((_w(ab), d, s, c) for ab, d, s, c in ((('77f590cc12122620157ca4959878379eeb11311355a3f19515b1586fb7c17c51ffeb1b07000000005aa55aa512122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '559032776cded560bd7c5d5f696b269883199fae794de4b915268b25b391221109a7701f3548a2b1bcc79b148dbec35abad1cfc1570159cf86d2e5f24d96f93c1501621b8fa498daae17f6c002704a7085357fc00e79a277298de9baec65957b4aa4de3df78a6f2fbd359a92cbb8c2bb2144522a6660f6386c23f9d9657891c052530116332ebf'), 'baf4669830646e10315b88ec31ab00f5b3236ba5b3e32fe1f6c0b191f600b091', 9500023, 119270399), (('60f590cc12122620157c8a959878379eeb1131137ba3f19595ba586fb7c17c516b2e4008000000005aa55aa512122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '68d1a063d99ca35262a46377ae7d35816a955b9d5124e90757ef61d5d3f23bb6a1f243263f0d63dade988a551937f714442bfe1f6f548f0541c147cf1470c81743d82ce0479c2f5a2de7e7f9b845435184a17d87b0e8e549fff88c7e24bda685b5c360092d37c1d4527e3de89d01dc125ed68599f735b9ee8b886bc48360fcae7d77704dc9e1b9'), '47bffc89cd9fb401f88a0c7ee87a0467290144cb28c1408b4949a319c209e799', 9500000, 138423915)))
EMBEDDED_N256_COMPACT = [[800004216044,500.056],[800004192960,215.348],[800004222078,492.409],[800006066447,255.017],[639709690632,204.49],[800004247623,469.622],[666774861091,245.69],[273530129842,326.122],[691754022125,352.628],[400004310723,425.45],[400007003789,355.524],[400004945392,269.999],[800029386647,517.896],[400004261004,422.089],[400004223827,252.595],[800008505050,859.354],[400007607896,253.554],[400004242895,356.168],[800004265920,523.835],[800004228707,343.743],[400004214290,810.842],[800004194579,500.992],[295360415894,208.136],[400004200092,293.204],[469736086005,269.484],[400007625723,210.926],[400004275404,270.52],[400004259859,386.678],[400017715460,332.281],[800012744619,333.199],[800007215956,418.604],[506032589850,480.005],[400018403519,307.528],[400006782543,252.349],[768720493804,279.837],[800004271173,361.516],[779929028133,259.026],[400004181470,385.668],[493675688399,286.102],[421385376688,187.658],[400004226614,340.703],[472416247695,367.565],[400004233455,395.439],[400013824749,270.949],[400007018730,483.811],[125718505964,237.384],[400011270196,311.025],[800004274362,192.256],[789950487278,224.482],[800004230300,911.025],[400004229874,253.095],[400041867390,132.196],[800004265074,350.614],[800004251308,723.169],[388306862286,266.808],[12531113766,139.215],[800004213803,361.27],[800004922865,632.92],[800004759686,246.395],[647884351761,204.967],[373160143754,270.349],[800004248838,363.797],[746929846214,206.176],[495436986487,216.231],[400007968275,373.216],[400010280969,330.94],[400006328501,283.742],[800004179268,495.388],[400013617024,335.223],[800009010248,383.56],[470879824262,368.412],[800045547300,248.366],[800004187646,676.413],[800004230961,415.852],[400004346650,223.229],[800008306549,609.496],[400077035155,268.315],[400040589959,304.258],[800038737367,272.334],[612592273161,207.251],[400029097561,297.074],[400004213313,427.46],[800004277019,544.555],[550134299518,406.401],[527578855213,289.831],[400031123452,335.393],[800007313019,415.395],[745695472520,298.575],[800004287249,448.097],[103347919890,271.282],[400004179410,226.074],[454443733805,385.514],[400011983499,223.402],[400004208032,298.553],[443284018390,252.67],[800013832019,464.717],[496927760895,406.87],[800024090897,444.743],[712324381124,229.701],[663951734759,175.525],[643865591688,298.828],[400004225347,332.032],[800004658372,437.258],[133972023726,170.155],[371584771893,253.358],[400006015929,398.969],[400004520011,337.445],[400004224713,521.797],[400009298134,321.561],[800006025469,230.876],[800025825463,433.74],[400004280747,849.359],[800009246089,359.14],[626801275975,211.203],[800004244567,464.978],[682083587616,366.734],[800045487608,351.364],[400004222959,233.862],[593072452479,400.128],[666847161671,241.662],[400013545507,440.205],[653709390680,342.738],[800004228882,555.17],[343956992582,216.25],[646397978766,261.31],[400004226280,394.787],[125087731044,189.225],[400004229740,287.46],[800018033253,411.412],[800004204343,676.563],[422551419365,372.746],[400007771090,330.243],[104796951222,195.363],[800010307762,423.777],[400006679774,449.691],[400049256905,345.408],[587969884610,184.232],[800006833364,372.455],[800005077537,552.972],[367592878877,249.147],[400006621817,367.088],[591522750079,351.068],[800016826225,563.491],[400005512349,166.49],[230172551904,225.657],[400011993297,287.579],[316282235177,279.296],[400004208800,165.249],[800004264780,247.358],[400006068418,290.342],[800015346444,543.55],[400011836880,326.854],[571285277354,483.092],[400016572431,270.152],[400004224811,345.483],[515927176548,564.342],[400004219753,246.522],[581268117624,163.271],[567444424275,304.953],[800004306966,463.112],[800052328605,627.47],[400011620012,223.119],[297552555053,198.509],[400004236456,279.588],[800011780099,406.305],[400005370239,236.538],[455086705553,496.366],[400015169312,202.166],[400010899565,182.821],[800004690680,389.61],[800004842672,433.346],[400004252503,300.873],[400007238217,382.206],[246005478098,147.345],[400004222453,269.184],[213751918050,194.839],[800004169918,688.0],[400004756624,215.372],[492324167802,286.551],[400004221493,272.807],[800004180304,619.925],[800004210119,324.25],[400007003100,263.064],[800004188588,314.137],[189894800325,190.406],[394639878820,189.696],[400006034469,374.497],[400004274550,206.817],[525117683306,261.301],[800007686808,664.493],[400009120622,217.712],[800040116326,499.613],[800004179106,446.219],[800004236490,434.823],[800004396109,546.182],[400006715513,355.377],[800007392772,388.563],[400004176799,244.064],[800004285288,286.999],[800004218560,364.543],[400018435619,389.952],[400004209415,262.241],[400012865459,268.584],[400004176426,307.051],[567138646245,207.939],[555850928342,152.387],[400004242095,769.358],[400004248377,264.863],[400005559619,237.359],[400004382438,252.932],[800004199804,1115.447],[740435260937,273.307],[400004381186,188.39],[762959499759,319.706],[388851199479,280.893],[400016294397,567.216],[443491698930,490.064],[479823679419,244.965],[800019457837,554.727],[740031660498,244.854],[421403646151,220.773],[800012618736,813.797],[400035795953,194.827],[400014625162,198.691],[400006625881,190.251],[400030962909,345.069],[654632815354,111.232],[361286317664,206.477],[800039967979,953.896],[800004190033,284.143],[400011711634,271.141],[800004258612,520.971],[800009610183,572.668],[400005404762,572.237],[800004273468,265.429],[400004198829,539.254],[400004248994,193.918],[548240321393,112.254],[562399228302,316.739],[800004207510,532.998],[400004361179,357.812],[170912801265,257.022],[335391765630,188.382],[400008759288,269.062],[800006746718,568.863],[400010936154,239.225],[471117344651,332.941],[400019989627,302.533],[800004238660,336.696],[400029218038,288.366],[465980103153,250.475],[277804431003,280.764],[663701915135,143.947],[800004197757,394.736],[400004211923,356.779],[549363453752,150.045]]
EMBEDDED_N256_META = {"n":256,"sid_lo":9800000,"sid_hi":9800255,"hits_per_seed":4194304,"tot_da3":499,"ver1_checked":67108864,"ver1_bad":0,"unweighted_mean":2048099450734.9,"sd":781041019798.46,"se":48815063737.404,"cv":0.381349,"max":5590816944273.31,"max_over_mean":2.729759,"t99_df255_crit":2.34106,"ucb99_student_t":2162378443847.98,"ucb99_bootstrap_10k":2162771637171.73,"ucb99_bootstrap_50k":2164187076685.32,"ucb99_governing":2164187076686.0}
EMBEDDED_FREESTANDING_AUDIT = {"source_sha256":"9361b4002b1dbb035ac9c256760f71e0f55c10431672ed8f616528005d715245","text":123205,"data":80,"bss":719376,"static_total":842661,"worst_case_stack":58272,"total_memory_bytes":900933,"page_aligned_union_bytes":909312,"per_section_aligned_bytes":921600,"total_insns_os":27781,"forbidden_ops":0,"helper_insns":{"ops_add":38,"ops_refresh_limit":47,"ops_check_ge":14}}
LOCKED_dB1 = (146,131136,1048585,344098,4,2147778706,131074,9,81952,4,2147778705,131072,1064971,65571,4,2147778706,131200,9,82082,4,2147844242,196608,65545,81954,65540)
LOCKED_dA2 = (32793,147523,1130511,344102,20,2147778707,131075,81933,344102,20,2147778707,131075,1130511,327718,21,2147778707,131075,81935,81958,2147483668,2147778707,196611,81935,344102,131092)
LOCKED_dA3 = (294912,0,0,0,0,0,0,0,0,0,32768,0,128,0,0,0,0,0,0,0,262144,0,128,0,0)
LOCKED_dA4 = (0,0,262144,0,0,0,0,262144,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0)
CERT_PARAMS = {"H2_cons":"145.854297","L":1,"M_eff":8987062655050554802176,"E_walk":8991674341068982190080,"E_tot":9005509399124264353794,"S":12288,"U":65536,"M_cap":44000,"DT":320,"theta_den_bits":66,"LRC":4611686018427387904,"J":64,"W":72057594037927936,"key_bits":30,"B_ANC":17179869184,"INIT_RES":100000000,"PROBE_RES":274877906944,"N_BUDGET":19587055095861833270972308976002606,"MAX_OVERSHOOT":15000000,"S_CAP":1108063783263232,"C6":1626,"claimed_time_log2":"103.24835","claim_p":2064967,"claim_q":20000,"lo_int_20k":2064966}
def chk(cond, msg):
 if not cond:
  raise RuntimeError(msg)
def rol32(x, n):
 n &= 31
 return ((x << n) | (x >> (32 - n))) & MASK32
def rol64(x, n):
 n &= 63
 return ((x << n) | (x >> (64 - n))) & MASK64 if n else (x & MASK64)
def chi5(b):
 out = 0
 for x in range(5):
  out |= (((b >> x) & 1) ^ ((1 ^ ((b >> ((x + 1) % 5)) & 1)) & ((b >> ((x + 2) % 5)) & 1))) << x
 return out
CHI_TBL = tuple(chi5(u) for u in range(32))
_L_SPEC = tuple((i, i % 5, PI[i], RHO[i], 64 - RHO[i]) for i in range(1, 25))
def keccak_L(a):
 c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
 c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
 c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
 c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
 c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
 m = MASK64
 dd = (
  c4 ^ (((c1 << 1) | (c1 >> 63)) & m),
  c0 ^ (((c2 << 1) | (c2 >> 63)) & m),
  c1 ^ (((c3 << 1) | (c3 >> 63)) & m),
  c2 ^ (((c4 << 1) | (c4 >> 63)) & m),
  c3 ^ (((c0 << 1) | (c0 >> 63)) & m),
 )
 b = [0] * 25
 b[0] = a[0] ^ dd[0]
 for i, xm, dst, sh, rsh in _L_SPEC:
  v = a[i] ^ dd[xm]
  b[dst] = ((v << sh) | (v >> rsh)) & m
 return b
def keccak_chi_iota(b, rc_val):
 a = [0] * 25
 for y in range(0, 25, 5):
  t0, t1, t2, t3, t4 = b[y], b[y + 1], b[y + 2], b[y + 3], b[y + 4]
  a[y] = t0 ^ ((~t1 & MASK64) & t2)
  a[y + 1] = t1 ^ ((~t2 & MASK64) & t3)
  a[y + 2] = t2 ^ ((~t3 & MASK64) & t4)
  a[y + 3] = t3 ^ ((~t4 & MASK64) & t0)
  a[y + 4] = t4 ^ ((~t0 & MASK64) & t1)
 a[0] ^= rc_val
 return a
def keccak_f(st, rounds):
 a = list(st)
 m = MASK64
 for r in range(rounds):
  c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
  c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
  c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
  c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
  c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
  dd = (
   c4 ^ (((c1 << 1) | (c1 >> 63)) & m),
   c0 ^ (((c2 << 1) | (c2 >> 63)) & m),
   c1 ^ (((c3 << 1) | (c3 >> 63)) & m),
   c2 ^ (((c4 << 1) | (c4 >> 63)) & m),
   c3 ^ (((c0 << 1) | (c0 >> 63)) & m),
  )
  b = [0] * 25
  b[0] = a[0] ^ dd[0]
  for i, xm, dst, sh, rsh in _L_SPEC:
   v = a[i] ^ dd[xm]
   b[dst] = ((v << sh) | (v >> rsh)) & m
  for y in (0, 5, 10, 15, 20):
   t0, t1, t2, t3, t4 = b[y], b[y + 1], b[y + 2], b[y + 3], b[y + 4]
   a[y] = t0 ^ ((~t1 & m) & t2)
   a[y + 1] = t1 ^ ((~t2 & m) & t3)
   a[y + 2] = t2 ^ ((~t3 & m) & t4)
   a[y + 3] = t3 ^ ((~t4 & m) & t0)
   a[y + 4] = t4 ^ ((~t0 & m) & t1)
  a[0] ^= RC[r]
 return a
def keccak_L32(st32):
 c = [st32[x] ^ st32[x + 5] ^ st32[x + 10] ^ st32[x + 15] ^ st32[x + 20] for x in range(5)]
 d = [c[(x - 1) % 5] ^ rol32(c[(x + 1) % 5], 1) for x in range(5)]
 b = [0] * 25
 for i in range(25):
  b[PI[i]] = rol32(st32[i] ^ d[i % 5], RHO[i] & 31)
 return b
def keccak_L32_inv(b32):
 st = [0] * 25
 st[0] = 1
 for _ in range(95):
  c = [st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20] for x in range(5)]
  d = [c[(x - 1) % 5] ^ rol32(c[(x + 1) % 5], 1) for x in range(5)]
  for i in range(25):
   st[i] ^= d[i % 5]
 circ = [st[x] ^ (1 if x == 0 else 0) for x in range(5)]
 t = [rol32(b32[PI[i]], (32 - (RHO[i] & 31)) & 31) for i in range(25)]
 c = [t[x] ^ t[x + 5] ^ t[x + 10] ^ t[x + 15] ^ t[x + 20] for x in range(5)]
 d = [0] * 5
 for x in range(5):
  for k in range(5):
   m, ck = circ[(x - k) % 5], c[k]
   while m:
    lsb = m & -m
    d[x] ^= rol32(ck, lsb.bit_length() - 1)
    m ^= lsb
 return tuple((t[i] ^ d[i % 5]) & MASK32 for i in range(25))
def sha3_256_rounds(msg, rounds):
 padded = bytearray(msg)
 padded.append(0x06)
 while len(padded) % 136 != 0:
  padded.append(0x00)
 padded[-1] ^= 0x80
 st = [0] * 25
 for off in range(0, len(padded), 136):
  for i in range(17):
   st[i] ^= int.from_bytes(padded[off + 8 * i:off + 8 * (i + 1)], "little")
  st = keccak_f(st, rounds)
 return b"".join(st[i].to_bytes(8, "little") for i in range(4))
def fold32_lanes(st):
 return [(lane ^ (lane >> 32)) & MASK32 for lane in st]
def gf2_basis(rows):
 basis = {}
 for r in rows:
  v = r
  while v:
   msb = v.bit_length() - 1
   if msb in basis:
    v ^= basis[msb]
   else:
    basis[msb] = v
    break
 return basis
def pack_160(lanes):
 out = 0
 for z in range(32):
  for x in range(5):
   if (lanes[x] >> z) & 1:
    out |= 1 << (5 * z + x)
 return out
def check_w166_membership(b5_fold_lanes, c0_160, v_basis_dict):
 rem = pack_160(b5_fold_lanes) ^ c0_160
 for p in sorted(v_basis_dict.keys(), reverse=True):
  if (rem >> p) & 1:
   rem ^= v_basis_dict[p]
 return rem == 0
def sm64(s):
 s = (s + 0x9E3779B97F4A7C15) & MASK64
 z = ((s ^ (s >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
 z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
 return s, (z ^ (z >> 31)) & MASK64
def derive_r0_and_folded_r2_parities():
 da1 = keccak_L32_inv(LOCKED_dB1)
 drc0 = (RC[0] ^ (RC[0] >> 32)) & MASK32
 drc1 = (RC[1] ^ (RC[1] >> 32)) & MASK32
 dz0 = list(da1)
 dz0[0] ^= drc0
 chk(tuple(keccak_L32(da1)) == LOCKED_dB1, "L32_inv failed")
 pas_r0 = [(y, z) for y in range(5) for z in range(32) if all(((dz0[5 * y + x] >> z) & 1) == 0 for x in range(5))]
 chk(len(pas_r0) == 40, "expected 40 passive R0 rows")
 def ddt_eqs(d_in_lanes, d_out_lanes, rc_idx):
  drc = (RC[rc_idx] ^ rol64(RC[rc_idx], 32)) & MASK32
  eqs, valid_map = [], {}
  for y in range(5):
   for z in range(32):
    din = sum(((d_in_lanes[5 * y + x] >> z) & 1) << x for x in range(5))
    dout = sum((((d_out_lanes[5 * y + x] ^ (drc if (x == 0 and y == 0) else 0)) >> z) & 1) << x for x in range(5))
    if din == 0:
     chk(dout == 0, "passive row nonzero dout")
     continue
    valid = tuple(u for u in range(32) if (CHI_TBL[u] ^ CHI_TBL[u ^ din]) == dout)
    chk(len(valid) > 0, "invalid DDT transition")
    valid_map[(y, z)] = (din, dout, valid)
    piv = {}
    for m in range(1, 32):
     pars = set((m & u).bit_count() & 1 for u in valid)
     if len(pars) == 1:
      v, rv = m, next(iter(pars))
      while v:
       msb = v.bit_length() - 1
       if msb in piv:
        pv, pr = piv[msb]
        v ^= pv
        rv ^= pr
       else:
        piv[msb] = (v, rv)
        eqs.append((y, z, m, next(iter(pars))))
        break
  return eqs, valid_map
 w1_eqs, _ = ddt_eqs(LOCKED_dB1, LOCKED_dA2, 1)
 db2 = keccak_L32(LOCKED_dA2)
 w2_eqs, r2_valid_map = ddt_eqs(db2, LOCKED_dA3, 2)
 db3 = keccak_L32(LOCKED_dA3)
 w3_eqs, r3_valid_map = ddt_eqs(db3, LOCKED_dA4, 3)
 chk(len(w1_eqs) == 141 and len(w2_eqs) == 23 and len(w3_eqs) == 11, "DDT weight mismatch")
 dc2 = [LOCKED_dA2[x] ^ LOCKED_dA2[x + 5] ^ LOCKED_dA2[x + 10] ^ LOCKED_dA2[x + 15] ^ LOCKED_dA2[x + 20] for x in range(5)]
 dd2 = [dc2[(x - 1) % 5] ^ rol32(dc2[(x + 1) % 5], 1) for x in range(5)]
 polar0, folded_r2_indices = [], []
 for ei, (y2, z2, m2, rhs2) in enumerate(w2_eqs):
  a2_m, c_tot, rb2 = [0] * 25, rhs2, 5 * y2
  for x2 in range(5):
   if not ((m2 >> x2) & 1):
    continue
   src_l = PI_SRC[rb2 + x2]
   sx = src_l % 5
   src = (z2 - RHO[src_l] + 64) & 63
   sz = src & 31
   a2_m[src_l] ^= 1 << sz
   xm1, xp1, szm1 = (sx - 1) % 5, (sx + 1) % 5, (sz - 1) & 31
   for yy in range(5):
    a2_m[5 * yy + xm1] ^= 1 << sz
    a2_m[5 * yy + xp1] ^= 1 << szm1
   if sz == 0 and ((dc2[xp1] >> 31) & 1):
    c_tot ^= 1
   if src >= 32 and (((LOCKED_dA2[src_l] ^ dd2[sx]) >> sz) & 1):
    c_tot ^= 1
  tot_hr, possible, b1_lin, extras = 0, True, [0] * 25, []
  for y1 in range(5):
   if not possible:
    break
   rb1 = 5 * y1
   for z1 in range(32):
    gm = sum(((a2_m[rb1 + x1] >> z1) & 1) << x1 for x1 in range(5))
    if not gm:
     continue
    if y1 == 0 and (gm & 1):
     c_tot ^= (RC[1] >> z1) & 1
    din1 = sum(((LOCKED_dB1[rb1 + x1] >> z1) & 1) << x1 for x1 in range(5))
    dout1 = sum((((LOCKED_dA2[rb1 + x1] ^ (drc1 if (x1 == 0 and y1 == 0) else 0)) >> z1) & 1) << x1 for x1 in range(5))
    sols = list(range(32)) if din1 == 0 else [u for u in range(32) if (CHI_TBL[u] ^ CHI_TBL[u ^ din1]) == dout1]
    found_lm, found_lc = -1, 0
    for lm in range(32):
     c0 = ((gm & CHI_TBL[sols[0]]).bit_count() & 1) ^ ((lm & sols[0]).bit_count() & 1)
     if all((((gm & CHI_TBL[u]).bit_count() & 1) ^ ((lm & u).bit_count() & 1)) == c0 for u in sols[1:]):
      found_lm, found_lc = lm, c0
      break
    if found_lm >= 0:
     c_tot ^= found_lc
     for xx in range(5):
      if (found_lm >> xx) & 1:
       b1_lin[rb1 + xx] ^= 1 << z1
     continue
    if tot_hr + 1 > 1:
     possible = False
     break
    seen_h, cands = [], []
    for mf in range(1, 32):
     for rf in range(2):
      sh = [u for u in sols if ((mf & u).bit_count() & 1) == rf]
      if len(sh) * 2 != len(sols):
       continue
      hbits = sum(1 << u for u in sh)
      if hbits in seen_h:
       continue
      for lm in range(32):
       c0 = ((gm & CHI_TBL[sh[0]]).bit_count() & 1) ^ ((lm & sh[0]).bit_count() & 1)
       if all((((gm & CHI_TBL[u]).bit_count() & 1) ^ ((lm & u).bit_count() & 1)) == c0 for u in sh[1:]):
        if len(cands) < 8:
         seen_h.append(hbits)
         cands.append((mf, rf, lm, c0, y1, z1))
        break
    if cands:
     mf, rf, h_lm, h_lc, hy1, hz1 = cands[3]
     em = [0] * 25
     for xx in range(5):
      if (mf >> xx) & 1:
       em[rb1 + xx] ^= 1 << z1
     extras.append((tuple(em), rf, hy1, hz1, mf))
     tot_hr += 1
     c_tot ^= h_lc
     for xx in range(5):
      if (h_lm >> xx) & 1:
       b1_lin[rb1 + xx] ^= 1 << z1
    else:
     possible = False
     break
  if possible:
   for em_t, rf_t, hy1, hz1, mf in extras:
    polar0.append((em_t, rf_t, hy1, hz1, mf))
   polar0.append((tuple(b1_lin), c_tot & 1, -1, -1, 0))
   folded_r2_indices.append(ei)
 chk(len(polar0) == 3 and folded_r2_indices == [8, 18], "expected 3 polar0 eqs & folded [8, 18]")
 chk(w2_eqs[8] == (0, 18, 16, 1) and w2_eqs[18] == (4, 7, 2, 1) and polar0[1][1:] == (1, 0, 15, 2), "folded R2 mismatch")
 r1_live = [[0] * 32 for _ in range(25)]
 for y1, z1, m1, _ in w1_eqs:
  for x1 in range(5):
   if (m1 >> x1) & 1:
    r1_live[5 * y1 + x1][z1] = 1
 for mask25, _, _, _, _ in polar0:
  for l in range(25):
   for z1 in range(32):
    if (mask25[l] >> z1) & 1:
     r1_live[l][z1] = 1
 n_lm31 = 0
 for y0, z0 in pas_r0:
  lm = 0
  for x0 in range(5):
   a1 = [0] * 25
   a1[5 * y0 + x0] = 1 << z0
   b1 = keccak_L32(a1)
   if any(((b1[l] >> z1) & 1) and r1_live[l][z1] for l in range(25) for z1 in range(32)):
    lm |= 1 << x0
  if lm == 31:
   n_lm31 += 1
 chk(n_lm31 == 27, "expected 27 passive R0 rows with lm == 31")
 return da1, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2_indices, r2_valid_map, r3_valid_map
def derive_exact_h2_pmax_and_w166():
 n_tab, max_n = [], []
 for d in range(32):
  cnt = {}
  for b in range(32):
   key = (CHI_TBL[b] & 0xF, CHI_TBL[b ^ d] & 0xF)
   cnt[key] = cnt.get(key, 0) + 1
  n_tab.append(cnt)
  max_n.append(max(cnt.values()))
 p_frac = [[Fraction(sum(v1 * n_tab[d2].get(k, 0) for k, v1 in n_tab[d1].items()), 1024) for d2 in range(32)] for d1 in range(32)]
 db4 = keccak_L32(LOCKED_dA4)
 act_rows, pas_rows = [], []
 for y in range(5):
  for z in range(32):
   pat = sum(((db4[x + 5 * y] >> z) & 1) << x for x in range(5))
   if pat:
    act_rows.append((y, z, pat))
   else:
    pas_rows.append((y, z))
 chk(len(act_rows) == 4 and len(pas_rows) == 156, "unexpected R4 active/passive rows")
 pas_proj = []
 for y, z in pas_rows:
  for x in range(5):
   v = [0] * 25
   v[x + 5 * y] = (1 << z) | (1 << (z + 32))
   b5 = keccak_L(v)
   pas_proj.append(pack_160([w & MASK32 for w in b5]))
 chk(len(gf2_basis(pas_proj)) == 160, "rk_u5 != 160")
 c0_a5 = [0] * 25
 c0_a5[0] = (RC[4] ^ rol64(RC[4], 32)) & MASK32
 v_vecs = []
 for y, z, pat in act_rows:
  outs = sorted(set(CHI_TBL[s] ^ CHI_TBL[s ^ pat] for s in range(32)))
  base_o = min(outs, key=lambda o: (o.bit_count(), o))
  for x in range(5):
   if (base_o >> x) & 1:
    c0_a5[x + 5 * y] ^= 1 << z
  sub = gf2_basis([o ^ base_o for o in outs if o != base_o])
  for bv in sub.values():
   vec = [0] * 25
   for x in range(5):
    if (bv >> x) & 1:
     vec[x + 5 * y] = 1 << z
   v_vecs.append(pack_160(keccak_L32(vec)))
 c0_160 = pack_160(keccak_L32(c0_a5))
 v_basis_dict = gf2_basis(v_vecs)
 chk(len(v_basis_dict) == 6, "dim(V) != 6")
 states = [([0] * 25, Fraction(1, 1))]
 for y, z, pat in act_rows:
  ddt_cnt = {}
  for s in range(32):
   d = CHI_TBL[s] ^ CHI_TBL[s ^ pat]
   ddt_cnt[d] = ddt_cnt.get(d, 0) + 1
  nxt = []
  for st, pr in states:
   for dout, cv in ddt_cnt.items():
    st2 = st[:]
    for x in range(5):
     if (dout >> x) & 1:
      st2[x + 5 * y] ^= 1 << z
    nxt.append((st2, pr * Fraction(cv, 32)))
  states = nxt
 coset_prob = {}
 for st, pr in states:
  st2 = st[:]
  st2[0] ^= c0_a5[0]
  pt = pack_160(keccak_L32(st2))
  coset_prob[pt] = coset_prob.get(pt, Fraction(0, 1)) + pr
 chk(len(coset_prob) == 64 and all(v == Fraction(1, 64) for v in coset_prob.values()), "64 cosets not uniform")
 items = [(pt, [(pt >> (5 * z)) & 0x1F for z in range(32)], pr) for pt, pr in coset_prob.items()]
 c_coll_exact = Fraction(0, 1)
 p_max_ub = Fraction(0, 1)
 for i, (_, s1, pr1) in enumerate(items):
  pd, mx = Fraction(1, 1), Fraction(1, 1)
  for z in range(32):
   pd *= p_frac[s1[z]][s1[z]]
   mx *= Fraction(max_n[s1[z]], 32)
  c_coll_exact += pr1 * pr1 * pd
  p_max_ub += pr1 * mx
  for j in range(i + 1, len(items)):
   _, s2, pr2 = items[j]
   cr = Fraction(1, 1)
   for z in range(32):
    cr *= p_frac[s1[z]][s2[z]]
    if cr == 0:
     break
   c_coll_exact += 2 * pr1 * pr2 * cr
 with localcontext() as ctx:
  ctx.prec = 80
  ln2 = Decimal(2).ln()
  c_dec = Decimal(c_coll_exact.numerator) / Decimal(c_coll_exact.denominator)
  pm_dec = Decimal(p_max_ub.numerator) / Decimal(p_max_ub.denominator)
  h2_dec = -c_dec.ln() / ln2
  hinf_dec = -pm_dec.ln() / ln2
  chk(abs(h2_dec - Decimal("145.85379679710465")) < Decimal("1e-9"), "H2 mismatch")
  chk(h2_dec < Decimal(CERT_PARAMS["H2_cons"]) and hinf_dec >= Decimal("133.9231844029"), "H2/Hinf bound failed")
  h2_full, hinf_lb = float(h2_dec), float(hinf_dec)
 return round(h2_full, 12), round(hinf_lb, 9), c_coll_exact, p_max_ub, c0_160, v_basis_dict, act_rows, items, p_frac
def trace_block2_states(msg_bytes):
 chk(len(msg_bytes) == 271, "expected 271B message")
 st = [0] * 25
 for i in range(17):
  st[i] ^= int.from_bytes(msg_bytes[8 * i:8 * (i + 1)], "little")
 st = keccak_f(st, 6)
 b2 = bytearray(msg_bytes[136:]) + b"\x86"
 for i in range(17):
  st[i] ^= int.from_bytes(b2[8 * i:8 * (i + 1)], "little")
 a = list(st)
 rounds_fold, b1_lo, b5_fold = [], None, None
 for r in range(6):
  b = keccak_L(a)
  if r == 1:
   b1_lo = tuple(w & MASK32 for w in b)
  elif r == 5:
   b5_fold = tuple(fold32_lanes(b))
  a = keccak_chi_iota(b, RC[r])
  rounds_fold.append(tuple(fold32_lanes(a)))
 return rounds_fold, b1_lo, b5_fold
def verify_witnesses(da1_expected, polar0, c0_160, v_basis_dict):
 chk(sha3_256_rounds(b"", 24).hex() == NIST_24R_EMPTY, "NIST 24r empty KAT mismatch")
 chk(sha3_256_rounds(b"abc", 24).hex() == NIST_24R_ABC, "NIST 24r abc KAT mismatch")
 def check_polar0_on_b1(b1_lo):
  for mask25, rhs, _, _, _ in polar0:
   chk((sum((b1_lo[i] & mask25[i]).bit_count() for i in range(25)) & 1) == rhs, "polar0 violation")
 dp1, dp2 = bytes.fromhex(DP_M1_HEX), bytes.fromhex(DP_M2_HEX)
 chk(len(dp1) == 271 and len(dp2) == 271 and dp1 != dp2 and dp1[:32] != dp2[:32], "invalid VOW DP pair")
 for m in (dp1, dp2):
  rf, b1_lo, _ = trace_block2_states(m)
  chk(rf[0] == da1_expected and rf[1] == LOCKED_dA2, "VOW DP message missed dA1/LOCKED_dA2")
  check_polar0_on_b1(b1_lo)
 dd1, dd2 = sha3_256_rounds(dp1, 6), sha3_256_rounds(dp2, 6)
 chk(((int.from_bytes(dd1, "little") ^ int.from_bytes(dd2, "little")) & ((1 << DP_PREFIX_BITS) - 1)) == 0, "DP 12b prefix mismatch")
 exp_hw0 = sum(w.bit_count() for w in da1_expected)
 seen_a3_x = set()
 for mhex, dhex, _, _ in V5_A3_WITNESSES:
  mb = bytes.fromhex(mhex)
  chk(len(mb) == 271 and sha3_256_rounds(mb, 6).hex() == dhex, "A3 witness digest mismatch")
  seen_a3_x.add(mb[:32])
  rf, b1_lo, _ = trace_block2_states(mb)
  chk(rf[0] == da1_expected and rf[1] == LOCKED_dA2 and rf[2] == LOCKED_dA3, "A3 witness missed trail")
  check_polar0_on_b1(b1_lo)
  chk([sum(w.bit_count() for w in r) for r in rf[:3]] == [exp_hw0, 122, 6], "unexpected A3 weights")
 chk(len(seen_a3_x) == len(V5_A3_WITNESSES), "A3 witnesses must have distinct walk states")
 seen_a4_x = set()
 for mhex, dhex, _, _ in A4_PRODUCTION_WITNESSES:
  mb = bytes.fromhex(mhex)
  chk(len(mb) == 271 and sha3_256_rounds(mb, 6).hex() == dhex, "A4 witness digest mismatch")
  seen_a4_x.add(mb[:32])
  rf, b1_lo, b5_fold = trace_block2_states(mb)
  chk(rf[0] == da1_expected and rf[1] == LOCKED_dA2 and rf[2] == LOCKED_dA3 and rf[3] == LOCKED_dA4, "A4 missed trail")
  check_polar0_on_b1(b1_lo)
  chk(check_w166_membership(b5_fold, c0_160, v_basis_dict), "A4 witness violated W_166")
  chk([sum(w.bit_count() for w in r) for r in rf[:4]] == [exp_hw0, 122, 6, 4], "unexpected A4 weights")
 chk(len(seen_a4_x) == len(A4_PRODUCTION_WITNESSES), "A4 witnesses must have distinct walk states")
 return {"nist_kat": 1, "a3_6cpC_ok": len(V5_A3_WITNESSES), "a4_w166_ok": len(A4_PRODUCTION_WITNESSES)}
def verify_anf_and_live_transitions(seed_hex, c0_160, v_basis_dict, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2, r2_valid_map, r3_valid_map, act_r4_rows, coset_items, p_frac):
 def bits_of(mask):
  out, m = [], mask
  while m:
   lsb = m & -m
   out.append(lsb.bit_length() - 1)
   m ^= lsb
  return out
 def build_b1_subspace_and_anf(include_polar0):
  sys_rows = []
  for y, z, m, rhs in w1_eqs:
   lhs = 0
   for x in range(5):
    if (m >> x) & 1:
     lhs |= 1 << (32 * (5 * y + x) + z)
   sys_rows.append(lhs | (rhs << 800))
  if include_polar0:
   for mask25, rhs, _, _, _ in polar0:
    lhs = 0
    for lane in range(25):
     for bz in bits_of(mask25[lane]):
      lhs |= 1 << (32 * lane + bz)
    sys_rows.append(lhs | (rhs << 800))
  pivs = {}
  for row in sys_rows:
   v = row
   while v & ((1 << 800) - 1):
    msb = (v & ((1 << 800) - 1)).bit_length() - 1
    if msb in pivs:
     v ^= pivs[msb]
    else:
     pivs[msb] = v
     break
   if (v & ((1 << 800) - 1)) == 0:
    chk((v >> 800) == 0, "inconsistent R1 system")
  for p in sorted(pivs):
   vp = pivs[p]
   for q in list(pivs):
    if q != p and ((pivs[q] >> p) & 1):
     pivs[q] ^= vp
  lin_b1 = [((pivs[v] & ((1 << 800) - 1)) ^ (1 << v)) if v in pivs else (1 << v) for v in range(800)]
  con_b1 = [((pivs[v] >> 800) & 1) if v in pivs else 0 for v in range(800)]
  eq_masks, need_a2 = [], [0] * 25
  for y, z, m, rhs in w2_eqs:
   m_lo, m_hi = [0] * 25, [0] * 25
   for x in range(5):
    if not ((m >> x) & 1):
     continue
    src_l = PI_SRC[5 * y + x]
    sx = src_l % 5
    xm1, xp1 = (sx - 1) % 5, (sx + 1) % 5
    b = (z - RHO[src_l]) & 63
    bm1 = (b - 1) & 63
    for ll, bb in [(src_l, b)] + [(5 * yy + xm1, b) for yy in range(5)] + [(5 * yy + xp1, bm1) for yy in range(5)]:
     if bb < 32:
      m_lo[ll] ^= 1 << bb
     else:
      m_hi[ll] ^= 1 << (bb - 32)
   for ll in range(25):
    need_a2[ll] |= m_lo[ll] | m_hi[ll]
   eq_masks.append((m_lo, m_hi, rhs))
  mon_id = {}
  a2_q = [[0] * 32 for _ in range(25)]
  a2_l = [[0] * 32 for _ in range(25)]
  a2_clo = [[0] * 32 for _ in range(25)]
  a2_chi = [[0] * 32 for _ in range(25)]
  for lane in range(25):
   if not need_a2[lane]:
    continue
   y, x = divmod(lane, 5)
   for z in bits_of(need_a2[lane]):
    base = [32 * (5 * y + xx) + z for xx in range(5)]
    l0, c0 = lin_b1[base[x]], con_b1[base[x]]
    l1, c1t = lin_b1[base[(x + 1) % 5]], 1 ^ con_b1[base[(x + 1) % 5]]
    l2, c2 = lin_b1[base[(x + 2) % 5]], con_b1[base[(x + 2) % 5]]
    lcur = l0 ^ (l1 & l2) ^ (l1 if c2 else 0) ^ (l2 if c1t else 0)
    con_lo = c0 ^ (c1t & c2) ^ (((RC[1] >> z) & 1) if (x == 0 and y == 0) else 0)
    qcur, s1, s2 = 0, bits_of(l1), bits_of(l2)
    for a in s1:
     for b in s2:
      if a != b:
       pair = (a, b) if a < b else (b, a)
       mid = mon_id.setdefault(pair, len(mon_id))
       qcur ^= 1 << mid
    a2_q[lane][z], a2_l[lane][z], a2_clo[lane][z], a2_chi[lane][z] = qcur, lcur, con_lo, con_lo ^ ((LOCKED_dA2[lane] >> z) & 1)
  qrows, qlc = [], []
  for m_lo, m_hi, rhs in eq_masks:
   eq_q = eq_l = 0
   eq_c = rhs
   for ll in range(25):
    for bz in bits_of(m_lo[ll] ^ m_hi[ll]):
     eq_q ^= a2_q[ll][bz]
     eq_l ^= a2_l[ll][bz]
    for bz in bits_of(m_lo[ll]):
     eq_c ^= a2_clo[ll][bz]
    for bz in bits_of(m_hi[ll]):
     eq_c ^= a2_chi[ll][bz]
   qrows.append(eq_q)
   qlc.append((eq_q, eq_l, eq_c))
  return pivs, qrows, qlc
 piv141, qrows141, _ = build_b1_subspace_and_anf(False)
 chk(len(piv141) == 141 and len(gf2_basis(qrows141)) == 22, "unfolded R1/R2 qrank mismatch")
 pivs, _, qlc144 = build_b1_subspace_and_anf(True)
 chk(len(pivs) == 144, "folded R1+polar0 rank != 144")
 rem_q144 = []
 for ei, (eq_q, eq_l, eq_c) in enumerate(qlc144):
  if ei in folded_r2:
   chk(eq_q == 0 and eq_l == 0 and eq_c == 0, "folded R2 eq nonzero")
  else:
   rem_q144.append(eq_q)
 chk(len(rem_q144) == 21 and len(gf2_basis(rem_q144)) == 21, "remaining 21 R2 qrank != 21")
 free_cols = [c for c in range(800) if c not in pivs]
 b1_base = sum((1 << p) for p, vp in pivs.items() if (vp >> 800) & 1)
 free_vecs = [((1 << fc) | sum((1 << p) for p, vp in pivs.items() if (vp >> fc) & 1)) for fc in free_cols]
 rng = int.from_bytes(hashlib.sha256(f"{seed_hex}:b1_joint".encode("ascii")).digest()[:8], "little")
 n_b1 = 2048
 rem_indices = [ei for ei in range(len(w2_eqs)) if ei not in folded_r2]
 r2_cnt = [0] * len(w2_eqs)
 blk7_hits = [0, 0, 0]
 er2_6_pass = 0
 er2_spec = ((7,), (1,), (9,), (7, 12), (1, 22), (11,))
 for i in range(n_b1):
  b1_vec = b1_base
  for w_idx in range(11):
   rng, rw = sm64(rng)
   base_f = 64 * w_idx
   lim = min(64, len(free_vecs) - base_f)
   for b in range(lim):
    if (rw >> b) & 1:
     b1_vec ^= free_vecs[base_f + b]
  b1_64 = [0] * 25
  for lane in range(25):
   lo = (b1_vec >> (32 * lane)) & MASK32
   b1_64[lane] = lo | ((lo ^ LOCKED_dB1[lane]) << 32)
  a2_64 = keccak_chi_iota(b1_64, RC[1])
  if i < 8:
   chk(tuple(fold32_lanes(a2_64)) == LOCKED_dA2, "conditioned B1 missed LOCKED_dA2")
  b2 = keccak_L(a2_64)
  sat_mask = 0
  for ei, (y, z, m, rhs) in enumerate(w2_eqs):
   u = sum(((b2[5 * y + x] >> z) & 1) << x for x in range(5))
   if ((m & u).bit_count() & 1) == rhs:
    r2_cnt[ei] += 1
    sat_mask |= 1 << ei
  for bi in range(3):
   if all((sat_mask >> rem_indices[7 * bi + k]) & 1 for k in range(7)):
    blk7_hits[bi] += 1
  if all(sum(((sat_mask >> idx) & 1) ^ 1 for idx in grp) % 2 == 0 for grp in er2_spec):
   er2_6_pass += 1
 for fei in folded_r2:
  chk(r2_cnt[fei] == n_b1, "folded R2 eq failed")
 r2_max_dev = max(abs(r2_cnt[ei] - (n_b1 // 2)) for ei in rem_indices)
 chk(r2_max_dev <= 160 and all(2 <= h <= 42 for h in blk7_hits) and 10 <= er2_6_pass <= 64, "R2/Early-R2 check out of range")
 rc2_lo = RC[2] & MASK32
 seen_da4 = set()
 hits_4cp = 0
 r3_active_rows = sorted(r3_valid_map.keys())
 for _ in range(16384):
  a3_lo = [0] * 25
  for y in range(5):
   rng, r0 = sm64(rng)
   rng, r1 = sm64(rng)
   rng, r2w = sm64(rng)
   bits = r0 | (r1 << 64) | (r2w << 128)
   l0 = l1 = l2 = l3 = l4 = 0
   for z in range(32):
    info = r2_valid_map.get((y, z))
    xv = info[2][(bits >> (5 * z)) & (len(info[2]) - 1)] if info is not None else ((bits >> (5 * z)) & 31)
    ov = CHI_TBL[xv]
    if ov & 1: l0 |= 1 << z
    if ov & 2: l1 |= 1 << z
    if ov & 4: l2 |= 1 << z
    if ov & 8: l3 |= 1 << z
    if ov & 16: l4 |= 1 << z
   a3_lo[5 * y], a3_lo[5 * y + 1], a3_lo[5 * y + 2], a3_lo[5 * y + 3], a3_lo[5 * y + 4] = l0, l1, l2, l3, l4
  a3_lo[0] ^= rc2_lo
  b3_lo = keccak_L32(a3_lo)
  sig = 0
  ok4 = True
  for ri, (y, z) in enumerate(r3_active_rows):
   din, dout_tgt, _ = r3_valid_map[(y, z)]
   x3 = sum(((b3_lo[5 * y + x] >> z) & 1) << x for x in range(5))
   do3 = CHI_TBL[x3] ^ CHI_TBL[x3 ^ din]
   sig |= do3 << (5 * ri)
   if do3 != dout_tgt:
    ok4 = False
  seen_da4.add(sig)
  if ok4:
   hits_4cp += 1
 chk(len(seen_da4) >= 2020 and 1 <= hits_4cp <= 28, "R2->R3->dA4 joint check failed")
 active_zs = [z for z in range(32) if any(s[z] != 0 for _, s, _ in coset_items)][:3]
 chk(len(active_zs) == 3, "expected >= 3 active z columns")
 c_sub24 = Fraction(0, 1)
 for i, (_, s1, pr1) in enumerate(coset_items):
  pd = Fraction(1, 1)
  for z in active_zs:
   pd *= p_frac[s1[z]][s1[z]]
  c_sub24 += pr1 * pr1 * pd
  for j in range(i + 1, len(coset_items)):
   _, s2, pr2 = coset_items[j]
   cr = Fraction(1, 1)
   for z in active_zs:
    cr *= p_frac[s1[z]][s2[z]]
   c_sub24 += 2 * pr1 * pr2 * cr
 c_sub24_flt = float(c_sub24)
 chk(c_sub24_flt > 16.0 / float(1 << 24), "W_166 sub24 amplification too low")
 n_r3 = 2048
 r4_basis = {}
 r4_hist = [[0] * 32 for _ in range(4)]
 dig12_hist = [0] * 4096
 sub24_hist = {}
 db3_32 = keccak_L32(LOCKED_dA3)
 for _ in range(n_r3):
  b3_64 = [0] * 25
  for y in range(5):
   rng, r0 = sm64(rng)
   rng, r1 = sm64(rng)
   rng, r2w = sm64(rng)
   bits = r0 | (r1 << 64) | (r2w << 128)
   for z in range(32):
    info = r3_valid_map.get((y, z))
    xv = info[2][(bits >> (5 * z)) & (len(info[2]) - 1)] if info is not None else ((bits >> (5 * z)) & 31)
    for x in range(5):
     if (xv >> x) & 1:
      b3_64[5 * y + x] |= 1 << z
  for lane in range(25):
   lo = b3_64[lane]
   b3_64[lane] = lo | ((lo ^ db3_32[lane]) << 32)
  a4_64 = keccak_chi_iota(b3_64, RC[3])
  b4_64 = keccak_L(a4_64)
  vec20 = 0
  for ri, (ry, rz, _) in enumerate(act_r4_rows):
   u5 = sum(((b4_64[5 * ry + rx] >> rz) & 1) << rx for rx in range(5))
   r4_hist[ri][u5] += 1
   vec20 |= u5 << (5 * ri)
  v = vec20
  while v:
   msb = v.bit_length() - 1
   if msb in r4_basis:
    v ^= r4_basis[msb]
   else:
    r4_basis[msb] = v
    break
  b5_64 = keccak_L(keccak_chi_iota(b4_64, RC[4]))
  chk(check_w166_membership(fold32_lanes(b5_64), c0_160, v_basis_dict), "R3->4cp_A4 violated W_166")
  a6_64 = keccak_chi_iota(b5_64, RC[5])
  dig12_hist[a6_64[0] & 0xFFF] += 1
  sig24 = 0
  for zi, z in enumerate(active_zs):
   lo4 = sum(((a6_64[x] >> z) & 1) << x for x in range(4))
   hi4 = sum(((a6_64[x] >> (z + 32)) & 1) << x for x in range(4))
   sig24 |= (lo4 | (hi4 << 4)) << (8 * zi)
  sub24_hist[sig24] = sub24_hist.get(sig24, 0) + 1
 exp_r4_bin = n_r3 / 32.0
 chk(len(r4_basis) == 20 and all(min(h) > 0 for h in r4_hist), "R3->B4 rank < 20")
 chk(max(sum((c - exp_r4_bin) ** 2 / exp_r4_bin for c in h) for h in r4_hist) < 85.0, "R3->B4 chi2 high")
 emp_pairs12 = sum(c * (c - 1) // 2 for c in dig12_hist)
 exp_pairs12 = (n_r3 * (n_r3 - 1) // 2) / 4096.0
 chk(abs(emp_pairs12 - exp_pairs12) <= 220 and sum(1 for c in dig12_hist if c > 0) >= 1420, "W_166 12b anomaly")
 sub24_colls = sum(c * (c - 1) // 2 for c in sub24_hist.values())
 exp_sub24 = (n_r3 * (n_r3 - 1) // 2) * c_sub24_flt
 chk(0.35 * exp_sub24 <= sub24_colls <= 2.10 * exp_sub24 + 12.0, "W_166 sub24 collision mismatch")
 return {"r2_max_dev": r2_max_dev, "r2r3_distinct_da4": len(seen_da4), "r2r3_4cp_hits": hits_4cp, "r3r4_rank20": len(r4_basis), "w166_sub24_colls": sub24_colls}
def vow_mix_dp_py(x, dp_salt):
 st = [0] * 25
 for i in range(4):
  st[i] = x[i] & MASK64
  st[4 + i] = dp_salt[i] & MASK64
 st[8] = 0x2026121144504D58
 st = keccak_f(st, 6)
 return st[0], st[1], st[2], st[3]
def verify_vow_mechanics_and_wordram_audit():
 dp_mask = (0, MASK64, 0x3, 0)
 slot_mask = (0xFFFF, 0, 0, 0)
 tag_mask = (0, 0, 0, 0x3FFFFFFF)
 for i in range(4):
  chk((dp_mask[i] & slot_mask[i]) == 0 and (dp_mask[i] & tag_mask[i]) == 0 and (slot_mask[i] & tag_mask[i]) == 0, "VOW masks overlap")
 dp_salt = (0x0123456789ABCDEF, 0xFEDCBA9876543210, 0x243F6A8885A308D3, 0x13198A2E03707344)
 tbl_bytes = bytearray(65536 * 6)
 def load48(sl):
  off = (sl << 2) + (sl << 1)
  return int.from_bytes(tbl_bytes[off:off + 6], "little")
 def store48(sl, tid, t30):
  v = (1 << 47) | ((tid & 0x1FFFF) << 30) | (t30 & 0x3FFFFFFF)
  off = (sl << 2) + (sl << 1)
  tbl_bytes[off:off + 6] = v.to_bytes(6, "little")
 filled_slots = []
 for k in range(64):
  x = ((0x202612155A000000 + k) ^ dp_salt[0], 0x9E3779B97F4A7C15 ^ (k << 17), 0x94D049BB133111EB ^ (k << 33), 0x517CC1B727220A95 ^ (k << 7))
  m = vow_mix_dp_py(x, dp_salt)
  sl = m[0] & 65535
  t30 = m[3] & 0x3FFFFFFF
  if k == 32:
   sl = filled_slots[0]
  while load48(sl) & (1 << 47):
   sl = (sl + 1) & 65535
  store48(sl, k + 1, t30)
  e = load48(sl)
  chk(((e >> 47) & 1) == 1 and ((e >> 30) & 0x1FFFF) == (k + 1) and (e & 0x3FFFFFFF) == t30, "48b DP round-trip failed")
  filled_slots.append(sl)
 chk(len(set(filled_slots)) == 64, "zero-eviction linear probing collision")
 tmasks = (0x00000000FFFFFFFF, 0x0000FFFF0000FFFF, 0x00FF00FF00FF00FF, 0x0F0F0F0F0F0F0F0F, 0x3333333333333333, 0x5555555555555555)
 j = 32
 for ms in tmasks:
  chk((ms >> (64 - j)) == 0, "transpose64x256 top-j mask nonzero")
  j >>= 1
 rng = 0x20261215CAFEBABE
 mat = []
 for _ in range(64):
  v256 = 0
  for w in range(4):
   rng, rv = sm64(rng)
   v256 |= rv << (64 * w)
  mat.append(v256)
 orig = list(mat)
 m256_all = [sum(ms << (64 * w) for w in range(4)) for ms in tmasks]
 j = 32
 for s_idx in range(6):
  mm = m256_all[s_idx]
  step = j << 1
  for k in range(0, 64, step):
   for i in range(j):
    t = ((mat[k + i] >> j) ^ mat[k + i + j]) & mm
    mat[k + i + j] ^= t
    mat[k + i] ^= (t << j)
  j >>= 1
 for w in range(4):
  for r in range(64):
   for c in range(64):
    chk(((mat[r] >> (64 * w + c)) & 1) == ((orig[c] >> (64 * w + r)) & 1), "transpose64x256 bit mismatch")
 run_salt = (0x123456789ABCDEF0, 0x0FEDCBA987654321, 0x3141592653589793, 0x2718281828459045)
 x_t = (0xA5A5A5A55A5A5A5A, 0x1122334455667788, 0x99AABBCCDDEEFF00, 0x0102030405060708)
 a0_base = [0] * 25
 a0_base[0:4], a0_base[4], a0_base[5:9] = list(x_t), 0x100, list(run_salt)
 b0_base = keccak_L(a0_base)
 var_b = [[0] * 64 for _ in range(25)]
 for y in range(5):
  for sx in (0, 3):
   sl = 5 * y + sx
   dl, rl = PI[sl], RHO[sl]
   for k in range(8):
    var_b[dl][(k + (1 if sx == 3 else 0) + rl) & 63] = k + 1
 dl4, rl4 = PI[4], RHO[4]
 for k in range(8):
  var_b[dl4][(k + rl4) & 63] = k + 1
 chk(sum(1 for l in range(25) for z in range(64) if var_b[l][z]) == 88, "R0 varying bits != 88")
 for off in (0, 1, 2, 4, 8, 16, 32, 64, 128, 85, 170, 255):
  st_ref = list(a0_base)
  st_ref[4] |= off
  st_ref = keccak_f(st_ref, 6)
  b0_pr = list(b0_base)
  for l in range(25):
   for z in range(64):
    vb = var_b[l][z]
    if vb and ((off >> (vb - 1)) & 1):
     b0_pr[l] ^= 1 << z
  a_pr = keccak_chi_iota(b0_pr, RC[0])
  for rr in range(1, 5):
   a_pr = keccak_chi_iota(keccak_L(a_pr), RC[rr])
  b5_pr = keccak_L(a_pr)
  a6_cap = keccak_chi_iota([0] * 15 + b5_pr[15:25], RC[5])[17:25]
  chk(a6_cap == st_ref[17:25], "pruned M1 R0/R5 mismatch vs scalar Keccak")
 kernel_ratios = (
  Fraction(1626, 6 * 271),       # keccak_f1600_6r: 1.000x
  Fraction(1626 + 32 + 24, 1626 + 22 + 18), # vow_mix_dp (incl. ops_add self-charge): 1.010x
  Fraction(20, 16),              # vow_dp_load48+store48 payload (excl. ops_add): 1.250x
  Fraction(2304 + 24, 2112 + 18),# transpose64x256 (incl. ops_add self-charge): 1.093x
  Fraction(6, 5),                # er2_m4ri6_eval ci=0 (2 W256 + 4 scalar vs 5 semantic): 1.200x
  Fraction(4, 4),                # er2_m4ri6_eval ci>=1 branchless chunk (2 W256 + 2 scalar vs 4 semantic): 1.000x
  Fraction(20, 14),              # g_ylut8 + zlut4 leaf back-sub: 1.429x
  Fraction(12032 + 48, 10880 + 36), # compute_m1_batch256 pruned R5+cap (incl. ops_add): 1.107x
  Fraction(24, 18),              # ops_add hot path (24 charged vs <=18 literal -Os x86-64 insns): 1.333x
  Fraction(28, 20),              # ops_add slow abort path (28 charged vs <=20 literal insns): 1.400x
  Fraction(80, 56),              # ops_refresh_limit + caller u128 min/add/sub (80 vs <=56 insns): 1.429x
  Fraction(24, 20),              # ops_check_ge + caller call/spent sub (24 vs <=20 insns): 1.200x
  Fraction(48, 36),              # v5 fused 2-quad leaf ri=0 (48 W256 charged vs 36 semantic): 1.333x
  Fraction(28, 16),              # v5 fused 2-quad leaf ri>0 1-qtr (28 W256 charged vs 16 semantic): 1.750x
  Fraction(82, 52),              # v5 fused 2-quad leaf ri>0 4-qtr (82 W256 charged vs 52 semantic): 1.577x
 )
 chk(min(kernel_ratios) >= Fraction(1, 1), "WordRAM256 / self-charging counter undercharge")
 nb, ov, c6 = CERT_PARAMS["N_BUDGET"], CERT_PARAMS["MAX_OVERSHOOT"], CERT_PARAMS["C6"]
 cp, cq, lo20k = CERT_PARAMS["claim_p"], CERT_PARAMS["claim_q"], CERT_PARAMS["lo_int_20k"]
 chk(pow(nb + ov, cq) < (pow(c6, cq) << cp) and (pow(c6, cq) << lo20k) <= pow(nb, cq), "exact power time_log2 cert failed")
 u = CERT_PARAMS["U"]
 chk(CERT_PARAMS["PROBE_RES"] == 64 * u * u and CERT_PARAMS["PROBE_RES"] >= 34 * u * u + 3480 * u, "probing reserve insufficient")
 return {"wordram_audit_ok": 1, "power_cert_ok": 1, "transpose_m1_ok": 1}
def verify_cert_200(c_coll_exact, p_max_ub):
 p = CERT_PARAMS
 s_words, u_slots, m_cap = p["S"], p["U"], p["M_cap"]
 m_eff, e_walk, e_tot, dt, lrc, j_ck, w_st = p["M_eff"], p["E_walk"], p["E_tot"], p["DT"], p["LRC"], p["J"], p["W"]
 key_bits, th_bits = p["key_bits"], p["theta_den_bits"]
 chk(u_slots == 65536 and m_cap == 44000 and s_words == 12288 and j_ck * w_st == lrc, "VOW param mismatch")
 chk(e_walk == m_eff + lrc and e_tot == e_walk + 3 * lrc + 2, "E_walk/E_tot mismatch")
 with localcontext() as ctx:
  ctx.prec = 200
  one, two = Decimal(1), Decimal(2)
  ln2 = two.ln()
  m_dom = (Decimal(p["H2_cons"]) * ln2).exp().next_plus()
  c_exact_d = Decimal(c_coll_exact.numerator) / Decimal(c_coll_exact.denominator)
  pmax_hi = (Decimal(p_max_ub.numerator) / Decimal(p_max_ub.denominator)).next_plus()
  chk(one / c_exact_d <= m_dom and Decimal(e_walk) * pmax_hi < Decimal("1e-18"), "M_dom / heavy-atom check failed")
  two_m = two * m_dom
  ew_d, u_d, mc_d, w_d, lrc_d = Decimal(e_walk), Decimal(u_slots), Decimal(m_cap), Decimal(w_st), Decimal(lrc)
  th = Decimal(dt) / Decimal(1 << th_bits)
  lnq = (one - th).ln()
  r = (w_d * lnq).exp()
  omr, qp, pcov = one - r, one, Decimal(0)
  for j in range(1, j_ck + 1):
   nj = ew_d - Decimal(j) * w_d
   if nj > one:
    pcov += qp * omr * (one - (-nj * (nj - one) / two_m).exp())
   qp *= r
  mu_dp = ew_d * th
  chk(mc_d > mu_dp, "M_cap <= mu_dp")
  f2 = (-mu_dp + mc_d * (one + (mu_dp / mc_d).ln())).exp()
  f3 = mc_d / (th * th * m_dom)
  start_rep = two * mc_d * (ew_d + Decimal(4)) / m_dom
  # Exact discrete sum <= 0.5*M_cap + 0.5*U^2*(1/(U-M_cap) - 1/U + 1/(U-M_cap)^2) = 88,952.6243 (exact discrete = 88,945.93)
  u_rem = Decimal(u_slots - m_cap)
  s_lp_ub = (mc_d + u_d * u_d * (one / u_rem - one / u_d + one / (u_rem * u_rem))) / two
  tag30 = s_lp_ub / Decimal(1 << key_bits)
  f5 = one / Decimal(1 << 500)
  qlrc = (lrc_d * lnq).exp()
  em = ew_d / m_dom
  dist_fac = (one - em) ** (-m_cap)
  f6 = mc_d * qlrc * dist_fac
  delta_c = mc_d * ew_d / m_dom + (ew_d * ew_d * th) / two_m + (mc_d * mc_d) / (two * th * m_dom)
  chk(delta_c < one / Decimal(1 << 50), "Delta_c >= 2^-50")
  f_lem = ((dist_fac / (one - delta_c)) - one).next_plus() * (one + f6)
  f_num = one / Decimal(1 << 60)
  f_budget = one / Decimal(1 << 500)
  h_walk = two * Decimal("0.005") * Decimal("0.005") * ew_d / Decimal(4 * 512 * 512)
  h_repl = two * Decimal("0.005") * Decimal("0.005") * Decimal(3 * lrc) / Decimal(4 * 512 * 512)
  chk(h_walk > Decimal(500) * ln2 and h_repl > Decimal(500) * ln2 and p["N_BUDGET"] < (1 << 128), "Hoeffding / 128b check failed")
  tl2 = (Decimal(p["N_BUDGET"] + p["MAX_OVERSHOOT"]) / Decimal(p["C6"])).ln() / ln2
  chk(tl2 <= Decimal(p["claimed_time_log2"]), "time_log2 exceeds claim")
  base_sub = (
   f2.next_plus() + f3.next_plus() + start_rep.next_plus() + tag30.next_plus()
   + f5.next_plus() + f6.next_plus() + f_lem.next_plus() + f_num.next_plus() + f_budget.next_plus()
  )
  union_lo = (pcov.next_minus() - (base_sub + Decimal("0.0001").next_plus())).next_minus()
  union_lo_1e3 = (pcov.next_minus() - (base_sub + Decimal("0.001").next_plus())).next_minus()
  chk(union_lo >= Decimal("0.3939") and union_lo_1e3 >= Decimal("0.3930"), "union_lower margin failed")
  pf_lo = float(int(union_lo * Decimal(1000000))) / 1000000.0
 return pf_lo
def ideal_vow_12bit_cdf_table(max_t=400):
 rng = 0x20261215C0A1BEEF
 samples = []
 for _ in range(1024):
  f_map, dp_flg = {}, {}
  def step_id(u):
   nonlocal rng
   v = f_map.get(u)
   if v is None:
    rng, r0 = sm64(rng)
    v = r0 & 0xFFF
    f_map[u] = v
    dp_flg[u] = 1 if ((r0 >> 12) & 3) == 0 else 0
   return v
  dp_seen, steps, found = {}, 0, False
  for tid in range(1, 513):
   rng, rs = sm64(rng)
   cur = st0 = rs & 0xFFF
   for ln in range(1, 29):
    cur = step_id(cur)
    steps += 1
    step_id(cur)
    if dp_flg[cur]:
     prev = dp_seen.get(cur)
     if prev is None:
      dp_seen[cur] = (tid, st0, ln)
     else:
      _, pst0, pln = prev
      if pst0 != st0:
       ca, cb = pst0, st0
       for _ in range(max(0, pln - ln)):
        ca = step_id(ca)
       for _ in range(max(0, ln - pln)):
        cb = step_id(cb)
       if ca != cb:
        samples.append(steps)
        found = True
     break
   if found:
    break
 cdf = [0.0] * (max_t + 1)
 samples.sort()
 n_s, idx = float(len(samples)), 0
 for t in range(1, max_t + 1):
  while idx < len(samples) and samples[idx] <= t:
   idx += 1
  cdf[t] = idx / n_s
 return cdf
def run_salted_vow_12bit_trial(trial_id, seed_hex, bit_shift, used_pairs):
 if bit_shift == 0 and trial_id == 0:
  ma, mb = bytes.fromhex(DP_M1_HEX), bytes.fromhex(DP_M2_HEX)
  pair = (ma, mb) if ma < mb else (mb, ma)
  used_pairs.add(pair)
  return ma, mb, DP_EVALS
 pad16 = 0x86 << 56
 for salt_try in range(8):
  hs = hashlib.sha512(f"vow12v5:{bit_shift}:{trial_id}:{salt_try}:{seed_hex}".encode("ascii")).digest()
  run_salt = tuple(int.from_bytes(hs[8 * i:8 * i + 8], "little") for i in range(4))
  dp_salt = tuple(int.from_bytes(hs[32 + 8 * i:32 + 8 * i + 8], "little") for i in range(4))
  def project12(s12):
   return (
    (0x202612156C704300 ^ s12) & MASK64,
    (0x9E3779B97F4A7C15 ^ (s12 << 21)) & MASK64,
    (0x94D049BB133111EB ^ (s12 << 43)) & MASK64,
    (0x517CC1B727220A95 ^ (s12 << 11)) & MASK64,
   )
  def start_state(tid):
   return project12(((0x5A000000 + tid) ^ dp_salt[0]) & 0xFFF)
  step_cache = {}
  def step_271b(x, emit_msg=False):
   if not emit_msg:
    c = step_cache.get(x[0])
    if c is not None:
     return c
   st = [0] * 25
   st[0], st[1], st[2], st[3] = x[0], x[1], x[2], x[3]
   st[4], st[5], st[6], st[7] = run_salt[0], run_salt[1], run_salt[2], run_salt[3]
   st[8] = 0x20261215564F5734 ^ trial_id
   st = keccak_f(st, 6)
   m2_w0 = (x[0] ^ run_salt[2] ^ 0x9E3779B97F4A7C15) & MASK64
   m2_w1 = (x[1] ^ run_salt[3] ^ 0x517CC1B727220A95) & MASK64
   st[0] ^= m2_w0
   st[1] ^= m2_w1
   st[16] ^= pad16
   st = keccak_f(st, 6)
   s12 = (st[0] >> bit_shift) & 0xFFF
   res = (project12(s12), s12, None)
   if not emit_msg:
    step_cache[x[0]] = res
    return res
   b1 = bytearray(136)
   for i in range(4):
    b1[8 * i:8 * i + 8] = x[i].to_bytes(8, "little")
    b1[32 + 8 * i:32 + 8 * i + 8] = run_salt[i].to_bytes(8, "little")
   b1[64:72] = (0x20261215564F5734 ^ trial_id).to_bytes(8, "little")
   b2 = bytearray(135)
   b2[0:8] = m2_w0.to_bytes(8, "little")
   b2[8:16] = m2_w1.to_bytes(8, "little")
   return project12(s12), s12, bytes(b1) + bytes(b2)
  def is_dp_and_slot(x):
   z = (x[0] ^ dp_salt[1] ^ ((x[2] + dp_salt[2]) & MASK64)) & MASK64
   z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
   z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
   z = (z ^ (z >> 31)) & MASK64
   return (z & 3) == 0, (z >> 2) & 65535, ((z >> 18) ^ (x[0] & 0xFFF)) & 0x3FFFFFFF
  dp_table, walk_steps, w_ckpt, lrc_max = {}, 0, 4, 28
  for tid in range(1, 513):
   cur = start_state(tid)
   ckpts = [(0, cur)]
   for ln in range(1, lrc_max + 1):
    cur, _, _ = step_271b(cur, False)
    walk_steps += 1
    if (ln % w_ckpt) == 0:
     ckpts.append((ln, cur))
    is_dp, slot, tag30 = is_dp_and_slot(cur)
    if is_dp:
     while True:
      ent = dp_table.get(slot)
      if ent is None:
       if len(dp_table) < 44000:
        dp_table[slot] = (tid, tag30)
       break
      tid_a, tag_a = ent
      if tag_a == tag30 and tid_a != tid:
       xa, la = start_state(tid_a), 0
       for s in range(1, lrc_max + 1):
        xa, _, _ = step_271b(xa, False)
        if xa == cur:
         la = s
         break
       if la > 0:
        lb = ln
        ta, tb, rem = max(0, la - lb), max(0, lb - la), min(la, lb)
        best_s, xb = 0, ckpts[0][1]
        for cs, cx in ckpts:
         if cs <= tb:
          best_s, xb = cs, cx
        for _ in range(best_s, tb):
         xb, _, _ = step_271b(xb, False)
        xa = start_state(tid_a)
        for _ in range(ta):
         xa, _, _ = step_271b(xa, False)
        if xa != xb:
         for _ in range(rem + 1):
          xna, sa, ma = step_271b(xa, True)
          xnb, sb, mb = step_271b(xb, True)
          if xna == xnb:
           chk(sa == sb and ma != mb and ma[:32] != mb[:32], "VOW replay distinctness mismatch")
           pair = (ma, mb) if ma < mb else (mb, ma)
           if pair not in used_pairs:
            used_pairs.add(pair)
            return ma, mb, walk_steps
           break
          xa, xb = xna, xnb
       break
      slot = (slot + 1) & 65535
     break
 raise RuntimeError("VOW 12-bit controller did not converge")
def audit_n256_and_freestanding():
 rows = EMBEDDED_N256_COMPACT
 chk(len(rows) == 256, "expected 256 virgin seeds")
 steps = [r[0] + (1 << 32) * r[1] + (1 << 11) * (1626 + 500) + 5000.0 for r in rows]
 mu = sum(steps) / 256.0
 var = sum((x - mu) ** 2 for x in steps) / 255.0
 with localcontext() as ctx:
  ctx.prec = 60
  sd = float(Decimal(str(var)).sqrt())
  ucb_t = mu + 2.34106 * (sd / 16.0)
 rng_mt = random.Random(20261223)
 ch = rng_mt.choices
 boot_means = sorted(sum(ch(steps, k=256)) / 256.0 for _ in range(10000))
 ucb_boot = boot_means[9900]
 meta = EMBEDDED_N256_META
 chk(abs(mu - meta["unweighted_mean"]) / mu < 1e-6, "N=256 mean mismatch")
 chk(abs(ucb_t - meta["ucb99_student_t"]) / ucb_t < 1e-6, "N=256 ucb99_t mismatch")
 chk(abs(ucb_boot - meta["ucb99_bootstrap_10k"]) / ucb_boot < 1e-6, "N=256 ucb99_boot mismatch")
 chk(meta["ucb99_governing"] >= max(ucb_t, ucb_boot), "governing ucb99 < max")
 ucb_int = math.ceil(meta["ucb99_governing"])
 chk(CERT_PARAMS["S_CAP"] == 512 * ucb_int, "S_CAP mismatch")
 e_tot = CERT_PARAMS["E_walk"] + 3 * CERT_PARAMS["LRC"] + 2
 chk(e_tot == CERT_PARAMS["E_tot"], "E_tot mismatch")
 raw_tot = (1 << 48) + CERT_PARAMS["INIT_RES"] + CERT_PARAMS["PROBE_RES"] + e_tot * ucb_int
 chk(CERT_PARAMS["N_BUDGET"] == (1005 * raw_tot + 999) // 1000, "N_BUDGET mismatch")
 aud = EMBEDDED_FREESTANDING_AUDIT
 chk(aud["forbidden_ops"] == 0 and aud["static_total"] == aud["text"] + aud["data"] + aud["bss"], "static audit mismatch")
 chk(aud["total_memory_bytes"] == aud["static_total"] + aud["worst_case_stack"], "memory sum mismatch")
 chk(aud["total_memory_bytes"] + 670 <= 1048576 and aud["page_aligned_union_bytes"] <= 1048576, "memory > 1 MiB")
 return aud["total_memory_bytes"], aud["page_aligned_union_bytes"]
def main():
 req = json.loads(sys.stdin.read())
 mask_hex = req["event"]["mask_hex"].lower()
 if mask_hex.startswith("ff0f"):
  bit_shift = 0
 elif mask_hex.startswith("00f0ff"):
  bit_shift = 12
 else:
  raise RuntimeError(f"Unsupported mask_hex: {mask_hex}")
 h2_exact, hinf_lb, c_coll_exact, p_max_ub, c0_160, v_basis_dict, act_r4, coset_items, p_frac = derive_exact_h2_pmax_and_w166()
 seed0 = req["trials"][0]["seed"] if req.get("trials") else "0" * 64
 if bit_shift == 0:
  da1_exp, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2, r2_vmap, r3_vmap = derive_r0_and_folded_r2_parities()
  obs = verify_witnesses(da1_exp, polar0, c0_160, v_basis_dict)
  obs.update(verify_anf_and_live_transitions(seed0, c0_160, v_basis_dict, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2, r2_vmap, r3_vmap, act_r4, coset_items, p_frac))
 else:
  obs = verify_vow_mechanics_and_wordram_audit()
  obs["mem_bytes"], obs["elf_union_bytes"] = audit_n256_and_freestanding()
  obs["pf_union_lo"] = verify_cert_200(c_coll_exact, p_max_ub)
 obs["h2_exact"] = h2_exact
 obs["hinf_lb"] = hinf_lb
 used, raw_pairs, step_counts = set(), [], []
 for t in req["trials"]:
  ma, mb, w_steps = run_salted_vow_12bit_trial(t["trial"], t["seed"], bit_shift, used)
  raw_pairs.append((t["trial"], ma, mb, w_steps))
  if not (bit_shift == 0 and t["trial"] == 0):
   step_counts.append(w_steps)
 if len(step_counts) >= 64:
  cdf_id = ideal_vow_12bit_cdf_table(max(400, max(step_counts) + 2))
  sc_sorted = sorted(step_counts)
  n_sc = float(len(sc_sorted))
  ks_d = 0.0
  for idx, sv in enumerate(sc_sorted):
   f_val = cdf_id[sv] if sv < len(cdf_id) else 1.0
   ks_d = max(ks_d, abs((idx + 1) / n_sc - f_val), abs(idx / n_sc - f_val))
  e12_bud = 72
  emp_cov = sum(1 for s in sc_sorted if s <= e12_bud) / n_sc
  id_cov = cdf_id[e12_bud]
  chk(ks_d <= 0.16 and abs(emp_cov - id_cov) <= 0.14, f"VOW KS/cov mismatch: D={ks_d:.4f}")
  obs["vow_ks_d"] = round(ks_d, 4)
  obs["vow_cov72"] = round(emp_cov, 4)
  obs["vow_id_cov72"] = round(id_cov, 4)
 chk(len(obs) <= 15, f"too many obs keys: {len(obs)}")
 trials_out = []
 for tid, ma, mb, w_steps in raw_pairs:
  row_obs = dict(obs)
  row_obs["vow_steps"] = w_steps
  trials_out.append({"trial": tid, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": row_obs})
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
