"""Renders preview pictures of Bitty with a small software renderer (no GPU needed)."""
import os
import sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_bitty as mb
from manifold3d import Manifold

OUT = os.path.join(mb.OUT, "previews")
os.makedirs(OUT, exist_ok=True)


def tris_of(m):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3].astype(np.float64)
    return v[np.asarray(mesh.tri_verts)]


def render(items, az, el, path, size=(1100, 900), section=None):
    """items: list of (manifold, rgb). az/el in degrees. section: optional (normal, offset) cut plane."""
    az, el = np.radians(az), np.radians(el)
    fwd = np.array([np.cos(el) * np.sin(az), np.cos(el) * np.cos(az), -np.sin(el)])   # view direction
    right = np.cross(fwd, [0, 0, 1.0]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    light = -fwd + 0.6 * up - 0.5 * right
    light /= np.linalg.norm(light)

    all_t, all_c = [], []
    for m, col in items:
        if section is not None:
            m = m.trim_by_plane(section[0], section[1])
        t = tris_of(m)
        all_t.append(t)
        all_c.append(np.tile(np.array(col, dtype=np.float64), (len(t), 1)))
    T = np.concatenate(all_t); C = np.concatenate(all_c)
    P = np.stack([T @ right, T @ up, T @ fwd], axis=-1)          # screen x, y, depth
    lo, hi = P[..., :2].reshape(-1, 2).min(0), P[..., :2].reshape(-1, 2).max(0)
    w, h = size
    s = min((w - 80) / (hi[0] - lo[0]), (h - 80) / (hi[1] - lo[1]))
    ox = (w - s * (hi[0] - lo[0])) / 2; oy = (h - s * (hi[1] - lo[1])) / 2
    X = (P[..., 0] - lo[0]) * s + ox
    Y = h - ((P[..., 1] - lo[1]) * s + oy)
    Z = P[..., 2]
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    n = n / np.maximum(ln, 1e-12)
    shade = 0.35 + 0.65 * np.clip(np.abs(n @ light) * 0.25 + np.clip(n @ light, 0, 1) * 0.75, 0, 1)
    img = np.full((h, w, 3), 247.0)
    zbuf = np.full((h, w), np.inf)
    for i in range(len(T)):
        x, y, z = X[i], Y[i], Z[i]
        x0, x1 = int(max(np.floor(x.min()), 0)), int(min(np.ceil(x.max()), w - 1))
        y0, y1 = int(max(np.floor(y.min()), 0)), int(min(np.ceil(y.max()), h - 1))
        if x1 < x0 or y1 < y0:
            continue
        den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(den) < 1e-9:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
        c = 1 - a - b
        inside = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6)
        if not inside.any():
            continue
        zz = a * z[0] + b * z[1] + c * z[2]
        sub = zbuf[y0:y1 + 1, x0:x1 + 1]
        win = inside & (zz < sub)
        sub[win] = zz[win]
        img[y0:y1 + 1, x0:x1 + 1][win] = C[i] * shade[i]
    # soft outlines from depth jumps
    zb = np.where(np.isinf(zbuf), zbuf[~np.isinf(zbuf)].max() + 50, zbuf)
    edge = (np.abs(np.diff(zb, axis=0, prepend=zb[:1])) > 0.9) | (np.abs(np.diff(zb, axis=1, prepend=zb[:, :1])) > 0.9)
    img[edge] *= 0.45
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)
    print("wrote", path)


def colored_parts():
    green, gold, grey, red = (40, 150, 110), (225, 185, 70), (70, 70, 80), (200, 60, 60)
    parts = mb.microbit_model(0.0)
    hw, yf = mb.PCB_W / 2, mb.FRAME
    items = [(parts["board"], green)]
    # real-size stand-ins for the look (the fit check uses the bigger keep-out zones instead)
    for s in (-1, 1):
        items.append((mb.box(s * 18.8 - 3.1, s * 18.8 + 3.1, yf - mb.BTN_OUT, yf, mb.Z0 + 18, mb.Z0 + 24.2), grey))
    for ix in range(5):
        for iz in range(5):
            cx, cz = (ix - 2) * 4.0, mb.Z0 + 21 + (iz - 2) * 4.0
            items.append((mb.box(cx - 0.9, cx + 0.9, yf - 0.6, yf, cz - 0.5, cz + 0.5), red))
    items.append((mb.box(-3.5, 3.5, yf - 0.1, yf, mb.Z0 + 36, mb.Z0 + 40), gold))
    items.append((mb.box(-hw + 2, hw - 2, yf - 0.1, yf, mb.Z0 + 0.5, mb.Z0 + 6.5), gold))
    items.append((parts["top connectors (5.5 mm)"], (190, 190, 195)))
    pack = mb.battery_models()["switched 2xAAA box, 63 x 26 x 16"]
    return items, pack


if __name__ == "__main__":
    body = mb.build_body()
    fit = mb.build_fit_test()
    cat = (235, 150, 60)
    render([(body, cat)], 25, 22, os.path.join(OUT, "body_front.png"))
    render([(body, cat)], 205, 28, os.path.join(OUT, "body_back.png"))
    render([(body, cat)], 0, 89, os.path.join(OUT, "body_top.png"))
    render([(fit, cat)], 25, 30, os.path.join(OUT, "fit_test.png"))
    items, pack = colored_parts()
    assembled = [(body, cat)] + items + [(pack, (60, 60, 70))]
    render(assembled, 20, 18, os.path.join(OUT, "assembled_front.png"))
    render(assembled, 0, 89, os.path.join(OUT, "assembled_top.png"))
    # side cut through the middle to show the board, the space behind it and the battery bay
    render(assembled, 90, 0, os.path.join(OUT, "assembled_section.png"), section=([1.0, 0.0, 0.0], 0.0))
