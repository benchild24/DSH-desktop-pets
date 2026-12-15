# Synthesizes the short, cute click sounds in assets/sounds/dsh-poke-*.wav.
import math, os, struct, wave
SR = 22050
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(os.path.dirname(os.path.dirname(here)), 'assets', 'sounds')

def write(name, samples):
    peak = max(1e-9, max(abs(s) for s in samples))
    with wave.open(os.path.join(out, name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(s / peak * 0.6 * 32767)) for s in samples))

def tone(dur, freq_at, env_at, harm=0.25):
    n = int(SR * dur); ph = 0.0; s = []
    for i in range(n):
        t = i / SR; f = freq_at(t / dur)
        ph += 2 * math.pi * f / SR
        s.append(env_at(t / dur) * (math.sin(ph) + harm * math.sin(2 * ph)))
    return s

def env(attack=0.04, power=2.0):
    return lambda x: (x / attack) if x < attack else (1 - (x - attack) / (1 - attack)) ** power

# 1: bubble pop — quick upward sweep
pop = tone(0.09, lambda x: 520 + 1300 * x ** 0.7, env(0.05, 2.5))
# 2: "pi-po" — two bright notes
pipo = tone(0.07, lambda x: 1568, env(0.08, 1.5), 0.15) + [0.0] * int(SR * 0.015) + tone(0.10, lambda x: 2093, env(0.06, 2.0), 0.15)
# 3: boing — springy wobble that rises
boing = tone(0.22, lambda x: (380 + 420 * x) * (1 + 0.18 * math.sin(2 * math.pi * 14 * x) * (1 - x)), env(0.03, 1.6), 0.3)
write('dsh-poke-1.wav', pop)
write('dsh-poke-2.wav', pipo)
write('dsh-poke-3.wav', boing)
print('ok')
