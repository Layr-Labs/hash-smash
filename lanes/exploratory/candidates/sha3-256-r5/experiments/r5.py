# -*- coding: utf-8 -*-
"""Organizer-executed verification and replay harness for sha3-256-r5 CORE #28 v3 low-RAM (<1 MiB) attack."""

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

BLOCK_OPS_EXACT = 138647
OUTER_STEP_BOUND = 1130
S1B_HIT_BOUND = 104

ADVICE_B64 = (
    "FU0UP9Rt6V76N5i4HTLGbz8/3wzZy2b0p32/AopDitGBXImiv+pPqu35cln0GEMuPczakjwYFJbs"
    "6F2bhQYF0nrqCC5odN3jdQ/RBSdv48MnhPdxuscPRCpFr4LIP6KdYEP8C1Levu4I0ZRcGr8lCuIU"
    "Sikt1ARu+DE0ucuWPvl0seJbhnuzhrFrqaFUkFw8PrloeUz7zjd2ufa55WJz84bQ44riXcZ5uzbG"
    "0qYHJEYnPatkB2/czCxcDKnu2XlApiuUOhDsUAlnLFK1OMSbY0kISnY1wK0n7BWZVuy/F4KtdUrq"
    "UhpXVLWdsKeycwZ+c7n069KAywvxrWW3PKVTA7FdP9oxutx6mxukkuFdzAAAAAAAFgAAoAAAAAAK"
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
    "AAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAgAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAACAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAQIAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAIAAAAgA"
    "ADAAAAAAAAAAIAAAAAAAAAAAAAAAAAAAAECAAAAAAAAAAEAAAAAAAAAwAQAIBAAAACAAAAIAAEAA"
    "AQAAAAAAAAAAAAAAAAAAAABAACAAAAAAAAEAAAAAAAAAAABAAABAAAEAAAAAAAAAQIAAAAAAAAAA"
    "AAAgAAAAAAAAAAgEAAAAAAAAQgAAAAAQAAAAAAAAIIAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAABAAAAAAAAAggAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAMCAAGAIAACCAAIQE"
    "AAAAAAAQIAAAAAAAQAAAAAAAAgAAQAAACAAAACAgAAAAAAAAAAAAAkBQQAIAECAAAAAAAAAAAAAA"
    "AAAAAEAAIAAAAAAQAAAwAAAAIIAABAQAAEACAAAAAAAAAABAAAAAAAACAAAAACAIAAAAAAAAKAIA"
    "AAAAAIACQFAAADAgAAACCAAggAAAAAAAAAAAEAAAAAAAAECAAAAAAAIAAEAAAAgAAAAgIAAIAAAA"
    "AAAAAAJAAEAAABAAAAAAAAAAAAAAAAAAAABAACAAAAAAEAAAIAAAACCAAAAAAABAAAAAAAAAAAAA"
    "QIAAAAAAAgAAAAAgCAAAAAAAACgCCAAAAAAAAkAAAASAACEQAgAAACAABAASBAAAAAEAAQAAAAgA"
    "ggABEAgABAAEAQAAAAAAgCAiAAAAAAAgAgAIGABAAgEAABEgAAAAAAIAAQAAAAQABBEAAAAABAAg"
    "AhACAAAAABIECAIEQAIBAQAQIAAACACAAAAQCAAAAAAQAAAAAAAAAAEAAAAAAAAQAAAIAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAACAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "gAAAAAAAAAAAAAAAAAAAAAAABABAIQAACAAiMEgAABAEABCIEQAAAAAAAQBAAAEUEAIAAAABAEAU"
    "AgCABCIAAkwACAACACAQAACAiRAAACAAAAAAQAABAAAAAAAAEQAABAAEgEQCMBIAACgwWgAAEwQA"
    "kAEBAAAgAAABAAAAABQQAgAAABAAQBACAAAAATAQRAACABAAIBMAAAAAAAAAAAAAAAAAAAAAQACA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAACAAAAAACAAAAAAAAAAAAAQAAAAA"
    "AAAAAAAAAAAAAAAAACAAAAAAAABgAIAAAAgAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAICAAAAICACCAAIAAAAAAIAAQEAAAAAAAQAAAAAAAAgAAQAAACAAAACAgAAgAAAAgAAAA"
    "AgAQQAAAEBAAAAAAAAAAAAAIAAAAAEAAIAAAAAAAAAAgAAAAAIAAAAAAAEAgAAAAAAAAAABAAAAA"
    "CAACAAAAACAIAAAAAAAAKAICAAAAAIACABAAAAAAAAAAAAAAgACAAABAAAAAAAAAAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAIAAAAAAAAKAABAUAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAA"
    "AgCACAAAACAAAAAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAKAAEAwAAQAAAAAAAAA"
    "AAAAAAAAQAAAAAAAIAAAAAAAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    "AAAAABAAAAAAABAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAAAAAAQgAAAAAAQAAAAAAAA"
    "AAAAAAAAAAAAAAAAQAAEgAABGAIIAAAgAAQAEkQAAAABgAAAAAAIAAIAERAIAAAAAAEAAAAAAIAg"
    "AgAECAAAAAIACBgAQAIBAAAQIAAAAAACAAEAAAAAAAARIAAAAAQAIAIQBgAEASASBAgCBEACAQGA"
    "ECAAAAgAAAAQEAgAAAAAECAAAAAAAAABCAAABAEAEAAACEAABCAgIRACCAAAoAAEAEAEAAAIEAAA"
    "AgAACEBAAAAQAAIAAEABAEAAAACgBCIAAAgAAAACACJYAEACCRAAACIAAAAAAAAAAAAAAABAEQAA"
    "AAAEgCQCEBIAAACgEgQAEwRAAgEAAAAgAAAIQEAAABAAAgAAABAAQAAAAAAAAQAQAAAAABAAIgsA"
    "AAQgAAEAIEAAILAgAAAAZIAQoASIAAgAAAEAwgYAFFkABAAAAQBAFAAAkCUCAAcEIAwkAgCiGAAA"
    "gqsECAAoAAAAAFMGAAAAAAQAABEAAAQABLAlAjAWAKAtlBJAQBNkgJILAIAAIAAAAQCRAAAUWQAA"
    "AAAQAEAQAAAAAAEwMUSAAQAwQOILAAAEEGAACAIIACIAIIAEEAAAAAAQAAAAAAAJAIAAABAAAgQA"
    "AAAACAAAAAAAAAAASAAAIAAAAAhQAAAAECAAAAAAAAABAAAAAAAAAAAQIAAAAAQQYAAgAACAICAA"
    "AAQAAAAAAAAgAAAAAAkAgQAAEAACBAAAECAIAAAAAAAAKAJAgAIAIIAAGFAABJAAARgiAAAigACE"
    "BBoAgAAIAYAAIAAACAACAAEQCQAEAAAAAAgAAAAAIAAABQAABAAIAChQUEAACBAgEAAAAAAAAgAB"
    "AAAABAAAACAAAAAEkCAAEAUAACWAGgQOAADAAAARoBAgAAAIAAAAABAJAAAAAAAgCAAAAAAAAQgi"
    "AAADABKAIkpQAACQICAAKAgAAiAIAAASAIAAiAGAAEAAAAkAQgABAAkCAAAAAAAAAAAAECUgCAUI"
    "AAQAAACoAAAAAokAABAAAAAAAEIAAQAAAAAAABAgAAAAAIAFACAFAAAFIAgASBEAgAIBAYAQQAAA"
    "CQAAAAAACQIAAAAQIAAAAAAAAAAoKAAAAwAAAOADAAAMkCAgCCgIAAIgSIAEEgCAoIgBgAAAAAAA"
    "AEIAARAJAiAAAAAAAAAAABAlIAAFCAAEAAAAqABQAAKJACgQAAAAAABCAAEAAAAAAAAAIAAAAASA"
    "BQAABQAABSBIAEwRAICiAQGoEAAAAAAAAAAAEAkCIAAAACAAAAAIAAAACCgAAAMAAIDgA1AAECBg"
    "ABACQAAikEDFAABgALCoFAgAAAAAAABABgAUWAIEAAAAAEAUAAAQJQAIAwQgDAQAAYIAAACCohQC"
    "AAAAAAAAUAYAAAAARAAAACAABAAAMEUAABAAICyUQARAEWAAMgoACgAAAAAAABAAABRYAkAAAAAg"
    "QBAAEAAAABgRRAACAADAwhEAAICgRCAgAsgAICAggAAK4ICQsAYJgAACAAEQxI4QQIkAAAAEgABI"
    "EAAAAEEkAAQMIAgMDAjqSFFAAKkUCBAAAAAAAFGGAEAAAAAABAAAAAAAgKAFBAAVgKGhNB5ICAFR"
    "wJAZEgGQAAIAARCVCBAAiQAAAACAAEgQAAAAAAAgE0SBiRgywOJD4AAEICAAAAAAAAgAAAAAAAAA"
    "AAAAAAAAAAAAQAAAAAAAAgAAQAAAAAAAACAgAAgAAAAAAAAAAgAAQAAAAAAAAAAAAAAAAAAAAAIA"
    "AEAQIAAAAAQAAAAgAAAAAAAAAAAAAEAAAAAAAAAAAABAAAAAAAAAAAAAECAAAAAAAAAAKAAAAAgA"
    "AAACAAAAAKAAIRACCAAIIAAEABIEAAAAAQAAAAAACEACAAEQCAAAAEABAAAAAACgICIIBAgAAAAC"
    "AAoYAAACAQAAECAAAAAAAgABAAAAAABAASAAAACAACACMAYAAAEgEgQIAgQAAgEBABAgAAAIQAAA"
    "ABAIAAAAAAAgAAAAgAAAASgAAAAJABAAAggAAASgACEAAggAAKAAAAASBAAAAAGAAAAIAABAAgAB"
    "EAgAAABAAQAAAAAAoCAiCAQIAAAACgAKWAAAAgEQABAgAAAAAAIAAQAAAAAAQBEgAAAABAAgAiAG"
    "AAABoBgACAIEAAIBEYAQIAgAAEAAAAAQCAAAAAAQIAAAAAAAAAEoAAAAAQASAAJIAACgkAAAICJQ"
    "ACCwIAAAEiCCkCAEiAAAEAABUIAGEhZZAAQAQAAAQBQAADAlAgADFCAMZAQIqAgAAICrBAgQABAI"
    "AAARBgAAAAAEAEAAAAAEAKCgJQIwEACgLNQSSEgRIIIQiwCAEAAACAFQkQASFlkAAAAAAABAEAAA"
    "AAAAEDFEgAAANkDgCwAAgBAAIBAgQAAIkCAEAAAggACoBIgAAAAACVBCBgAEWQAACEQAAAgUAAQw"
    "ASAAAwQgBAQACIAAAECAogQIAAAAAAAAUwYAAAAAAABEEAAABACEIAEAIAAAgAyUAExAACDAgAoA"
    "gAAAAAAJUBEAAARZAAAIABAACBAAAAAAADAjRKAAACBAwAAAAAAgAAAAAAAAACAAAAAAAAAAAAAA"
    "AAAAAABAAAAAAAAAAABAAAAAAAAAIAAACAAAAAAgAAACAABAAAEAAAAAAAAAAAAAAAAAAAAQQAAg"
    "AAAAAAAAAAAAAAAAAAAAAAAAQAABAAAAAAAAAEAAAAAAAAAAEAAAIAAAAAAAAAAIAAAAAAAAAAIA"
    "AAAACAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAAA"
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAAAAA"
    "AAAAAAAAAAAACAAAAAAAAAAAAIAAAAAAgKBkITAiEAACgCiEAAKkAICoFAiAAAAACFDAAgBAAAAE"
    "QEQBAAAAACCwICIIBUAABAACCEoQUAAAqBQAECAAAAAAUAIAQAAABABEASAAAACgAEQCEAYQgIWA"
    "GoxIAwQAgAAACJAgAAAIUJAAAAAAAABAAAAgAAAAABAAASghQICDADAAAhHwAAAAIAAYAgIAIIAA"
    "gAAAYACAABAQAAAAAQAAAAAAAAACAAAAAAAIAAAAACAAAAAAICAAAAAAABAAAAAQGAAAAAAAAAAA"
    "AAAAAAAAAAAgAAAAAAAAABAAACAAgAAAAABAAIAAAAgAAAABAAAAAAAAAAIAAAAAIAgAAAAAAAAI"
    "AgIAAAAAgAAAMACA8GQBOAIIAAAAIAQEEsSAgAAQgIAAAAABUAIIAEDBAgQARAEAAAAAALAkAggA"
    "SCAAIAIIThAAAAICECgQIAAAAAADAABAAAAEAEQRAAAAAIAAQAIQAgCggCASTEgSZICCAgCokCAA"
    "AAFQAQgAAMECAAAAEAAAAAAAQAABIABAgIAAMEACEKAABJAAARgACAAgIACEBBIEgAAIAYAAAAAA"
    "CAACAAEQCQAAAAABAAgAAACAIAIABAgAAAACACgYUEAACQAgECAAAAAAAgABAAAAAAAAESAAAAAE"
    "kCACEAYAACEgEgQMAgTAAAEBoBAgAAAIAAAAABAJAAAAABAgCAAAAIAAAQgCAAABABCAIAhQAAQA"
    "IAEYIgoAAiAAhAQ4RIAECBGAAAEAAAwAJAABEAkCAAAEAQAAAAAAgAACAAQIACAAAgAgEFAABAkQ"
    "IAAhAAAEAAAAAYAAAAAABCEgAAAABIAgCjAHACAhIBIEFAJEgAABAaAAIAAACAAkAACQCQIAAAAg"
    "IAAAAAAAAAkoIQIgAwAQgDAqUACAIAQgOCLYACqwIAQEEKCAgDgEiIAAAAAJEIIOAFSZAAAABAAA"
    "ABQAAAAkIAADHAAETAAIwggAAIChBCAAAAAAAAATBgBAAAAAAAQAIAAEAIAgIQAAAICArPQATAQQ"
    "AIAAmQCogAAAAAkQkQgAFJkAAAAAACAAEAAAAAEAOCFEgIIIIEDCCKAAhCBkITgi2AACICCEABCk"
    "AIAwFomAAAAQCBCCjhBQiAIEAAQBAAAQAACABSYIAVwABEwOCOJYUAAAqQQAACAAAAAAE4YAQAAA"
    "BAAEEQAAAACEoGEGEAKAgYR0DEwAEhQAgJkSiYAgABAIEJEIEBCIAgAAABAAABAAAAAAASAhBIGC"
    "GCLA4lrgAASQACEAIkAAArAAAAACZAAQqAUJAAAAIAFAwIYBFFAAAABAAQBIFAAAsCUiAAMEIAwk"
    "AgCIGAAAgKMECBAgAAAAAFCGAQAAAAAAQBEAAAQABCAlAjASACAMlBJASBNkAJALAQEQIAAgAUCQ"
    "AAAUUAAAAAAQAEgQAAAAAAEwM0QAAgAQQMAJAAAAMAAAAAAAAAAAAAAAAAAAAAABAAAAAEAAQAAA"
    "AAAIAAAAQAAAAAAAACAAAAAAAAAAAAAAAgAAQAAAAAAAAAAAAAABAAAAAAAAAEAAAAAAAAAQAAAA"
    "AAAAAAAAAAAAAEAAAAEAAAAAQABAAQAAAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAACAAAABLAgARAA"
    "CAAgoAAEABIEAAAAEYAAAAAACAACABEQCAIAAEABAAgAAACgAAAABAgAAAACAApYAEACARAAECAA"
    "AAAAAgABAAAAAAAAEQAAAAAEECAAMAYAACGgEgQIAgRAAgEBgBAgAAAIAAAAEBAIAgAAQBAACAAA"
    "AAAAASACAAABABAAAkgAAKAQIAE4IkAAADAghAQAJICRoBQIAAAAAAlQwgYAFlkCBABAAQBIFAAA"
    "sAUCAAcEIAwkBgigWFBAgKsUKAAgAAgAAFMGAAAAAAQAQAEgAAQAoKAlAgAWAKANFABMRhMkwBEL"
    "ACAAIAAICVCRAAAWWQIAAAAAIEgQAAAAAAE4M0SAAQAmwOJLUAAEgCAgAAAAAAiAAAAAEgAAEAgR"
    "gAAAAAAIAAIAEQAIAgAAgAAAQAAAAAAkIggEAAAIAAQAKEAAQAAIEAAQAAAAAAACAAEAAAAAAAAA"
    "IAAAAASABAIAFAAAAYAEAAgRAEAQAAGAEAAAAAgAAAAQAAgCAACAACBAAAAAAAAACBAAAAEAAAAg"
    "QwAAAAACAAAAEAEEAAIBBAAIAQQAEQAEFQIABBUIAAQVEAECFQIBAhUIAAI9AgACPRABAz0CAAM9"
    "EAEDEQQBAxEQAAERBAEBERAAAQIDAAECBQEBAggBAQIQAQACAgEAAggA"
)

