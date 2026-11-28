"""AI Workflow Lottie: scattered dots 'denoise' into a line drawing of a snowboard binding,
which slowly rotates. Matches the thin white line style of the other service animations.
Units: cm. x = lateral, y = up, z = toe direction."""
import json, math, sys
import numpy as np

rng = np.random.default_rng(5)
W = H = 640
FR, OP = 25, 250
STEP = 6                       # keyframe interval (frames)
SCALE = W/44
TILT = math.radians(-17)
STROKE = 2.5

# ---------------- geometry: feature curves ----------------
def outline(t):
    a = 2*np.pi*np.asarray(t)
    c, s = np.cos(a), np.sin(a)
    half_w = np.where(s < 0, 8.3, 9.4)
    x = half_w*np.sign(c)*np.abs(c)**0.55
    z = np.where(s < 0, 13.5, 12.5)*np.sign(s)*np.abs(s)**0.85
    return x, z

curves = []   # list of (Nx3 array, closed, weight)
def C(pts, closed=False, w=1.0): curves.append((np.asarray(pts, float), closed, w))

t = np.linspace(0, 1, 56, endpoint=False)
x, z = outline(t); C(np.c_[x, np.zeros_like(x), z], True)                    # baseplate rim
a = np.linspace(0, 2*np.pi, 28, endpoint=False)
C(np.c_[5.6*np.cos(a), np.full_like(a, 0.3), 0.5 + 5.6*np.sin(a)], True, 0.8)  # disc

def wall_h(t):
    s = np.sin(2*np.pi*t); return 3.0 + 7.5*np.clip(-s, 0, 1)**0.8
t = np.linspace(0.47, 1.03, 44) % 1.0
x, z = outline(t); h = wall_h(t)
C(np.c_[x*(1 + 0.03*h), h, z*(1 + 0.01*h)])                                  # sidewall top edge
for tt in (0.47, 1.03 % 1):                                                  # wall front ends
    xx, zz = outline(tt); hh = wall_h(tt)
    C(np.c_[[xx, xx*(1+0.03*hh)], [0, hh], [zz, zz*(1+0.01*hh)]])
# heel loop band (two edges)
t = np.linspace(0.6, 0.9, 24); x, z = outline(t)
C(np.c_[x*1.09, np.full_like(x, 9.6), z*1.06])
C(np.c_[x*1.09, np.full_like(x, 5.6), z*1.06])

def highback(u, v):
    Hh = 24.0
    width = 15.5 - 3.5*v**1.3 + 1.5*np.sin(np.pi*v)
    xx = u*width/2
    depth = 6.5*(1 - 0.3*v)*(u**2)
    yy = 4.0 + v*Hh
    zz = -14.0 - (yy - 4)*math.tan(math.radians(16)) + depth
    return np.c_[xx, yy, zz]
eu, ev = [], []
for q in np.linspace(0, 1, 60):
    if q < 0.35: eu.append(-1); ev.append(q/0.35*0.78)
    elif q < 0.65:
        a = (q - 0.35)/0.30*np.pi; eu.append(-np.cos(a)); ev.append(0.78 + 0.22*np.sin(a)**0.8)
    else: eu.append(1); ev.append((1 - q)/0.35*0.78)
C(highback(np.array(eu), np.array(ev)))                                      # highback outline
u = np.linspace(-1, 1, 24); C(highback(u, np.zeros_like(u)))                 # highback base edge
v = np.linspace(0.06, 0.8, 16); C(highback(np.zeros_like(v), v) + [0, 0, -0.8], w=0.6)  # spine
for sx in (-1, 1):                                                           # pivots
    a = np.linspace(0, 2*np.pi, 14, endpoint=False)
    C(np.c_[np.full_like(a, sx*9.0), 7.4 + 1.0*np.sin(a), -9.0 + 1.0*np.cos(a)], True, 0.8)

def strap_edges(x0, x1, base_y, peak_y, z_base, z_peak, width, pad):
    s = np.linspace(0, 1, 30); a = np.pi*s
    x = x0 + (x1 - x0)*(1 - np.cos(a))/2
    out = []
    for k in (-1, 0, 1):
        y = base_y + (peak_y - base_y)*np.sin(a)**0.75 + (pad*np.sin(a) if k == 0 else 0)
        z = z_base + (z_peak - z_base)*np.sin(a) + k*width/2
        out.append(np.c_[x, y, z])
    return out
