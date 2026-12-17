"""Check GND_LOGIC topology, I2C crossings, tab clearances, schematic topology, and ignored ERC/DRC rules."""
import math
import csv
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import pcbnew as p

b = p.LoadBoard("kicad/PV_Reconfig_4x4.kicad_pcb")
mm = p.ToMM
edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
ox = min(mm(q.x) for d in edges for q in (d.GetStart(), d.GetEnd()))
oy = min(mm(q.y) for d in edges for q in (d.GetStart(), d.GetEnd()))
parts = {f.GetReference(): f for f in b.GetFootprints()}
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]

print("=== 1. GND_LOGIC FULL TOPOLOGY (TRACKS + VIAS + ZONES) ===")
gnd_ts = [t for t in tracks if t.GetNetname() == "GND_LOGIC"]
gnd_vs = [v for v in vias if v.GetNetname() == "GND_LOGIC"]
print(f"GND_LOGIC: {len(gnd_ts)} tracks, {len(gnd_vs)} vias")
for t in gnd_ts:
    s, e = t.GetStart(), t.GetEnd()
    # Print tracks in the upper / vertical corridor (Y < 110) or near NT1/J3
    if min(mm(s.y)-oy, mm(e.y)-oy) < 120:
        print(f"  [{b.GetLayerName(t.GetLayer())}] w={mm(t.GetWidth()):.2f} len={mm(t.GetLength()):.2f} ({mm(s.x)-ox:5.2f},{mm(s.y)-oy:5.2f})->({mm(e.x)-ox:5.2f},{mm(e.y)-oy:5.2f})")

print("\n=== 2. 3V3 FULL TRACKS ===")
for t in [t for t in tracks if t.GetNetname() == "3V3"]:
    s, e = t.GetStart(), t.GetEnd()
    print(f"  [{b.GetLayerName(t.GetLayer())}] w={mm(t.GetWidth()):.2f} len={mm(t.GetLength()):.2f} ({mm(s.x)-ox:5.2f},{mm(s.y)-oy:5.2f})->({mm(e.x)-ox:5.2f},{mm(e.y)-oy:5.2f})")

print("\n=== 3. CROSSINGS OF I2C & 3V3 & GND_LOGIC OVER PV POWER TRACKS ===")
def seg_intersect(a, b, c, d):
    def ccw(p1, p2, p3):
        return (p3[1]-p1[1])*(p2[0]-p1[0]) > (p2[1]-p1[1])*(p3[0]-p1[0])
    return ccw(a,c,d) != ccw(b,c,d) and ccw(a,b,c) != ccw(a,b,d)

sig_nets = ["/I2C_SDA", "/I2C_SCL", "/INA_ALERT", "3V3"]
pwr_tracks = [t for t in tracks if t.GetNetname().startswith(("/N", "PV_")) or "SRC_COMMON" in t.GetNetname()]
for sn in sig_nets:
    sts = [t for t in tracks if t.GetNetname() == sn]
    crossings = []
    for st in sts:
        a = (mm(st.GetStart().x)-ox, mm(st.GetStart().y)-oy)
        b_pt = (mm(st.GetEnd().x)-ox, mm(st.GetEnd().y)-oy)
        for pt in pwr_tracks:
            c = (mm(pt.GetStart().x)-ox, mm(pt.GetStart().y)-oy)
            d = (mm(pt.GetEnd().x)-ox, mm(pt.GetEnd().y)-oy)
            if seg_intersect(a, b_pt, c, d):
                crossings.append((pt.GetNetname(), b.GetLayerName(st.GetLayer()), b.GetLayerName(pt.GetLayer()), round((c[1]+d[1])/2,1)))
    print(f"  {sn:<12} crosses {len(crossings)} PV tracks: {crossings}")

print("\n=== 4. CHECK B.CU GROUND UNDER I2C CORRIDOR (X=61..63, Y=24..120) ===")
gnd_zones_b = [z for z in b.Zones() if not z.GetIsRuleArea() and z.GetNetname() == "GND_LOGIC" and z.GetLayer() == p.B_Cu]
covered = 0
total = 0
for y in range(25, 121):
    total += 1
    pt_v = p.VECTOR2I_MM(ox + 62.0, oy + y)
    if any(z.HitTestFilledArea(p.B_Cu, pt_v) for z in gnd_zones_b):
        covered += 1