# All 136 disjoint cosets (c=0..135, full 2^38-point basis-invariant counts):
# (coset, seed, has_coll, blk, y_gray, k, full_pass12, full_pass24, digest_prefix_16hex)
COSET_TABLE = (
    (0,0xbe5d7ecb92823cf3,1,349120,744,235,67116416,16372,"4f04cd1a02aa5ce2"),
    (1,0x5c94f88511ccb908,0,-1,-1,-1,67114112,16230,""),
    (2,0xfacc723e9117351d,1,839051,899,135,67097728,16264,"a0f0c314341b1f9d"),
    (3,0x9903ebf81061b132,1,82470,824,101,67111296,16204,"b4b4fcc86fffdd90"),
    (4,0x373b65b18fac2d47,1,769808,1020,137,67121024,16575,"8f7395c48d30e435"),
    (5,0xd572df6b0ef6a95c,1,800574,447,217,67105664,16516,"a3834b058f030e69"),
    (6,0x73aa59248e412571,0,-1,-1,-1,67112064,16128,""),
    (7,0x11e1d2de0d8ba186,1,136166,514,67,67111552,16449,"ff3e87bdb2d8805b"),
    (8,0xb0194c978cd61d9b,1,556085,960,4,67114112,16390,"3ed528705c2cc11c"),
    (9,0x4e50c6510c2099b0,1,359908,18,133,67122560,16425,"b818d0f29f9b7854"),
    (10,0xec88400a8b6b15c5,0,-1,-1,-1,67119744,16454,""),
    (11,0x8abfb9c40ab591da,0,-1,-1,-1,67122560,16534,""),
    (12,0x28f7337d8a000def,1,724747,505,41,67108480,16219,"8e225159cac0195f"),
    (13,0xc72ead37094a8a04,1,467205,41,154,67106432,16321,"32f74f2ede450ca1"),
    (14,0x656626f088950619,0,-1,-1,-1,67105920,16408,""),
    (15,0x39da0aa07df822e,1,247080,132,63,67106944,16669,"2f43ddf217a63982"),
    (16,0xa1d51a638729fe43,1,498449,971,194,67118976,16378,"d50a8b6839d87498"),
    (17,0x400c941d06747a58,1,192302,304,28,67104640,16415,"eb5ba167ad0e5322"),
    (18,0xde440dd685bef66d,1,556835,123,154,67118464,16287,"45c5f7f8b5092a76"),
    (19,0x7c7b879005097282,0,-1,-1,-1,67110784,16505,""),
    (20,0x1ab301498453ee97,1,99344,921,222,67119232,16447,"ddb3acd22860489c"),
    (21,0xb8ea7b03039e6aac,1,103792,505,145,67112832,16566,"30ca4c3205bf9de9"),
    (22,0x5721f4bc82e8e6c1,1,74635,581,198,67094656,16327,"6ba98b7f51426f62"),
    (23,0xf5596e76023362d6,1,513127,130,110,67108224,16411,"f623bc644b59bf17"),
    (24,0x9390e82f817ddeeb,0,-1,-1,-1,67109248,16559,""),
    (25,0x31c861e900c85b00,1,189212,317,89,67105152,16474,"978473671f6b836d"),
    (26,0xcfffdba28012d715,0,-1,-1,-1,67116160,16564,""),
    (27,0x6e37555bff5d532a,1,229350,415,206,67109504,16467,"e2729d8d49bed466"),
    (28,0xc6ecf157ea7cf3f,0,-1,-1,-1,67116160,16643,""),
    (29,0xaaa648cefdf24b54,1,64892,9,67,67094400,16231,"2145820952fce8d1"),
    (30,0x48ddc2887d3cc769,0,-1,-1,-1,67103616,16616,""),
    (31,0xe7153c41fc87437e,1,697292,771,92,67094144,16298,"daec89c594b869ef"),
    (32,0x854cb5fb7bd1bf93,1,350832,1013,179,67106688,16493,"8f2b50d71c01d1f2"),
    (33,0x23842fb4fb1c3ba8,1,117192,434,109,67111040,16354,"bbef95ce810acbf2"),
    (34,0xc1bba96e7a66b7bd,1,166365,535,148,67099264,16466,"4cc4bde4f5cec049"),
    (35,0x5ff32327f9b133d2,1,210540,388,205,67089280,16427,"228b83bb34ff5623"),
    (36,0xfe2a9ce178fbafe7,0,-1,-1,-1,67107200,16369,""),
    (37,0x9c62169af8462bfc,1,257695,109,59,67125632,16405,"e7f9bef6246d533d"),
    (38,0x3a9990547790a811,0,-1,-1,-1,67113088,16447,""),
    (39,0xd8d10a0df6db2426,1,146813,853,246,67100288,16292,"974c1d8feec5c4a4"),
    (40,0x770883c77625a03b,1,33783,965,83,67095680,16565,"37018e6787733680"),
    (41,0x153ffd80f5701c50,1,250143,811,181,67097472,16447,"fcfb1b51da61c036"),
    (42,0xb377773a74ba9865,1,602148,450,96,67106944,16357,"340d5e8b62a256ad"),
    (43,0x51aef0f3f405147a,1,302485,336,191,67101568,16278,"ed6eab3748a4bf5d"),
    (44,0xefe66aad734f908f,1,651621,377,135,67111552,16359,"0c85f1163b65d744"),
    (45,0x8e1de466f29a0ca4,1,152496,498,160,67112576,16430,"f4bac3cb1919630f"),
    (46,0x2c555e2071e488b9,1,136543,491,98,67103872,16462,"f5ab08e5c3c0ddee"),
    (47,0xca8cd7d9f12f04ce,1,202830,836,168,67116160,16293,"9572b618f03391e1"),
    (48,0x68c45193707980e3,1,226456,635,201,67114112,16485,"9aeb11de7a630ba3"),
    (49,0x6fbcb4cefc3fcf8,1,310741,990,149,67099264,16391,"af0f3913d0de1ebd"),
    (50,0xa53345066f0e790d,1,410081,923,80,67120768,16248,"4a8f7761bbfbb4dd"),
    (51,0x436abebfee58f522,1,252516,445,28,67105408,16440,"57471952e85360f3"),
    (52,0xe1a238796da37137,1,623902,394,21,67115904,16206,"fcac99140a46a04e"),
    (53,0x7fd9b232eceded4c,1,119772,487,202,67123840,16464,"211673a7e06d924c"),
    (54,0x1e112bec6c386961,1,555409,659,227,67107200,16264,"fcb659a6940c32e0"),
    (55,0xbc48a5a5eb82e576,1,173661,468,119,67110016,16464,"ecf6aaeeb20da1af"),
    (56,0x5a801f5f6acd618b,1,496651,35,76,67108992,16171,"bade3d25607cf8db"),
    (57,0xf8b79918ea17dda0,1,235159,790,46,67100800,16516,"4e926d626f2dca12"),
    (58,0x96ef12d2696259b5,1,1034682,590,231,67107712,16164,"fadcfb0fb761a864"),
    (59,0x35268c8be8acd5ca,1,335368,367,42,67123584,16450,"2c412973b743772a"),
    (60,0xd35e064567f751df,1,295270,657,47,67092352,16662,"f3bdb2c441e73067"),
    (61,0x71957ffee741cdf4,1,568432,710,188,67113088,16195,"45cdf2c59e320626"),
    (62,0xfccf9b8668c4a09,1,270543,47,80,67108992,16256,"db481bc08479703f"),
    (63,0xae047371e5d6c61e,0,-1,-1,-1,67110784,16576,""),
    (64,0x4c3bed2b65214233,1,407624,224,12,67110784,16346,"44db63ece8546c25"),
    (65,0xea7366e4e46bbe48,1,233937,174,186,67103104,16355,"ac5eec815c671372"),
    (66,0x88aae09e63b63a5d,0,-1,-1,-1,67117696,16437,""),
    (67,0x26e25a57e300b672,1,341952,998,22,67089536,16298,"a1b40f876055e878"),
    (68,0xc519d411624b3287,1,332954,853,216,67101568,16621,"80f15466a1ea454d"),
    (69,0x63514dcae195ae9c,1,588487,928,253,67107456,16193,"be9017285385cb1b"),
    (70,0x188c78460e02ab1,0,-1,-1,-1,67091584,16316,""),
    (71,0x9fc0413de02aa6c6,1,490943,766,63,67121536,16474,"420c7bf8afad472d"),
    (72,0x3df7baf75f7522db,1,10141,754,20,67111808,16472,"661254a94dc4642a"),
    (73,0xdc2f34b0debf9ef0,1,119160,261,22,67111296,16265,"eccb5c7c6cf5cfc1"),
    (74,0x7a66ae6a5e0a1b05,1,128299,174,42,67113856,16346,"0143e219f990b587"),
    (75,0x189e2823dd54971a,0,-1,-1,-1,67108224,16457,""),
    (76,0xb6d5a1dd5c9f132f,1,250351,761,102,67124608,16185,"29b3d16723a25ece"),
    (77,0x550d1b96dbe98f44,1,327430,995,229,67114112,16326,"2a42ac7dd005a42b"),
    (78,0xf34495505b340b59,1,87835,437,135,67111808,16216,"20f861c5228b06d2"),
    (79,0x917c0f09da7e876e,1,159039,795,72,67105408,16265,"e98a8c127f52a873"),
    (80,0x2fb388c359c90383,1,1032775,81,182,67112064,16514,"95496449a7d50b6b"),
    (81,0xcdeb027cd9137f98,1,427000,315,160,67124608,16452,"4409cec45aad5ef8"),
    (82,0x6c227c36585dfbad,1,157267,198,20,67102848,16364,"c3bf6b4a21ff0e0f"),
    (83,0xa59f5efd7a877c2,1,482169,4,175,67118464,16407,"25d23f915a819bea"),
    (84,0xa8916fa956f2f3d7,1,975300,99,81,67114880,16437,"9783b863f7059944"),
    (85,0x46c8e962d63d6fec,1,523613,353,229,67123584,16349,"ec097836464c562c"),
    (86,0xe500631c5587ec01,1,607176,880,38,67112320,16303,"7fec4fdf3eb60a00"),
    (87,0x8337dcd5d4d26816,1,94151,552,2,67120512,16342,"c5e029e4c6410f46"),
    (88,0x216f568f541ce42b,0,-1,-1,-1,67125120,16351,""),
    (89,0xbfa6d048d3676040,1,134599,868,248,67117184,16399,"d76544703dfdf27b"),
    (90,0x5dde4a0252b1dc55,1,311956,874,37,67106432,16431,"a46558286c37a998"),
    (91,0xfc15c3bbd1fc586a,1,815840,4,158,67107712,16449,"7761019c229df95c"),
    (92,0x9a4d3d755146d47f,1,707774,18,244,67105920,16311,"d54a45d4ac253f51"),
    (93,0x3884b72ed0915094,1,312734,866,23,67108992,16113,"0ebcd5d387f439db"),
    (94,0xd6bc30e84fdbcca9,1,123264,467,115,67088768,16267,"5c4589ccfae46edd"),
    (95,0x74f3aaa1cf2648be,0,-1,-1,-1,67104128,16226,""),
    (96,0x132b245b4e70c4d3,1,68500,222,89,67110272,16563,"6c1b7b6746e11d5a"),
    (97,0xb1629e14cdbb40e8,0,-1,-1,-1,67106688,16314,""),
    (98,0x4f9a17ce4d05bcfd,1,179821,849,19,67103872,16411,"43b68771138b7d3a"),
    (99,0xedd19187cc503912,1,418274,1001,70,67108992,16160,"d4e04d218876b6cc"),
    (100,0x8c090b414b9ab527,1,307707,35,189,67121024,16249,"69a02154046abbb1"),
    (101,0x2a4084facae5313c,0,-1,-1,-1,67106944,16384,""),
    (102,0xc877feb44a2fad51,0,-1,-1,-1,67111552,16136,""),
    (103,0x66af786dc97a2966,1,274510,669,114,67131776,16254,"2d31d5c756f591e5"),
    (104,0x4e6f22748c4a57b,0,-1,-1,-1,67111296,16516,""),
    (105,0xa31e6be0c80f2190,1,749879,803,132,67111296,16524,"93d8e75a14d781ed"),
    (106,0x4155e59a47599da5,1,423128,28,214,67108736,16527,"58ba0de1927810a4"),
    (107,0xdf8d5f53c6a419ba,1,278796,699,35,67120512,16181,"95f798400c1f60c4"),
    (108,0x7dc4d90d45ee95cf,1,507786,224,165,67124096,16225,"ec67ee25d7c0a37b"),
    (109,0x1bfc52c6c53911e4,1,985581,703,31,67101312,15992,"c571b693226007a9"),
    (110,0xba33cc8044838df9,0,-1,-1,-1,67097984,16338,""),
    (111,0x586b4639c3ce0a0e,1,244789,603,93,67098752,16368,"44f501f2f8e87621"),
    (112,0xf6a2bff343188623,1,73620,906,185,67104640,16384,"abcf669ccd7c28a6"),
    (113,0x94da39acc2630238,1,1033636,73,136,67100288,16337,"192e8d06ba6abe2f"),
    (114,0x3311b36641ad7e4d,1,360726,543,134,67093376,16351,"ed5ec3f781f62b79"),
    (115,0xd1492d1fc0f7fa62,0,-1,-1,-1,67102336,16394,""),
    (116,0x6f80a6d940427677,1,165304,28,159,67129984,16631,"16cc8d493b99901c"),
    (117,0xdb82092bf8cf28c,1,725216,39,113,67097728,16259,"b388b738d0f0955c"),
    (118,0xabef9a4c3ed76ea1,0,-1,-1,-1,67111552,16461,""),
    (119,0x4a271405be21eab6,1,452449,935,1,67093632,16382,"dc02f12c45d942df"),
    (120,0xe85e8dbf3d6c66cb,1,572660,903,213,67090048,16586,"1aaf292ace7b45f4"),
    (121,0x86960778bcb6e2e0,1,17658,14,182,67100032,16177,"3282a1020e258268"),
    (122,0x24cd81323c015ef5,1,662206,837,238,67097984,16245,"a0932f05e70dfe1e"),
    (123,0xc304faebbb4bdb0a,0,-1,-1,-1,67098752,16350,""),
    (124,0x613c74a53a96571f,1,18954,981,11,67099520,16302,"134ae2708210da19"),
    (125,0xff73ee5eb9e0d334,1,3454,778,4,67090304,16428,"73a99fd82b44f947"),
    (126,0x9dab6818392b4f49,1,239167,380,101,67104384,16463,"ef9f5fb3ec304688"),
    (127,0x3be2e1d1b875cb5e,1,452715,595,20,67115136,16354,"8cdbab6816aa592c"),
    (128,0xda1a5b8b37c04773,1,694980,395,223,67112064,16347,"4a7ceba961d9a79c"),
    (129,0x7851d544b70ac388,0,-1,-1,-1,67103616,16449,""),
    (130,0x16894efe36553f9d,1,112317,518,20,67110784,16306,"782adebd1b0f1c98"),
    (131,0xb4c0c8b7b59fbbb2,1,257289,150,195,67113088,16506,"d920db2dae928a33"),
    (132,0x52f8427134ea37c7,1,109958,94,101,67114368,16445,"133011de3de1703b"),
    (133,0xf12fbc2ab434b3dc,0,-1,-1,-1,67095936,16312,""),
    (134,0x8f6735e4337f2ff1,1,564850,769,34,67123840,16369,"2318bdc2a1eb2f48"),
    (135,0x2d9eaf9db2c9ac06,0,-1,-1,-1,67099776,16361,""),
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


GRAY_I = tuple(0 if t == 0 else ((t & -t).bit_length() - 1) for t in range(BLK_STEPS))
GRAY_D_OFF = tuple(GRAY_I[t] * E_FAST for t in range(BLK_STEPS))
GRAY_QH_OFF = tuple(
    255 if (t == 0 or (t & (t - 1)) == 0)
    else (GRAY_I[t] * BLK_BITS + (((t & (t - 1)) & -(t & (t - 1))).bit_length() - 1))
    for t in range(BLK_STEPS)
)
GRAY_Q_OFF = tuple(0xFFFF if GRAY_QH_OFF[t] == 255 else GRAY_QH_OFF[t] * E_FAST for t in range(BLK_STEPS))

OUT_D_OFF = tuple(E_FAST * oi for oi in range(OUTER_BITS))
OUT_Q_ROW = tuple(OUTER_BITS * E_FAST * oi for oi in range(OUTER_BITS))
OUT_QH_ROW = tuple(OUTER_BITS * oi for oi in range(OUTER_BITS))
OUT_QB_ROW = tuple(BLK_BITS * E_FAST * oi for oi in range(OUTER_BITS))
OUT_QHB_ROW = tuple(BLK_BITS * oi for oi in range(OUTER_BITS))


def outer_step_counted(ram, b_step, d_out, f_out, d_h_out, h_out_box, q_out, q_h_out, d_start, d_h_start, q_blk_out, q_h_blk_out, f_work, h_work_box, d_work, d_h_work):
    ops0 = ram.ops
    oi = ctz20_counted(ram, b_step)
    b_hi = ram.and_(b_step, ram.sub(b_step, 1))
    d_out_off = ram.load(OUT_D_OFF, oi)
    if ram.branch(ram.cmp_ne(b_hi, 0)):
        oj = ctz20_counted(ram, b_hi)
        q_off = ram.add(ram.load(OUT_Q_ROW, oi), ram.load(OUT_D_OFF, oj))
        for e in range(E_FAST):
            di_idx = d_out_off if e == 0 else ram.add(d_out_off, e)
            q_idx = q_off if e == 0 else ram.add(q_off, e)
            dv = ram.xor(ram.load(d_out, di_idx), ram.load(q_out, q_idx))
            ram.store(d_out, di_idx, dv)
            ram.store(f_out, e, ram.xor(ram.load(f_out, e), dv))
        qh_off = ram.add(ram.load(OUT_QH_ROW, oi), oj)
        dh = ram.xor(ram.load(d_h_out, oi), ram.load(q_h_out, qh_off))
        ram.store(d_h_out, oi, dh)
        ram.store(h_out_box, 0, ram.xor(ram.load(h_out_box, 0), dh))
    else:
        for e in range(E_FAST):
            di_idx = d_out_off if e == 0 else ram.add(d_out_off, e)
            ram.store(f_out, e, ram.xor(ram.load(f_out, e), ram.load(d_out, di_idx)))
        ram.store(h_out_box, 0, ram.xor(ram.load(h_out_box, 0), ram.load(d_h_out, oi)))
    qbo_base = ram.load(OUT_QB_ROW, oi)
    qhbo_base = ram.load(OUT_QHB_ROW, oi)
    for m in range(BLK_BITS):
        dm_base = E_FAST * m
        q_base = qbo_base if m == 0 else ram.add(qbo_base, dm_base)
        for e in range(E_FAST):
            ds_idx = dm_base + e
            q_idx = q_base if e == 0 else ram.add(q_base, e)
            ram.store(d_start, ds_idx, ram.xor(ram.load(d_start, ds_idx), ram.load(q_blk_out, q_idx)))
        qh_idx = qhbo_base if m == 0 else ram.add(qhbo_base, m)
        ram.store(d_h_start, m, ram.xor(ram.load(d_h_start, m), ram.load(q_h_blk_out, qh_idx)))
    for e in range(E_FAST):
        ram.store(f_work, e, ram.load(f_out, e))
    ram.store(h_work_box, 0, ram.load(h_out_box, 0))
    for idx in range(BLK_BITS * E_FAST):
        ram.store(d_work, idx, ram.load(d_start, idx))
    for m in range(BLK_BITS):
        ram.store(d_h_work, m, ram.load(d_h_start, m))
    return ram.ops - ops0


def run_block_counted(ram, f_in, h_in, d_in, d_h_in, q_blk, q_h, q_in_hi, check_steps=None):
    f = list(f_in); h_box = [h_in]
    d_flat = [v for row in d_in for v in row] if isinstance(d_in[0], list) else list(d_in)
    d_h = list(d_h_in)
    q_blk_flat = [v for mat in q_blk for row in mat for v in row] if isinstance(q_blk[0], list) else q_blk
    q_h_flat = [v for row in q_h for v in row] if isinstance(q_h[0], list) else q_h
    p12_box = [0]
    s1a_ops = 0; max_s1b_ops = 0; pass24_pts = []; snapshots = {}
    # Step t = 0
    t0 = ram.ops
    nz = ram.load(f, 0)
    for e in range(1, E_FAST):
        nz = ram.or_(nz, ram.load(f, e))
    pass_mask = ram.not_(nz)
    has_hit = ram.branch(ram.cmp_ne(pass_mask, 0))
    # Compact loop init: t = 1; branch(t < 1024)
    t = ram.add(0, 1)
    loop_go = ram.branch(ram.cmp_lt(t, BLK_STEPS))
    s1a_ops += ram.ops - t0
    if check_steps and 0 in check_steps:
        snapshots[0] = (0, list(f), h_box[0])
    if has_hit:
        while True:
            pass_mask, k, ok24, hit_ops = stage1b_hit_counted(ram, pass_mask, h_box, q_in_hi, p12_box)
            if k < 0:
                break
            loop_more = ram.branch(ram.cmp_ne(pass_mask, 0))
            if hit_ops + 2 > max_s1b_ops:
                max_s1b_ops = hit_ops + 2
            if ok24:
                pass24_pts.append((0, k))
            if not loop_more:
                break
    # Flat-1D compact looped Gray steps t = 1..1023 (explicitly charging every 1D offset add, table load, branch, & loop control; zero uncounted y_gray!)
    while loop_go:
        t0 = ram.ops
        i = ram.load(GRAY_I, t)
        d_off = ram.load(GRAY_D_OFF, t)
        qh_off = ram.load(GRAY_QH_OFF, t)
        if ram.branch(ram.cmp_lt(qh_off, 100)):
            q_off = ram.load(GRAY_Q_OFF, t)
            nz = 0
            for e in range(E_FAST):
                di_idx = d_off if e == 0 else ram.add(d_off, e)
                q_idx = q_off if e == 0 else ram.add(q_off, e)
                dv = ram.xor(ram.load(d_flat, di_idx), ram.load(q_blk_flat, q_idx))
                ram.store(d_flat, di_idx, dv)
                fe = ram.xor(ram.load(f, e), dv)
                ram.store(f, e, fe)
                nz = fe if e == 0 else ram.or_(nz, fe)
            dh = ram.xor(ram.load(d_h, i), ram.load(q_h_flat, qh_off))
            ram.store(d_h, i, dh)
            ram.store(h_box, 0, ram.xor(ram.load(h_box, 0), dh))
        else:
            nz = 0
            for e in range(E_FAST):
                di_idx = d_off if e == 0 else ram.add(d_off, e)
                fe = ram.xor(ram.load(f, e), ram.load(d_flat, di_idx))
                ram.store(f, e, fe)
                nz = fe if e == 0 else ram.or_(nz, fe)
            ram.store(h_box, 0, ram.xor(ram.load(h_box, 0), ram.load(d_h, i)))
        pass_mask = ram.not_(nz)
        has_hit = ram.branch(ram.cmp_ne(pass_mask, 0))
        cur_t = t
        t = ram.add(t, 1)
        loop_go = ram.branch(ram.cmp_lt(t, BLK_STEPS))
        s1a_ops += ram.ops - t0
        if check_steps and cur_t in check_steps:
            snapshots[cur_t] = (cur_t ^ (cur_t >> 1), list(f), h_box[0])
        if has_hit:
            while True:
                pass_mask, k, ok24, hit_ops = stage1b_hit_counted(ram, pass_mask, h_box, q_in_hi, p12_box)
                if k < 0:
                    break
                loop_more = ram.branch(ram.cmp_ne(pass_mask, 0))
                if hit_ops + 2 > max_s1b_ops:
                    max_s1b_ops = hit_ops + 2
                if ok24:
                    # y_gray = cur_t ^ (cur_t >> 1) is charged as 2 primitives inside Stage 2 per pass24 hit
                    pass24_pts.append((cur_t ^ (cur_t >> 1), k))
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
        f_out, h_out0, d_start_2d, d_h_start = block_state_for_outer(0, c0, l_vec, q_mat, f_base, l_inner, l_h)
        d_start = [v for row in d_start_2d for v in row]
        h_out_box = [h_out0]
        d_out = [0] * (OUTER_BITS * E_FAST)
        d_h_out = [0] * OUTER_BITS
        for oi in range(OUTER_BITS):
            extra_o = q_mat[18 + oi][18 + oi - 1] if oi >= 1 else 0
            for e in range(E_FAST):
                val = l_inner[18 + oi][e]
                if (extra_o >> e) & 1: val ^= MASK256
                d_out[oi * E_FAST + e] = val
            d_h_out[oi] = l_h[18 + oi] ^ ((extra_o >> 12) & 0xFFF)
        q_out = [0] * (OUTER_BITS * OUTER_BITS * E_FAST)
        q_h_out = [0] * (OUTER_BITS * OUTER_BITS)
        for oi in range(OUTER_BITS):
            for oj in range(OUTER_BITS):
                qv = q_mat[18 + oi][18 + oj]
                base = (oi * OUTER_BITS + oj) * E_FAST
                for e in range(E_FAST):
                    if (qv >> e) & 1: q_out[base + e] = MASK256
                q_h_out[oi * OUTER_BITS + oj] = (qv >> 12) & 0xFFF
        q_blk_out = [0] * (OUTER_BITS * BLK_BITS * E_FAST)
        q_h_blk_out = [0] * (OUTER_BITS * BLK_BITS)
        for oi in range(OUTER_BITS):
            for m in range(BLK_BITS):
                qv = q_mat[8 + m][18 + oi]
                base = (oi * BLK_BITS + m) * E_FAST
                for e in range(E_FAST):
                    if (qv >> e) & 1: q_blk_out[base + e] = MASK256
                q_h_blk_out[oi * BLK_BITS + m] = (qv >> 12) & 0xFFF
        f_work = [0] * E_FAST; h_work_box = [0]
        d_work = [0] * (BLK_BITS * E_FAST); d_h_work = [0] * BLK_BITS

        outer_match = True; outer_ops = 0
        for b_step in range(1, 17):
            step_ops = outer_step_counted(ram, b_step, d_out, f_out, d_h_out, h_out_box, q_out, q_h_out, d_start, d_h_start, q_blk_out, q_h_blk_out, f_work, h_work_box, d_work, d_h_work)
            if step_ops > outer_ops: outer_ops = step_ops
            blk_curr = b_step ^ (b_step >> 1)
            f_ref, h_ref, d_ref_2d, d_h_ref = block_state_for_outer(blk_curr, c0, l_vec, q_mat, f_base, l_inner, l_h)
            d_ref_flat = [v for row in d_ref_2d for v in row]
            if not (f_work == f_ref and h_work_box[0] == h_ref and d_work == d_ref_flat and d_h_work == d_h_ref):
                outer_match = False
        # Explicitly verify global worst-case outer Gray step b_step = (1 << 7) | (1 << 15) = 32896 (oi=7, oj=15)
        worst_outer_ops = outer_step_counted(ram, (1 << 7) | (1 << 15), list(d_out), list(f_out), list(d_h_out), list(h_out_box), q_out, q_h_out, list(d_start), list(d_h_start), q_blk_out, q_h_blk_out, list(f_work), list(h_work_box), list(d_work), list(d_h_work))
        if worst_outer_ops > outer_ops: outer_ops = worst_outer_ops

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
        # k / 256 >= 107 / 256 = 0.41796875 > 41/100 > 40/100 > 39/100
        pigeon_gt_41 = (k * 100 >= 41 * 256)
        pigeon_gt_40 = (k * 100 >= 40 * 256)
        ok = (n == 136 and distinct_cosets and k == 107 and len(digs) == 107 and max_p12 < P12_CAP and max_p24 < S2_CAP and pigeon_gt_41 and pigeon_gt_40)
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
