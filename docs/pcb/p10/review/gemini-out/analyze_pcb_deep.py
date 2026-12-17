"""Deep inspection of footprints, clearances, power bottlenecks, silkscreen, and mechanical layout."""
import math
from collections import defaultdict
from pathlib import Path
import pcbnew as p

b = p.LoadBoard("kicad/PV_Reconfig_4x4.kicad_pcb")
mm = p.ToMM

edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
ox = min(mm(q.x) for d in edges for q in (d.GetStart(), d.GetEnd()))
oy = min(mm(q.y) for d in edges for q in (d.GetStart(), d.GetEnd()))
parts = {f.GetReference(): f for f in b.GetFootprints()}

print("=== 1. DETAILED FOOTPRINT GRAPHICS & PADS (UNROTATED LOCAL FROM PCB FILE) ===")
# Parse raw s-expr of footprints for one instance of each key ref
raw = Path("kicad/PV_Reconfig_4x4.kicad_pcb").read_text(encoding="utf-8")
def extract_fp_block(ref):
    # Find (property "Reference" "<ref>"
    idx = raw.find(f'(property "Reference" "{ref}"')
    if idx == -1:
        return ""
    start = raw.rfind("\t(footprint ", 0, idx)
    depth = 0
    for i in range(start, len(raw)):
        if raw[i] == '(':
            depth += 1
        elif raw[i] == ')':
            depth -= 1
            if depth == 0:
                return raw[start:i+1]
    return ""

for ref in ["D11", "D13", "Q111", "U11", "J11", "J13", "J50", "J51", "F1", "D50", "NT1", "J3"]:
    blk = extract_fp_block(ref)
    print(f"\n--- RAW FOOTPRINT FOR {ref} ---")
    for line in blk.splitlines():
        if any(k in line for k in ["(footprint ", "(at ", "(pad ", "(fp_line", "(fp_rect", "(fp_circle", "(fp_poly", "(fp_text", "(start ", "(end ", "(size ", "(drill ", "(layers ", "(model ", "(offset ", "(rotate ", "(net ", "(net_tie"]):
            print("  " + line.strip())

print("\n=== 2. ALL TRACKS ON PV_OUT_POS, PV_PROT_POS, PV_POS_RAW, PV_NEG ===")
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]
for net in ["PV_POS_RAW", "PV_PROT_POS", "/PV_OUT_POS", "PV_NEG"]:
    ts = [t for t in tracks if t.GetNetname() == net]
    vs = [v for v in vias if v.GetNetname() == net]
    print(f"\nNet {net}: {len(ts)} tracks, {len(vs)} vias")
    for t in ts:
        s, e = t.GetStart(), t.GetEnd()
        print(f"  [{b.GetLayerName(t.GetLayer())}] w={mm(t.GetWidth()):.2f} len={mm(t.GetLength()):.2f} ({mm(s.x)-ox:.2f},{mm(s.y)-oy:.2f})->({mm(e.x)-ox:.2f},{mm(e.y)-oy:.2f})")
    for v in vs:
        pos = v.GetPosition()
        print(f"  VIA ({mm(v.GetWidth(p.F_Cu)):.2f}/{mm(v.GetDrillValue()):.2f}) at ({mm(pos.x)-ox:.2f},{mm(pos.y)-oy:.2f})")

print("\n=== 3. COMPONENTS NEAR ESP32-S3 (Y > 105) ===")
for ref, f in sorted(parts.items()):
    fx, fy = mm(f.GetPosition().x) - ox, mm(f.GetPosition().y) - oy
    if fy > 105:
        bb = f.GetBoundingBox(False, False)
        print(f"  {ref:<6} ({f.GetValue():<22}) side={'B' if f.IsFlipped() else 'F'} rot={f.GetOrientationDegrees():6.1f} pos=({fx:6.2f},{fy:6.2f}) "
              f"bbox=X[{mm(bb.GetLeft())-ox:6.2f}..{mm(bb.GetRight())-ox:6.2f}] Y[{mm(bb.GetTop())-oy:6.2f}..{mm(bb.GetBottom())-oy:6.2f}]")