print(f"  I2C vertical corridor (X=62, Y=25..120): B.Cu GND plane covers {covered}/{total} mm ({100*covered/total:.1f}%)")

print("\n=== 5. CHECK MINIMUM COPPER-TO-COPPER CLEARANCE ON J3, VOM, AND LOGIC-TO-PV ===")
# Check distance from every pad/track of logic nets to every pad/track of PV nets (sampled via bounding boxes)
# Specifically check VOM1271T pads to nearby copper, and NT1 to nearby copper
for ref in ["U11", "U12", "U13", "U21", "U22", "U23", "U31", "U32", "U33"]:
    u = parts[ref]
    ux, uy = mm(u.GetPosition().x)-ox, mm(u.GetPosition().y)-oy
    # Check nearest track of any /N or PV_ net
    min_d = 999
    min_net = ""
    for t in pwr_tracks:
        # distance from point to segment approx
        x1, y1 = mm(t.GetStart().x)-ox, mm(t.GetStart().y)-oy
        x2, y2 = mm(t.GetEnd().x)-ox, mm(t.GetEnd().y)-oy
        w = mm(t.GetWidth())/2
        # distance to U center
        dx, dy = x2-x1, y2-y1
        L2 = dx*dx + dy*dy
        proj = 0 if L2 == 0 else max(0, min(1, ((ux-x1)*dx + (uy-y1)*dy)/L2))
        px, py = x1 + proj*dx, y1 + proj*dy
        d = math.hypot(ux-px, uy-py) - w
        if d < min_d:
            min_d = d
            min_net = f"{t.GetNetname()}@{b.GetLayerName(t.GetLayer())}"
    print(f"  {ref} center=({ux:.1f},{uy:.1f}): nearest PV/SRC track edge = {min_d:.2f} mm ({min_net})")

print("\n=== 6. CHECK ALL FOOTPRINT ATTRIBUTE TYPES (SMD vs THT) vs PADS (IGNORED DRC CHECK) ===")
for ref, f in sorted(parts.items()):
    attrs = f.GetAttributes()
    pad_attrs = set(pad.GetAttribute() for pad in f.Pads())
    # FP_SMD=2, FP_THROUGH_HOLE=1 in KiCad
    if (attrs & p.FP_SMD and 0 in pad_attrs) or (attrs & p.FP_THROUGH_HOLE and 1 in pad_attrs) or (attrs == 0 and len(pad_attrs) > 0):
        print(f"  Type mismatch/unspecified: {ref} ({f.GetFPIDAsString()}) fp_attr={attrs} pad_attrs={pad_attrs}")

print("\n=== 7. INDEPENDENT CHECK OF 4x4 TOPOLOGY, DIODE POLARITY & SWITCH BIT MAPPING ===")
tree = ET.parse("out/netlist.xml")
root = tree.getroot()
pin_net = {}
for net in root.findall("./nets/net"):
    for n in net.findall("node"):
        pin_net[(n.get("ref"), n.get("pin"))] = net.get("name").lstrip("/")

# Verify 4 columns x 4 rows
for col in range(1, 5):
    for row in range(1, 5):
        j = f"J{row}{col}"
        d = f"D{row}{col}"
        expected_pos = "PV_POS_RAW" if row == 1 else f"N{row-1}{col}"
        expected_neg = "PV_NEG" if row == 4 else f"N{row}{col}"
        j_neg, j_pos = pin_net[(j, "1")], pin_net[(j, "2")]
        d_k, d_a = pin_net[(d, "1")], pin_net[(d, "2")]
        ok = (j_pos == expected_pos and j_neg == expected_neg and d_k == expected_pos and d_a == expected_neg)
        if not ok:
            print(f"  TOPO MISMATCH at panel ({row},{col}): J={j_neg}/{j_pos}, D={d_k}/{d_a}, exp={expected_neg}/{expected_pos}")
print("  Panel 4x4 series & bypass diode anti-parallel polarity check complete.")

