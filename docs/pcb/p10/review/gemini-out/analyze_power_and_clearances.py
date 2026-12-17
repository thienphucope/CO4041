"""Check power trace bottlenecks, via counts, clearances, thermal reliefs, and ESP32 mechanical envelope."""
import math
from collections import defaultdict
import pcbnew as p

b = p.LoadBoard("kicad/PV_Reconfig_4x4.kicad_pcb")
mm = p.ToMM
edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
ox = min(mm(q.x) for d in edges for q in (d.GetStart(), d.GetEnd()))
oy = min(mm(q.y) for d in edges for q in (d.GetStart(), d.GetEnd()))
parts = {f.GetReference(): f for f in b.GetFootprints()}
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]

print("=== 1. INTERMEDIATE NODES N11..N34 ROUTING & VIA ANALYSIS ===")
for r in "123":
    for c in "1234":
        net = f"/N{r}{c}"
        ts = [t for t in tracks if t.GetNetname() == net]
        vs = [v for v in vias if v.GetNetname() == net]
        f_ts = [t for t in ts if t.GetLayer() == p.F_Cu]
        b_ts = [t for t in ts if t.GetLayer() == p.B_Cu]
        f_w = sorted(set(round(mm(t.GetWidth()),2) for t in f_ts))
        b_w = sorted(set(round(mm(t.GetWidth()),2) for t in b_ts))
        f_len = sum(mm(t.GetLength()) for t in f_ts)
        b_len = sum(mm(t.GetLength()) for t in b_ts)
        # Check via clustering
        vpos = [(round(mm(v.GetPosition().x)-ox,1), round(mm(v.GetPosition().y)-oy,1)) for v in vs]
        print(f"  {net}: vias={len(vs)} {vpos[:3]}.. | F.Cu: {len(f_ts)} segs, w={f_w}, len={f_len:.1f}mm | B.Cu: {len(b_ts)} segs, w={b_w}, len={b_len:.1f}mm")

print("\n=== 2. CHECK ALL SWITCH CHANNEL SRC_COMMON & GATE ROUTING ===")
for r in "123":
    for c in "123":
        k = r + c
        src_net = f"/SW_S{k}/SRC_COMMON"
        ga_net = f"/SW_S{k}/GATE_A"
        gb_net = f"/SW_S{k}/GATE_B"
        gd_net = f"/SW_S{k}/GATE_DRV"
        st = [t for t in tracks if t.GetNetname() == src_net]
        gt = [t for t in tracks if t.GetNetname() in (ga_net, gb_net, gd_net)]
        sv = [v for v in vias if v.GetNetname() == src_net]
        # Check distance from CGSA/CGSB to Q Gate/Source
        cgsa = parts[f"CGSA{k}"]
        qa = parts[f"Q{k}1"]
        d_cgs_g = math.hypot(mm(cgsa.FindPadByNumber("1").GetPosition().x - qa.FindPadByNumber("1").GetPosition().x),
                             mm(cgsa.FindPadByNumber("1").GetPosition().y - qa.FindPadByNumber("1").GetPosition().y))
        d_cgs_s = math.hypot(mm(cgsa.FindPadByNumber("2").GetPosition().x - qa.FindPadByNumber("3").GetPosition().x),
                             mm(cgsa.FindPadByNumber("2").GetPosition().y - qa.FindPadByNumber("3").GetPosition().y))
        if k == "11" or k == "33":
            print(f"  S{k}: SRC tracks={[(b.GetLayerName(t.GetLayer()), round(mm(t.GetWidth()),2), round(mm(t.GetLength()),2)) for t in st]}")
            print(f"       GATE tracks={[(t.GetNetname().split('/')[-1], b.GetLayerName(t.GetLayer()), round(mm(t.GetWidth()),2), round(mm(t.GetLength()),2)) for t in gt]}")
            print(f"       CGSA{k} dist to Q{k}1.G={d_cgs_g:.2f}mm, Q{k}1.S={d_cgs_s:.2f}mm")

print("\n=== 3. CHECK 3V3 AND GND_LOGIC ROUTING & DECOUPLING ===")
c1 = parts["C1"]
j3 = parts["J3"]
j1 = parts["J1"]
d_c1_j3 = math.hypot(mm(c1.GetPosition().x - j3.FindPadByNumber("1").GetPosition().x),
                     mm(c1.GetPosition().y - j3.FindPadByNumber("1").GetPosition().y))
d_c1_j1 = math.hypot(mm(c1.GetPosition().x - j1.FindPadByNumber("1").GetPosition().x),
                     mm(c1.GetPosition().y - j1.FindPadByNumber("1").GetPosition().y))
print(f"  C1 (100nF) distance to J3.1 (INA228 3V3) = {d_c1_j3:.2f} mm, to J1.1 (ESP32 3V3) = {d_c1_j1:.2f} mm")
ts_3v3 = [t for t in tracks if t.GetNetname() == "3V3"]
print(f"  3V3 total track length = {sum(mm(t.GetLength()) for t in ts_3v3):.1f} mm, widths = {sorted(set(round(mm(t.GetWidth()),2) for t in ts_3v3))}")
# Check if J1.1 and J1.2 are both connected
for padn in ["1", "2"]:
    pp = j1.FindPadByNumber(padn).GetPosition()
    hits = [t for t in ts_3v3 if t.HitTest(pp)]
    print(f"  J1.{padn} (3V3) connected tracks: {len(hits)}")

