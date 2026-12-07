src0 = open(__file__.replace("p7_river", "p7_level"), encoding="utf-8").read().split("# --- 1.")[0].replace('for p in ("LM_", "LFV_River", "LFV_Trail", "LFV_Dark", "PPV_DarkValley", "PL_DarkGlow", "AMB_", "FX_Snow", "FX_Spindrift"): hv.clear(p)', 'for p in ("LFV_River", "AMB_River"): hv.clear(p)')
exec(src0)
import math
R = [(-1000, 613), (-600, 565), (-200, 525), (100, 490), (220, 452), (320, 395), (500, 250), (750, 125), (1000, 72)]
river = []
for (x0, y0), (x1, y1) in zip(R, R[1:]):
    n = max(1, int(math.hypot(x1-x0, y1-y0)/110))
    for i in range(n): x, y = x0 + (x1-x0)*i/n, y0 + (y1-y0)*i/n; river.append((x, y, hv.ground(x, y)))
src = open(__file__.replace("p7_river", "p7_level"), encoding="utf-8").read()
exec(src[src.index("def lfv"):src.index("for k, (x, y) in enumerate([(-520")])
for k, (x, y, z) in enumerate(river): lfv("LFV_River_%02d" % k, "Env/River/Fog", x, y, z + 4, (18, 18, 3.5), 0.10, 0.12)
D = "/Game/HunzaValley/Audio"
exec(src[src.index("def amb"):src.index('amb("AMB_ValleyWind"')])
for k, (x, y, z) in enumerate(river[::2]): amb("AMB_River_%02d" % k, D + "/SW_HV_River", x, y, z + 2, 25, 70, 0.9)
print(len(river), "river pts; saved", hv.save())
