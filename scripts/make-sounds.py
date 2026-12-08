"""Builds the app's 19 UI sounds into assets/sounds/*.mp3 — Sound 4.0, "cinematic".

    pip install numpy scipy && python3 scripts/make-sounds.py
    python3 scripts/make-sounds.py --sfx <folder>   # the meditation bell uses the Higgsfield bowl raw-bell.mp3

Direction (user feedback): epic film-score sound design in the spirit of modern blockbuster scores — deep brass
"braams", taiko and timpani, sub booms, string ostinatos and swells, risers into hits, felt piano, wide stereo and a
big hall. Everything here is synthesised and every motif is original (no themes or melodies from any score).

Tonal centre: D. Small interactions are felt-piano notes with a short room, so they stay quick and quiet; the
moments (level complete, level up, chapter unlock, streak, programme finale) use the full orchestra in a 3.5 s hall.
"""
import argparse, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, resample_poly, sosfilt

SR = 44100
OS = 4  # oversampling for the saw-based voices (anti-aliasing)
OUT = Path(__file__).resolve().parent.parent / "assets" / "sounds"
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
RNG = np.random.default_rng(42)

def hz(note):
    name, octave = note[:-1], int(note[-1])
    return 440.0 * 2 ** ((NAMES.index(name) + 12 * (octave + 1) - 69) / 12)

def secs(d): return int(SR * d)
def t_axis(n, sr=SR): return np.arange(n) / sr

# ---------------- building blocks ----------------
def env(n, a=0.01, d=0.3, s=0.6, r=0.3, sr=SR):
    t = t_axis(n, sr); e = np.where(t < a, t / max(a, 1e-4), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rn = min(n, int(sr * r)); e[-rn:] *= np.linspace(1, 0, rn) ** 2
    return e

def lowpass(y, fc, order=2):
    return sosfilt(butter(order, min(fc, SR * 0.45) / (SR / 2), "low", output="sos"), y)

def highpass(y, fc, order=2):
    return sosfilt(butter(order, fc / (SR / 2), "high", output="sos"), y)

def bandpass(y, lo, hi, order=2):
    return sosfilt(butter(order, [lo / (SR / 2), min(hi, SR * 0.45) / (SR / 2)], "band", output="sos"), y)

def sweep_lp(y, f0, f1, curve=2.0, block=256):
    """Time-varying 2-pole low-pass (block-wise) for brass 'bite' and swells."""
    out = np.zeros_like(y); zi = np.zeros(2); n = len(y)
    for i in range(0, n, block):
        x = min(1.0, i / max(1, n - 1)) ** (1 / curve); fc = f0 * (f1 / f0) ** x
        b, a = butter(2, min(fc, SR * 0.45) / (SR / 2), "low")
        out[i:i + block], zi = lfilter(b, a, y[i:i + block], zi=zi * 1.0 if zi.any() else np.zeros(2))
    return out

def saw_stack(freqs, n, detune_cents=9, voices=5, vib=0.0, drift=None):
    """Detuned band-limited saw ensemble (naive saw at 4x, then decimated)."""
    m = n * OS; t = t_axis(m, SR * OS); out = np.zeros(m)
    for f in freqs:
        for v in range(voices):
            c = (v - (voices - 1) / 2) / max(1, (voices - 1) / 2) * detune_cents
            fr = f * 2 ** (c / 1200) * (1 + vib * np.sin(2 * np.pi * (5 + 0.4 * v) * t + v))
            if drift is not None: fr = fr * np.interp(t, np.linspace(0, t[-1], len(drift)), drift)
            ph = np.cumsum(fr) / (SR * OS) + RNG.random()
            out += 2 * (ph % 1) - 1
    return resample_poly(out, 1, OS) / (len(freqs) * voices) ** 0.5

def felt(note, dur=0.8, bright=2600, vel=1.0):
    """Felt piano: slightly inharmonic partials, soft hammer, higher partials die first."""
    f = hz(note) if isinstance(note, str) else note; n = secs(dur); t = t_axis(n); y = np.zeros(n)
    for k in range(1, 12):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 12000: break
        y += (1 / k ** 1.4) * np.sin(2 * np.pi * fk * t + RNG.random()) * np.exp(-t * (1.6 + 1.1 * k) / max(dur, 0.2))
    y *= np.minimum(1, t / 0.004)
    hammer = lowpass(RNG.standard_normal(secs(0.012)), 1800) * np.exp(-t_axis(secs(0.012)) / 0.003) * 0.15
    y[: len(hammer)] += hammer
    return lowpass(y, bright * (0.6 + 0.4 * vel)) * vel

def strings(notes, dur, a=0.25, r=0.5, cutoff=3200, detune=10, vib=0.004):
    n = secs(dur); y = saw_stack([hz(x) for x in notes], n, detune, 5, vib)
    return lowpass(y, cutoff) * env(n, a, dur, 0.85, r)

def staccato(note, dur=0.14):
    n = secs(dur); y = saw_stack([hz(note)], n, 8, 4, 0.0)
    return lowpass(y, 3000) * env(n, 0.006, 0.07, 0.0, 0.05)

def brass(notes, dur, a=0.06, bite=(250, 2400), r=0.5, drive=2.2):
    n = secs(dur); y = saw_stack([hz(x) for x in notes], n, 7, 4, 0.002)
    y = sweep_lp(y * env(n, a, dur * 0.8, 0.8, r), *bite, curve=0.5)
    return np.tanh(drive * y) / np.tanh(drive)

def braam(root="D1", dur=2.4, major=True):
    """The big low brass chord: sub + low brass stack with an opening filter and heavy drive."""
    r = hz(root); chord = [r * 2, r * 3, r * 4] + ([r * 5, r * 6] if major else [r * 4.8, r * 6])
    n = secs(dur); y = saw_stack(chord, n, 12, 5, 0.0015)
    e = env(n, 0.05, dur * 0.7, 0.55, dur * 0.4)
    y = sweep_lp(y * e, 160, 1900, curve=0.35); y = np.tanh(3.0 * y) / np.tanh(3.0)
    sub = np.sin(2 * np.pi * r * t_axis(n)) * env(n, 0.03, dur * 0.6, 0.4, dur * 0.4)
    return y + 0.9 * sub

def taiko(size=1.0, vel=1.0):
    n = secs(1.2); t = t_axis(n); f0 = 95 / size
    f = f0 * (1 + 0.9 * np.exp(-t / 0.03)); ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t / (0.32 * size)) + 0.35 * np.sin(1.59 * ph) * np.exp(-t / 0.12) + 0.2 * np.sin(2.14 * ph) * np.exp(-t / 0.07)
    slap = bandpass(RNG.standard_normal(n), 300, 2500) * np.exp(-t / 0.012) * 0.6
    return np.tanh(1.6 * (body + slap)) * vel

