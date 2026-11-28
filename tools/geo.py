import math
import numpy as np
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

