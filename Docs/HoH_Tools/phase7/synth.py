# Ambience loops (22.05 kHz mono, 20 s, seamless crossfade). Pure Python.
import math, random, struct, wave, sys
SR, D = 22050, 20.0; N = int(SR*D); OUT = sys.argv[1]
def lp(x, a):
    y, s = [], 0.0
    for v in x: s += a*(v - s); y.append(s)
    return y
def noise(seed): r = random.Random(seed); return [r.uniform(-1, 1) for _ in range(N + SR)]
def loop(x):
    F = SR  # 1 s crossfade
    return [x[i]*(i/F if False else 1) for i in range(N)] if False else [x[i] if i >= F else x[i]*(i/F) + x[N+i]*(1-i/F) for i in range(N)]
def norm(x, peak):
    m = max(abs(v) for v in x) or 1; return [v*peak/m for v in x]
def save(name, x):
    w = wave.open(OUT + "/" + name + ".wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v))*32000)) for v in x)); w.close(); print(name)
T = lambda i: i/SR
# river: two low-passed noise bands with gurgle modulation
n = noise(1); a = lp(n, 0.25); b = lp(n, 0.05)
river = [0.6*a[i] - 0.5*lp_v + 0.0 for i, lp_v in enumerate(lp(a, 0.02))]
river = [river[i]*(0.8 + 0.2*math.sin(2*math.pi*0.7*T(i))*math.sin(2*math.pi*0.23*T(i))) + 0.5*b[i] for i in range(len(river))]
save("SW_HV_River", norm(loop(river), 0.8))
# high wind: low-passed noise with slow gusts + soft whistle
n = noise(2); w1 = lp(n, 0.03); g = lp(lp(noise(3), 0.0004), 0.0004); gm = max(abs(v) for v in g)
wind = [w1[i]*(0.35 + 0.65*abs(g[i])/gm) + 0.04*math.sin(2*math.pi*(620 + 80*g[i]/gm)*T(i))*abs(g[i])/gm for i in range(len(w1))]
save("SW_HV_HighWind", norm(loop(wind), 0.8))
# dark valley drone: detuned low sines + rumble
n = lp(lp(noise(4), 0.01), 0.01)
drone = [0.5*math.sin(2*math.pi*55*T(i)) + 0.35*math.sin(2*math.pi*55.4*T(i)) + 0.25*math.sin(2*math.pi*82.5*T(i) + math.sin(2*math.pi*0.1*T(i))) + 8*n[i] for i in range(N + SR)]
save("SW_HV_DarkDrone", norm(loop(drone), 0.7))
# forest: soft air bed + wood creaks + distant bird chirps
r = random.Random(5); n = lp(noise(6), 0.02); f = [0.6*v for v in n]
for _ in range(7):   # creaks
    s = r.randint(0, N - SR*2); L = r.randint(int(SR*0.5), int(SR*1.2)); f0 = r.uniform(90, 160)
    for k in range(L): e = math.sin(math.pi*k/L); f[s+k] += 0.25*e*math.sin(2*math.pi*f0*(1 + 0.3*k/L)*k/SR)*(1 if (k//60) % 3 else 0.4)
for _ in range(10):  # chirps
    s = r.randint(0, N - SR); L = int(SR*0.12); f0 = r.uniform(2600, 3800)
    for rep in range(r.randint(2, 4)):
        for k in range(L): e = math.sin(math.pi*k/L); f[s + rep*int(SR*0.18) + k] += 0.12*e*math.sin(2*math.pi*(f0 - 900*k/L)*k/SR)
save("SW_HV_Forest", norm(loop(f), 0.7))
# village: very quiet air + rare distant bird
r = random.Random(7); n = lp(noise(8), 0.015); v = [0.5*x for x in n]
for _ in range(4):
    s = r.randint(0, N - SR); L = int(SR*0.1); f0 = r.uniform(2200, 3000)
    for rep in range(2):
        for k in range(L): v[s + rep*int(SR*0.2) + k] += 0.08*math.sin(math.pi*k/L)*math.sin(2*math.pi*(f0 + 500*k/L)*k/SR)
save("SW_HV_Village", norm(loop(v), 0.5))