print("\n=== 4. CHECK GND_LOGIC CONNECTION FROM ESP32 TO VOM1271T AND NT1 ===")
# Check which pads of J1/J2 GND are connected to zones or tracks
for ref, pnum in [("J1","22"), ("J2","1"), ("J2","21"), ("J2","22"), ("J3","2"), ("NT1","2")]:
    pp = parts[ref].FindPadByNumber(pnum).GetPosition()
    ts_hit = [t for t in tracks if t.GetNetname() == "GND_LOGIC" and t.HitTest(pp)]
    zs_hit = [z.GetZoneName() for z in b.Zones() if not z.GetIsRuleArea() and z.GetNetname() == "GND_LOGIC" and z.HitTestFilledArea(z.GetLayer(), pp)]
    print(f"  {ref}.{pnum} GND_LOGIC: tracks={len(ts_hit)}, zones={zs_hit}")

print("\n=== 5. CHECK I2C ROUTE LENGTH, CROSSINGS & PROXIMITY TO POWER ===")
for net in ["/I2C_SDA", "/I2C_SCL", "/INA_ALERT"]:
    ts = [t for t in tracks if t.GetNetname() == net]
    vs = [v for v in vias if v.GetNetname() == net]
    layers = Counter = defaultdict(int)
    for t in ts: layers[b.GetLayerName(t.GetLayer())] += 1
    print(f"  {net:<12}: len={sum(mm(t.GetLength()) for t in ts):6.1f} mm, vias={len(vs)}, layers={dict(layers)}")
    for t in ts:
        s, e = t.GetStart(), t.GetEnd()
        print(f"    [{b.GetLayerName(t.GetLayer())}] w={mm(t.GetWidth()):.2f} ({mm(s.x)-ox:5.1f},{mm(s.y)-oy:5.1f})->({mm(e.x)-ox:5.1f},{mm(e.y)-oy:5.1f})")

print("\n=== 6. CHECK MINIMUM CLEARANCE BETWEEN BOARD EDGE AND ALL FOOTPRINT BODIES / COURTYARDS ===")
for ref, f in sorted(parts.items()):
    bb = f.GetBoundingBox(False, False)
    l, r, t_y, bot = mm(bb.GetLeft())-ox, mm(bb.GetRight())-ox, mm(bb.GetTop())-oy, mm(bb.GetBottom())-oy
    min_edge = min(l, 150-r, t_y, 150-bot)
    if min_edge < 2.0:
        print(f"  {ref:<6} ({f.GetValue():<20}): min_edge_dist={min_edge:.2f} mm (X[{l:.2f}..{r:.2f}], Y[{t_y:.2f}..{bot:.2f}])")

print("\n=== 7. CHECK ESP32-S3 PHYSICAL ENVELOPE INTERFERENCE ===")
# ESP32-S3-DevKitC-1 N16R8 physical dimensions:
# Length ~ 62.7 mm (standard DevKitC-1) or 63-69 mm (clones), Pin1..Pin22 span = 21*2.54 = 53.34 mm.
# J1.22 is at X=48.66, J1.1 is at X=102.00.
# USB-C overhang past Pin 22: ~5-7 mm -> X ~ 41.5..43.5 mm (plus USB-C plug ~15-25 mm -> X ~ 15..42 mm!)
# Antenna overhang past Pin 1: ~6-9 mm -> X ~ 108..111 mm.
# Width: if 22.86 mm spacing, board width ~25.4 mm -> Y = 124 - 1.27 .. 146.86 + 1.27 = [122.73 .. 148.13]
# If 25.4 mm spacing (official DevKitC-1), DOES NOT FIT AT ALL!
print("Checking all components in USB-C cable path X=[0..48], Y=[120..150]:")
for ref, f in sorted(parts.items()):
    bb = f.GetBoundingBox(False, False)
    l, r, t_y, bot = mm(bb.GetLeft())-ox, mm(bb.GetRight())-ox, mm(bb.GetTop())-oy, mm(bb.GetBottom())-oy
    if r > 0 and l < 48 and bot > 118 and t_y < 150:
        print(f"  {ref:<6} ({f.GetValue():<20}): X[{l:.1f}..{r:.1f}] Y[{t_y:.1f}..{bot:.1f}]")

print("Checking all components in Antenna zone X=[102..135], Y=[118..150]:")
for ref, f in sorted(parts.items()):
    bb = f.GetBoundingBox(False, False)
    l, r, t_y, bot = mm(bb.GetLeft())-ox, mm(bb.GetRight())-ox, mm(bb.GetTop())-oy, mm(bb.GetBottom())-oy
    if r > 102 and l < 135 and bot > 118 and t_y < 150:
        print(f"  {ref:<6} ({f.GetValue():<20}): X[{l:.1f}..{r:.1f}] Y[{t_y:.1f}..{bot:.1f}]")

print("\n=== 8. CHECK SILKSCREEN OVERLAP WITH PADS OR OTHER SILKSCREEN ===")
# Check where F.Silkscreen text 'J51  /  INA228' is vs F1, J51, J3
for ref in ["F1", "J51", "J50", "D50", "J3", "NT1", "C1"]:
    f = parts[ref]
    bb = f.GetBoundingBox(False, False)
    print(f"  {ref:<4} bbox: X[{mm(bb.GetLeft())-ox:5.1f}..{mm(bb.GetRight())-ox:5.1f}] Y[{mm(bb.GetTop())-oy:5.1f}..{mm(bb.GetBottom())-oy:5.1f}]")
