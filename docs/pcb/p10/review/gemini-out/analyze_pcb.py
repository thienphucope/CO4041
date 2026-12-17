"""Deep independent audit of PV_Reconfig_4x4.kicad_pcb using KiCad 10 pcbnew."""
import math
from collections import defaultdict, Counter
from pathlib import Path
import pcbnew as p

PCB_PATH = Path("kicad/PV_Reconfig_4x4.kicad_pcb")
b = p.LoadBoard(str(PCB_PATH))

def mm(val):
    return p.ToMM(val)

def pt(v):
    return (round(mm(v.x), 3), round(mm(v.y), 3))

# Board outline bbox
edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
xs, ys = [], []
for d in edges:
    for q in (d.GetStart(), d.GetEnd()):
        xs.append(mm(q.x))
        ys.append(mm(q.y))
ox, oy = min(xs), min(ys)
bx1, by1 = max(xs), max(ys)
print(f"=== BOARD OUTLINE ===")
print(f"Origin: ({ox:.3f}, {oy:.3f}), Size: {bx1-ox:.3f} x {by1-oy:.3f} mm")

# 1. Footprint definitions summary (one representative per FPID)
fps_by_id = defaultdict(list)
parts = {}
for f in b.GetFootprints():
    ref = f.GetReference()
    parts[ref] = f
    fps_by_id[f.GetFPIDAsString()].append(f)

print(f"\n=== UNIQUE FOOTPRINTS ({len(fps_by_id)}) ===")
for fpid, flist in sorted(fps_by_id.items()):
    f = flist[0]
    ref = f.GetReference()
    rot = f.GetOrientationDegrees()
    fx, fy = mm(f.GetPosition().x), mm(f.GetPosition().y)
    print(f"\nFP: {fpid} (qty={len(flist)}, sample={ref} at board ({fx-ox:.2f}, {fy-oy:.2f}) rot={rot} deg, flipped={f.IsFlipped()})")
    # Print pads in local coordinates (unrotate)
    rad = math.radians(-rot)
    for pad in sorted(f.Pads(), key=lambda x: (int(x.GetNumber()) if x.GetNumber().isdigit() else 999, x.GetNumber())):
        px, py = mm(pad.GetPosition().x) - fx, mm(pad.GetPosition().y) - fy
        # KiCad rotation: let's also report raw board offset and local
        # Note KiCad CCW rotation in Y-down screen coords: x' = x cos a + y sin a, y' = -x sin a + y cos a
        # Let's just print board coords AND delta from fp center
        sz = pad.GetSize()
        dr = pad.GetDrillSize()
        shape = pad.GetShape()
        attr = pad.GetAttribute()
        ann = (min(mm(sz.x), mm(sz.y)) - max(mm(dr.x), mm(dr.y))) / 2.0 if mm(dr.x) > 0 else -1
        print(f"  Pad {pad.GetNumber():>2}: net={pad.GetNetname():<22} rel=({px:+6.2f},{py:+6.2f}) size=({mm(sz.x):.2f}x{mm(sz.y):.2f}) drill=({mm(dr.x):.2f}x{mm(dr.y):.2f}) ann={ann:.3f} shape={shape} attr={attr}")
    # Graphical items on F.Fab / F.SilkS (summarize bbox + key lines/rects)
    for lname, lid in [("F.Fab", p.F_Fab), ("F.SilkS", p.F_SilkS), ("F.CrtYd", p.F_CrtYd)]:
        gitems = [g for g in f.GraphicalItems() if g.GetLayer() == lid]
        if gitems:
            gxs, gys = [], []
            rects = []
            for g in gitems:
                bb = g.GetBoundingBox()
                gxs.extend([mm(bb.GetLeft()) - fx, mm(bb.GetRight()) - fx])
                gys.extend([mm(bb.GetTop()) - fy, mm(bb.GetBottom()) - fy])
                if g.GetClass() == "PCB_SHAPE" and g.GetShape() == p.SHAPE_T_RECT:
                    s, e = g.GetStart(), g.GetEnd()
                    rects.append((round(mm(s.x)-fx,2), round(mm(s.y)-fy,2), round(mm(e.x)-fx,2), round(mm(e.y)-fy,2)))
            print(f"  {lname:<7}: count={len(gitems)} rel_bbox=X[{min(gxs):+.2f}..{max(gxs):+.2f}] Y[{min(gys):+.2f}..{max(gys):+.2f}] rects={rects[:3]}")

