"""AI Workflow animation (video): dots gather into the line drawing of a snowboard binding.
The dots themselves form the lines (no separate strokes). Renders PNG frames for ffmpeg.
Usage: python3 binding_v4.py OUTDIR [SIZE] [--all]"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geo                                    # feature curves of the binding (cm)

rng = np.random.default_rng(3)
out = sys.argv[1] if len(sys.argv) > 1 else "frames"
W = H = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 540
SS = 3                                         # supersampling
FR, OP = 25, 250
SCALE = W/44
TILT = math.radians(-17)
DOT_D = W/540*2.6                              # final dot diameter in px (~0.9 px at 180 px display)
SPACING = W/540*2.1                            # dot spacing along the lines

# ---- dots evenly along every curve ----
tgt, wts = [], []
for c, closed, w in geo.curves:
    p = np.vstack([c, c[:1]]) if closed else c
    seg = np.linalg.norm(np.diff(p, axis=0), axis=1)
    L = seg.sum()
    n = max(2, int(L*SCALE/SPACING))
    s = np.linspace(0, L, n, endpoint=not closed)
    cum = np.r_[0, np.cumsum(seg)]
    i = np.clip(np.searchsorted(cum, s, side="right") - 1, 0, len(seg) - 1)
    f = ((s - cum[i])/np.maximum(seg[i], 1e-9))[:, None]
    tgt.append(p[i] + (p[i+1] - p[i])*f); wts.append(np.full(n, w))
tgt = np.vstack(tgt); wts = np.concatenate(wts)
N = len(tgt)
print("dots", N)

# start close to the shape: a loose cloud around each target, not across the canvas
offset = rng.normal(0, 1, (N, 3))*1.9          # cm
offset2 = rng.normal(0, 1, (N, 3))*1.9
lag = rng.random(N)*0.35

def ease(q): q = np.clip(q, 0, 1); return q*q*(3 - 2*q)

def amount(f):
    """0 = loose cloud, 1 = formed. per-dot staggered."""
    if f < 15: base = np.zeros(N)
    elif f < 110: base = ((f - 15)/95 - lag*0.6)/(1 - 0.21)
    elif f < 200: base = np.ones(N)
    else: base = 1 - ((f - 200)/50 - (0.35 - lag)*0.5)/(1 - 0.18)
    return ease(base)

def project(p, f):
    ang = 2*math.pi*f/OP + math.radians(35)
    ca, sa = math.cos(ang), math.sin(ang)
    x = p[:, 0]*ca + p[:, 2]*sa
    z = -p[:, 0]*sa + p[:, 2]*ca
    y = p[:, 1]
    ct, st = math.cos(TILT), math.sin(TILT)
    y2 = y*ct - z*st; z2 = y*st + z*ct
    persp = 85/(85 + z2)
    return W/2 + x*SCALE*persp, H/2 - y2*SCALE*persp, z2

def render(f):
    a = amount(f)
    k = 0.5 - 0.5*math.cos(2*math.pi*f/OP)    # cloud slowly reshuffles; identical at f=0 and f=OP
    off = offset*(1 - k) + offset2*k
    p = tgt + off*(1 - a)[:, None]
    sx, sy, z = project(p, f)
    depth = np.clip((z + 20)/40, 0, 1)
    bright = (0.5 + 0.5*(1 - depth))*(0.55 + 0.45*wts)*(0.45 + 0.55*a)
    rad = DOT_D/2*(1 + 0.25*(1 - a))*SS
    im = Image.new("L", (W*SS, H*SS), 0); d = ImageDraw.Draw(im)
    for i in np.argsort(-z):
        x, y = sx[i]*SS, sy[i]*SS; r = rad[i]
        d.ellipse([x - r, y - r, x + r, y + r], fill=int(255*min(1, bright[i])))
    return im.resize((W, H), Image.LANCZOS)

os.makedirs(out, exist_ok=True)
frames = range(OP) if "--all" in sys.argv else [0, 50, 85, 120, 165, 225]
for f in frames:
    render(f).save(f"{out}/f{f:04d}.png")