def boom(dur=1.6, f0=58, f1=30):
    n = secs(dur); t = t_axis(n); f = f0 * (f1 / f0) ** (t / dur); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(2.0 * np.sin(ph)) * np.exp(-t / (dur * 0.35)) * np.minimum(1, t / 0.005)

def riser(dur=1.0, f0=300, f1=5000):
    n = secs(dur); t = t_axis(n)
    noise = sweep_lp(RNG.standard_normal(n), f0, f1, curve=1.0) * (t / dur) ** 2
    tone = saw_stack([hz("D3")], n, 25, 6, 0.0, drift=np.geomspace(1, 2, 64)) * (t / dur) ** 2.5
    return highpass(noise * 0.6 + lowpass(tone, 2500) * 0.5, 120)

def whoosh(dur=0.4, f0=400, f1=3500):
    n = secs(dur); y = sweep_lp(RNG.standard_normal(n), f0, f1, curve=1.2)
    return highpass(y, 200) * np.sin(np.pi * t_axis(n) / (n / SR)) ** 2

def shimmer(notes=("A5", "D6", "F#6"), dur=1.2):
    n = secs(dur); t = t_axis(n); y = np.zeros(n)
    for i, x in enumerate(notes):
        y += np.sin(2 * np.pi * hz(x) * t + i) * (1 + 0.3 * np.sin(2 * np.pi * (6 + i) * t)) / len(notes)
    return y * env(n, 0.12, dur, 0.6, dur * 0.6)

def choir(notes, dur, a=0.4):
    """Wordless 'ah' pad: saw ensemble through three vowel formants."""
    n = secs(dur); y = saw_stack([hz(x) for x in notes], n, 14, 5, 0.005)
    v = bandpass(y, 600, 900) + 0.6 * bandpass(y, 1050, 1400) + 0.25 * bandpass(y, 2400, 2900)
    return v * env(n, a, dur, 0.85, dur * 0.5)