print("\n=== 4. ALL 16 KF301 AND 16 DIODE POSITIONS & ORIENTATIONS ===")
for r in "1234":
    for c in "1234":
        j = parts[f"J{r}{c}"]
        d = parts[f"D{r}{c}"]
        jp1, jp2 = j.FindPadByNumber("1").GetPosition(), j.FindPadByNumber("2").GetPosition()
        dp1, dp2 = d.FindPadByNumber("1").GetPosition(), d.FindPadByNumber("2").GetPosition()
        print(f"  J{r}{c} rot={j.GetOrientationDegrees():5.0f} pos=({mm(j.GetPosition().x)-ox:6.2f},{mm(j.GetPosition().y)-oy:6.2f}) p1(-)=({mm(jp1.x)-ox:5.1f},{mm(jp1.y)-oy:5.1f}) p2(+)=({mm(jp2.x)-ox:5.1f},{mm(jp2.y)-oy:5.1f}) | "
              f"D{r}{c} rot={d.GetOrientationDegrees():5.0f} p1(K)=({mm(dp1.x)-ox:5.1f},{mm(dp1.y)-oy:5.1f}) p2(A)=({mm(dp2.x)-ox:5.1f},{mm(dp2.y)-oy:5.1f})")

print("\n=== 5. SILKSCREEN TEXT VS FOOTPRINT PADS & LOCATIONS ===")
for d in b.GetDrawings():
    if d.GetClass() == "PCB_TEXT" and d.GetLayer() in (p.F_SilkS, p.B_SilkS):
        txt = d.GetText().replace("\n", "\\n")
        if txt in ("+", "-"):
            continue
        bb = d.GetBoundingBox()
        # Check if near any component or misplaced
        if any(w in txt for w in ["J51", "J50", "J3", "VIN", "OUT", "HOLD", "USB", "ANTENNA", "22.86", "PV!"]):
            print(f"  {txt:<30} at ({mm(d.GetPosition().x)-ox:6.2f},{mm(d.GetPosition().y)-oy:6.2f}) bbox=X[{mm(bb.GetLeft())-ox:.1f}..{mm(bb.GetRight())-ox:.1f}] Y[{mm(bb.GetTop())-oy:.1f}..{mm(bb.GetBottom())-oy:.1f}]")

print("\n=== 6. CHECK IGNORED DRC ITEMS: FOOTPRINTS WITHOUT COURTYARD / TRACKS OFF-CENTER ON VIA / PAD THERMAL SPOKES ===")
no_crtyd = []
for ref, f in sorted(parts.items()):
    has_c = any(g.GetLayer() in (p.F_CrtYd, p.B_CrtYd) for g in f.GraphicalItems())
    if not has_c:
        no_crtyd.append(ref)
print(f"Footprints missing courtyard: {no_crtyd}")

# Check via count per net and any track not centered on via
off_center_vias = []
for v in vias:
    vp = v.GetPosition()
    vnet = v.GetNetname()
    for layer in (p.F_Cu, p.B_Cu):
        hit_ts = [t for t in tracks if t.GetLayer() == layer and t.GetNetname() == vnet and t.HitTest(vp)]
        if hit_ts:
            centered = any(t.GetStart() == vp or t.GetEnd() == vp for t in hit_ts)
            if not centered:
                off_center_vias.append((vnet, round(mm(vp.x)-ox,2), round(mm(vp.y)-oy,2), b.GetLayerName(layer)))
print(f"Vias touching track mid-segment (not endpoint): {len(off_center_vias)} -> {off_center_vias[:10]}")

# Check clearance of J3.5 to J3.6 and VOM pads to adjacent pads
j3p5 = parts["J3"].FindPadByNumber("5")
j3p6 = parts["J3"].FindPadByNumber("6")
d_j3 = math.hypot(mm(j3p6.GetPosition().x - j3p5.GetPosition().x), mm(j3p6.GetPosition().y - j3p5.GetPosition().y))
gap_j3 = d_j3 - (mm(j3p5.GetSize().x) + mm(j3p6.GetSize().x))/2
print(f"J3.5 to J3.6 center={d_j3:.3f} mm, copper gap={gap_j3:.3f} mm")

u11 = parts["U11"]
for a, c in [("1","2"), ("3","4"), ("1","4"), ("2","3")]:
    pa, pc = u11.FindPadByNumber(a), u11.FindPadByNumber(c)
    dx = abs(mm(pa.GetPosition().x - pc.GetPosition().x))
    dy = abs(mm(pa.GetPosition().y - pc.GetPosition().y))
    print(f"U11 Pad {a}-{c}: dx={dx:.3f}, dy={dy:.3f}, padA_size=({mm(pa.GetSize().x):.2f}x{mm(pa.GetSize().y):.2f}), padA_rot={pa.GetOrientationDegrees()}")
