import numpy as np, wave
SR = 44100; DUR = 55.45; n = int(SR * DUR); t = np.arange(n) / SR
rng = np.random.default_rng(7)
def env(a, b, fi=0.4, fo=0.4):
    e = np.zeros(n); ia, ib = int(a * SR), min(n, int(b * SR)); seg = np.ones(ib - ia)
    k1 = int(fi * SR); k2 = int(fo * SR)
    if k1: seg[:k1] *= np.linspace(0, 1, k1)[:len(seg[:k1])]
    if k2: seg[-k2:] *= np.linspace(1, 0, k2)[-len(seg[-k2:]):]
    e[ia:ib] = seg; return e
def lp(x, a):  # one-pole lowpass
    from scipy.signal import lfilter; return lfilter([a], [1, a - 1], x)
def bp(x, lo, hi):
    from scipy.signal import butter, sosfilt; return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def hp(x, f):
    from scipy.signal import butter, sosfilt; return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
white = rng.standard_normal(n)
out = np.zeros(n)
SH = dict(s1=0, s2=4.9, s2b=8.1, s3=11.0, s4=14.0, s4b=16.85, s5=19.3, s6=22.5, s7=24.55, s7b=25.55, s8=26.84, s9=29.7, s10=32.8, s11=34.6, s11b=37.6, s12=38.75, s13=41.55, s14=43.9, s15=46.7, s16=49.35, out=53.45)
# --- music pad: minor chord drones, slow evolution
def pad(freqs, a, b, amp, fi=1.5, fo=1.5):
    e = env(a, b, fi, fo); s = np.zeros(n)
    for f in freqs:
        for det in (-0.6, 0.6): s += np.sin(2 * np.pi * (f + det) * t + rng.uniform(0, 6))
    s *= (0.8 + 0.2 * np.sin(2 * np.pi * 0.15 * t)); return s * e * amp / len(freqs)
A = 55.0
out += pad([A, A * 1.5, A * 2, A * 2.4], 0, 26.8, 0.22)              # A minor (sombre)
out += pad([A * 0.89, A * 1.335, A * 1.78, A * 2.12], 26.6, 43.9, 0.22)  # G-ish, time passing
out += pad([A * 0.79, A * 1.19, A * 1.58, A * 1.89, A * 2.38], 43.7, 53.6, 0.26, 1.0, 1.5)  # F maj7: release
# piano-ish plucks (sine + decay) on key beats
def pluck(at, f, amp=0.25, d=1.6):
    s = np.zeros(n); i = int(at * SR); L = min(n - i, int(d * SR)); tt = np.arange(L) / SR
    s[i:i + L] = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 3.0) * amp; return s
for at, f in ((0.05, 440), (2.44, 330), (4.9, 220), (12.22, 262), (14.14, 196), (21.26, 349), (23.56, 165), (34.7, 294), (40.26, 220), (45.26, 523), (45.8, 440), (46.82, 349), (49.44, 330), (50.78, 392), (51.7, 440)):
    out += pluck(at, f)
# low hits
def hit(at, amp=0.6):
    s = np.zeros(n); i = int(at * SR); L = min(n - i, int(1.2 * SR)); tt = np.arange(L) / SR
    s[i:i + L] = np.sin(2 * np.pi * (60 * np.exp(-tt * 2) + 35) * tt) * np.exp(-tt * 4) * amp; return s
for at in (0.0, 4.9, 14.14, 23.56, 34.6, 38.24, 45.26): out += hit(at)
# --- jungle ambience (insects + birds) everywhere exc. beach/out
jung = np.zeros(n)
ins = bp(white, 4200, 6200) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t) ** 2) * 0.10
jung += ins
for k in range(70):  # bird chirps
    at = rng.uniform(0, 53); f0 = rng.uniform(1800, 3600); L = int(rng.uniform(0.08, 0.22) * SR); i = int(at * SR)
    tt = np.arange(L) / SR; f = f0 * (1 + rng.choice([-0.4, 0.5]) * tt / tt[-1])
    for rep in range(rng.integers(1, 4)):
        j = i + int(rep * 0.18 * SR)
        if j + L < n: jung[j:j + L] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(L) * rng.uniform(0.04, 0.10)
