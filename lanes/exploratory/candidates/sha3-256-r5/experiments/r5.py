# -*- coding: utf-8 -*-
"""Organizer-executed verification and replay harness for sha3-256-r5 CORE #28 v2 attack."""

import base64
import hashlib
import json
import struct
import sys

MASK64 = 0xFFFFFFFFFFFFFFFF
MASK256 = (1 << 256) - 1
RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)
RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B,
)
SENTINEL_A = "00" * 135
SENTINEL_PASS_B = "01" + ("00" * 134)
SENTINEL_FAIL_B = "02" + ("00" * 134)

N_BITS = 38
DIM_V = 46
E_FAST = 12
BLK_BITS = 10
BLK_STEPS = 1024
OUTER_BITS = 20
P12_CAP = 68000000
S2_CAP = 20480

BLOCK_OPS_EXACT = 107051
OUTER_STEP_BOUND = 970
S1B_HIT_BOUND = 104

ADVICE_B64 = (
    "akMQbkrW5J+glM4UWIBctnBIL9gwC0De1oJgj83ADCmZTl/0jdbeLZ5bLEHb8KBe+aucEhEM9m9g"
    "FC6rvkyhecRSC7tvWF2TjVXDw20jp04HbYLnArS8Pc8VlQ4qPASgixosyDYEF5ZeigDPsluwO3eA"
    "juIJWh3rtf4ejsI2QGx5aloIMZwOhvAs3S0Jff+oIakzbqYaUv8PR46419XYHgvObGt3gXSOROSC"
    "fjBpXshPpRkZFVVUmCvI7bH4NeRrPF+wYoEDVVnewRHsbbhOBg1IaTh85Er4RpA9xkFCaoQeQ8sc"
    "UEf8UhRvJDkI1Xct8pMUCGd8U2v4xGCbxkDYn7f3zTTgbDVhWxrG3fWrmAAAAAAAFgAAoAAAAAAK"
    "AACQBACAAA4AAFAAAAAACgAAUAAAAAAiAAAAAQAAABYAAKAAAAAACgAAgAAAAAAOAABQAAAAAEoA"
    "AFAAAAAAJkAAAAEAAAAWAAAgAAAAAAoAAIAAAIAADgAAUAAAAABKAABAAAAAACZAAAABAAAAFgAA"
    "oAAAAAAaAACABAAAAA4AAFAAAAAASgAAUAAAAAAmAAAAAQAAABYAAKAAAAAACgAAwAAAAAAOAABQ"
    "AAAAAEoAAFAAAAAAJgAAAAEAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAE"
    "AAAAAAAAAAQAAAAAAAAABAAAAAAAAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAAA"
    "IAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAA"
    "AAAAAAABACAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAEAAAAAAAAAAQAAAAAAAAAAAAAA"
    "AAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAgAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "ACAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAACAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAACAAAAAAAAAAEAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAEAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAA"
    "AAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAABAAAAAAAAAEAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAIACAAAACABAAAAAACAAAAAAAAAAAACAAAAAAAAAAAAAAAAAAAAAAACAAgAAAAgAAAA"
    "BAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAIAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAA"
    "AAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAEAAAAAAAAAAAAAAAA"
    "AAQABAEQAAABAACBAAgAAAgAAAAAAAAAAAQEAAAAAEAAAAAAAAAAAAAEAAAIEAAAAQAAoBAAAAAA"
    "AAAAAAAACAAEBAAAAAAAAAAAAAAAAAAAAAAECAAAAAAAAAAQAAAACAAAAAAAAAgAAAAAAAAAQAAA"
    "AAAAAAAAAAAAAAEAAAAAAAAhAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAACAAAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAgAAAAAAAIAAEAAAAAAAAAMEA"
    "AgAAAACAAgAAAAAQAAAAAAAAQAAAAAAAAAAAACAAAAAAAAAAAACAAAAAAAAAgAIAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAABAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAEEAAgAAAAQABAAQCAABAAABAAgEQAgAACAAAAAAAAQEAAAAAEAAAAAAAAAAAAAEAAAAEAAA"
    "AQAAMBAAAAAAAAAAAAAACAAEBAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAABAQAABACAAAIAAAAAgA"
    "AAAAAAAAQAAAAAAAAAAAAAAAAAAACAAAAAAhAAgEAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAEAAAAAAAAAAAAAABAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAIAAAAAAAQBQyAERBIkBiYCJIA4ASAhEACABAAAACAQAECgAANCUCAEAECjY"
    "gAEAQAghHBGKEcAIELAFJAgIBAAAAwhACAAkABAgAAAAlAgBABAogIAAABCAIIAAARBBCB0AASBA"
    "AEAAIAIIQAgIIAAACAAA0AAAAAAAAFgAAAAAQACNFQIACICEkAoEAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAIAAAAAAAAAAAABAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "gAAAAAAAAAAEAAAAAAAAAACAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAAAAAA"
    "gAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAgAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACIAAIAAAAAgAAAAAAAGAAAAAAA"
    "AAACCAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAgAAAAAAAAAAAAAAAAgAAAAAAAAAAAAABAAA"
    "AAAAAAgAAAAAAAAAAAIAAAAYAAAAAAAAAAIAAAAAAAAAAAAAAAQAAAAAAACAAAIAAAAAEAQAAAAA"
    "AAAAgQADAEAAAIAAAAgAABgAAAAAAAQAAAgAAAAACAAgAAAAAAQAABAAAAAAAQAAAACAAAIIAAAA"
    "AAAAAAAEAAAIAAAAAAAAIAAQBAQAAAAQAAAIAAAAQAAAAAACAAAAGAAAAAAAAAAAAAAAAAAIAAAA"
    "AAAEBAAAAAAAiQACAAABBAAEAQEAAAABAAEgAgAAAACEAAEAAAAYAAQAEAAAAAAIAAAAAAAAAAQA"
    "AAEAAAAAAAAgOAAAAAgAgAABAAAAACAEAAAAAAAACAAAAAAAAAAAAAQAAAAAAAEAABAAAAAIAAQA"
    "AAAAABggAAAQAAAAAAAAAAAAAAABAAAAAAEAAAAAACEIAgAAAAQARAAEFAAAAICJAAIEAAgAhCAA"
    "AAAAGAQEABAAABAACAAAAADYAAAEAAAIDAEAEAAAMIgABEAAAIAAAgQAAAAEAAAAAAAAEAgAAAAA"
    "gAAAAAAEDIAAABAAABgQAABACAAEIAIEAAAYAAQAEAAAEBAAAAAAAFgAAAAAQASIFQAAAIChmAIA"
    "AAAAAE0RAACBACGAAAU2AkkAQYAQiAAAADEEABIJAADQlAABABIIkIQACAAJCAgVCgBACJAAMCQJ"
    "CAGAIIIEQAAAABAQAAAgAJQAAQhSCMAAAAgABA0AAIIASAgRAAUmQAhAADAKBEAAMQQQAgkAINAA"
    "AAAIQABQhAAAAEAUCBUJACmAgQUDAAAABAABABwAAAEBAAEALABACAAAAACAAAAABAQCAAAAAAAA"
    "AAACAICAAAwAAQgQAQABAAAgEDAAQAgAAAAAAAAIAAQMAAAAAAAAAAAAAgCAgAAIAAAIiAAAAgAA"
    "ABAEBAAAAAAAAIAACAAACAIAAAAAAAAAAAAAAAAAAAAAAIQBAAIBACEAGAQAECQQYAEgAAAACICB"
    "ACIAQAQABCAAAAAAIQAEABIAAIDAAAAAAADABAAsAGAJAAEgAgABsYghBAAAAAAAAAQAAAACBAAC"
    "AAAAgAAACAAAwAAACBAACAAAIQIIhxEQAIBABAAEIAAEAAAhAgAAEAAAgEAAAAgAAAAEEAAAAAAg"
    "AQEAAAYhmAOEAAAEAAAAEAAABQGAAAAIAAAIAAAAAAABAAAEAAAAAABAAAAAAAAAgAAADAAACBAB"
    "AAEAACCQAAAACAAAAAAAAQgABAAAAAAAAAAAAAAAAIAAAAgAAAgIAAACAAAAEAAAAAAAAAAAAAAI"
    "AAAAAAAAAEAAAAAAAAAAAAAAAAAACAEABgGAIIAIAAAABAAAAQEAAAQBAIggAAAACAAEAAEAAAAB"
    "BAAAEAAAgAAAAAAAAAAAAAwAACEAAAAAAAAgOCAAAAgAAAADAAAAACQAAAAAAACAAAAAAAAAAAAI"
    "AAAkAAAAAAEACBAAAAAAAAQAAgAAAAEgAAAQAACAgAAAAAAAAAAAAAAABAEAAAQAAKAIIAAAAAQA"
    "BAAQAAAFAAABAAgAAAgAAAAAAAAAAAQEAAAAAEAAAAAAAAAAAAAEAEAAEAAAAQAAIBAAAAAAAAAA"
    "AAAACAAEBAAAAAAAAAAAAAAAAABAAAAEAAAAAAAAABAQAAAACAAAAAAAAAgAAAAAAAAAQAAAAAAA"
    "AAAAQAAAQAAAAAAEAAAxAAgAAAAAEAAAAAAABACAiAAgAAAAAIAAAAAAABgAAAAAAAACAggAAAAA"
    "gIAAAAAAAAABAAgAAAAAAQAAEACAAAIAAAAAAAAAAAAAAgIIAAAAAICAAAAQAAQAAAAAAAAIAAAA"
    "ABAAAAACAAAAGAAAAAAAAAAAAAAAAAAAAAAAAAAEAAEADACAgAAhAACAAAAAAAAAAAQAAAEAIAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAwA"
    "AAEAIAAAAAQADAABFIEEAICIAAgEShgAhDAAABAAOQQEEBgAAMCECAABEAlCBACMAIgoARUCAEAI"
    "sPAgIAgQAIAAAABQAAAEBBAAAAAAhAgACRAIQgAIiACELAAAggRICBgQAyBCCAAEMAAAQAA5AAAA"
    "GAAAwAAAAAgAAQAECAAAAAQAAQEACIAg4CsEAAAEAAUAHAAAAQEAAQAGAEAAAAQAAAAAAAAAAAIQ"
    "AABAAAAAAQIAAoAAhgABCBEBAAEAACAoMABACAAAAAAAAAgAAAgAAAAAAAAAAAECAAKACIAABAiI"
    "AAAGAAAAEAYEAAgABAAAAAAIAAAIAhAAAEAAAAAAAAAAAAgCAAAAhQEABgEAITgwBAAABAAEAQEA"
    "AAQBAAEgCAAAAACAAAEAAAAYAAQAAAAAQAAIAAEAAIIAAIQAACEBAAAAAAAgAAAAAAgAgAABBAAA"
    "ACAEAAAAABAACAABAACCAAiAAAQgAAAABAEAABACAAAIAAAAAAQAABggAAAAAABQAAAAAAAAAAAI"
    "AAAAAAAAAAAAACEwCgAAAAQAAAERAAAFAQAAIAAAAAgAgAABAAAAGAQAAAAAAAAACAABAACCAACA"
    "AAApEQAAAQAAIBAAAAAIAIAAAQAACAAkAAAAAAAAAAgAAQAAggAIgAAAKAAAAAQBAAAAAgAAAAAA"
    "AAAAAAgYIAAAAAAAAAAAAAAAAAAACAQAAAAAAAAAAAAgMAIAAAAAEAEBEQAAAQAAACAKBAAAAIQA"
    "AQAAABgAAAIQAAAAAAgAAAIAgIAAAAABKRABAAEAAAAoMQAAAACAAAEAAAgAIAAAAAAAAAAIAAAC"
    "AICAAAgQACiAAAAAAQAAAAEEAAAABAAAAAAIGCAAAhAAAAAAAAAAAAAAAAAIAAAAgQEAAAEAAAg6"
    "AAAAQAAEARUEAQEJAAEgCgBAAACEAAEAAAA4ACAAEAAAgICIADAAABAEQCAQQCEYAAABAAAAKAAA"
    "QAgAgAABBAAIACAAAAAAAACACAAwAAAAAEAAEAQggAAAAAkAEABBAAAIAAQAAAQACDggIAAQAACA"
    "AIAAAAAAEAQAYABAAI0EAQAAABEISwAAAARARDAQAAEFCYAJJQYCARhAACAJAAAEKgAkgAEAAJCQ"
    "CAEhAAFCBACEUIAhEREIAUAAINgEBAMYAAAgAQgECAIkBIAAAAAAkAgBIUAAAoAIgBCEBYAAAARJ"
    "AAkQQwICAEAAAAgIBAwoJCAAAQAAkAAAAABAAUCECAAAQBSBEQkAAIAg7UEEAAAgEEABEBAABQGA"
    "ASAABEAAAIQgAQAAABkAIAAQAAAAAAgAIQAAgoAAoBAAAREBAAEAABAoIQQACACAAAEABAgAIAAA"
    "AAAAAAAIACEAAMKACAAAAAAAAAAEAQAQAEMAQAgABCAAAAQIGSAgABAAAAAAAAAAAABAAAiAAEAA"
    "AREAAACAAQhiAAAABADIABAEiQGIAIEACAJICESEMAAAAAgRBASQOAAAEBQAAAAQKFgAAAwACAgc"
    "EAoRwAgwiCAkCAAEgAACAEAIAAQEkCAAAAAUAAAIECgAAAAIAIAIAACDEEAIEBAAIkAIQAQwAgBA"
    "ABEAAAAYAAAQAAAACAAAWAAAAABAAAwUAAAIAKGYKAQAAAQQQAAABAAAAICIAAIAQAhAhCAAAAAQ"
    "GAQEABAAAEAACAAAAADYAAAEAEAIDBEAEEAAMIgBBAAAAIAAAgAAEAgEBAAAAAAAAAgAAAAAgAAA"
    "ABAADIAAABBAABgQAQBACEAEIAIAAAAQAAAAEAAAQAAAAAAAAFgAAAAAAASMFQAAAICgmAIEAAAE"
    "AIwAEASBAQgAAQAKAkgIAIAwAAAAAAAEBBAIAABABAAAABAIAIAADAAIABAEAgEACLAQACAIAACA"
    "AAIEQAgQBAQQAAAAAAQAAAgQCACAAAgAhAAAAIMAAAgQEAAiQAgAADACBEAIEAAAAAgAAEAAAAAI"
    "AAAAAAAAAAAAAAAAAAgAoQAKAAAABBCIAQUEiQCAAIEgAAJICAQAEAEAAAAoBAQQKAAA0JSIAAgQ"
    "KEAEQCQESCkABAoAgAggoAEgSAAEAAADBEAAACQEECAAAACUCAAAEChAAEAAEIAoAACCAAkIEBAA"
    "IgAIAAAQAgRAACggAAAIAADQAIAACAAAAAQAIARAAAUAAQAJALGQAQAAAARQBQABFAgAiAAAIAIE"
    "QAhEACABAABAKAQEAiAAANCQCAAAAiDABAAEQAEoABUIAMAAMKA1AAAABAAAAQgAQAAkBAAgAAAA"
    "kAgAAAIgwAAAABAEKAAAAQBJABAQBARACEAAIAAIAAAoIAACAAAA0AAAAAAAAAAEAAAAAAABAQEA"
    "AQAgkDMAAAAAQI0AARCJAIiACCADBEgARAQQAQAAAAkgABI4AAAQFAgAABIoAIAgCEAJIAAQCgDA"
    "CIAoFCAIAAQAAAMIQAAAAAAQIAAAABQIIAgSKACAIAgAhCCAAIMAQQgAAAUkQABABBACCEAACSAA"
    "AhgAABAAACAIAAAAAAAAAAAAgQAAAAmAiAgSAAAABEDgECEQIAABgAAlFgYBBEAEIIkAAIAJBASA"
    "EwAAkJAIAQAAAACAAAxAYCEAEAgCQAAgOAQEAQgAACCBDACAACIUgAIAAACQCAEIQAAAAAAIAIAl"
    "gAAgAkEGABAAggAMQAQACAwAAAkmEAARAACQAAAACEAAAIAAAAAAFKEACAAAhiANEoAAAQAQgQAG"
    "AAAEAYCBIAcAYAgAhCABAAAAGEQAAgAAAMCACAEAAgiCACEAAAEJAQAAAAAAkDgxgGAIAIAAAQAA"
    "AQBkAAAgAAAAgAhBAAIAggAgABCACYAAAAQAAB0ABBQAAAAEIAAAAAEYIAACIAAAwAAAQAAACAAA"
    "AAAAAACHAAAAAYAMGDKUAAEAUOARIxAgAAAACSUVBmEFQIQgiQAAAJAEAIADAACQkAAAAAAIAAAh"
    "CEBgIQARCAJABIA4JYQhAACAIIMMAAGAIhSAIgAAAJAAAAhAAACAIAgQgCCAACACQAIFAACSQAVA"
    "BAAKDAABECYUACEAAJAAAAAIQAgAgAAAAAAQowEIAAAGjB0wEAAAJECgECEQKACJgAklFgQBBAQA"
    "IIkAAAAhBASAIwAAAAAAAQAAIEAEACwAYCEAAAACgACgoAQAAQgEACCDDAAAACIUgCIAAAAAAAEI"
    "QCAAgAAIAIAhAAAhAgkACBABgAAMAAAACgwAACEmEAABAAAAAAAACEAAQIQAAEBAECEQCQAAgKGV"
    "E4QAAAACAAAAEAEEAAIBBAAIAQQAEQAEFQIABBUIAAQVEAECFQIBAhUIAAI9AgACPRABAz0CAAM9"
    "EAEDEQQBAxEQAAERBAEBERAAAQIDAAECBQEBAggBAQIQAQACAgEAAggA"
)

