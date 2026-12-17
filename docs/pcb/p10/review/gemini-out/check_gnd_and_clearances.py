"""Verify N33 under U33/R331/D331, GND_ROW connectivity, thermal spoke counts, and narrow clearances."""
import math
import pcbnew as p

b = p.LoadBoard("kicad/PV_Reconfig_4x4.kicad_pcb")
mm = p.ToMM
edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
ox = min(mm(q.x) for d in edges for q in (d.GetStart(), d.GetEnd()))
oy = min(mm(q.y) for d in edges for q in (d.GetStart(), d.GetEnd()))
parts = {f.GetReference(): f for f in b.GetFootprints()}
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]

print("=== 1. /N33 B.Cu TRACKS VS U33, R331, R332, D331 (F.Cu) ===")
for t in tracks:
    if t.GetNetname() == "/N33" and t.GetLayer() == p.B_Cu:
        s, e = t.GetStart(), t.GetEnd()
        print(f"  /N33 [B.Cu] w={mm(t.GetWidth()):.2f} ({mm(s.x)-ox:6.2f},{mm(s.y)-oy:6.2f}) -> ({mm(e.x)-ox:6.2f},{mm(e.y)-oy:6.2f})")

for ref in ["U33", "R331", "R332", "D331"]:
    f = parts[ref]
    print(f"  {ref} [F.Cu] pos=({mm(f.GetPosition().x)-ox:.2f},{mm(f.GetPosition().y)-oy:.2f}):")
    for pad in sorted(f.Pads(), key=lambda x: x.GetNumber()):
        px, py = mm(pad.GetPosition().x)-ox, mm(pad.GetPosition().y)-oy
        print(f"    Pad {pad.GetNumber()} ({pad.GetNetname()}): ({px:.2f}, {py:.2f})")

print("\n=== 2. ALL GND_LOGIC VIAS & HOW GND_ROW_1 / GND_ROW_2 CONNECT TO GND_CTRL ===")
for v in vias:
    if v.GetNetname() == "GND_LOGIC":
        vp = v.GetPosition()
        vx, vy = mm(vp.x)-ox, mm(vp.y)-oy
        zones_hit = [z.GetZoneName() for z in b.Zones() if not z.GetIsRuleArea() and z.GetNetname() == "GND_LOGIC" and z.HitTestFilledArea(z.GetLayer(), vp)]
        print(f"  GND_LOGIC VIA ({mm(v.GetWidth(p.F_Cu)):.2f}/{mm(v.GetDrillValue()):.2f}) at ({vx:6.2f},{vy:6.2f}) zones={zones_hit}")

print("\n=== 3. CHECK ALL SW_CTRL TRACKS FOR CROSSINGS OVER PV POWER ===")
def seg_intersect(a, b, c, d):
    def ccw(p1, p2, p3):
        return (p3[1]-p1[1])*(p2[0]-p1[0]) > (p2[1]-p1[1])*(p3[0]-p1[0])
    return ccw(a,c,d) != ccw(b,c,d) and ccw(a,b,c) != ccw(a,b,d)

pwr_tracks = [t for t in tracks if t.GetNetname().startswith(("/N", "PV_")) or "SRC_COMMON" in t.GetNetname()]
for r in "123":
    for c in "123":
        net = f"/SW_CTRL_{r}{c}"
        ts = [t for t in tracks if t.GetNetname() == net]
        vs = [v for v in vias if v.GetNetname() == net]
        tot_len = sum(mm(t.GetLength()) for t in ts)
        cross = []
        for st in ts:
            a = (mm(st.GetStart().x)-ox, mm(st.GetStart().y)-oy)
            b_pt = (mm(st.GetEnd().x)-ox, mm(st.GetEnd().y)-oy)
            for pt in pwr_tracks:
                if pt.GetLayer() == st.GetLayer():
                    continue
                c_pt = (mm(pt.GetStart().x)-ox, mm(pt.GetStart().y)-oy)
                d_pt = (mm(pt.GetEnd().x)-ox, mm(pt.GetEnd().y)-oy)
                if seg_intersect(a, b_pt, c_pt, d_pt):
                    cross.append(pt.GetNetname())
        print(f"  {net}: len={tot_len:5.1f}mm, vias={len(vs)}, crosses_other_layer_PV={cross}")