# Verify 9 switches back-to-back topology and GPIO mapping
with open("docs/pcb/phase3/switches.csv", encoding="utf-8-sig") as f:
    sw_rows = list(csv.DictReader(f))
for row in sw_rows:
    sid = row["switch_id"][1:] # e.g. 11
    q1, q2 = f"Q{sid}1", f"Q{sid}2"
    u = f"U{sid}"
    left = row["left"].replace("_", "")
    right = row["right"].replace("_", "")
    # Check Q1.D=left, Q2.D=right, Q1.S == Q2.S == U.3
    d1, s1, g1 = pin_net[(q1,"2")], pin_net[(q1,"3")], pin_net[(q1,"1")]
    d2, s2, g2 = pin_net[(q2,"2")], pin_net[(q2,"3")], pin_net[(q2,"1")]
    u3, u4 = pin_net[(u,"3")], pin_net[(u,"4")]
    assert d1 == left and d2 == right, (sid, d1, left, d2, right)
    assert s1 == s2 == u3, (sid, s1, s2, u3)
    # Check GPIO on J1
    sock_ref, sock_pin = row["socket"].split(".")
    ctrl_net = pin_net[(sock_ref, sock_pin)]
    assert ctrl_net == f"SW_CTRL_{sid}", (sid, ctrl_net)
print("  All 9 switches verified: back-to-back common-source MOSFETs, drain nodes, and J1 GPIO pins match switches.csv.")

# Verify SP=0, BL=341, HC=170, TCT=511 bit semantics!
# BL (Bridge-Linked) in 4x4: standard BL has alternating bridges!
# Wait: check 341 = 0b101010101 = S11=1, S12=0, S13=1, S21=0, S22=1, S23=0, S31=1, S32=0, S33=1!
# HC (Honey-Comb) = 170 = 0b010101010 = S11=0, S12=1, S13=0, S21=1, S22=0, S23=1, S31=0, S32=1, S33=0!
for val, name in [(0,"SP"), (341,"BL"), (170,"HC"), (511,"TCT")]:
    bstr = f"{val:09b}"
    closed = [sw_rows[i]["switch_id"] for i in range(9) if bstr[i] == "1"]
    print(f"  State {val:3d} ({name:3s}, {bstr}): closed = {closed}")

print("\n=== 8. CHECK N11..N34 TOTAL TRACE LENGTH & VOLTAGE DROP / POWER LOSS AT 5.5A AND 6.875A ===")
# Estimate resistance of PV_POS_RAW, PV_NEG, N22 (longest node)
# Cu 2oz = 70 um, rho @ 50C ~ 1.92e-8 ohm*m -> R_sheet = 1.92e-8 / 70e-6 = 0.274 mOhm/sq
rho_50 = 1.92e-8
t_cu = 70e-6
r_sq = rho_50 / t_cu # Ohm/sq
print(f"  2oz Cu sheet resistance @ 50C: {r_sq*1e3:.3f} mOhm/sq (at 75C: {2.1e-8/t_cu*1e3:.3f} mOhm/sq)")
# Bus PV_POS_RAW worst path (Col 4 J14.2 -> F1.1): 11.2+5.9+37.5+108.8+6.5 = ~170mm of 6mm wide
# Wait: current increases along bus (2.75A from Col4, 5.5A after Col3, 11A on final 6.5mm stub)
# Let's print exact path resistance of 6mm bus per 100mm:
r_6mm_100 = r_sq * (100.0 / 6.0)
print(f"  6.0 mm wide 2oz track per 100 mm: R = {r_6mm_100*1e3:.2f} mOhm (at 11A: Vdrop={r_6mm_100*11*1e3:.1f} mV, P={r_6mm_100*121:.2f} W; at 13.75A: Vdrop={r_6mm_100*13.75*1e3:.1f} mV, P={r_6mm_100*13.75**2:.2f} W)")
r_3mm_100 = r_sq * (100.0 / 3.0)
print(f"  3.0 mm wide 2oz track per 100 mm: R = {r_3mm_100*1e3:.2f} mOhm (at 5.5A: Vdrop={r_3mm_100*5.5*1e3:.1f} mV, P={r_3mm_100*5.5**2:.2f} W)")