def tick():
    n = secs(0.03); t = t_axis(n)
    return bandpass(RNG.standard_normal(n), 1800, 4500) * np.exp(-t / 0.004) + 0.4 * np.sin(2 * np.pi * 1650 * t) * np.exp(-t / 0.006)

# ---------------- space ----------------
def _ir(rt60, predelay=0.02, bright=6000, dark=1800, seed=0):
    rng = np.random.default_rng(seed); n = secs(rt60 * 1.1); t = t_axis(n)
    tail = rng.standard_normal(n) * np.exp(-6.9 * t / rt60)
    early, late = lowpass(tail, bright), lowpass(tail, dark)
    mixw = np.clip(t / 0.25, 0, 1); ir = early * (1 - mixw) + late * mixw
    for d, g in ((0.011, 0.5), (0.019, 0.4), (0.027, 0.33), (0.041, 0.25)):
        ir[secs(d)] += g * (1 if rng.random() > 0.5 else -1)
    ir = np.concatenate([np.zeros(secs(predelay)), ir]); return ir / np.sqrt(np.sum(ir ** 2))

IRS = {}
def space(y, wet=0.3, rt60=3.5, width=1.0):
    """Mono dry → stereo with a decorrelated hall. Returns (n, 2)."""
    key = round(rt60, 2)
    if key not in IRS: IRS[key] = (_ir(rt60, seed=1), _ir(rt60, seed=2))
    irl, irr = IRS[key]
    tail = secs(rt60 * 1.15); y = np.concatenate([y, np.zeros(tail)])
    L = fftconvolve(y, irl)[: len(y)]; R = fftconvolve(y, irr)[: len(y)]
    mid = (L + R) / 2; side = (L - R) / 2 * width
    return np.stack([y + wet * (mid + side), y + wet * (mid - side)], axis=1)

def seq(events, total):
    out = np.zeros(secs(total))
    for st, y, g in events:
        i = secs(st); out[i:i + len(y)] += g * y[: max(0, len(out) - i)]
    return out

# ---------------- the set (original motifs, tonal centre D) ----------------
def s_tap():      return space(seq([(0, felt("D3", 0.18, 1800, 0.7), 1.0), (0, boom(0.08, 90, 60), 0.4)], 0.18), 0.06, 0.8)
def s_select():   return space(felt("A3", 0.35, 2200, 0.8), 0.14, 1.2)
def s_card():     return space(seq([(0, whoosh(0.38, 300, 3000), 0.6), (0.05, strings(["D3", "A3"], 0.35, 0.12, 0.2, 1500), 0.25)], 0.4), 0.18, 1.6)
def s_check():    return space(seq([(0, felt("D4", 0.4, 2400, 0.8), 0.8), (0.07, felt("A4", 0.6, 2600, 0.9), 0.9)], 0.7), 0.18, 1.6)

