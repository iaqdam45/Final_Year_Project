import builtins
l = builtins._jl; last = None
for e in l:
    if last is None or abs(e[2] - last[2]) > 0.3 or e[0] - last[0] > 1.0: print(e); last = e
print("final", l[-1])
