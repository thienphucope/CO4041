"""Check the saved, filled PA1 review board with KiCad 10 Python."""

from collections import Counter
import csv
from itertools import combinations
from math import dist, hypot
from pathlib import Path
import pcbnew as p

HERE = Path(__file__).resolve().parent
PCB = HERE.parents[2] / "kicad-pa1" / "PV_Reconfig_3x3.kicad_pcb"
b = p.LoadBoard(str(PCB))
F, B = p.F_Cu, p.B_Cu
parts = {f.GetReference(): f for f in b.GetFootprints()}
zones = {z.GetZoneName(): z for z in b.Zones()}
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
vias = [t for t in b.GetTracks() if t.GetClass() == "PCB_VIA"]
report = []


def check(ok, label):
    if not ok:
        raise ValueError(label)


def pad(ref, i):
    return parts[ref].FindPadByNumber(str(i))


def pos(item):
    return p.ToMM(item.GetPosition())


def gap(a, c):
    return max(0, a[0] - c[1], c[0] - a[1])


def body(ref):
    # F.Fab body rectangle, excluding the smaller tab stripe.
    boxes = []
    for g in parts[ref].GraphicalItems():
        if g.GetLayer() == p.F_Fab and g.GetClass() == "PCB_SHAPE" and g.GetShape() == p.SHAPE_T_RECT:
            boxes.append([sorted(axis) for axis in zip(p.ToMM(g.GetStart()), p.ToMM(g.GetEnd()))])
    return max(boxes, key=lambda r: r[1][1] - r[1][0])


def separation(a, c):
    return hypot(*(gap(u, v) for u, v in zip(body(a), body(c))))


def copper(t, layer, point):
    return t.GetLayer() == layer and t.HitTest(point)


edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
check(len(edges) == 8 and sum(d.GetShape() == p.SHAPE_T_ARC for d in edges) == 4, "outline")
ends = Counter(p.ToMM(pt) for d in edges for pt in (d.GetStart(), d.GetEnd()))
xs, ys = zip(*ends)
ox, oy = min(xs), min(ys)
check(max(xs) - ox == 120 and max(ys) - oy == 120 and set(ends.values()) == {2}, "dimensions")
for i, (x, y) in enumerate([(5, 4), (115, 4), (5, 115), (115, 115)], 1):
    check(pos(parts["H" + str(i)]) == (ox + x, oy + y), "M3")
check({ref for ref, f in parts.items() if f.IsFlipped()} == {"TP4", "TP5", "TP6", "TP7"}, "back probes")
check(b.GetCopperLayerCount() == 2 and PCB.read_text(encoding="utf8").count("(thickness 0.07)") == 2, "stack")
check(
    "PA1 (120x120 mm)" in PCB.read_text(encoding="utf8") and "R015" not in PCB.read_text(encoding="utf8"),
    "metadata",
)
check(
    len(parts) == 78
    and len(list(b.GetFootprints())) == 78
    and sum(bool(d.GetNumber()) for d in b.GetPads()) == 201,
    "population",
)
report.append(
    f"120 x 120 mm, 2 x 70 um. 78 footprints, 201 electrical pads, {len(tracks)} tracks, {len(vias)} vias."
)

ink = [
    (d.GetText(), pos(d)) for d in b.GetDrawings() if d.GetClass() == "PCB_TEXT" and d.GetLayer() == p.F_SilkS
]
for row in "123":
    for col in "123":
        j = "J" + row + col
        for i, mark in [(1, "-"), (2, "+")]:
            x, y = pos(pad(j, i))
            check(
                any(txt == mark and abs(px - x) < 5.5 and abs(py - y) < 1.3 for txt, (px, py) in ink),
                (j, i, mark),
            )
        for index in (1, 2):
            check(pad(j, index).GetNetname() == pad("D" + row + col, 3 - index).GetNetname(), j)
        check(parts[j].GetOrientationDegrees() == (-90 if j in ("J22", "J12", "J21", "J11", "J31") else 90), j)
