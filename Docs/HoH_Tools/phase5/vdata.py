import json, math
B = json.load(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/p4/blockout.json"))
PATHS = {
 "start_b":   [(152, 438), (110, 405), (60, 372), (0, 330)],
 "entr_ctr":  [(0, 330), (-30, 250), (-80, 160)],
 "street_E":  [(-80, 160), (20, 140), (112, 118)],
 "side_SW":   [(-80, 160), (-130, 205), (-180, 250)],
 "warehouse": [(-80, 160), (-140, 120), (-190, 90), (-222, 62)],
 "north":     [(-80, 160), (-70, 90), (-60, 28)],
 "trail_in":  [(-80, 160), (-140, 180), (-200, 190)],
 "fort":      [(-130, 30), (-150, -40), (-170, -92)],
 "cliff":     [(112, 118), (140, 122), (250, 142)],
 "descent":   [(-250, 0), (-215, 40)],
}
WIDTH = {"street_E": 6, "side_SW": 3.5, "entr_ctr": 5, "warehouse": 4, "north": 4, "trail_in": 4, "start_b": 4, "fort": 3, "cliff": 2.4, "descent": 3}
def seg_d(px, py, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx-ax, by-ay; L = dx*dx+dy*dy
    t = max(0, min(1, ((px-ax)*dx + (py-ay)*dy)/L)) if L else 0
    qx, qy = ax+t*dx, ay+t*dy
    return math.hypot(px-qx, py-qy), (qx, qy), (dx, dy)
def nearest_path(px, py, names=None):
    best = (1e9, None, None, None)
    for n, pts in PATHS.items():
        if names and n not in names: continue
        for a, b in zip(pts, pts[1:]):
            d, q, dirv = seg_d(px, py, a, b)
            if d < best[0]: best = (d, q, n, dirv)
    return best
def path_clear(px, py, margin=1.0):
    """distance from point to the nearest path edge (negative = on the path)"""
    d, q, n, _ = nearest_path(px, py)
    return d - WIDTH.get(n, 4)/2 - margin
