#!/usr/bin/env python3
"""Build embedded real-voice clips for PhonicsMaster (see audio-sources.md
for per-file attribution/license).

NO pitch conversion (2026-12-26): woman = Dvortygirl words + VCTK p228
phonemes (oyekamal/phonics-sounds, CC BY 4.0); man = Grendelkhan et al.
words + Peter Isotalo/Denelson83 phonemes rebuilt at pitch factor 1.0.
The pitch-shifted child voice was removed. This file keeps the shared
trim/loudness-normalise/encode logic; per-voice source lists are in
audio-sources.md. Clips are trimmed, loudness-normalised, encoded as
mono MP3 and emitted as base64 JSON for embedding into index.html.
"""
import json, os, subprocess, base64, math
import numpy as np

SR = 24000
meta = json.load(open("/tmp/phon/meta.json"))
os.makedirs("/tmp/phon/wav24", exist_ok=True)
os.makedirs("/tmp/phon/out", exist_ok=True)

def load(key):
    m = meta[key]
    wav = "/tmp/phon/wav24/" + os.path.basename(m["file"]).rsplit(".", 1)[0] + ".wav"
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", m["file"],
                        "-ac", "1", "-ar", str(SR), wav], check=True)
    data = open(wav, "rb").read()
    i = data.find(b"data"); raw = data[i+8:]
    n = len(raw) // 2
    return np.frombuffer(raw[:n*2], dtype=np.int16).astype(np.float64) / 32768

def windows(s):
    win = int(SR * 0.01)
    rms, lf = [], []
    for j in range(0, len(s) - win, win):
        seg = s[j:j+win]
        rms.append(np.sqrt((seg**2).mean()))
        spec = np.abs(np.fft.rfft(seg * np.hanning(win), 1024))
        fr = np.fft.rfftfreq(1024, 1/SR)
        lo = spec[(fr > 80) & (fr < 500)].sum(); hi = spec[fr > 3000].sum()
        lf.append(lo / (lo + hi + 1e-9))
    return np.array(rms), np.array(lf)

FRIC = {"f","v","s","z","ʃ","ʒ","θ","ð","h"}
STOPS = {"b","d","g","p","t","k","tʃ","dʒ"}
SONOR = {"m","n","ŋ","l","r","w","j"}
VOWELS = {"æ","ɛ","ɪ","ɒ","ʌ","ə","iː","uː","ʊ","ɔː","ɑː","ɜː"}
# manual (start,end) seconds, from envelope inspection 2026-12-12
OVERRIDE = {
    "ph:f": (0.00, 0.38), "ph:v": (0.00, 0.34), "ph:θ": (0.03, 0.34),
    "ph:ð": (0.18, 0.50), "ph:p": (0.00, 0.30),
}

def extract(key):
    s = load(key)
    rms, lf = windows(s)
    peak = rms.max()
    thr = max(0.008, peak * (0.07 if key.startswith("w:") else 0.14))
    active = np.where(rms > thr)[0]
    onset = active[0] * 0.01
    last = active[-1] * 0.01 + 0.01
    if key in OVERRIDE:
        a, b = OVERRIDE[key]
    elif key.startswith("w:"):
        a, b = max(0, onset - 0.05), min(len(s)/SR, last + 0.12)
    else:
        ph = key[3:]
        if ph in VOWELS:
            a, b = max(0, onset - 0.02), min(len(s)/SR, last + 0.05, onset + 0.58)
        elif ph in FRIC:
            # cut at vowel onset: LF share jumps while level rises
            b = onset + 0.38
            for j in range(int((onset + 0.08) / 0.01), len(rms)):
                if lf[j] > 0.45 and rms[j] > peak * 0.45:
                    b = j * 0.01 + 0.02; break
            a, b = max(0, onset - 0.02), max(onset + 0.16, min(b, onset + 0.40))
        elif ph in STOPS:
            a, b = max(0, onset - 0.02), onset + 0.26
        else:  # sonorants: murmur + transition into the vowel, faded
            a, b = max(0, onset - 0.02), onset + 0.36
    seg = s[int(a*SR):int(b*SR)].copy()
    # fades
    fi, fo = int(0.005*SR), int(0.045*SR)
    seg[:fi] *= np.linspace(0, 1, fi)
    seg[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    # loudness: fricatives deliberately under the vowels (よし: 擦過音が派手)
    ph = key[3:] if key.startswith("ph:") else None
    target = 0.10 if ph in FRIC else 0.15
    cur = np.sqrt((seg**2).mean()) or 1e-6
    seg *= min(target / cur, 4.0)  # cap gain: +12 dB
    pk = np.abs(seg).max()
    if pk > 0.89: seg *= 0.89 / pk
    return seg

def write_wav(path, seg):
    pcm = (np.clip(seg, -1, 1) * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())

EXAMPLE_ONLY = {"apple","bear","goat","hat","kite","lion","nose","octopus",
                "queen","rabbit","tiger","umbrella","water","yellow","zebra"}
clips = {}
for key in sorted(meta):
    if key.startswith("w:") and key[2:] in EXAMPLE_ONLY:
        continue  # example words are not played in the UI; keep HTML lean
    clips[key] = extract(key)

# diphthongs: crossfade real vowel clips
def splice(a, b, total=0.55):
    x, y = clips["ph:"+a], clips["ph:"+b]
    n = int(total * SR); xf = int(0.09 * SR)
    out = np.zeros(n)
    x = x[:n - xf]; out[:len(x)] += x * np.concatenate(
        [np.ones(len(x)-xf), np.linspace(1, 0, xf)])
    y = y[:n - (n - xf - len(y)) if False else len(y)]
    start = n - len(y)
    if start < 0: y = y[-n:]; start = 0
    fade = np.ones(len(y)); fade[:xf] = np.linspace(0, 1, xf)
    out[start:] += y * fade
    pk = np.abs(out).max()
    if pk > 0.89: out *= 0.89 / pk
    return out

clips["ph:eɪ"] = splice("ɛ", "ɪ")
clips["ph:aɪ"] = splice("ɑː", "ɪ")
clips["ph:əʊ"] = splice("ə", "ʊ")
clips["ph:aʊ"] = splice("ɑː", "ʊ")

# NO pitch conversion: every voice is a real speaker at natural pitch.
# (Old factors woman/man/child = 1.00/0.78/1.40 for words and
# 1.26/0.96/1.52 for phonemes were removed 2026-12-26.)
FACTORS = {
    "w":  {"woman": 1.00},
    "ph": {"man": 1.00},
}
result = {}
total = 0
for key, seg in sorted(clips.items()):
    kind = key.split(":")[0]
    wav = f"/tmp/phon/out/{key.replace(':','_')}.wav"
    write_wav(wav, seg)
    result[key] = [round(len(seg)/SR, 3)]
    for voice, factor in FACTORS[kind].items():
        mp3 = f"/tmp/phon/out/{key.replace(':','_')}_{voice}.mp3"
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", wav]
        if abs(factor - 1.0) > 0.01:
            cmd += ["-af", f"rubberband=pitch={factor}:formant=shifted"]
        cmd += ["-ac", "1", "-ar", str(SR), "-codec:a", "libmp3lame",
                "-b:a", "32k", mp3]
        subprocess.run(cmd, check=True)
        b64 = base64.b64encode(open(mp3, "rb").read()).decode()
        result[key].append(b64)
        total += len(b64)
    print(key, f"{len(seg)/SR:.2f}s")
json.dump(result, open("/tmp/phon/clips.json", "w"))
print(f"{len(result)} clips x3 voices, base64 total {total/1024:.0f} KB")