links = set()
for side, keys in [(1, ("22", "12", "21", "11", "31")), (-1, ("13", "23", "33", "32"))]:
    for index, key in enumerate(keys):
        y = 28 + 16 * index
        x = 5.3 if side == 1 else 114.7
        check(dist(pos(parts["J" + key]), (ox + x, oy + y)) < 0.001, ("terminal row", key))
        cy = sum(pos(pad("D" + key, i))[1] for i in (1, 2)) / 2
        check(abs(cy - oy - y) < 0.001, ("diode row", key, cy))
        for pin in (1, 2):
            j_y = pos(pad("J" + key, pin))[1]
            d_y = pos(pad("D" + key, 3 - pin))[1]
            check(abs(j_y - d_y) < 0.001, ("terminal to diode alignment", key, pin))
            jpad, dpad = pad("J" + key, pin), pad("D" + key, 3 - pin)
            matches = [
                t for t in tracks if t.GetLayer() == F and t.GetNetname() == jpad.GetNetname()
                and all(min(dist(pos(a), p.ToMM(pt)) for pt in (t.GetStart(), t.GetEnd())) < 0.001
                        for a in (jpad, dpad))
            ]
            check(len(matches) == 1 and matches[0].GetWidth() == p.FromMM(4)
                  and abs(p.ToMM(matches[0].GetLength()) - 11.2) < 0.001, ("PV link", key, pin))
            links.add(matches[0].m_Uuid.AsString())
        pitch = abs(pos(pad("J" + key, 1))[1] - pos(pad("J" + key, 2))[1])
        check(abs(pitch - 5.08) < 0.001, ("PV pitch", key))
check(len(links) == 18, "PV links")
main_links = Counter(t.GetNetname() for t in tracks
                     if t.m_Uuid.AsString() in links and t.GetNetname().startswith("PV_"))
check(main_links == {"PV_POS_RAW": 3, "PV_NEG": 3}, "PWR_MAIN links")
report.append("18 F.Cu terminal-diode links, 4.00 x 11.20 mm, nominal gap 1.08 mm. "
              "Six below 6 mm on PWR_MAIN (3 PV_POS_RAW, 3 PV_NEG).")
report.append("PV row centres: 28, 44, 60, 76 mm on both sides, 92 mm on left. Pitch 16 mm.")
check([f.GetReference() for f in parts.values() if f.IsNetTie()] == ["NT1"], "net tie")
tie = dist(pos(parts["NT1"]), pos(pad("J3", 2)))
check(tie <= 5 and pad("J3", 6).GetNetname() == "PV_PROT_POS", "J3")
check(abs(dist(pos(parts["J1"]), pos(parts["J2"])) - 22.86) < 0.001, "socket span")
ant = zones["ESP32_ANT"]
check(
    ant.GetIsRuleArea()
    and set(ant.GetLayerSet().Seq()) == {F, B}
    and ant.GetDoNotAllowTracks()
    and ant.GetDoNotAllowPads()
    and ant.GetDoNotAllowVias()
    and ant.GetDoNotAllowZoneFills(),
    "RF keepout",
)
report.append(
    f"9 KF301 polarity pairs. Only NT1 ties nets, {tie:.2f} mm centre to J3.2. J1-J2 22.86 mm. RF keepout F+B."
)

for z in zones.values():
    if not z.GetIsRuleArea():
        check(z.IsFilled() and z.GetFilledArea() > 0, z.GetZoneName())
for t in tracks:
    if "/GATE_" in t.GetNetname():
        check(t.GetLayer() == F and t.GetWidth() >= p.FromMM(0.5), "gate")
