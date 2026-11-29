"""Shared synthesized SFX library for LilPipeTv shorts (numpy only, deterministic).

Extracted on 2026-11-29 from lilpipetv/scripts/sfx2.py ... sfx10.py, where the same
helpers were copied into every project. Old scripts still run unchanged; new
projects import this module instead of copying it.

Usage (from a project's own sfx script):

    import sys; sys.path.insert(0, "../library/sound-design")
    import sfxlib as S
    S.start(21.0)            # duration in seconds; seed defaults to 7
    S.boom(11.2); S.whoosh(6.0, 0.45)
    S.save("assets/sfx.wav")

Every effect takes its start time ``t`` in seconds. ``S.catalog()`` lists them.
"""
import sys
import wave

import numpy as np

SR = 44100
N = 0
out = np.zeros(0)
rng = np.random.default_rng(7)


def start(dur, seed=7):
    """Begin a new mono track of ``dur`` seconds (resets the buffer and the RNG)."""
    global N, out, rng
    N = int(SR * dur)
    out = np.zeros(N)
    rng = np.random.default_rng(seed)
    return out


def write(path, x):
    """Peak-normalise ``x`` to -1 dBFS and write a 16-bit stereo WAV."""
    x = x / max(1e-9, np.abs(x).max()) * 0.89
    st = np.stack([x, x], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def save(path):
    write(path, out)


def env(n, a=0.003, d=0.15):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def lp(x, k):  # one-pole lowpass
    y = np.zeros_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += k * (v - acc)
        y[i] = acc
    return y


def noise(sec):
    return rng.uniform(-1, 1, int(SR * sec))


def tone(f0, f1, sec, shape="sine"):
    n = int(SR * sec)
    f = np.linspace(f0, f1, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) if shape == "sine" else np.sign(np.sin(ph)) * 0.5


def put(t, x, g=1.0):
    """Mix ``x`` into the track at ``t`` seconds (clipped at the end)."""
    i = int(t * SR)
    if i >= N:
        return
    x = x[: N - i]
    out[i : i + len(x)] += x * g


# ---------------- effects (last version of each from the project scripts) ----------------

def scratch_pick(t, hits=4):  # pickaxe ticks while cracking (sfx10 first variant)
    for k in range(hits):
        n = noise(0.06)
        put(t + k * 0.15, lp(n, 0.5) * env(len(n), 0.001, 0.02), 0.5)

# from scripts/sfx10.py
def boing(t):
    n=int(SR*0.5); tt=np.arange(n)/SR
    put(t, np.sin(2*np.pi*(180+120*np.sin(2*np.pi*9*tt)*np.exp(-tt*4))*tt)*np.exp(-tt*4),0.6)

# from scripts/sfx10.py
def boom(t,g=1.0):
    put(t, tone(110,35,0.7)*env(int(SR*0.7),0.002,0.25),g); n=noise(0.25); put(t, lp(n,0.3)*env(len(n),0.001,0.06),0.6*g)

# from scripts/sfx10.py
def bubble(t):
    for k in range(5): put(t+k*0.05, tone(300+k*120,500+k*150,0.08)*env(int(SR*0.08),0.002,0.03),0.35)

# from scripts/sfx10.py
def chime(t,f=880):
    for k,m in enumerate([1,1.5,2]): put(t, tone(f*m,f*m,0.8)*env(int(SR*0.8),0.002,0.3),0.18/(k+1))

# from scripts/sfx10.py
def clang(t):
    for f,g in [(1180,0.5),(1830,0.35),(2570,0.25),(3410,0.15)]: put(t, tone(f,f,0.9)*env(int(SR*0.9),0.001,0.25),g)

# from scripts/sfx10.py
def click(t):
    n=noise(0.03); put(t, n*env(len(n),0.0005,0.006),0.9); put(t, tone(2400,1800,0.04)*env(int(SR*0.04),0.001,0.01),0.4)

# from scripts/sfx10.py
def creak(t,sec):
    n=int(SR*sec); tt=np.arange(n)/SR
    put(t,np.sign(np.sin(2*np.pi*(60+40*tt/sec)*tt))*0.15*np.sin(np.linspace(0,np.pi,n)),0.5)

# from scripts/sfx10.py
def crunch(t):
    n=noise(0.35); put(t, lp(n,0.25)*env(len(n),0.002,0.08),1.0)
    put(t, tone(180,60,0.25)*env(int(SR*0.25),0.002,0.06),0.8)

# from scripts/sfx10.py
def dig(t): n=noise(0.06); put(t, lp(n,0.35)*env(len(n),0.001,0.02),0.5); put(t, tone(220,120,0.05)*env(int(SR*0.05),0.001,0.015),0.3)

# from scripts/sfx10.py
def ding(t):
    for f,g in [(1318,0.4),(1976,0.3),(2637,0.2)]:
        put(t, tone(f,f,1.2)*env(int(SR*1.2),0.002,0.35),g)

# from scripts/sfx10.py
def disconnect(t):
    for k,f in enumerate([660,440,262]): put(t+k*0.16, tone(f,f,0.18)*env(int(SR*0.18),0.003,0.08),0.35)

# from scripts/sfx10.py
def drone(t,sec):
    n=int(SR*sec); tt=np.arange(n)/SR
    put(t,(np.sin(2*np.pi*55*tt)+0.5*np.sin(2*np.pi*82.5*tt))*np.sin(np.linspace(0,np.pi,n))*0.5,0.6)

# from scripts/sfx3.py
def fallwhistle(t,sec):
    put(t, tone(1400,300,sec)*np.linspace(0.6,1,int(SR*sec)),0.35)

# from scripts/sfx10.py
def fizzle(t):
    n=noise(0.6); put(t, lp(n,0.5)*np.linspace(1,0,len(n))*0.6,0.6); put(t, tone(400,120,0.5)*env(int(SR*0.5),0.01,0.2),0.25)

# from scripts/sfx10.py
def fuse(t,sec):
    n=noise(sec); put(t, n*0.25*(0.7+0.3*np.sin(np.linspace(0,60,len(n)))),0.5)

# from scripts/sfx10.py
def glitch(t,sec=0.25):
    n=int(SR*sec); tt=np.arange(n)/SR
    put(t, np.sign(np.sin(2*np.pi*(400+300*np.sign(np.sin(2*np.pi*30*tt)))*tt))*0.3*np.exp(-tt*4),0.5)

# from scripts/sfx10.py
def groan(t):
    n=int(SR*0.8); tt=np.arange(n)/SR
    put(t,np.sin(2*np.pi*(95+15*np.sin(2*np.pi*5*tt))*tt)*np.sin(np.linspace(0,np.pi,n))*0.6,0.6)

# from scripts/sfx10.py
def heal(t):
    for k,f in enumerate([523,659,784,1047]): put(t+k*0.09, tone(f,f,0.25)*env(int(SR*0.25),0.002,0.1),0.3)

# from scripts/sfx10.py
def hiss(t,sec):
    n=noise(sec); put(t, n*np.linspace(0.15,1,len(n))*0.35,0.6)

# from scripts/sfx10.py
def knock(t):
    put(t, tone(180,90,0.12)*env(int(SR*0.12),0.001,0.03),0.9); n=noise(0.05); put(t, lp(n,0.2)*env(len(n),0.001,0.015),0.6)

# from scripts/sfx10.py
def lavab(t,sec):
    for k in range(int(sec*3)): put(t+k*0.33+((k*7)%5)*0.03, tone(120,60,0.12)*env(int(SR*0.12),0.005,0.05),0.25)

# from scripts/sfx10.py
def mouse(t): put(t, noise(0.02)*env(int(SR*0.02),0.0005,0.004),0.6)

# from scripts/sfx10.py
def offzap(t):
    put(t, tone(1800,60,0.3)*env(int(SR*0.3),0.001,0.12),0.5)

# from scripts/sfx10.py
def pickhit(t): put(t, tone(1500,900,0.08)*env(int(SR*0.08),0.001,0.02),0.35); n=noise(0.05); put(t, n*env(len(n),0.001,0.01),0.3)

# from scripts/sfx10.py
def pluck(t,f,g=0.35):
    put(t, tone(f,f,0.18)*env(int(SR*0.18),0.002,0.05),g)

# from scripts/sfx10.py
def pop(t,f=600):
    put(t, tone(f,f*2.2,0.12)*env(int(SR*0.12),0.002,0.04),0.5)

# from scripts/sfx10.py
def rewind(t,sec):
    n=int(SR*sec); tt=np.arange(n)/SR
    f=1800+900*np.sin(2*np.pi*14*tt); ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)*0.35+lp(noise(sec),0.6)*0.25
    put(t, x*np.sin(np.linspace(0,np.pi,n))**0.5,0.8)

