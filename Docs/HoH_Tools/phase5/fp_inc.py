FP = {"forest_in": [(-60, 28), (-50, -40), (-30, -100), (-20, -150)],
      "forest": [(-20, -150), (15, -205), (35, -245), (85, -290), (112, -338), (88, -382), (40, -405), (-8, -410), (-50, -378), (-68, -325), (-62, -262), (-45, -205), (-20, -150)],
      "stash": [(-57, -356), (-95, -390), (-130, -420)]}
def pdist(x, y):
    best = (1e9, None, None)
    for n, pts in FP.items():
        for a, b in zip(pts, pts[1:]):
            d, q, dv = vdata.seg_d(x, y, a, b)
            if d < best[0]: best = (d, q, dv)
    return best
LOGS = {}