def s_correct(up=0):
    k = lambda x: NAMES[(NAMES.index(x[:-1]) + up) % 12] + str(int(x[-1]) + (NAMES.index(x[:-1]) + up) // 12)
    ev = [(0.00, felt(k("D4"), 0.9), 0.7), (0.06, felt(k("F#4"), 0.9), 0.7), (0.12, felt(k("A4"), 1.1, 3000), 0.85),
          (0.00, strings([k("D3"), k("A3"), k("F#4")], 0.9, 0.08, 0.5, 2600), 0.35), (0.15, shimmer((k("A5"), k("D6")), 0.8), 0.12)]
    return space(seq(ev, 1.1), 0.3, 2.2)

def s_wrong():    # a low cello sigh down a half step, cushioned by a soft sub — gentle, never a buzzer
    n = secs(0.6); cello = saw_stack([hz("D3")], n, 6, 4, 0.003, drift=np.r_[np.ones(20), np.geomspace(1, 2 ** (-1 / 12), 44)])
    cello = lowpass(cello, 1400) * env(n, 0.03, 0.4, 0.5, 0.25)
    return space(seq([(0, cello, 0.8), (0, boom(0.5, 70, 40), 0.35), (0.02, felt("D2", 0.5, 900, 0.6), 0.4)], 0.65), 0.22, 1.8)

def s_xp():       return space(seq([(0, felt("A5", 0.8, 4000, 0.8), 0.6), (0.05, felt("D6", 0.9, 4500, 0.8), 0.55), (0.0, shimmer(("D6", "F#6", "A6"), 0.9), 0.35)], 0.95), 0.35, 2.5)
def s_nudge():    return space(seq([(0, felt("F#4", 0.5), 0.75), (0.1, felt("A4", 0.7), 0.85)], 0.8), 0.22, 1.8)
def s_heart():    return space(seq([(0, felt("D2", 0.45, 800, 0.8), 0.8), (0, boom(0.3, 80, 45), 0.4)], 0.5), 0.18, 1.5)
def s_tally():    return space(tick(), 0.04, 0.6)

def s_combo():    # taiko + brass stab + rising string swell
    ev = [(0, taiko(1.0), 0.9), (0.0, brass(["D3", "F#3", "A3"], 0.45, 0.02, (400, 2600), 0.25), 0.55),
          (0.05, strings(["A3", "D4", "F#4"], 0.6, 0.2, 0.3, 3000), 0.3), (0.1, shimmer(("A5", "D6"), 0.6), 0.12)]
    return space(seq(ev, 0.8), 0.32, 2.8)

def s_complete(): # taiko, a major braam swelling open, strings holding the chord, a felt-piano answer
    ev = [(0, taiko(1.1), 1.0), (0, braam("D1", 2.0, True), 0.6), (0.05, strings(["D3", "A3", "D4", "F#4"], 1.8, 0.3, 0.8, 3200), 0.35),
          (0.35, felt("A4", 1.2, 3000), 0.5), (0.47, felt("D5", 1.4, 3200), 0.55), (0.5, shimmer(), 0.15)]
    return space(seq(ev, 2.0), 0.38, 3.5)

def s_levelup():  # riser → hit (taiko + boom + suspended brass resolving to major) → string ostinato tail
    hit = 0.9
    ev = [(0, riser(hit, 250, 6000), 0.55), (hit, taiko(1.2), 1.0), (hit, boom(1.6), 0.7),
          (hit, brass(["D3", "G3", "A3"], 0.45, 0.03, (500, 2800), 0.2), 0.55), (hit + 0.42, brass(["D3", "F#3", "A3", "D4"], 1.4, 0.05, (500, 2600), 0.7), 0.6),
          (hit, strings(["D4", "A4", "D5"], 1.8, 0.15, 0.9, 3600), 0.3)]
    ev += [(hit + 0.42 + i * 0.12, staccato(x), 0.25) for i, x in enumerate(["A4", "D5", "F#5", "A5", "D6", "A5", "F#5", "D5"])]
    return space(seq(ev, hit + 2.0), 0.4, 3.5)

def s_unlock():   # low drone + choir, a rising minor ostinato that turns major on arrival
    ost = ["D4", "F4", "A4", "D5", "F5", "A5", "D6"]
    ev = [(0, strings(["D2", "A2"], 2.3, 0.25, 1.0, 900), 0.45), (0, choir(["D4", "A4"], 2.0, 0.5), 0.25)]
    ev += [(0.15 + i * 0.1, staccato(x, 0.13), 0.35) for i, x in enumerate(ost)]
    arrive = 0.15 + len(ost) * 0.1
    ev += [(arrive, taiko(1.0, 0.8), 0.8), (arrive, brass(["D3", "F#3", "A3"], 1.2, 0.04, (500, 2600), 0.6), 0.5),
           (arrive, shimmer(("F#5", "A5", "D6")), 0.25), (arrive, felt("F#5", 1.2, 3500), 0.45)]
    return space(seq(ev, arrive + 1.5), 0.4, 3.5)

def s_streak():   # ignition: whoosh + taiko, brass rising a third, warm string bed
    ev = [(0, whoosh(0.45, 200, 4500), 0.6), (0.3, taiko(1.0), 0.9), (0.3, brass(["F#3", "A3"], 0.35, 0.03, (400, 2400), 0.2), 0.45),
          (0.58, brass(["A3", "D4", "F#4"], 1.0, 0.04, (500, 2800), 0.6), 0.5), (0.3, strings(["D3", "A3", "D4"], 1.3, 0.15, 0.7, 2800), 0.3),
          (0.6, shimmer(("A5", "D6", "F#6"), 1.0), 0.15)]
    return space(seq(ev, 1.9), 0.38, 3.2)

def s_celebrate():  # taiko build + riser → massive major braam, choir, high strings and timpani — the finale
    hit = 1.3; ev = []
    for i, tt in enumerate([0, 0.35, 0.6, 0.8, 0.95, 1.06, 1.15, 1.22]):
        ev.append((tt, taiko(1.2 - i * 0.03, 0.55 + i * 0.05), 0.8))
    ev += [(0.2, riser(hit - 0.2, 300, 7000), 0.5), (hit, taiko(1.3), 1.0), (hit, boom(2.4, 60, 28), 0.8), (hit, braam("D1", 3.2, True), 0.7),
           (hit, choir(["D4", "F#4", "A4", "D5"], 3.0, 0.15), 0.3), (hit, strings(["A4", "D5", "F#5", "A5"], 3.0, 0.2, 1.4, 4200), 0.3),
           (hit + 0.5, taiko(1.1, 0.8), 0.7), (hit + 0.75, taiko(1.1, 0.7), 0.6), (hit + 0.1, felt("D5", 2.0, 3500), 0.45), (hit + 0.22, felt("A5", 2.0, 3800), 0.4)]
    return space(seq(ev, hit + 3.3), 0.42, 3.8)

def s_bell():
    n = secs(2.6); t = t_axis(n); f = hz("A4")
    y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d) for m, a, d in ((1, 1.0, 1.2), (2.76, 0.45, 0.6), (5.4, 0.25, 0.35), (8.93, 0.1, 0.2)))
    return y * np.minimum(1, t / 0.004)