jmask = 1 - env(SH['s2'], SH['s3'], 0.3, 0.3) * 0.75 - env(SH['out'], DUR, 0.5, 0.01)
out += jung * jmask
# --- waves on beach
sw = lp(white, 0.02) * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 3.2) ** 2)
out += sw * env(SH['s2'], SH['s3'] + 0.2, 0.3, 0.4) * 0.5
# --- wind at lookout
wind = bp(white, 200, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 2.7)) * 0.35
out += wind * (env(SH['s4'], SH['s4b'], 0.3, 0.3) + env(SH['s15'], SH['s16'], 0.3, 0.3))
# --- plane drone with doppler
pe = env(SH['s5'] - 0.5, SH['s6'] + 0.3, 0.9, 0.8); ff = 95 + 18 * np.tanh((t - 20.6) * -1.5)
ph = 2 * np.pi * np.cumsum(ff) / SR
drone = (np.sign(np.sin(ph)) * 0.4 + np.sin(ph * 2) * 0.3 + bp(white, 80, 400) * 0.6)
out += lp(drone, 0.15) * pe * 0.5
# --- paper rustle (leaflet) + crumple
for a, b, amp in ((21.0, 21.8, 0.25), (23.4, 24.1, 0.45)):
    cr = hp(white, 2500) * (rng.random(n) > 0.6) * env(a, b, 0.05, 0.2) * amp; out += cr
# --- fire crackle
fire = np.zeros(n)
for k in range(260):
    i = int(rng.uniform(0, DUR) * SR); L = int(0.012 * SR)
    if i + L < n: fire[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (0.002 * SR)) * rng.uniform(0.1, 0.4)
fire += lp(white, 0.01) * 0.4
fe = env(SH['s9'], SH['s10'], 0.3, 0.3) + env(SH['s7b'], SH['s8'], 0.2, 0.2) * 0.4 + env(SH['s11'], SH['s12'], 0.3, 0.3) * 0.6 + env(SH['s8'], SH['s9'], 0.2, 0.2) * 0.4
out += fire * fe
# --- rain s10
rain = lp(white, 0.3) * 0.5 + hp(white, 3000) * 0.15
out += rain * env(SH['s10'] - 0.2, SH['s11'], 0.3, 0.5)
# --- clock ticks s8 time-lapse
for k in range(int((SH['s9'] - SH['s8']) / 0.25)):
    i = int((SH['s8'] + k * 0.25) * SR); L = int(0.03 * SR)
    out[i:i + L] += np.sin(2 * np.pi * 2200 * np.arange(L) / SR) * np.exp(-np.arange(L) / (0.004 * SR)) * 0.35
# --- footsteps (beach, trail) + rifle click s11b + camera click s12
def click(at, amp=0.5, f=1500, d=0.006):
    i = int(at * SR); L = int(0.05 * SR); x = (rng.standard_normal(L) * 0.5 + np.sin(2 * np.pi * f * np.arange(L) / SR)) * np.exp(-np.arange(L) / (d * SR)) * amp
    out[i:i + L] += x
click(38.24, 0.8, 900, 0.01); click(38.34, 0.7, 1200, 0.008)
click(41.1, 0.6, 3000, 0.004); click(41.16, 0.5, 2000, 0.006)
click(45.3, 0.5, 600, 0.02)   # rifle set down
for k in range(14): click(SH['s13'] + 0.1 + k * 0.17, 0.12, 300, 0.012)
out /= np.max(np.abs(out)) + 1e-9
st = np.stack([out, out], 1)
st[:, 0] *= 1 + 0.03 * np.sin(2 * np.pi * 0.2 * t); st[:, 1] *= 1 - 0.03 * np.sin(2 * np.pi * 0.2 * t)
w = wave.open('/tmp/on/amb.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 30000).astype(np.int16).tobytes()); w.close()