e = strap_edges(-9.6, 9.6, 4.5, 15.5, -1.0, -4.5, 7.5, 1.6)                   # ankle strap
C(e[0]); C(e[2])
for end in (0, -1): C(np.array([e[0][end], e[2][end]]))
e = strap_edges(-9.8, 9.8, 2.5, 8.0, 7.5, 12.0, 3.8, 0.8)                     # toe strap
C(e[0]); C(e[2])
for end in (0, -1): C(np.array([e[0][end], e[2][end]]))
for (y0, z0, L, ang) in [(5.5, -1.0, 7, 55), (3.0, 8.0, 5, 35)]:             # ladders
    s = np.linspace(0, L, 6); yy = y0 + s*math.sin(math.radians(ang)); xx = 10.3 + 0.2*s
    for dz in (-0.9, 0.9): C(np.c_[xx, yy, np.full_like(s, z0 + dz)], w=0.8)
for (y0, z0) in [(9.5, -2.5), (5.0, 10.0)]:                                  # ratchets
    C(np.array([[-11.2, y0-1.6, z0-1.3], [-11.2, y0+1.6, z0-1.3], [-11.2, y0+1.6, z0+1.3], [-11.2, y0-1.6, z0+1.3]]), True, 0.8)

allp = np.vstack([c[0] for c in curves])
centre = (allp.max(0) + allp.min(0))/2
curves = [(c - centre, cl, w) for c, cl, w in curves]

# ---------------- projection ----------------
def project(p, f):
    ang = 2*math.pi*f/OP + math.radians(35)
    ca, sa = math.cos(ang), math.sin(ang)
    x = p[:, 0]*ca + p[:, 2]*sa
    z = -p[:, 0]*sa + p[:, 2]*ca
    y = p[:, 1]
    ct, st = math.cos(TILT), math.sin(TILT)
    y2 = y*ct - z*st; z2 = y*st + z*ct
    persp = 85/(85 + z2)
    return np.c_[W/2 + x*SCALE*persp, H/2 - y2*SCALE*persp], z2

# ---------------- timeline ----------------
# 0-20 noise | 20-115 dots converge onto the lines | 100-135 lines draw in, dots fade
# 135-200 line drawing holds | 200-225 lines fade, dots return | 225-250 dots scatter (= frame 0)
def ease(q): q = np.clip(q, 0, 1); return q*q*(3 - 2*q)
frames = list(range(0, OP + 1, STEP))

# dots: sample on the curves (by length)
segs = []
for c, cl, w in curves:
    pts = np.vstack([c, c[:1]]) if cl else c
    for i in range(len(pts) - 1):
        segs.append((pts[i], pts[i+1], np.linalg.norm(pts[i+1] - pts[i])))
lens = np.array([s[2] for s in segs]); cum = np.cumsum(lens)/lens.sum()
ND = 260
pick = np.searchsorted(cum, (np.arange(ND) + rng.random(ND))/ND)
tgt = np.array([segs[i][0] + (segs[i][1] - segs[i][0])*rng.random() for i in pick])
noise = rng.normal(0, 1, (ND, 3))*np.array([17, 15, 17])
drift = rng.normal(0, 1, (ND, 3))
delay = rng.random(ND)*0.3

def dot_state(f):
    if f <= 20: a = np.zeros(ND)
    elif f <= 95: a = ease(((f - 20)/75 - delay*0.5)/(1 - 0.15))
    elif f <= 215: a = np.ones(ND)
    elif f <= 250: a = 1 - ease(((f - 215)/35 - (0.3 - delay)*0.4)/(1 - 0.12))
    a = np.clip(a, 0, 1)
    wob = drift*np.sin(2*np.pi*f/OP*3 + delay[:, None]*20)[:, :]*2.0
    p = noise*(1 - a)[:, None] + tgt*a[:, None] + wob*(1 - a)[:, None]
    xy, z = project(p, f)
    vis = np.where(f < 80, 1.0, np.where(f < 110, 1 - (f - 80)/30, np.where(f < 210, 0.0, np.clip((f - 210)/15, 0, 1))))
    depth = np.clip((z + 20)/40, 0, 1)
    op = (0.55 + 0.45*(1 - depth))*(0.6 + 0.4*a)*vis*100
    return xy, op

def line_vis(f):
    if f < 75: return 0.0
    if f < 105: return float(ease((f - 75)/30))
    if f < 212: return 1.0
    if f < 232: return float(1 - ease((f - 212)/20))
    return 0.0
def line_trim(f):  # draw-on amount
    return float(ease((f - 75)/40)) if f < 200 else 1.0

# ---------------- lottie building ----------------
LIN = {"i": {"x": 1, "y": 1}, "o": {"x": 0, "y": 0}}
LIN1 = {"i": {"x": [1], "y": [1]}, "o": {"x": [0], "y": [0]}}
def anim(vals, scalar=False):
    ks = []
    for i, (f, v) in enumerate(vals):
        k = {"t": f, "s": v}
        if i < len(vals) - 1: k.update(LIN1 if scalar else LIN)
        ks.append(k)
    return {"a": 1, "k": ks}