# from scripts/sfx10.py
def roar(t,sec=1.1):
    n=int(SR*sec); tt=np.arange(n)/SR
    x=(np.sin(2*np.pi*(70+25*np.sin(2*np.pi*7*tt))*tt)+0.6*lp(noise(sec),0.12))*np.minimum(1,tt/0.08)*np.exp(-tt/0.7)
    put(t,x,1.0)

# from scripts/sfx10.py
def scratch(t):
    n=noise(0.3); k=np.linspace(0.6,0.05,len(n)); y=np.zeros_like(n); acc=0.
    for i,v in enumerate(n): acc+=k[i]*(v-acc); y[i]=acc
    put(t, y*env(len(n),0.002,0.1),0.9); put(t, tone(900,140,0.25)*env(int(SR*0.25),0.002,0.08),0.4)

# from scripts/sfx3.py
def scratchrec(t):
    n=noise(0.35); k=np.linspace(0.6,0.05,len(n)); y=np.zeros_like(n); acc=0.
    for i,v in enumerate(n): acc+=k[i]*(v-acc); y[i]=acc
    put(t, y*env(len(n),0.002,0.12),1.0); put(t, tone(900,120,0.3)*env(int(SR*0.3),0.002,0.1),0.5)

# from scripts/sfx10.py
def shatter(t):
    n=noise(0.5); put(t, n*env(len(n),0.001,0.12),0.7)
    for k,f in enumerate([2093,2637,3136,3951]): put(t+k*0.03, tone(f,f,0.5)*env(int(SR*0.5),0.001,0.15),0.2)