for v in vias:
    net = v.GetNetname()
    check("/GATE_" not in net, net)
    for layer in (F, B):
        check(
            any(t.GetNetname() == net and copper(t, layer, v.GetPosition()) for t in tracks)
            or any(
                z.GetNetname() == net
                and z.GetLayer() == layer
                and z.HitTestFilledArea(layer, v.GetPosition())
                for z in zones.values()
            ),
            (net, pos(v), layer),
        )
for row in "12":
    for col in "12":
        k = row + col
        name = "/SW_S" + k + "/SRC_COMMON"
        z = zones["SRC_S" + k]
        check(z.GetNetname() == name and z.GetLayer() == B, k)
        left, right = [pad("Q" + k + q, 3) for q in "12"]
        lx, y = pos(left)
        rx, _ = pos(right)
        center = (lx + rx) / 2
        bridges = [
            t
            for t in tracks
            if t.GetNetname() == name and t.GetLayer() == B and t.GetWidth() >= p.FromMM(3.2)
        ]
        check(len(bridges) == 1 and all(bridges[0].HitTest(d.GetPosition()) for d in [left, right]), k)
        check(sum(v.GetNetname() == name for v in vias) == 1, k)
        for dx in range(-9, 10):
            for dy in (*range(3, 10), 9.25):
                check(z.HitTestFilledArea(B, p.VECTOR2I_MM(center + dx, y + dy)), (k, dx, dy))
        u = parts["U" + k]
        area = zones["VOM_U" + k]
        check(u.GetOrientationDegrees() == 90 and area.GetIsRuleArea()
              and set(area.GetLayerSet().Seq()) == {F, B}
              and area.GetDoNotAllowTracks() and area.GetDoNotAllowVias()
              and area.GetDoNotAllowPads() and area.GetDoNotAllowZoneFills(), ("keepout", k))
        x0, y0 = pos(u)
        outline = area.Outline()
        check(outline.OutlineCount() == 1 and outline.HoleCount(0) == 0 and outline.Outline(0).PointCount() == 4, k)
        corners = {tuple(p.ToMM(outline.Outline(0).CPoint(i))) for i in range(4)}
        check(corners == {(x0 + dx, y0 + dy) for dx in (-2.5, 2.5) for dy in (-2.45, 2.45)}, ("VOM span", k))
        # Test the saved polygons themselves. DRC checks pads, tracks and vias.
        for pour in zones.values():
            if pour.GetIsRuleArea():
                continue
            overlap = p.SHAPE_POLY_SET()
            overlap.BooleanIntersection(outline, pour.GetFilledPolysList(pour.GetLayer()))
            check(overlap.OutlineCount() == 0, (k, pour.GetZoneName()))
        sv = next(v for v in vias if v.GetNetname() == name)
        check(dist(pos(sv), (x0+2.45, y0-3.2)) < 0.001, ("source via", k))
report.append(
    "4 source bridges 3.2 mm on B.Cu. All 608 samples in source fills. All gates F.Cu without vias."
)
report.append("4 VOM rule areas 5.00 x 4.90 mm on F+B, centred on U11..U22. No filled polygon inside.")

power = [v for v in vias if v.GetNetname().startswith(("/N", "PV_"))]
expected = Counter({"/N" + r + c: 6 for r in "12" for c in "123"})
expected["PV_NEG"] = 1
check(Counter(v.GetNetname() for v in power) == expected, "power transitions")
check(all(v.GetWidth(F) == p.FromMM(1) and v.GetDrillValue() == p.FromMM(0.5) for v in power), "via sizes")
taps = []
for t in tracks:
    net = t.GetNetname().strip("/")
    width = p.ToMM(t.GetWidth())
    if net.startswith("PV_") and width < 6 and t.m_Uuid.AsString() not in links:
        taps.append((net, width, round(p.ToMM(t.GetLength()), 2)))
    if net.startswith("N"):
        check(width >= 2.5, net)