def r1(v): return [round(float(x), 1) for x in v]

layers = []
ind = 1
# line layers
for c, closed, w in curves:
    path_k = []
    op_k = []
    for f in frames:
        xy, z = project(c, f)
        v = [r1(p) for p in xy]
        zeros = [[0, 0]]*len(v)
        path_k.append((f, [{"c": bool(closed), "v": v, "i": zeros, "o": zeros}]))
        depth = float(np.clip((z.mean() + 20)/40, 0, 1))
        op_k.append((f, [round((0.6 + 0.4*(1 - depth))*w*line_vis(f)*100, 1)]))
    trim_k = [(f, [round(line_trim(f)*100, 1)]) for f in frames]
    layers.append({
        "ddd": 0, "ind": ind, "ty": 4, "nm": f"line{ind}", "sr": 1, "ip": 0, "op": OP, "st": 0, "bm": 0,
        "ks": {"o": anim(op_k, True), "r": {"a": 0, "k": 0}, "p": {"a": 0, "k": [0, 0]}, "a": {"a": 0, "k": [0, 0]}, "s": {"a": 0, "k": [100, 100]}},
        "shapes": [
            {"ty": "sh", "ks": anim(path_k)},
            {"ty": "tm", "s": {"a": 0, "k": 0}, "e": anim(trim_k, True), "o": {"a": 0, "k": 0}, "m": 1},
            {"ty": "st", "c": {"a": 0, "k": [1, 1, 1, 1]}, "o": {"a": 0, "k": 100}, "w": {"a": 0, "k": STROKE}, "lc": 2, "lj": 2},
        ]})
    ind += 1
# dot layers
states = [dot_state(f) for f in frames]
for j in range(ND):
    pk = [(f, r1(states[i][0][j])) for i, f in enumerate(frames)]
    ok = [(f, [round(float(states[i][1][j]), 1)]) for i, f in enumerate(frames)]
    layers.append({
        "ddd": 0, "ind": ind, "ty": 4, "nm": f"dot{j}", "sr": 1, "ip": 0, "op": OP, "st": 0, "bm": 0,
        "ks": {"o": anim(ok, True), "r": {"a": 0, "k": 0}, "p": anim(pk), "a": {"a": 0, "k": [0, 0]}, "s": {"a": 0, "k": [100, 100]}},
        "shapes": [{"ty": "gr", "it": [
            {"ty": "el", "p": {"a": 0, "k": [0, 0]}, "s": {"a": 0, "k": [8, 8]}, "d": 1},
            {"ty": "fl", "c": {"a": 0, "k": [1, 1, 1, 1]}, "o": {"a": 0, "k": 100}, "r": 1},
            {"ty": "tr", "p": {"a": 0, "k": [0, 0]}, "a": {"a": 0, "k": [0, 0]}, "s": {"a": 0, "k": [100, 100]}, "r": {"a": 0, "k": 0}, "o": {"a": 0, "k": 100}}]}]})
    ind += 1

doc = {"v": "5.7.4", "fr": FR, "ip": 0, "op": OP, "w": W, "h": H, "nm": "AI workflow", "ddd": 0, "assets": [], "layers": layers}
out = sys.argv[1] if len(sys.argv) > 1 else "ai-workflow.json"
json.dump(doc, open(out, "w"), separators=(",", ":"))
print("curves", len(curves), "dots", ND)

# ---------------- preview sheet ----------------
if "--sheet" in sys.argv:
    from PIL import Image, ImageDraw
    picks = [0, 60, 110, 130, 165, 215]
    SS = 2
    sheet = Image.new("L", (W*3//2, H))
    for k, f in enumerate(picks):
        im = Image.new("L", (W*SS, H*SS), 14); d = ImageDraw.Draw(im)
        lv, tr = line_vis(f), line_trim(f)
        for c, closed, w in curves:
            xy, z = project(c, f)
            pts = np.vstack([xy, xy[:1]]) if closed else xy
            n = max(2, int(round(len(pts)*tr)))
            col = int(14 + 240*(0.45 + 0.55*(1 - np.clip((z.mean()+20)/40, 0, 1)))*w*lv)
            if lv > 0: d.line([tuple(p*SS) for p in pts[:n]], fill=col, width=STROKE*SS)
        xy, op = dot_state(f)
        for (x, y), o in zip(xy, op):
            c = int(14 + 2.4*o); d.ellipse([(x-2.5)*SS, (y-2.5)*SS, (x+2.5)*SS, (y+2.5)*SS], fill=c)
        sheet.paste(im.resize((W//2, H//2), Image.LANCZOS), ((k % 3)*W//2, (k//3)*H//2))
    sheet.save("sheet3.png")