# 2. Check J1/J2 orientation and pin positions
print("\n=== ESP32-S3 SOCKETS J1, J2 & ANTENNA KEEPOUT ===")
for ref in ["J1", "J2"]:
    f = parts[ref]
    p1 = f.FindPadByNumber("1")
    p22 = f.FindPadByNumber("22")
    print(f"{ref}: rot={f.GetOrientationDegrees()} pos=({mm(f.GetPosition().x)-ox:.2f},{mm(f.GetPosition().y)-oy:.2f}) "
          f"Pin1=({mm(p1.GetPosition().x)-ox:.2f},{mm(p1.GetPosition().y)-oy:.2f}) "
          f"Pin22=({mm(p22.GetPosition().x)-ox:.2f},{mm(p22.GetPosition().y)-oy:.2f})")
j1p1 = parts["J1"].FindPadByNumber("1").GetPosition()
j2p1 = parts["J2"].FindPadByNumber("1").GetPosition()
print(f"J1.1 to J2.1 delta: dx={mm(j2p1.x-j1p1.x):.3f}, dy={mm(j2p1.y-j1p1.y):.3f} mm")

for z in b.Zones():
    if z.GetIsRuleArea():
        bb = z.GetBoundingBox()
        print(f"Keepout {z.GetZoneName()}: X[{mm(bb.GetLeft())-ox:.2f}..{mm(bb.GetRight())-ox:.2f}] Y[{mm(bb.GetTop())-oy:.2f}..{mm(bb.GetBottom())-oy:.2f}] layers={[b.GetLayerName(l) for l in z.GetLayerSet().Seq()]}")

# 3. Check J3, J50, J51, F1, D50, NT1, C1 exact placement and pads
print("\n=== KEY POWER / MEASURE / PROTECTION COMPONENTS ===")
for ref in ["J3", "J50", "J51", "F1", "D50", "NT1", "C1", "TP1", "TP2", "TP3", "TP4", "TP5", "TP6", "TP7"]:
    f = parts[ref]
    print(f"{ref:<4} ({f.GetValue():<22}): board=({mm(f.GetPosition().x)-ox:6.2f},{mm(f.GetPosition().y)-oy:6.2f}) rot={f.GetOrientationDegrees():6.1f} side={'B' if f.IsFlipped() else 'F'}")
    for pad in sorted(f.Pads(), key=lambda x: (int(x.GetNumber()) if x.GetNumber().isdigit() else 999, x.GetNumber())):
        print(f"     Pad {pad.GetNumber()}: ({mm(pad.GetPosition().x)-ox:6.2f},{mm(pad.GetPosition().y)-oy:6.2f}) net={pad.GetNetname()}")

# 4. Check TO-220 orientation for Q111, Q112 and D11, D12, D13, D14 (tab facing which way?)
print("\n=== MOSFET & DIODE SAMPLE ORIENTATIONS (Board coords) ===")
for ref in ["Q111", "Q112", "Q121", "Q122", "D11", "D12", "D13", "D14", "U11", "RGA11", "RGB11", "CGSA11", "CGSB11"]:
    f = parts[ref]
    pads_str = ", ".join(f"{pad.GetNumber()}:({mm(pad.GetPosition().x)-ox:.2f},{mm(pad.GetPosition().y)-oy:.2f})[{pad.GetNetname()}]" for pad in sorted(f.Pads(), key=lambda x: x.GetNumber()))
    print(f"{ref:<6} rot={f.GetOrientationDegrees():6.1f}: {pads_str}")

# 5. DFM Metrics across ALL tracks, vias, pads, texts
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]
print("\n=== DFM METRICS ===")
min_tr = min(tracks, key=lambda t: t.GetWidth())
print(f"Min track width: {mm(min_tr.GetWidth()):.3f} mm (net={min_tr.GetNetname()}, layer={b.GetLayerName(min_tr.GetLayer())})")
via_sizes = Counter((round(mm(v.GetWidth(p.F_Cu)),3), round(mm(v.GetDrillValue()),3)) for v in vias)
print(f"Via (diam, drill) counts: {dict(via_sizes)}")
min_via_ann = min((mm(v.GetWidth(p.F_Cu)) - mm(v.GetDrillValue()))/2 for v in vias)
print(f"Min via annular ring: {min_via_ann:.3f} mm")

