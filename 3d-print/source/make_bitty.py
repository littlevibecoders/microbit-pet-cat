"""Bitty the micro:bit cat: builds the printable STL files and checks the fit.

Run:  python make_bitty.py
Writes bitty_cat_body.stl and bitty_fit_test.stl into the folder above this one.

World axes: X = left/right, Y = front (0) to back, Z = up. Units are mm.
"""
import os
import struct
import numpy as np
from manifold3d import Manifold, CrossSection, set_circular_segments

set_circular_segments(64)
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# ---------------------------------------------------------------- parts we must fit
PCB_W, PCB_H, PCB_T = 51.6, 42.0, 1.6      # official micro:bit V2 outline; 11.65 - 4.55 - 5.5 = 1.6
BTN_OUT = 4.55                              # buttons stand this far off the front
JST_OUT = 5.5                               # battery socket stands this far off the back
SPK_OUT = 3.0                               # speaker stands this far off the back

# ---------------------------------------------------------------- body parameters
W, D, H = 76.0, 34.0, 56.0                  # outer body
WALL, FLOOR = 2.4, 2.0
Z0 = 9.0                                    # the board's bottom edge rests here
FRAME = 5.0                                 # face frame thickness (buttons end up just below flush)
SLOT_T = 2.0                                # groove thickness for the 1.6 mm board
POCKET_HW = PCB_W / 2 + 0.3                 # half width of the groove pocket (0.3 play per side)
WIN_HW = 24.5                               # half width of the face window (lips cover 1.3 mm of each board edge)
CHAMFER = 3.5                               # window edge chamfer so fingers reach the buttons
RAIL_H = 26.0                               # back rails only hold the lower part of the board
UPPER_HW = 27.0                             # above the rails the back opens up for the plugs
CAV_BACK = 13.0                             # back of the space behind the board
DIV_T = 1.2                                 # low divider between board space and battery bay
DIV_TOP = FLOOR + 27.0
BAY_Y0 = CAV_BACK + DIV_T
BAY_Y1 = D - WALL
BAY_HW = W / 2 - WALL
RIB = 0.4                                   # crush ribs in the groove grip the board
TOP = 120.0                                 # "to infinity" for cuts that stay open at the top


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def prism_xy(points, z0, z1):
    return Manifold.extrude(CrossSection([points]), z1 - z0).translate([0, 0, z0])


def prism_xz(points, y0, y1):
    """Polygon given as (x, z) pairs, extruded from y0 to y1."""
    m = Manifold.extrude(CrossSection([points]), y1 - y0)
    return m.rotate([90, 0, 0]).translate([0, y1, 0])


def capsule(p, q, r):
    a = Manifold.sphere(r).translate(list(p))
    b = Manifold.sphere(r).translate(list(q))
    return Manifold.batch_hull([a, b])


def footprint():
    """Rounded loaf outline, tighter corners at the front, rounder at the back."""
    rf, rb = 4.0, 7.0
    pts = [(-W / 2 + rf, rf, rf), (W / 2 - rf, rf, rf), (W / 2 - rb, D - rb, rb), (-W / 2 + rb, D - rb, rb)]
    return CrossSection.batch_hull([CrossSection.circle(r).translate((x, y)) for x, y, r in pts])


def cradle_cuts():
    """Everything removed so the board can slide in from the top. Shared by body and fit test."""
    window = box(-WIN_HW, WIN_HW, -1, FRAME, Z0 + 1.5, TOP)
    cw = WIN_HW + CHAMFER
    chamfer = prism_xy([(-cw, -1), (cw, -1), (cw, 0), (WIN_HW, CHAMFER), (-WIN_HW, CHAMFER), (-cw, 0)], Z0 + 1.5, TOP)
    slot = box(-POCKET_HW, POCKET_HW, FRAME, FRAME + SLOT_T, Z0, TOP)
    behind_low = box(-WIN_HW, WIN_HW, FRAME + SLOT_T, CAV_BACK, Z0, TOP)
    behind_high = box(-UPPER_HW, UPPER_HW, FRAME + SLOT_T, CAV_BACK, Z0 + RAIL_H, TOP)
    return window + chamfer + slot + behind_low + behind_high