# from scripts/sfx10.py
def siren(t,sec):
    n=int(SR*sec); tt=np.arange(n)/SR
    f=np.where((tt*4).astype(int)%2==0,880,660)
    put(t,np.sin(2*np.pi*np.cumsum(f)/SR)*0.25,0.5)

# from scripts/sfx10.py
def sparkle(t):
    for k,f in enumerate([1568,2093,2637,3136,4186]):
        put(t+k*0.07, tone(f,f,0.4)*env(int(SR*0.4),0.002,0.12),0.25)

# from scripts/sfx10.py
def splash(t):
    n=noise(0.8); put(t, lp(n,0.35)*env(len(n),0.003,0.25),1.0); put(t, tone(120,50,0.3)*env(int(SR*0.3),0.002,0.1),0.7)

# from scripts/sfx10.py
def squish(t):
    n=int(SR*0.4); tt=np.arange(n)/SR
    put(t, np.sin(2*np.pi*(90+40*np.sin(2*np.pi*12*tt))*tt)*np.exp(-tt/0.15),0.7)

# from scripts/sfx10.py
def step(t):
    n=noise(0.05); put(t, lp(n,0.2)*env(len(n),0.001,0.015),0.35)

# from scripts/sfx10.py
def sting(t):
    for f in [740,1046,1480]: put(t, tone(f,f*0.98,0.6)*env(int(SR*0.6),0.001,0.25),0.25)
    boom(t,0.8)

# from scripts/sfx10.py
def thunk(t):
    put(t, tone(150,70,0.2)*env(int(SR*0.2),0.002,0.05),0.9)
    n=noise(0.1); put(t, lp(n,0.15)*env(len(n),0.001,0.03),0.6)

# from scripts/sfx10.py
def thwip(t):
    n=noise(0.18); k=np.linspace(0.05,0.8,len(n)); y=np.zeros_like(n); acc=0.
    for i,v in enumerate(n): acc+=k[i]*(v-acc); y[i]=acc
    put(t,y*env(len(n),0.002,0.06),0.9)

# from scripts/sfx10.py
def tick(t,g=0.5):
    n=noise(0.02); put(t, lp(n,0.6)*env(len(n),0.0005,0.004),g); put(t, tone(3200,2800,0.02)*env(int(SR*0.02),0.0005,0.004),g*0.5)

# from scripts/sfx10.py
def tun(t): put(t, tone(70,45,0.6)*env(int(SR*0.6),0.002,0.25),1.0); n=noise(0.08); put(t, lp(n,0.2)*env(len(n),0.001,0.02),0.5)

# from scripts/sfx10.py
def whoosh(t,sec=0.6):
    n=noise(sec); e=np.sin(np.linspace(0,np.pi,len(n)))**2
    k=np.linspace(0.05,0.4,len(n)); y=np.zeros_like(n); acc=0.
    for i,v in enumerate(n): acc+=k[i]*(v-acc); y[i]=acc
    put(t,y*e,0.7)

# from scripts/sfx10.py
def womp(t):
    for k,f in enumerate([392,370,349,262]): put(t+k*0.22, (tone(f,f*0.97,0.3 if k<3 else 0.7)*env(int(SR*(0.3 if k<3 else 0.7)),0.01,0.2)),0.25)

# from scripts/sfx10.py
def zap(t):
    n=int(SR*0.45); tt=np.arange(n)/SR
    x=np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(200,1400,n))/SR))*0.3*np.exp(-tt/0.25)
    put(t,x,0.6); put(t,lp(noise(0.3),0.7)*env(int(SR*0.3),0.001,0.08),0.3)


_BASE = {"start", "write", "save", "env", "lp", "noise", "tone", "put", "catalog"}


def catalog():
    """Names of every effect function in this library."""
    g = globals()
    return sorted(
        k for k, v in g.items() if callable(v) and not k.startswith("_") and k not in _BASE
        and getattr(v, "__module__", None) == __name__
    )


def _demo_args(fn, t):
    """Start time plus a value for each required parameter (sec=0.6 s, f=440 Hz)."""
    import inspect

    args = [t]
    for name, prm in list(inspect.signature(fn).parameters.items())[1:]:
        if prm.default is inspect.Parameter.empty:
            args.append(440 if name == "f" else 0.6)
    return args


if __name__ == "__main__":
    # Demo: every effect 1.2 s apart, written to the path given (default sfxlib-demo.wav).
    names = catalog()
    start(len(names) * 1.2 + 1)
    for i, n in enumerate(names):
        fn = globals()[n]
        fn(*_demo_args(fn, i * 1.2 + 0.1))
    save(sys.argv[1] if len(sys.argv) > 1 else "sfxlib-demo.wav")
    print(len(names), "effects")
