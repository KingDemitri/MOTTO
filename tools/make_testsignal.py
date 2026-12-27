#!/usr/bin/env python3
"""MOTTO test signal: one WAV that gives every measurement from one render.

48 kHz, 32-bit float, stereo. Every section starts at a fixed time (see the
printed timeline, also written next to the WAV as a .txt), so renders of the
same file through any processor line up sample for sample.

Sections (each followed by 1 s of silence):
  impulse                 latency / crossover phase
  staircases              sine at 100 Hz, 1 kHz, 8 kHz, -80..0 dBFS in 2 dB steps (0.4 s each)
                          -> static gain law per band, both upward and downward
  level jumps             -50 -> -10 -> -50 dBFS bursts at 100 Hz, 1 kHz, 8 kHz
                          -> attack and release per band (upward and downward)
  log sweeps              20 Hz-20 kHz at -40, -12 and 0 dBFS
                          -> crossover points, band balance at quiet/loud levels
  pink noise steps        -60, -40, -20, -6 dBFS
                          -> whole-spectrum flattening ("OTT tilt")
  two-tone                60 Hz + 7 kHz (crossover interaction / IMD)
  stereo                  L only, R only, L -6 dB vs R, mid-only, side-only
                          -> stereo link, mid/side behaviour
  drum + bass loop        4 bars at 120 BPM, synthesized (real-world check)
"""
import sys, struct, numpy as np

SR = 48000
rng = np.random.default_rng(12345)  # fixed: same file every time
db = lambda d: 10 ** (d / 20)
t_of = lambda n: np.arange(n) / SR

def sine(f, sec, amp):
    return amp * np.sin(2 * np.pi * f * t_of(int(sec * SR)))

def fade(x, ms=2):
    n = min(int(ms * SR / 1000), len(x) // 2)
    if n > 0:
        w = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))
        x[:n] *= w; x[-n:] *= w[::-1]
    return x

def pink(n):
    w = rng.standard_normal(n)
    f = np.fft.rfft(w)
    k = np.arange(len(f)); k[0] = 1
    f /= np.sqrt(k)
    p = np.fft.irfft(f, n)
    return p / np.sqrt(np.mean(p ** 2))  # RMS 1

sections, out = [], []
pos = 0
def add(name, L, R=None, gap=1.0):
    global pos
    R = L if R is None else R
    sections.append((pos / SR, name))
    out.append(np.stack([L, R], 1))
    pos += len(L)
    g = np.zeros((int(gap * SR), 2)); out.append(g); pos += len(g)