def crush_ribs():
    """Small vertical ridges on the back rails. They squash slightly and grip the board."""
    ribs = Manifold()
    y = FRAME + SLOT_T
    for s in (-1, 1):
        cx = s * (POCKET_HW - 0.75)
        z_a, z_b, z_c = Z0 + 1.5, Z0 + RAIL_H - 2.5, Z0 + RAIL_H - 0.5
        pts = []
        for z in (z_a, z_b):
            pts += [(cx - 0.45, y + 0.2, z), (cx + 0.45, y + 0.2, z), (cx, y - RIB, z)]
        pts += [(cx - 0.45, y + 0.2, z_c), (cx + 0.45, y + 0.2, z_c)]   # lead-in ramp at the top
        ribs += Manifold.hull_points(np.array(pts, dtype=np.float64))
    return ribs


def build_body(ribs=True):
    shell = Manifold.extrude(footprint(), H)
    fp_tall = Manifold.extrude(footprint(), TOP)

    # ears: triangles standing on the solid cheeks either side of the face
    ears = Manifold()
    for s in (-1, 1):
        outline = [(28.0, H - 1), (W / 2, H - 1), (W / 2, H + 2), (34.2, H + 14), (32.2, H + 14), (28.0, H + 2)]
        inner = [(30.4, H + 2.5), (35.8, H + 2.5), (33.6, H + 10.5), (32.6, H + 10.5)]
        if s < 0:
            outline = [(-x, z) for x, z in reversed(outline)]
            inner = [(-x, z) for x, z in reversed(inner)]
        ear = prism_xz(outline, 0.0, 9.0) ^ fp_tall
        ear -= prism_xz(inner, -1.0, 0.8)          # shallow inner-ear dimple on the front
        ears += ear

    # whiskers: three shallow grooves fanning out on each cheek
    whiskers = Manifold()
    for k, ang in enumerate((-16, 0, 16)):
        w = box(0, 8.5, -1, 0.6, -0.4, 0.4).rotate([0, -ang, 0]).translate([29.6, 0, Z0 + 12.5 + 2.2 * k])
        whiskers += w + w.mirror([1, 0, 0])

    # front paws: half domes sitting on the print bed
    paws = Manifold()
    for s in (-1, 1):
        paws += Manifold.sphere(1.0).scale([7.0, 4.5, 7.0]).translate([s * 16.0, 0.5, 0.0])
    paws = paws ^ box(-W, W, -20, 20, 0, 30)

    # tail: rounded relief up the right side, tip leaning forward
    tx = W / 2 + 0.6
    tail = capsule((tx, D - 8, -2), (tx, D - 8, 22), 4.0) + capsule((tx, D - 8, 22), (tx, D - 16, 32), 4.0)
    tail = tail ^ box(-W, W, -20, D + 20, 0, 60)

    body = shell + ears + paws + tail

    # hollow it out
    bay = box(-BAY_HW, BAY_HW, BAY_Y0, BAY_Y1, FLOOR, TOP)
    over_divider = box(-BAY_HW, BAY_HW, CAV_BACK - 0.01, BAY_Y0 + 0.01, DIV_TOP, TOP)
    back_notch = box(-14, 14, BAY_Y1 - 0.01, D + 5, 22, TOP)       # finger gap to lift the battery pack
    body -= bay + over_divider + back_notch + cradle_cuts() + whiskers
    return body + crush_ribs() if ribs else body


FIT_HW, FIT_DEPTH, FIT_BASE = 30.0, 10.0, 3.0


def build_fit_test():
    """Just the part that holds the board: lips, groove, back rails, ribs and ledge."""
    z_lo, z_hi = Z0 - FIT_BASE, Z0 + RAIL_H + 1.0
    block = box(-FIT_HW, FIT_HW, 0, FIT_DEPTH, z_lo, z_hi)
    piece = block - cradle_cuts() + (crush_ribs() ^ block)
    return piece.translate([0, 0, -z_lo])


# ---------------------------------------------------------------- models of the bought parts
def microbit_model(play_y=0.2):
    """micro:bit V2 seated in the groove. Returns named keep-out solids."""
    yf = FRAME + play_y                      # board front face
    yb = yf + PCB_T                          # board back face
    hw = PCB_W / 2
    parts = {
        "board": box(-hw, hw, yf, yb, Z0, Z0 + PCB_H),
        # buttons: generous zone covering anywhere from 3 mm to 11 mm in from each side edge
        "button A zone": box(-hw + 3.0, -hw + 11.0, yf - BTN_OUT, yf, Z0 + 14, Z0 + 30),
        "button B zone": box(hw - 11.0, hw - 3.0, yf - BTN_OUT, yf, Z0 + 14, Z0 + 30),
        # back: speaker-height zone over the whole back above the gold edge strip
        "back parts (3.0 mm)": box(-hw + 2.0, hw - 2.0, yb, yb + SPK_OUT, Z0 + 8, Z0 + PCB_H),
        # connectors along the top: full JST height across the top strip, both sides
        "top connectors (5.5 mm)": box(-hw + 2.0, hw - 2.0, yb, yb + JST_OUT, Z0 + PCB_H - 10, Z0 + PCB_H),
    }
    return parts