print("\n=== 4. CHECK 3V3 VIA COUNT AND PATH FROM J1.1 TO J3.1 ===")
for v in vias:
    if v.GetNetname() == "3V3":
        vp = v.GetPosition()
        print(f"  3V3 VIA ({mm(v.GetWidth(p.F_Cu)):.2f}/{mm(v.GetDrillValue()):.2f}) at ({mm(vp.x)-ox:.2f},{mm(vp.y)-oy:.2f})")

print("\n=== 5. CHECK MINIMUM DISTANCE BETWEEN ANY TWO DIFFERENT-NET TO-220 TABS (Q & D) ===")
# Q F.Fab tab is y in [-2.3, -1.1], x in [-5.2, 5.2] (local). D F.Fab tab is y in [-3.5, -2.3], x in [-2.66, 7.74] (local).
# Let's check actual center-to-center and F.Fab body-to-body gaps of adjacent D and Q pairs
for label, pairs in [
    ("Q same-switch (different drains!)", [(f"Q{r}{c}1", f"Q{r}{c}2") for r in "123" for c in "123"]),
    ("Q adjacent-switch (same drain!)", [(f"Q{r}12", f"Q{r}21") for r in "123"] + [(f"Q{r}22", f"Q{r}31") for r in "123"]),
    ("D adjacent left col", [("D22","D12"),("D12","D21"),("D21","D11"),("D11","D41"),("D41","D31"),("D31","D42"),("D42","D32")]),
    ("D adjacent right col", [("D13","D23"),("D23","D14"),("D14","D24"),("D24","D34"),("D34","D44"),("D44","D33"),("D33","D43")]),
]:
    print(f"  {label}:")
    for a, c in pairs[:4]:
        pa, pc = parts[a], parts[c]
        na = pa.FindPadByNumber("2" if a.startswith("Q") else "1").GetNetname()
        nc = pc.FindPadByNumber("2" if c.startswith("Q") else "1").GetNetname()
        dx = abs(mm(pa.GetPosition().x - pc.GetPosition().x))
        dy = abs(mm(pa.GetPosition().y - pc.GetPosition().y))
        dist_c = math.hypot(dx, dy)
        print(f"    {a}({na}) <-> {c}({nc}): center_dist={dist_c:.2f} mm (dx={dx:.2f}, dy={dy:.2f})")

print("\n=== 6. CHECK GATE LOOP OVERLAP: GATE_A/B/DRV ON F.Cu VS SRC_COMMON ZONE ON B.Cu ===")
for k in ["11", "22", "33"]:
    src_z = next(z for z in b.Zones() if z.GetZoneName() == f"SRC_S{k}")
    gts = [t for t in tracks if t.GetNetname() in (f"/SW_S{k}/GATE_A", f"/SW_S{k}/GATE_B", f"/SW_S{k}/GATE_DRV")]
    in_z = 0
    tot = 0
    for t in gts:
        s, e = t.GetStart(), t.GetEnd()
        for frac in [0.0, 0.25, 0.5, 0.75, 1.0]:
            pt_v = p.VECTOR2I(int(s.x + frac*(e.x-s.x)), int(s.y + frac*(e.y-s.y)))
            tot += 1
            if src_z.HitTestFilledArea(p.B_Cu, pt_v):
                in_z += 1
    print(f"  S{k}: Gate F.Cu samples directly over B.Cu SRC_S{k} copper pour = {in_z}/{tot} ({100*in_z/tot:.1f}%)")

print("\n=== 7. CHECK MOUNTING HOLE CLEARANCE TO NEAREST COPPER/COMPONENT ===")
for h in ["H1", "H2", "H3", "H4"]:
    hp = parts[h].GetPosition()
    hx, hy = mm(hp.x)-ox, mm(hp.y)-oy
    nearest = []
    for ref, f in parts.items():
        if ref == h: continue
        bb = f.GetBoundingBox(False, False)
        dx = max(mm(bb.GetLeft())-ox - hx, 0, hx - (mm(bb.GetRight())-ox))
        dy = max(mm(bb.GetTop())-oy - hy, 0, hy - (mm(bb.GetBottom())-oy))
        d = math.hypot(dx, dy)
        nearest.append((d, ref, f.GetValue()))
    nearest.sort()
    print(f"  {h} ({hx:.1f},{hy:.1f}): nearest parts to hole center = {[(round(x[0],2), x[1]) for x in nearest[:3]]}")