# All 136 disjoint cosets (c=0..135, full 2^38-point basis-invariant counts):
# (coset, seed, has_coll, blk, y_gray, k, full_pass12, full_pass24, digest_prefix_16hex)
COSET_TABLE = (
    (0,0x6f887ab99f707c15,1,300816,620,23,67112064,16296,"6947bcde9a576841"),
    (1,0xdbff4731ebaf82a,1,1025516,50,27,67105152,16163,"4f0800614563280c"),
    (2,0xabf76e2c9e05743f,1,298719,222,143,67096448,16518,"6ae676a150782be1"),
    (3,0x4a2ee7e61d4ff054,1,104943,243,188,67096704,16317,"f3b0f29a1f17bdc6"),
    (4,0xe866619f9c9a6c69,0,-1,-1,-1,67110528,16273,""),
    (5,0x869ddb591be4e87e,1,19804,488,79,67095680,16320,"f3fca24bde28ba30"),
    (6,0x24d555129b2f6493,1,14259,162,85,67107200,16290,"a8cacfad21ba6c60"),
    (7,0xc30ccecc1a79e0a8,1,321135,122,4,67102080,16314,"5af3f6567f6937a3"),
    (8,0x6144488599c45cbd,1,480258,926,108,67105664,16370,"66889666af44e1b3"),
    (9,0xff7bc23f190ed8d2,1,376919,266,251,67097216,16373,"3e358858c84da325"),
    (10,0x9db33bf8985954e7,1,955318,928,227,67096704,16268,"ab6530dc36836e69"),
    (11,0x3beab5b217a3d0fc,1,162974,523,131,67109760,16510,"ac23226997c0346a"),
    (12,0xda222f6b96ee4d11,1,32012,728,0,67114624,16452,"51e023c926ed9e5b"),
    (13,0x7859a9251638c926,1,217529,710,182,67101824,16484,"c7482f347af85d57"),
    (14,0x169122de9583453b,0,-1,-1,-1,67104128,16336,""),
    (15,0xb4c89c9814cdc150,1,89263,46,252,67109760,16645,"46f10542b608947d"),
    (16,0x5300165194183d65,1,136718,603,138,67108480,16249,"166504ed1b904703"),
    (17,0xf137900b1362b97a,1,104625,267,11,67096192,16313,"66f4fb72e5dcff06"),
    (18,0x8f6f09c492ad358f,1,184149,387,218,67109248,16147,"da42928ec52fffbe"),
    (19,0x2da6837e11f7b1a4,0,-1,-1,-1,67109248,16251,""),
    (20,0xcbddfd3791422db9,1,105849,887,96,67112064,16470,"3106f461c39ed23b"),
    (21,0x6a1576f1108ca9ce,1,730031,104,92,67097472,16168,"f94e234f90c9e8a8"),
    (22,0x84cf0aa8fd725e3,1,689282,752,87,67115904,16329,"8cf0cc0a21cf192e"),
    (23,0xa6846a640f21a1f8,0,-1,-1,-1,67109504,16462,""),
    (24,0x44bbe41d8e6c1e0d,1,297104,859,153,67102336,16289,"65a6bdeefbe8d52d"),
    (25,0xe2f35dd70db69a22,1,180873,430,30,67108992,16424,"383f122f044b7f89"),
    (26,0x812ad7908d011637,1,577539,186,2,67105664,16330,"a6c3e36561db2312"),
    (27,0x1f62514a0c4b924c,1,493557,491,210,67121024,16242,"bb15b7f09da11422"),
    (28,0xbd99cb038b960e61,0,-1,-1,-1,67113344,16328,""),
    (29,0x5bd144bd0ae08a76,1,51092,271,204,67110016,16526,"d7e3d3d64310b9d0"),
    (30,0xfa08be768a2b068b,1,105002,587,66,67110528,16307,"fd008fa976002e47"),
    (31,0x98403830097582a0,1,1000931,765,67,67111296,16374,"89f3ed52480b3edd"),
    (32,0x3677b1e988bffeb5,1,348197,952,52,67112320,16499,"978aeca925b20861"),
    (33,0xd4af2ba3080a7aca,1,51449,848,60,67116928,16366,"5947275220f7856f"),
    (34,0x72e6a55c8754f6df,1,373211,903,238,67100544,16491,"5295aca87ee342ec"),
    (35,0x111e1f16069f72f4,1,711552,1,28,67109760,16569,"70f7fba164673675"),
    (36,0xaf5598cf85e9ef09,0,-1,-1,-1,67108480,16229,""),
    (37,0x4d8d128905346b1e,1,288095,711,213,67106688,16544,"60bc20096f74ba5c"),
    (38,0xebc48c42847ee733,1,297560,769,185,67106944,16402,"3dfda5219b21d023"),
    (39,0x89fc05fc03c96348,1,432670,938,241,67096448,16324,"7417a29124f3eb21"),
    (40,0x28337fb58313df5d,1,156463,341,233,67106688,16440,"ca8014568a9e66f0"),
    (41,0xc66af96f025e5b72,1,491340,658,180,67110272,16277,"e5b40112b0e414cd"),
    (42,0x64a2732881a8d787,1,232632,533,108,67108736,16243,"e8632ba7e7f691d3"),
    (43,0x2d9ece200f3539c,1,181980,328,211,67101056,16483,"536ee3dc155ddac0"),
    (44,0xa111669b803dcfb1,1,162081,1,141,67113856,16565,"f7107da854232b84"),
    (45,0x3f48e054ff884bc6,0,-1,-1,-1,67111552,16149,""),
    (46,0xdd805a0e7ed2c7db,0,-1,-1,-1,67101568,16348,""),
    (47,0x7bb7d3c7fe1d43f0,1,87399,218,52,67103872,16614,"c07b9f1f24e1edfd"),
    (48,0x19ef4d817d67c005,1,846220,875,201,67126656,16148,"e10f203fceda3279"),
    (49,0xb826c73afcb23c1a,1,324632,68,36,67102336,16456,"833f4559603504fb"),
    (50,0x565e40f47bfcb82f,1,155544,258,112,67107712,16342,"9778b5edf8271f2d"),
    (51,0xf495baadfb473444,1,814849,241,12,67103872,16582,"628f248751a68147"),
    (52,0x92cd34677a91b059,1,725251,148,72,67101824,16252,"2a021b1a20a0ecb1"),
    (53,0x3104ae20f9dc2c6e,1,296045,30,148,67108480,16360,"4952c2e4b55121e1"),
    (54,0xcf3c27da7926a883,0,-1,-1,-1,67107456,16391,""),
    (55,0x6d73a193f8712498,0,-1,-1,-1,67111552,16429,""),
    (56,0xbab1b4d77bba0ad,0,-1,-1,-1,67107456,16442,""),
    (57,0xa9e29506f7061cc2,1,234476,423,242,67124096,16358,"7bbfd8a8281dba79"),
    (58,0x481a0ec0765098d7,1,94220,797,114,67110528,16341,"93d4a72b1e5d5013"),
    (59,0xe6518879f59b14ec,1,111583,822,57,67109760,16669,"6662317b3b926667"),
    (60,0x8489023374e59101,1,15935,916,5,67113088,16595,"9bf4727bbf628466"),
    (61,0x22c07becf4300d16,1,401177,350,111,67108992,16048,"e4066170713b43c8"),
    (62,0xc0f7f5a6737a892b,1,626373,987,13,67115648,16567,"7290c00efb3318bb"),
    (63,0x5f2f6f5ff2c50540,1,153035,359,103,67110528,16695,"75dad24387eb810d"),
    (64,0xfd66e919720f8155,1,859919,313,175,67104896,16173,"ecb9cf9c7ef1760f"),
    (65,0x9b9e62d2f159fd6a,0,-1,-1,-1,67114624,16590,""),
    (66,0x39d5dc8c70a4797f,0,-1,-1,-1,67106176,16461,""),
    (67,0xd80d5645efeef594,1,678978,763,77,67115392,16409,"163f81f9d02b8d85"),
    (68,0x7644cfff6f3971a9,1,965676,814,63,67085696,16351,"7f2ca878805a6ea6"),
    (69,0x147c49b8ee83edbe,1,467087,400,101,67108992,16447,"fcde2d817dc79afc"),
    (70,0xb2b3c3726dce69d3,0,-1,-1,-1,67112576,16349,""),
    (71,0x50eb3d2bed18e5e8,1,530727,732,69,67114368,16513,"c0e356ad4336ad03"),
    (72,0xef22b6e56c6361fd,1,246288,653,186,67122560,16282,"4ff47c6f0109c2e5"),
    (73,0x8d5a309eebadde12,1,118486,988,154,67111296,16279,"04350cb35da04061"),
    (74,0x2b91aa586af85a27,1,213654,67,210,67119744,16280,"32ca0b3fe938669e"),
    (75,0xc9c92411ea42d63c,1,222337,977,229,67100288,16327,"02292341244906ad"),
    (76,0x68009dcb698d5251,1,325828,560,213,67102080,16227,"29eeacf7e94b1140"),
    (77,0x6381784e8d7ce66,0,-1,-1,-1,67093632,16361,""),
    (78,0xa46f913e68224a7b,1,531880,799,215,67099264,16319,"a5aa8be059e7cbd7"),
    (79,0x42a70af7e76cc690,1,201525,863,32,67115392,16529,"e1577d4ab2779cdc"),
    (80,0xe0de84b166b742a5,1,66361,188,109,67094656,16272,"5129a7f135a0913e"),
    (81,0x7f15fe6ae601beba,1,485692,881,189,67107712,16641,"9cfceaa040b8be4c"),
    (82,0x1d4d7824654c3acf,1,286015,54,16,67099520,16234,"ff286828987fb439"),
    (83,0xbb84f1dde496b6e4,1,351716,622,7,67104384,16234,"cc20ce94851eb3d5"),
    (84,0x59bc6b9763e132f9,1,359249,152,230,67100544,16454,"8b763e88f5962506"),
    (85,0xf7f3e550e32baf0e,1,40547,205,78,67107712,16286,"6510176959b5667a"),
    (86,0x962b5f0a62762b23,0,-1,-1,-1,67100288,16304,""),
    (87,0x3462d8c3e1c0a738,1,183931,963,123,67110528,16530,"9a30deab71d52cdc"),
    (88,0xd29a527d610b234d,0,-1,-1,-1,67116160,16572,""),
    (89,0x70d1cc36e0559f62,1,238523,962,70,67110272,16460,"4f3b0dcadda16e61"),
    (90,0xf0945f05fa01b77,1,999646,414,108,67108224,16390,"652d0caadf73257b"),
    (91,0xad40bfa9deea978c,1,5940,925,137,67106432,16399,"684aab37111136d2"),
    (92,0x4b7839635e3513a1,1,507283,150,184,67107456,16431,"fce9f272f03a5587"),
    (93,0xe9afb31cdd7f8fb6,1,85230,776,187,67112576,16386,"f4faebb358c617f5"),
    (94,0x87e72cd65cca0bcb,1,639947,760,89,67108224,16506,"f32acb54a1a87d6e"),
    (95,0x261ea68fdc1487e0,1,471608,209,174,67097472,16427,"e5de50e5ea5db03f"),
    (96,0xc45620495b5f03f5,0,-1,-1,-1,67100800,16481,""),
    (97,0x628d9a02daa9800a,1,958977,980,71,67105664,16540,"daefc4d8b95a47b6"),
    (98,0xc513bc59f3fc1f,1,299176,933,115,67106432,16514,"5d608d524fe94db4"),
    (99,0x9efc8d75d93e7834,1,90257,880,192,67109248,16436,"26bae58591d22789"),
    (100,0x3d34072f5888f449,1,853854,575,41,67123840,16371,"8ef096d18e1b843d"),
    (101,0xdb6b80e8d7d3705e,1,22676,274,15,67102336,16314,"be7c82fa09dc638f"),
    (102,0x79a2faa2571dec73,1,349387,138,187,67100288,16458,"5bc9e978dc2b85f9"),
    (103,0x17da745bd6686888,1,523899,95,170,67114624,16493,"e83812d74f427d76"),
    (104,0xb611ee1555b2e49d,1,248300,517,132,67097216,16476,"32a1c7b9162cb981"),
    (105,0x544967ced4fd60b2,1,611076,272,6,67104128,16292,"bac490e1684953f9"),
    (106,0xf280e1885447dcc7,1,381798,914,243,67105920,16298,"9f039b5e6865fc15"),
    (107,0x90b85b41d39258dc,1,347817,212,232,67110784,16304,"0e0ed4e6ee8da2ab"),
    (108,0x2eefd4fb52dcd4f1,0,-1,-1,-1,67120000,16360,""),
    (109,0xcd274eb4d2275106,1,103479,583,158,67116416,16358,"a2c4d6c19e7b3dd0"),
    (110,0x6b5ec86e5171cd1b,1,412646,295,78,67116416,16331,"2a08fa4af61b4a87"),
    (111,0x9964227d0bc4930,1,386500,450,140,67106176,16473,"5436336f5e9703b6"),
    (112,0xa7cdbbe15006c545,1,835801,835,84,67099264,16306,"963c644cdb3683d0"),
    (113,0x4605359acf51415a,1,121517,231,66,67113088,16266,"a382026b868399ef"),
    (114,0xe43caf544e9bbd6f,1,839644,631,24,67106432,16231,"578f72dde10e7175"),
    (115,0x8274290dcde63984,0,-1,-1,-1,67103872,16440,""),
    (116,0x20aba2c74d30b599,1,4063,22,205,67095168,16290,"b7a41fffbd0687cd"),
    (117,0xbee31c80cc7b31ae,1,409453,721,44,67115392,16511,"bdd8bd6e9f8a940b"),
    (118,0x5d1a963a4bc5adc3,1,456337,358,240,67100800,16179,"79245dbb68fe7529"),
    (119,0xfb520ff3cb1029d8,1,185599,10,10,67110272,16287,"5004e64b9cf82ef0"),
    (120,0x998989ad4a5aa5ed,1,992957,693,235,67121536,16564,"b54c667a7adda83c"),
    (121,0x37c10366c9a52202,1,253175,269,156,67100544,16259,"987ebc8e3724095d"),
    (122,0xd5f87d2048ef9e17,1,380121,516,104,67112832,16404,"c5bb82af4952f1d4"),
    (123,0x742ff6d9c83a1a2c,0,-1,-1,-1,67099520,16439,""),
    (124,0x1267709347849641,1,232384,211,238,67105920,16395,"6560d309449529fb"),
    (125,0xb09eea4cc6cf1256,1,786770,320,252,67115392,16443,"50b8189d07792c32"),
    (126,0x4ed6640646198e6b,1,477273,84,133,67088512,16289,"20041e17cf3cfa4c"),
    (127,0xed0dddbfc5640a80,1,164742,814,66,67105664,16425,"0e0aa6c97343c23d"),
    (128,0x8b45577944ae8695,1,300740,761,218,67097216,16567,"d9efbe87211821e6"),
    (129,0x297cd132c3f902aa,1,174224,405,209,67097984,16386,"5444840eb3ea0f06"),
    (130,0xc7b44aec43437ebf,0,-1,-1,-1,67118720,16332,""),
    (131,0x65ebc4a5c28dfad4,1,701368,730,139,67107200,16192,"b22417631e7aefa0"),
    (132,0x4233e5f41d876e9,1,482321,883,169,67109504,16393,"a0288345684a8826"),
    (133,0xa25ab818c122f2fe,1,858676,706,184,67116160,16394,"072a2642f503121f"),
    (134,0x409231d2406d6f13,0,-1,-1,-1,67103360,16662,""),
    (135,0xdec9ab8bbfb7eb28,1,120007,420,107,67107968,16498,"47e64793ad38d123"),
)