check(
    sorted(taps) == [("PV_NEG", 0.6, 1.45)] + [("PV_PROT_POS", 0.3, n) for n in (2.1, 3.7, 6, 7.07, 8.49)],
    taps,
)
report.append(
    "6 x 6 branch vias and 1 PV_NEG sense via, 1.0/0.5 mm. All via centres touch copper on both layers."
)
report.append(f"Other PWR_MAIN below 6 mm (net, width, length in mm): {sorted(taps)}")
# Check actual branches, including every endpoint, not just sorted lengths.
for net, chain in [
    ("PV_NEG", [pos(next(v for v in power if v.GetNetname() == "PV_NEG")), (112.54, 58.35)]),
    ("PV_PROT_POS", [pos(pad("F1", 2)), (107, 55.5), (113, 55.5), (119, 61.5),
                     (122.7, 61.5), pos(pad("J3", 6))]),
]:
    branch = [t for t in tracks if t.GetNetname() == net and t.GetWidth() < p.FromMM(6)
              and t.m_Uuid.AsString() not in links]
    check(len(branch) == len(chain)-1, net)
    for a, c in zip(chain, chain[1:]):
        check(any(t.GetLayer() == F and all(min(dist(pt, p.ToMM(end)) for end in
                  (t.GetStart(), t.GetEnd())) < 0.001 for pt in (a, c)) for t in branch), (net, a, c))
check(pad("NT1", 1).HitTest(p.VECTOR2I_MM(112.54, 58.35)), "NT1 entry")
report.append("Verified six narrow F.Cu segments: PV_NEG via to NT1.1 and F1.2 to J3.6.")
# Nominal body gaps for PA1 with straight diode rows. Allow 1 um for coordinate rounding.
for prefix, min_gap in [("Q", 5.00), ("D", 5.60)]:
    refs = sorted(
        r for r in parts if r.startswith(prefix) and parts[r].GetValue() in ["STP55NF06L", "STPS10L60D"]
    )
    check(len(refs) == (8 if prefix == "Q" else 9), prefix)
    d, a, c = min((separation(a, c), a, c) for a, c in combinations(refs, 2))
    check(d >= min_gap - 0.001, (a, c, d))
    report.append(f"{prefix} minimum same-family F.Fab gap {d:.2f} mm ({a}, {c}).")
d, a, c = min((separation(a, c), a, c) for a in parts if a.startswith("Q") for c in refs)
check(d >= 10.00 - 0.001, (a, c, d))
report.append(f"Minimum Q to D body gap {d:.2f} mm ({a}, {c}).")
report.append("M3 holes: 5 mm from sides, 4 mm from top or 5 mm from bottom. TP4 to TP7 on back. USB to left.")
check(all(pos(pad(j, 1))[0] > pos(pad(j, 22))[0] for j in ["J1", "J2"]), "socket orientation")
# Reference DevKitC-1 drawing in docs/pcb/esp32-s3-n16r8.md. Cable housing is not modelled.
usb_edge = pos(pad("J1", 22))[0] - 8.0
gap_d31 = usb_edge - body("D31")[0][1]
check(gap_d31 > 0, "D31 versus nominal USB edge")
report.append(f"D31 F.Fab to nominal DevKit USB board edge: {gap_d31:.2f} mm horizontally. Verify plug fit.")
report.append("Nominal geometry only. No thermal, transient, fault, external ground or mechanical approval.")
with (HERE / "assembly-map.csv").open("w", newline="", encoding="utf8") as stream:
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(["Ref", "Value", "Footprint", "X_mm_from_left", "Y_mm_from_top", "Rotation_deg", "Side"])
    for ref, f in sorted(parts.items()):
        x, y = pos(f)
        out.writerow(
            [
                ref,
                f.GetValue(),
                f.GetFPIDAsString(),
                round(x - ox, 3),
                round(y - oy, 3),
                f.GetOrientationDegrees(),
                "B" if f.IsFlipped() else "F",
            ]
        )
print(*report, sep="\n")
(HERE / "audit.txt").write_text("\n".join(report) + "\n", encoding="utf8", newline="\n")
