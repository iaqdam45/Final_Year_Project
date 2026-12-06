import builtins
l = builtins._jl; last = None
for e in l:
    if last is None or e[0] != last[0] or abs(e[4] - last[4]) > 0.4 or abs(e[3] - last[3]) > 2 or e[1] - last[1] > 2.0: print(e); last = e
print("final", l[-1], builtins._ph)