add("lead-in silence", np.zeros(SR // 2), gap=0)
imp = np.zeros(SR // 2); imp[0] = 0.5
add("impulse 0.5 (-6 dBFS)", imp)

for f in (100, 1000, 8000):
    steps = [fade(sine(f, 0.4, db(d)), 1) for d in range(-80, 1, 2)]
    add(f"staircase {f} Hz -80..0 dBFS, 2 dB steps of 0.4 s", np.concatenate(steps))

for f in (100, 1000, 8000):
    x = np.concatenate([sine(f, 1.0, db(-50)), sine(f, 1.0, db(-10)), sine(f, 1.5, db(-50))])
    # keep phase continuous: build as one sine with a stepped envelope
    n = len(x); env = np.full(n, db(-50)); env[SR:2 * SR] = db(-10)
    add(f"level jump {f} Hz: -50 (1 s) -> -10 (1 s) -> -50 dBFS (1.5 s)",
        np.sin(2 * np.pi * f * t_of(n)) * env)

for lvl in (-40, -12, 0):
    T = 6.0; n = int(T * SR); tt = t_of(n); f0, f1 = 20, 20000
    k = np.log(f1 / f0)
    add(f"log sweep 20 Hz-20 kHz, 6 s, {lvl} dBFS",
        fade(db(lvl) * np.sin(2 * np.pi * f0 * T / k * (np.exp(tt / T * k) - 1)), 5))

for lvl in (-60, -40, -20, -12):
    p = pink(int(2.0 * SR)) * db(lvl - 3)  # RMS lvl-3, peaks near lvl+9
    add(f"pink noise 2 s, RMS {lvl - 3} dBFS", fade(p, 5))

add("two-tone 60 Hz + 7 kHz, each -12 dBFS, 2 s",
    fade(sine(60, 2, db(-12)) + sine(7000, 2, db(-12)), 5))

s = fade(pink(int(1.5 * SR)) * db(-20), 5)
z = np.zeros_like(s)
add("stereo: L only (pink RMS -20)", s, z)
add("stereo: R only", z, s)
add("stereo: L -20, R -26", s, s * db(-6))
s2 = fade(pink(int(1.5 * SR)) * db(-20), 5)
add("stereo: mid only (L = R)", s2, s2)
add("stereo: side only (L = -R)", s2, -s2)

# drum + bass loop, 120 BPM, 4 bars of 16ths
bpm = 120; step = int(SR * 60 / bpm / 4); n = step * 64
L = np.zeros(n); R = np.zeros(n)
def put(buf, at, x):
    e = min(n, at + len(x)); buf[at:e] += x[:e - at]
for i in range(64):
    at = i * step
    if i % 16 in (0, 6, 10):  # kick
        tt = t_of(int(0.35 * SR))
        f = 45 + 120 * np.exp(-tt / 0.03)
        k = 0.8 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.12)
        put(L, at, k); put(R, at, k)
    if i % 16 in (4, 12):  # snare
        tt = t_of(int(0.25 * SR))
        sn = 0.35 * rng.standard_normal(len(tt)) * np.exp(-tt / 0.06) \
             + 0.3 * np.sin(2 * np.pi * 190 * tt) * np.exp(-tt / 0.04)
        put(L, at, sn); put(R, at, sn * 0.9)
    if i % 2 == 0 or i % 16 == 15:  # hats
        tt = t_of(int(0.05 * SR))
        h = rng.standard_normal(len(tt)); h = np.diff(h, prepend=0)
        h *= 0.12 * (0.6 if i % 4 else 1.0) * np.exp(-tt / 0.012)
        put(L, at, h * 1.0); put(R, at, h * 0.7)
# bass: saw-ish, notes per bar
notes = [41.2, 41.2, 49.0, 36.7]
for b in range(4):
    nn = step * 16; tt = t_of(nn); f = notes[b]
    ph = (f * tt) % 1.0
    saw = sum(np.sin(2 * np.pi * h * f * tt) / h for h in range(1, 12))
    env = np.ones(nn); env[:200] = np.linspace(0, 1, 200); env[-400:] = np.linspace(1, 0, 400)
    put(L, b * nn, 0.18 * saw * env); put(R, b * nn, 0.18 * saw * env)
pk = max(np.abs(L).max(), np.abs(R).max()); L *= db(-3) / pk; R *= db(-3) / pk
add("drum + bass loop, 4 bars at 120 BPM, peak -3 dBFS", L, R, gap=1.5)

sig = np.concatenate(out).astype(np.float32)

def write_wav_float(path, x):
    data = x.tobytes()
    with open(path, "wb") as f:
        f.write(b"RIFF" + struct.pack("<I", 36 + len(data)) + b"WAVE")
        f.write(b"fmt " + struct.pack("<IHHIIHH", 16, 3, 2, SR, SR * 8, 8, 32))
        f.write(b"data" + struct.pack("<I", len(data)) + data)

path = sys.argv[1] if len(sys.argv) > 1 else "MOTTO_testsignal.wav"
write_wav_float(path, sig)
lines = [f"{t:8.3f} s  {name}" for t, name in sections]
lines.append(f"{len(sig) / SR:8.3f} s  end (peak {20*np.log10(np.abs(sig).max()):.1f} dBFS)")
open(path.rsplit(".", 1)[0] + "_timeline.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