SOUNDS = {"tap": s_tap, "select": s_select, "card": s_card, "check": s_check, "correct": s_correct,
          "correct2": lambda: s_correct(2), "correct3": lambda: s_correct(4), "wrong": s_wrong, "xp": s_xp, "nudge": s_nudge,
          "heart": s_heart, "tally": s_tally, "combo": s_combo, "complete": s_complete, "levelup": s_levelup, "unlock": s_unlock,
          "streak": s_streak, "celebrate": s_celebrate, "bell": s_bell}

# Loudness per role (RMS of the loud part, dBFS): small interactions sit low, moments sit high.
LEVEL = {"tap": -27, "select": -25, "card": -27, "check": -23, "correct": -19, "correct2": -19, "correct3": -19, "wrong": -22, "xp": -21,
         "nudge": -24, "heart": -24, "tally": -30, "combo": -18, "complete": -17, "levelup": -16, "unlock": -17, "streak": -18,
         "celebrate": -15, "bell": -21}

def higgsfield_bell(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.int16).astype(float) / 32768
    i0 = int(np.argmax(np.abs(y) > np.max(np.abs(y)) * 0.06)); y = y[i0:i0 + secs(3.0)]
    t = t_axis(len(y)); y = y * np.exp(-1.1 * t) * np.minimum(1, t / 0.003); fo = secs(0.8); y[-fo:] *= np.linspace(1, 0, fo) ** 2
    return y

def finish(name, y):
    if y.ndim == 1: y = space(y, 0.3, 3.0)
    y = y - y.mean(axis=0)
    mag = np.abs(y).max(axis=1); nz = np.where(mag > mag.max() * 10 ** (-58 / 20))[0]
    y = y[: nz[-1] + 1] if len(nz) else y
    fo = min(len(y) // 3, secs(0.05)); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    loud = y[np.abs(y).max(axis=1) > np.abs(y).max() * 0.1]
    y = y * (10 ** (LEVEL[name] / 20) / (np.sqrt(np.mean(loud ** 2)) + 1e-12))
    knee, ceil = 0.6, 0.84
    over = np.abs(y) > knee
    y[over] = np.sign(y[over]) * (knee + (ceil - knee) * np.tanh((np.abs(y[over]) - knee) / (ceil - knee)))
    wav = OUT / f"{name}.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-codec:a", "libmp3lame", "-b:a", "128k", str(OUT / f"{name}.mp3")], check=True)
    wav.unlink()
    return len(y) / SR

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--sfx", type=Path); ap.add_argument("--only", nargs="*"); a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, make in SOUNDS.items():
        if a.only and name not in a.only: continue
        raw = a.sfx / "raw-bell.mp3" if a.sfx else None
        y = space(higgsfield_bell(raw), 0.35, 4.0) if name == "bell" and raw and raw.exists() else make()
        print(f"{name:10s} {finish(name, y):4.2f}s")

if __name__ == "__main__":
    main()