SUCC_COSETS = tuple(row for row in COSET_TABLE if row[2] == 1)


def unpack_advice():
    raw = base64.b64decode(ADVICE_B64)
    off = 0
    def take_u64(n):
        nonlocal off
        vals = list(struct.unpack_from(f"<{n}Q", raw, off))
        off += 8 * n
        return vals
    m_base = take_u64(17) + [0] * 8
    dm = take_u64(17) + [0] * 8
    a2 = take_u64(25)
    b2 = take_u64(25)
    a3 = take_u64(25)
    v_basis = [take_u64(17) for _ in range(DIM_V)]
    r2_eqs = []
    for _ in range(24):
        r2_eqs.append(struct.unpack_from("<4B", raw, off))
        off += 4
    return m_base, dm, a2, b2, a3, v_basis, r2_eqs


def rol64(x, r):
    return ((x << r) | (x >> (64 - r))) & MASK64 if r else x


def apply_L(a):
    c = [a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20] for x in range(5)]
    d = [c[(x + 4) % 5] ^ rol64(c[(x + 1) % 5], 1) for x in range(5)]
    b = [0] * 25
    for y in range(5):
        for x in range(5):
            idx = x + 5 * y
            b[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(a[idx] ^ d[x], RHO[idx])
    return b


def keccak_p(state, nr):
    a = list(state)
    for r in range(nr):
        b = apply_L(a)
        for y in range(5):
            o = 5 * y
            b0, b1, b2, b3, b4 = b[o], b[o + 1], b[o + 2], b[o + 3], b[o + 4]
            a[o] = b0 ^ ((~b1 & MASK64) & b2)
            a[o + 1] = b1 ^ ((~b2 & MASK64) & b3)
            a[o + 2] = b2 ^ ((~b3 & MASK64) & b4)
            a[o + 3] = b3 ^ ((~b4 & MASK64) & b0)
            a[o + 4] = b4 ^ ((~b0 & MASK64) & b1)
        a[0] ^= RC[r]
    return a


def sha3_256_r5_from_lanes(lanes25):
    s = keccak_p(lanes25, 5)
    return struct.pack("<4Q", s[0], s[1], s[2], s[3])


def eval_r2_eqs(m_lanes, r2_eqs):
    b2 = apply_L(keccak_p(m_lanes, 2))
    res = 0
    for e, (y, z, m5, rhs) in enumerate(r2_eqs):
        bit = rhs
        row_o = 5 * y
        for x in range(5):
            if (m5 >> x) & 1:
                bit ^= (b2[row_o + x] >> z) & 1
        res |= bit << e
    return res


def splitmix64(s):
    s = (s + 0x9E3779B97F4A7C15) & MASK64
    z = s
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
    z = (z ^ (z >> 31)) & MASK64
    return s, z


def build_trial_space(m_base, v_basis, seed, coset_id):
    rng = seed & MASK64
    m0 = list(m_base)
    basis = [list(r) for r in v_basis]
    for c in range(DIM_V - N_BITS):
        if (coset_id >> c) & 1:
            bv = basis[N_BITS + c]
            for l in range(17):
                m0[l] ^= bv[l]
    for i in range(N_BITS):
        rng, z = splitmix64(rng)
        if z & 1:
            bv = basis[i]
            for l in range(17):
                m0[l] ^= bv[l]
    for i in range(N_BITS - 1, 0, -1):
        rng, z = splitmix64(rng)
        j = z % (i + 1)
        basis[i], basis[j] = basis[j], basis[i]
    for _ in range(128):
        rng, z1 = splitmix64(rng)
        a = z1 % N_BITS
        rng, z2 = splitmix64(rng)
        b = z2 % N_BITS
        if a != b:
            ba, bb = basis[a], basis[b]
            for l in range(17):
                ba[l] ^= bb[l]
    return m0, basis[:N_BITS]


def extract_anf(m0, basis, r2_eqs):
    n = len(basis)
    c0 = eval_r2_eqs(m0, r2_eqs)
    l_vec = [0] * n
    q_mat = [[0] * n for _ in range(n)]
    m_tmp = list(m0)
    for i in range(n):
        bi = basis[i]
        for l in range(17):
            m_tmp[l] = m0[l] ^ bi[l]
        l_vec[i] = eval_r2_eqs(m_tmp, r2_eqs) ^ c0
    for i in range(n):
        bi = basis[i]
        for l in range(17):
            m_tmp[l] = m0[l] ^ bi[l]
        li = l_vec[i]
        for j in range(i + 1, n):
            bj = basis[j]
            m2 = list(m_tmp)
            for l in range(17):
                m2[l] ^= bj[l]
            q = eval_r2_eqs(m2, r2_eqs) ^ c0 ^ li ^ l_vec[j]
            q_mat[i][j] = q
            q_mat[j][i] = q
    return c0, l_vec, q_mat


def pack_hi_word(c_hi12, l_in_hi12):
    w = c_hi12 & 0xFFF
    for a in range(8):
        w |= (l_in_hi12[a] & 0xFFF) << (12 * (a + 1))
    return w


def build_inner_tables(c0, l_vec, q_mat):
    f_base = [0] * E_FAST
    l_inner = [[0] * E_FAST for _ in range(N_BITS)]
    q_in_hi = [0] * 256
    for k in range(256):
        fval = c0
        for a in range(8):
            if (k >> a) & 1:
                fval ^= l_vec[a]
                for b in range(a + 1, 8):
                    if (k >> b) & 1:
                        fval ^= q_mat[a][b]
        q_in_hi[k] = (fval >> 12) & 0xFFF
        bit = 1 << k
        for e in range(E_FAST):
            if (fval >> e) & 1:
                f_base[e] |= bit
        for i in range(8, N_BITS):
            lv = l_vec[i]
            for a in range(8):
                if (k >> a) & 1:
                    lv ^= q_mat[a][i]
            for e in range(E_FAST):
                if (lv >> e) & 1:
                    l_inner[i][e] |= bit
    q_blk = [[[0] * E_FAST for _ in range(BLK_BITS)] for _ in range(BLK_BITS)]
    q_h = [[0] * BLK_BITS for _ in range(BLK_BITS)]
    for i in range(BLK_BITS):
        for j in range(BLK_BITS):
            qv = q_mat[8 + i][8 + j]
            for e in range(E_FAST):
                if (qv >> e) & 1:
                    q_blk[i][j][e] = MASK256
            q_h[i][j] = (qv >> 12) & 0xFFF
    l_h = [0] * N_BITS
    for i in range(8, N_BITS):
        l_h[i] = pack_hi_word((l_vec[i] >> 12) & 0xFFF, [(q_mat[a][i] >> 12) & 0xFFF for a in range(8)])
    return f_base, l_inner, q_blk, q_in_hi, l_h, q_h


def block_state_for_outer(blk, c0, l_vec, q_mat, f_base, l_inner, l_h):
    f = list(f_base)
    h = 0
    quad_const = 0
    lin_blk_add = [0] * BLK_BITS
    active = [ob for ob in range(OUTER_BITS) if (blk >> ob) & 1]
    for idx_a, ob in enumerate(active):
        vidx = 18 + ob
        for e in range(E_FAST):
            f[e] ^= l_inner[vidx][e]
        h ^= l_h[vidx]
        for ob2 in active[idx_a + 1:]:
            quad_const ^= q_mat[vidx][18 + ob2]
        for i in range(BLK_BITS):
            lin_blk_add[i] ^= q_mat[8 + i][vidx]
    for e in range(E_FAST):
        if (quad_const >> e) & 1:
            f[e] ^= MASK256
    h ^= (quad_const >> 12) & 0xFFF
    d = [[0] * E_FAST for _ in range(BLK_BITS)]
    d_h = [0] * BLK_BITS
    for i in range(BLK_BITS):
        extra = lin_blk_add[i] ^ (q_mat[8 + i][8 + i - 1] if i >= 1 else 0)
        for e in range(E_FAST):
            val = l_inner[8 + i][e]
            if (extra >> e) & 1:
                val ^= MASK256
            d[i][e] = val
        d_h[i] = l_h[8 + i] ^ ((extra >> 12) & 0xFFF)
    return f, h, d, d_h


class WordRAM:
    __slots__ = ("ops",)
    def __init__(self): self.ops = 0
    def load(self, arr, idx): self.ops += 1; return arr[idx]
    def store(self, arr, idx, val): self.ops += 1; arr[idx] = val
    def xor(self, a, b): self.ops += 1; return a ^ b
    def or_(self, a, b): self.ops += 1; return a | b
    def and_(self, a, b): self.ops += 1; return a & b
    def not_(self, a): self.ops += 1; return (~a) & MASK256
    def add(self, a, b): self.ops += 1; return (a + b) & MASK256
    def sub(self, a, b): self.ops += 1; return (a - b) & MASK256
    def rshift(self, a, s): self.ops += 1; return a >> s
    def cmp_ne(self, a, b): self.ops += 1; return a != b
    def cmp_eq(self, a, b): self.ops += 1; return a == b
    def cmp_lt(self, a, b): self.ops += 1; return a < b
    def branch(self, cond): self.ops += 1; return cond


CTZ256_MASKS = tuple(sum(1 << b for b in range(256) if b & s) for s in (128, 64, 32, 16, 8, 4, 2, 1))
CTZ20_MASKS = tuple(sum(1 << b for b in range(20) if b & s) for s in (16, 8, 4, 2, 1))


def ctz20_counted(ram, x):
    lsb = ram.and_(x, ram.sub(0, x))
    idx = 0
    for s_i, s in enumerate((16, 8, 4, 2, 1)):
        m = ram.load(CTZ20_MASKS, s_i)
        if ram.branch(ram.cmp_ne(ram.and_(lsb, m), 0)):
            idx = ram.add(idx, s)
    return idx


def stage1b_hit_counted(ram, pass_mask, h_box, q_in_hi, p12_cnt_box):
    ops0 = ram.ops
    p12 = ram.load(p12_cnt_box, 0)
    if ram.branch(ram.cmp_lt(p12, P12_CAP)):
        p12 = ram.add(p12, 1)
        ram.store(p12_cnt_box, 0, p12)
    else:
        return 0, -1, False, ram.ops - ops0
    lsb = ram.and_(pass_mask, ram.sub(0, pass_mask))
    pass_mask = ram.xor(pass_mask, lsb)
    k = 0
    for s_i, s in enumerate((128, 64, 32, 16, 8, 4, 2, 1)):
        m = ram.load(CTZ256_MASKS, s_i)
        if ram.branch(ram.cmp_ne(ram.and_(lsb, m), 0)):
            k = ram.add(k, s)
    acc = ram.load(q_in_hi, k)
    h = ram.load(h_box, 0)
    acc = ram.xor(acc, h)
    for a in range(8):
        bit = ram.and_(ram.rshift(k, a), 1)
        mask = ram.sub(0, bit)
        acc = ram.xor(acc, ram.and_(ram.rshift(h, 12 * (a + 1)), mask))
    ok24 = ram.branch(ram.cmp_eq(ram.and_(acc, 0xFFF), 0))
    return pass_mask, k, ok24, ram.ops - ops0


def outer_step_counted(ram, b_step, d_out, f_out, d_h_out, h_out_box, q_out, q_h_out, d_start, d_h_start, q_blk_out, q_h_blk_out, f_work, h_work_box, d_work, d_h_work):
    ops0 = ram.ops
    oi = ctz20_counted(ram, b_step)
    b_hi = ram.and_(b_step, ram.sub(b_step, 1))
    if ram.branch(ram.cmp_ne(b_hi, 0)):
        oj = ctz20_counted(ram, b_hi)
        doi = d_out[oi]; qij = q_out[oi][oj]
        for e in range(E_FAST):
            dv = ram.xor(ram.load(doi, e), ram.load(qij, e))
            ram.store(doi, e, dv)
            ram.store(f_out, e, ram.xor(ram.load(f_out, e), dv))
        dh = ram.xor(ram.load(d_h_out, oi), ram.load(q_h_out[oi], oj))
        ram.store(d_h_out, oi, dh)
        ram.store(h_out_box, 0, ram.xor(ram.load(h_out_box, 0), dh))
    else:
        doi = d_out[oi]
        for e in range(E_FAST):
            ram.store(f_out, e, ram.xor(ram.load(f_out, e), ram.load(doi, e)))
        ram.store(h_out_box, 0, ram.xor(ram.load(h_out_box, 0), ram.load(d_h_out, oi)))
    qbo = q_blk_out[oi]; qhbo = q_h_blk_out[oi]
    for m in range(BLK_BITS):
        dsm = d_start[m]; qbom = qbo[m]
        for e in range(E_FAST):
            ram.store(dsm, e, ram.xor(ram.load(dsm, e), ram.load(qbom, e)))
        ram.store(d_h_start, m, ram.xor(ram.load(d_h_start, m), ram.load(qhbo, m)))
    for e in range(E_FAST):
        ram.store(f_work, e, ram.load(f_out, e))
    ram.store(h_work_box, 0, ram.load(h_out_box, 0))
    for m in range(BLK_BITS):
        dsm = d_start[m]; dwm = d_work[m]
        for e in range(E_FAST):
            ram.store(dwm, e, ram.load(dsm, e))
        ram.store(d_h_work, m, ram.load(d_h_start, m))
    return ram.ops - ops0


def run_block_counted(ram, f_in, h_in, d_in, d_h_in, q_blk, q_h, q_in_hi, check_steps=None):
    f = list(f_in); h_box = [h_in]
    d = [list(row) for row in d_in]; d_h = list(d_h_in)
    p12_box = [0]
    s1a_ops = 0; max_s1b_ops = 0; pass24_pts = []; snapshots = {}; y_gray = 0
    for t in range(BLK_STEPS):
        t0 = ram.ops
        if t == 0:
            nz = ram.load(f, 0)
            for e in range(1, E_FAST):
                nz = ram.or_(nz, ram.load(f, e))
        else:
            i = (t & -t).bit_length() - 1
            t_hi = t & (t - 1)
            y_gray ^= 1 << i
            di = d[i]
            if t_hi:
                j = (t_hi & -t_hi).bit_length() - 1
                qij = q_blk[i][j]
                nz = 0
                for e in range(E_FAST):
                    dv = ram.xor(ram.load(di, e), ram.load(qij, e))
                    ram.store(di, e, dv)
                    fe = ram.xor(ram.load(f, e), dv)
                    ram.store(f, e, fe)
                    nz = fe if e == 0 else ram.or_(nz, fe)
                dh = ram.xor(ram.load(d_h, i), ram.load(q_h[i], j))
                ram.store(d_h, i, dh)
                ram.store(h_box, 0, ram.xor(ram.load(h_box, 0), dh))
            else:
                nz = 0
                for e in range(E_FAST):
                    fe = ram.xor(ram.load(f, e), ram.load(di, e))
                    ram.store(f, e, fe)
                    nz = fe if e == 0 else ram.or_(nz, fe)
                ram.store(h_box, 0, ram.xor(ram.load(h_box, 0), ram.load(d_h, i)))
        pass_mask = ram.not_(nz)
        has_hit = ram.branch(ram.cmp_ne(pass_mask, 0))
        s1a_ops += ram.ops - t0
        if check_steps and t in check_steps:
            snapshots[t] = (y_gray, list(f), h_box[0])
        if has_hit:
            while True:
                pass_mask, k, ok24, hit_ops = stage1b_hit_counted(ram, pass_mask, h_box, q_in_hi, p12_box)
                if k < 0:
                    break
                loop_more = ram.branch(ram.cmp_ne(pass_mask, 0))
                if hit_ops + 2 > max_s1b_ops:
                    max_s1b_ops = hit_ops + 2
                if ok24:
                    pass24_pts.append((y_gray, k))
                if not loop_more:
                    break
    return s1a_ops, max_s1b_ops, p12_box[0], pass24_pts, snapshots


def exp_advice_check(req):
    m_base, dm, a2, b2, a3, v_basis, r2_eqs = unpack_advice()
    trials_out = []
    for tr in req["trials"]:
        if tr["trial"] != 0:
            trials_out.append({"trial": tr["trial"], "message_a_hex": None, "message_b_hex": None})
            continue
        w_a3 = sum(bin(w).count("1") for w in a3)
        cp_ok = all((a3[x] ^ a3[x + 5] ^ a3[x + 10] ^ a3[x + 15] ^ a3[x + 20]) == 0 for x in range(5))
        l_ok = (apply_L(a2) == b2)
        pad_ok = ((m_base[16] >> 56) & 0xFF) == 0x86 and ((dm[16] >> 56) & 0xFF) == 0
        cap_ok = all(m_base[l] == 0 and dm[l] == 0 for l in range(17, 25))
        v_pad_ok = all(((v[16] >> 56) & 0xFF) == 0 for v in v_basis)
        piv = {}
        for v in v_basis:
            x = 0
            for l in range(17):
                x |= v[l] << (64 * l)
            while x:
                p = (x & -x).bit_length() - 1
                if p in piv:
                    x ^= piv[p]
                else:
                    piv[p] = x
                    break
        rank_v = len(piv)
        # Round-0 differential invariance + Round-1 homogeneous invariance across all 46 basis vectors
        a1_base_a = keccak_p(m_base, 1)
        a1_base_d = [u ^ w for u, w in zip(a1_base_a, keccak_p([m_base[l] ^ dm[l] for l in range(25)], 1))]
        r0_inv = 0
        hits_basis = 0
        for bv in v_basis:
            ma = [m_base[l] ^ (bv[l] if l < 17 else 0) for l in range(25)]
            mb = [ma[l] ^ dm[l] for l in range(25)]
            if [u ^ w for u, w in zip(keccak_p(ma, 1), keccak_p(mb, 1))] == a1_base_d:
                r0_inv += 1
            a2a = keccak_p(ma, 2); a2b = keccak_p(mb, 2)
            if [u ^ w for u, w in zip(a2a, a2b)] == a2 and [u ^ w for u, w in zip(apply_L(a2a), apply_L(a2b))] == b2:
                hits_basis += 1
        # Round-0 affine propagation on 16 organizer-seeded basis pairs + 16 full random combinations
        r0_aff = 0
        hits_rand = 0
        for s_i in range(16):
            hd = hashlib.sha256(f"{tr['seed']}:{s_i}".encode()).digest()
            i1 = hd[0] % DIM_V; i2 = (i1 + 1 + (hd[1] % (DIM_V - 1))) % DIM_V
            m_i = [m_base[l] ^ (v_basis[i1][l] if l < 17 else 0) for l in range(25)]
            m_j = [m_base[l] ^ (v_basis[i2][l] if l < 17 else 0) for l in range(25)]
            m_ij = [m_i[l] ^ (v_basis[i2][l] if l < 17 else 0) for l in range(25)]
            a1_i = keccak_p(m_i, 1); a1_j = keccak_p(m_j, 1); a1_ij = keccak_p(m_ij, 1)
            if all((a1_ij[l] ^ a1_i[l] ^ a1_j[l] ^ a1_base_a[l]) == 0 for l in range(25)):
                r0_aff += 1
            h = int.from_bytes(hd, "little")
            ma = list(m_base)
            for bi in range(DIM_V):
                if (h >> bi) & 1:
                    bv = v_basis[bi]
                    for l in range(17):
                        ma[l] ^= bv[l]
            mb = [ma[l] ^ dm[l] for l in range(25)]
            a2a = keccak_p(ma, 2); a2b = keccak_p(mb, 2)
            if [u ^ w for u, w in zip(a2a, a2b)] == a2 and [u ^ w for u, w in zip(apply_L(a2a), apply_L(a2b))] == b2:
                hits_rand += 1
        chi5 = [sum((((v >> x) & 1) ^ ((1 ^ ((v >> ((x + 1) % 5)) & 1)) & ((v >> ((x + 2) % 5)) & 1))) << x for x in range(5)) for v in range(32)]
        eq_by_row = {}
        for y, z, m5, rhs in r2_eqs:
            eq_by_row.setdefault((y, z), []).append((m5, rhs))
        eq_ok = (len(r2_eqs) == 24)
        for y in range(5):
            for z in range(64):
                b2_row = sum((((b2[x + 5 * y] >> z) & 1) << x) for x in range(5))
                a3_row = sum((((a3[x + 5 * y] >> z) & 1) << x) for x in range(5))
                row_eqs = eq_by_row.get((y, z), [])
                for v5 in range(32):
                    if ((chi5[v5] ^ chi5[v5 ^ b2_row]) == a3_row) != all(((bin(v5 & m5).count("1") & 1) == rhs) for m5, rhs in row_eqs):
                        eq_ok = False; break
                if not eq_ok: break
            if not eq_ok: break
        ok = (w_a3 == 10 and cp_ok and l_ok and pad_ok and cap_ok and v_pad_ok and rank_v == 46 and r0_inv == 46 and r0_aff == 16 and hits_basis == 46 and hits_rand == 16 and eq_ok)
        trials_out.append({
            "trial": 0,
            "message_a_hex": SENTINEL_A,
            "message_b_hex": SENTINEL_PASS_B if ok else SENTINEL_FAIL_B,
            "observations": {"w_a3": w_a3, "rank_v": rank_v, "r0_inv_46": r0_inv, "r0_aff_16": r0_aff, "hits_basis_46": hits_basis, "hits_rand_16": hits_rand},
        })
    return trials_out


def exp_counted_fes(req):
    m_base, dm, a2, b2, a3, v_basis, r2_eqs = unpack_advice()
    trials_out = []
    for tr in req["trials"]:
        tid = tr["trial"]
        if tid >= 2:
            trials_out.append({"trial": tid, "message_a_hex": None, "message_b_hex": None})
            continue
        seed_bytes = bytes.fromhex(tr["seed"])
        seed64 = struct.unpack_from("<Q", seed_bytes, 0)[0]
        coset_id = seed_bytes[8]
        m0, basis = build_trial_space(m_base, v_basis, seed64, coset_id)
        c0, l_vec, q_mat = extract_anf(m0, basis, r2_eqs)
        f_base, l_inner, q_blk, q_in_hi, l_h, q_h = build_inner_tables(c0, l_vec, q_mat)

        ram = WordRAM()
        f_out, h_out0, d_start, d_h_start = block_state_for_outer(0, c0, l_vec, q_mat, f_base, l_inner, l_h)
        h_out_box = [h_out0]
        d_out = [[0] * E_FAST for _ in range(OUTER_BITS)]
        d_h_out = [0] * OUTER_BITS
        for oi in range(OUTER_BITS):
            extra_o = q_mat[18 + oi][18 + oi - 1] if oi >= 1 else 0
            for e in range(E_FAST):
                val = l_inner[18 + oi][e]
                if (extra_o >> e) & 1: val ^= MASK256
                d_out[oi][e] = val
            d_h_out[oi] = l_h[18 + oi] ^ ((extra_o >> 12) & 0xFFF)
        q_out = [[[0] * E_FAST for _ in range(OUTER_BITS)] for _ in range(OUTER_BITS)]
        q_h_out = [[0] * OUTER_BITS for _ in range(OUTER_BITS)]
        for oi in range(OUTER_BITS):
            for oj in range(OUTER_BITS):
                qv = q_mat[18 + oi][18 + oj]
                for e in range(E_FAST):
                    if (qv >> e) & 1: q_out[oi][oj][e] = MASK256
                q_h_out[oi][oj] = (qv >> 12) & 0xFFF
        q_blk_out = [[[0] * E_FAST for _ in range(BLK_BITS)] for _ in range(OUTER_BITS)]
        q_h_blk_out = [[0] * BLK_BITS for _ in range(OUTER_BITS)]
        for oi in range(OUTER_BITS):
            for m in range(BLK_BITS):
                qv = q_mat[8 + m][18 + oi]
                for e in range(E_FAST):
                    if (qv >> e) & 1: q_blk_out[oi][m][e] = MASK256
                q_h_blk_out[oi][m] = (qv >> 12) & 0xFFF
        f_work = [0] * E_FAST; h_work_box = [0]
        d_work = [[0] * E_FAST for _ in range(BLK_BITS)]; d_h_work = [0] * BLK_BITS

        outer_match = True; outer_ops = 0
        for b_step in range(1, 17):
            step_ops = outer_step_counted(ram, b_step, d_out, f_out, d_h_out, h_out_box, q_out, q_h_out, d_start, d_h_start, q_blk_out, q_h_blk_out, f_work, h_work_box, d_work, d_h_work)
            if step_ops > outer_ops: outer_ops = step_ops
            blk_curr = b_step ^ (b_step >> 1)
            f_ref, h_ref, d_ref, d_h_ref = block_state_for_outer(blk_curr, c0, l_vec, q_mat, f_base, l_inner, l_h)
            if not (f_work == f_ref and h_work_box[0] == h_ref and d_work == d_ref and d_h_work == d_h_ref):
                outer_match = False

        blk_curr = struct.unpack_from("<I", seed_bytes, 12)[0] & 0xFFFFF
        f_work, h_w0, d_work, d_h_work = block_state_for_outer(blk_curr, c0, l_vec, q_mat, f_base, l_inner, l_h)
        chk = {0, 1, 2, 3, 17, 63, 64, 255, 512, 1023}
        s1a_ops, max_s1b_ops, p12_cnt, pass24_pts, snaps = run_block_counted(ram, f_work, h_w0, d_work, d_h_work, q_blk, q_h, q_in_hi, check_steps=chk)

        k_check_0 = seed_bytes[16]; k_check_1 = seed_bytes[17]
        snap_ok = True
        for st_t, (yg, fv, hv) in snaps.items():
            for kk in (k_check_0, k_check_1):
                v_coord = (blk_curr << 18) | (yg << 8) | kk
                mp = list(m0)
                for bi in range(N_BITS):
                    if (v_coord >> bi) & 1:
                        bv = basis[bi]
                        for l in range(17): mp[l] ^= bv[l]
                exact_eq = eval_r2_eqs(mp, r2_eqs)
                got_lo = sum((((fv[e] >> kk) & 1) << e) for e in range(E_FAST))
                acc = q_in_hi[kk] ^ hv
                for a in range(8):
                    if (kk >> a) & 1: acc ^= (hv >> (12 * (a + 1)))
                if (got_lo | ((acc & 0xFFF) << 12)) != exact_eq: snap_ok = False

        p24_ok = True
        for yg, kk in pass24_pts:
            v_coord = (blk_curr << 18) | (yg << 8) | kk
            mp = list(m0)
            for bi in range(N_BITS):
                if (v_coord >> bi) & 1:
                    bv = basis[bi]
                    for l in range(17): mp[l] ^= bv[l]
            mb = [mp[l] ^ dm[l] for l in range(25)]
            if eval_r2_eqs(mp, r2_eqs) != 0 or [u ^ w for u, w in zip(keccak_p(mp, 3), keccak_p(mb, 3))] != a3:
                p24_ok = False

        ok = (outer_match and snap_ok and p24_ok and s1a_ops == BLOCK_OPS_EXACT and outer_ops <= OUTER_STEP_BOUND and max_s1b_ops <= S1B_HIT_BOUND)
        trials_out.append({
            "trial": tid,
            "message_a_hex": SENTINEL_A,
            "message_b_hex": SENTINEL_PASS_B if ok else SENTINEL_FAIL_B,
            "observations": {"s1a_block_ops": s1a_ops, "outer_step_ops": outer_ops, "max_s1b_hit_ops": max_s1b_ops, "pass12_in_block": p12_cnt, "pass24_in_block": len(pass24_pts)},
        })
    return trials_out


def exp_pigeonhole_check(req):
    trials_out = []
    for tr in req["trials"]:
        if tr["trial"] != 0:
            trials_out.append({"trial": tr["trial"], "message_a_hex": None, "message_b_hex": None})
            continue
        n = len(COSET_TABLE)
        coset_ids = [row[0] for row in COSET_TABLE]
        distinct_cosets = (len(set(coset_ids)) == n and coset_ids == list(range(n)))
        k = sum(row[2] for row in COSET_TABLE)
        max_p12 = max(row[6] for row in COSET_TABLE)
        max_p24 = max(row[7] for row in COSET_TABLE)
        digs = {row[8] for row in COSET_TABLE if row[2] == 1}
        # Exact zero-assumption deterministic pigeonhole arithmetic:
        # k / 256 >= 113 / 256 = 0.44140625 > 44/100 > 40/100 > 39/100
        pigeon_gt_44 = (k * 100 >= 44 * 256)
        pigeon_gt_40 = (k * 100 >= 40 * 256)
        ok = (n == 136 and distinct_cosets and k == 113 and len(digs) == 113 and max_p12 < P12_CAP and max_p24 < S2_CAP and pigeon_gt_44 and pigeon_gt_40)
        trials_out.append({
            "trial": 0,
            "message_a_hex": SENTINEL_A,
            "message_b_hex": SENTINEL_PASS_B if ok else SENTINEL_FAIL_B,
            "observations": {"n_cosets_tested": n, "n_certified_good": k, "distinct_digests": len(digs), "max_full_pass12": max_p12, "max_full_pass24": max_p24},
        })
    return trials_out


def exp_replay_stratum(req, stratum_idx):
    m_base, dm, a2, b2, a3, v_basis, r2_eqs = unpack_advice()
    stratum = [SUCC_COSETS[i] for i in range(stratum_idx, len(SUCC_COSETS), 4)]
    trials_out = []
    for tr in req["trials"]:
        if tr["trial"] != 0:
            trials_out.append({"trial": tr["trial"], "message_a_hex": None, "message_b_hex": None})
            continue
        pick = int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])).digest(), "little") % len(stratum)
        orig_c, orig_seed, _, blk, exp_yg, exp_k, _, _, exp_dig_pfx = stratum[pick]
        m0, basis = build_trial_space(m_base, v_basis, orig_seed, orig_c)
        c0, l_vec, q_mat = extract_anf(m0, basis, r2_eqs)
        f_base, l_inner, q_blk, q_in_hi, l_h, q_h = build_inner_tables(c0, l_vec, q_mat)
        f_w, h_w, d_w, d_h_w = block_state_for_outer(blk, c0, l_vec, q_mat, f_base, l_inner, l_h)
        ram = WordRAM()
        s1a_ops, max_s1b_ops, p12_cnt, pass24_pts, _ = run_block_counted(ram, f_w, h_w, d_w, d_h_w, q_blk, q_h, q_in_hi)
        found_a = None; found_b = None
        for yg, kk in pass24_pts:
            v_coord = (blk << 18) | (yg << 8) | kk
            ma = list(m0)
            for bi in range(N_BITS):
                if (v_coord >> bi) & 1:
                    bv = basis[bi]
                    for l in range(17): ma[l] ^= bv[l]
            mb = [ma[l] ^ dm[l] for l in range(25)]
            da = sha3_256_r5_from_lanes(ma); db = sha3_256_r5_from_lanes(mb)
            if da == db and yg == exp_yg and kk == exp_k and da.hex().startswith(exp_dig_pfx):
                found_a = struct.pack("<17Q", *ma[:17])[:135].hex()
                found_b = struct.pack("<17Q", *mb[:17])[:135].hex()
                break
        trials_out.append({
            "trial": 0,
            "message_a_hex": found_a,
            "message_b_hex": found_b,
            "observations": {"replayed_coset": orig_c, "stratum_size": len(stratum), "blk": blk, "s1a_block_ops": s1a_ops, "pass24_in_block": len(pass24_pts)},
        })
    return trials_out


def main():
    req = json.loads(sys.stdin.read())
    eid = req["experiment_id"]
    if eid == "r5-advice-check":
        trials_out = exp_advice_check(req)
    elif eid == "r5-counted-fes":
        trials_out = exp_counted_fes(req)
    elif eid == "r5-pigeonhole-check":
        trials_out = exp_pigeonhole_check(req)
    elif eid.startswith("r5-replay-"):
        trials_out = exp_replay_stratum(req, int(eid.split("-")[-1]))
    else:
        raise ValueError(f"Unknown experiment_id: {eid}")
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")))


if __name__ == "__main__":
    main()