pth_pads = [pad for pad in b.GetPads() if mm(pad.GetDrillSize().x) > 0]
min_pad_drill = min(pth_pads, key=lambda d: mm(d.GetDrillSize().x))
print(f"Min PTH drill: {mm(min_pad_drill.GetDrillSize().x):.3f} mm ({min_pad_drill.GetParentFootprint().GetReference()}.{min_pad_drill.GetNumber()})")
ann_list = []
for pad in pth_pads:
    if pad.GetAttribute() == p.PAD_ATTRIB_NPTH:
        continue
    sz = min(mm(pad.GetSize().x), mm(pad.GetSize().y))
    dr = max(mm(pad.GetDrillSize().x), mm(pad.GetDrillSize().y))
    ann = (sz - dr) / 2.0
    ann_list.append((ann, pad.GetParentFootprint().GetReference(), pad.GetNumber(), sz, dr))
ann_list.sort()
print("Smallest 10 PTH pad annular rings:")
for a in ann_list[:10]:
    print(f"  ann={a[0]:.3f} mm: {a[1]}.{a[2]} (pad_min={a[3]:.2f}, drill={a[4]:.2f})")

# 6. Tracks by power net: width distribution and lengths
print("\n=== POWER NET TRACKS & ZONES ===")
net_tracks = defaultdict(list)
for t in tracks:
    net_tracks[t.GetNetname()].append((round(mm(t.GetWidth()),3), round(mm(t.GetLength()),2), b.GetLayerName(t.GetLayer())))
for net in sorted(net_tracks):
    if any(k in net for k in ["PV_", "/N", "SRC_COMMON", "3V3", "I2C", "GND_LOGIC"]):
        widths = sorted(set(x[0] for x in net_tracks[net]))
        tot_len = sum(x[1] for x in net_tracks[net])
        if net.startswith(("PV_", "/N", "3V3", "GND_LOGIC", "/I2C")) or "S11/SRC" in net:
            print(f"  Net {net:<24}: count={len(net_tracks[net]):3d} widths={widths} tot_len={tot_len:.1f} mm")

print("\n=== FILLED COPPER ZONES ===")
for z in b.Zones():
    if not z.GetIsRuleArea():
        bb = z.GetBoundingBox()
        area = z.GetFilledArea() / 1e12 # nm^2 -> mm^2? Wait pcbnew area units: IU^2, IU=1nm -> 1e12 nm^2 = 1 mm^2
        # Check GetFilledArea units by checking bbox area
        bbox_mm2 = (mm(bb.GetWidth()) * mm(bb.GetHeight()))
        print(f"  Zone {z.GetZoneName():<16} net={z.GetNetname():<24} layer={b.GetLayerName(z.GetLayer()):<5} "
              f"min_th={mm(z.GetMinThickness()):.2f} clr={mm(z.GetLocalClearance()):.2f} "
              f"therm_gap={mm(z.GetThermalReliefGap()):.2f} spoke={mm(z.GetThermalReliefSpokeWidth()):.2f} "
              f"bbox_mm=({mm(bb.GetWidth()):.1f}x{mm(bb.GetHeight()):.1f}) filled_area_raw={z.GetFilledArea():.3e}")

# 7. Silkscreen text check on board
print("\n=== BOARD SILKSCREEN TEXTS ===")
for d in b.GetDrawings():
    if d.GetClass() == "PCB_TEXT" and d.GetLayer() in (p.F_SilkS, p.B_SilkS):
        txt = d.GetText().replace("\n", "\\n")
        if txt not in ("+", "-"):
            print(f"  [{b.GetLayerName(d.GetLayer())}] at ({mm(d.GetPosition().x)-ox:6.2f},{mm(d.GetPosition().y)-oy:6.2f}) h={mm(d.GetTextHeight()):.2f} th={mm(d.GetTextThickness()):.2f}: {txt!r}")