def battery_models():
    y0 = BAY_Y0 + 0.3
    return {
        "open 2xAAA holder with plug, 53 x 24 x 13.3": box(-26.5, 26.5, y0, y0 + 13.3, FLOOR, FLOOR + 24),
        "switched 2xAAA box, 63 x 26 x 16": box(-31.5, 31.5, y0, y0 + 16.0, FLOOR, FLOOR + 26),
    }


def sweep_up(m):
    """The space a part passes through when lifted straight out of the top."""
    bb = m.bounding_box()
    return box(bb[0], bb[3], bb[1], bb[4], bb[2], TOP)


# ---------------------------------------------------------------- output
def write_stl(m, path):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3].astype(np.float32)
    f = np.asarray(mesh.tri_verts)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    n = np.where(ln > 0, n / np.maximum(ln, 1e-12), 0).astype(np.float32)
    with open(path, "wb") as fh:
        fh.write(b"Bitty micro:bit cat".ljust(80, b" "))
        fh.write(struct.pack("<I", len(f)))
        rec = np.zeros(len(f), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
        rec["n"], rec["v"] = n, tri
        fh.write(rec.tobytes())
    return len(f)


def describe(name, m):
    bb = m.bounding_box()
    size = (bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2])
    print(f"{name}: {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm, volume {m.volume() / 1000:.1f} cm3, "
          f"pieces {len(m.decompose())}, status {m.status()}")


def fit_report(body):
    """The ribs are meant to touch the board, so the hard-plastic check uses the body without them."""
    print("\nFIT CHECK (overlap must be 0; gap is the smallest distance to the plastic)")
    ok = True
    hard = build_body(ribs=False)
    for play, label in ((0.0, "board against the lips"), (SLOT_T - PCB_T, "board against the rails")):
        for name, part in microbit_model(play).items():
            hit = (hard ^ part).volume()
            path = (hard ^ sweep_up(part)).volume()
            gap = hard.min_gap(part, 10.0)
            good = hit < 1e-6 and path < 1e-6
            ok = ok and good
            note = "ok" if good else "COLLISION"
            if good and name == "board":
                note = "ok (held here)"
            print(f"  {label:24s} {name:26s} overlap {hit:6.3f}  lift-out overlap {path:6.3f}  gap {gap:5.2f}  {note}")
    squeeze = PCB_T - (SLOT_T - RIB)
    print(f"  grip ribs: leave {SLOT_T - RIB:.2f} mm for the {PCB_T} mm board (squeeze {squeeze:+.2f} mm as drawn; "
          f"a typical print closes up 0.1 to 0.2 mm more)")
    for name, part in battery_models().items():
        hit = (body ^ part).volume()
        path = (body ^ sweep_up(part)).volume()
        bb = part.bounding_box()
        print(f"  battery: {name}: overlap {hit:.3f}, lift-out overlap {path:.3f}, "
              f"side room {BAY_HW - bb[3]:.1f} mm each side, depth room {BAY_Y1 - bb[4]:.1f} mm, "
              f"top of pack {H - bb[5]:.0f} mm below the rim")
        ok = ok and hit < 1e-6 and path < 1e-6
    print(f"  bay opening: {2 * BAY_HW:.1f} x {BAY_Y1 - BAY_Y0:.1f} mm, {H - FLOOR:.0f} mm deep")
    print(f"  groove: {2 * POCKET_HW:.1f} wide x {SLOT_T:.1f} thick for a {PCB_W} x {PCB_T} board; "
          f"lips cover {POCKET_HW - WIN_HW - 0.3:.1f} mm of each board edge; "
          f"rib gap {SLOT_T - RIB:.2f} mm")
    print("  RESULT:", "everything fits" if ok else "PROBLEM FOUND")
    return ok


if __name__ == "__main__":
    body = build_body()
    fit = build_fit_test()
    describe("body", body)
    describe("fit test", fit)
    n1 = write_stl(body, os.path.join(OUT, "bitty_cat_body.stl"))
    n2 = write_stl(fit, os.path.join(OUT, "bitty_fit_test.stl"))
    print(f"wrote bitty_cat_body.stl ({n1} triangles), bitty_fit_test.stl ({n2} triangles)")
    fit_report(body)
