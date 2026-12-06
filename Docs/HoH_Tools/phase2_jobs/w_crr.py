import builtins
l = builtins._cl
for e in l[::12]: print(e)
print("final", l[-1] if l else None)
