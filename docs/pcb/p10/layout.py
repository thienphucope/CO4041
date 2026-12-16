"""Build the P10 review layout from KiCad XML. Output must be a new file."""

from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import pcbnew as p

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2] / "kicad"
xml, original, output = map(Path, sys.argv[1:4])
if not original.is_file():
    raise FileNotFoundError(original)
if output.exists():
    raise FileExistsError(output)
tree = ET.parse(xml)
parts = {e.get("ref"): e for e in tree.findall("./components/comp")}
board = p.LoadBoard(str(original))
if list(board.GetFootprints()) or len(list(board.GetTracks())):
    raise ValueError("Use the empty PhucPhan board from 2ac185e")
board.SetCopperLayerCount(2)
mm = p.FromMM
F, B = p.F_Cu, p.B_Cu
settings = board.GetDesignSettings()
settings.m_SolderMaskExpansion = mm(0.05)
settings.m_SolderMaskMinWidth = mm(0.15)
nets, pins, placed = {}, {}, set()
for n in tree.findall("./nets/net"):
    name = n.get("name")
    net = p.NETINFO_ITEM(board, name)
    board.Add(net)
    nets[name.lstrip("/")] = net
    for node in n.findall("node"):
        pins[node.get("ref"), node.get("pin")] = net, node

TRIAL = "--trial" in sys.argv
W, H = (125, 95) if TRIAL else (150, 150)


def xy(x, y):
    return p.VECTOR2I_MM(x + 50, y + 40)


def label(t, x, y, size=1, angle=0, layer=p.F_SilkS):
    item = p.PCB_TEXT(board)
    item.SetLayer(layer)
    item.SetText(t)
    item.SetPosition(xy(x, y))
    item.SetTextSize(p.VECTOR2I_MM(size, size))
    item.SetTextThickness(mm(max(0.15, size * 0.15)))
    item.SetTextAngleDegrees(angle)
    if layer == p.B_SilkS:
        item.SetMirrored(True)
    board.Add(item)


def part(ref, x, y, angle=0, at=None):
    assert ref not in placed
    placed.add(ref)
    comp = parts[ref]
    lib, name = comp.findtext("footprint").split(":")
    f = p.FootprintLoad(str(PROJECT / "libs" / (lib + ".pretty")), name)
    f.SetFPID(p.LIB_ID(lib, name))
    f.SetReference(ref)
    f.SetValue(comp.findtext("value"))
    for key, field in [("datasheet", p.FIELD_T_DATASHEET), ("description", p.FIELD_T_DESCRIPTION)]:
        f.GetField(field).SetText(comp.findtext(key, ""))
    f.SetPath(p.KIID_PATH(comp.find("sheetpath").get("tstamps") + comp.findtext("tstamps")))
    props = {e.get("name"): e.get("value") for e in comp.findall("property")}
    f.SetSheetfile(props["Sheetfile"])
    f.SetSheetname(props["Sheetname"])
    f.SetExcludedFromBOM("exclude_from_bom" in props)
    f.SetOrientationDegrees(angle)
    f.SetPosition(xy(x, y))
    f.Value().SetVisible(False)
    r = f.Reference()
    if at:
        r.SetPosition(xy(*at[:2]))
        r.SetTextAngleDegrees((at[2] if len(at) > 2 else 0) - angle)
    r.SetTextSize(p.VECTOR2I_MM(0.9, 0.9))
    r.SetTextThickness(mm(0.15))
    board.Add(f)
    if not TRIAL and ref in ("TP4", "TP5", "TP6", "TP7"):
        f.Flip(f.GetPosition(), p.FLIP_DIRECTION_LEFT_RIGHT)
    for pad in f.Pads():
        if pad.GetNumber():
            n, node = pins[ref, pad.GetNumber()]
            pad.SetNet(n)
            pad.SetPinFunction(node.get("pinfunction", ""))
            pad.SetPinType(node.get("pintype", ""))


def path(net, layer, width, *pts):
    for a, b in zip(pts, pts[1:]):
        if xy(*a) == xy(*b):
            continue
        t = p.PCB_TRACK(board)
        t.SetLayer(layer)
        t.SetNet(nets[net])
        t.SetWidth(mm(width))
        t.SetStart(xy(*a))
        t.SetEnd(xy(*b))
        board.Add(t)


def via(net, x, y, size=0.8, drill=0.4):
    v = p.PCB_VIA(board)
    v.SetNet(nets[net])
    v.SetPosition(xy(x, y))
    v.SetWidth(mm(size))
    v.SetDrill(mm(drill))
    v.SetLayerPair(F, B)
    board.Add(v)


def rect(name, x1, y1, x2, y2, net=None, layer=B, *, notch_y=None):
    z = p.ZONE(board)
    z.SetZoneName(name)
    if net:
        if name == "GND_CTRL_B":
            z.SetAssignedPriority(1)
        z.SetLayer(layer)
        z.SetNet(nets[net])
        z.SetLocalClearance(mm(0.35))
        z.SetMinThickness(mm(0.25))
        z.SetPadConnection(p.ZONE_CONNECTION_FULL)
        z.SetIslandRemovalMode(p.ISLAND_REMOVAL_MODE_ALWAYS)
    else:
        z.SetIsRuleArea(True)
        z.SetLayerSet(p.LSET.AllCuMask(2))
        z.SetDoNotAllowTracks(True)
        z.SetDoNotAllowVias(True)
        z.SetDoNotAllowZoneFills(True)
        z.SetDoNotAllowPads(True)
        z.SetDoNotAllowFootprints(name == "ESP32_ANT")
    points = [xy(x1, y1)]
    if notch_y is not None:
        for x in XS:
            points.extend([xy(x-7, y1), xy(x-7, notch_y), xy(x+7, notch_y), xy(x+7, y1)])
    points.extend([xy(x2, y1), xy(x2, y2), xy(x1, y2)])
    z.AddPolygon(p.VECTOR_VECTOR2I(points))
    board.Add(z)


for i, (x, y) in enumerate([(5, 5), (W - 5, 5), (5, H - 5), (W - 5, H - 5)], 1):
    part("H" + str(i), x, y, at=(x + (5 if x < 70 else -5), y))
if TRIAL:
    for side, order in enumerate(
        [["22", "12", "21", "11", "41", "31", "42", "32"], ["13", "23", "14", "24", "34", "44", "33", "43"]]
    ):
        sign = 1 if not side else -1
        for i, k in enumerate(order):
            j, d = (5.3, 16) if not side else (119.7, 109)
            y = 47.5 + (i - 3.5) * 10.8
            part("J" + k, j, y, -90 * sign)
            if "--turn" in sys.argv:
                part("D" + k, d - 2.54, y, 0)
            else:
                part("D" + k, d, y + sign * 2.54, 90 * sign)
    for r in range(3):
        for c in range(3):
            k = str(r + 1) + str(c + 1)
            x, y = 36 + 26.5 * c, 25 + 14 * r
            for side, a, m in [("A", "1", -1), ("B", "2", 1)]:
                part("Q" + k + a, x + 7 * m, y, 0 if m < 0 else 180)
                part("CGS" + side + k, x + 8 * m, y + 4.2)
                part("RG" + side + k, x + 6 * m, y + 7)
            part("U" + k, x, y + 10, 90)
            part("R" + k + "1", x - 7, y + 10)
            part("R" + k + "2", x - 7, y + 13)
            part("D" + k + "1", x + 7, y + 13)
    for ref, x, y, a in [
        ("J1", 85, 68, -90),
        ("J2", 85, 90.86, -90),
        ("F1", 41, 8, 0),
        ("J51", 69, 8, 180),
        ("J50", 88, 8, 180),
        ("D50", 37, 17, 0),
        ("J3", 65, 18, 90),
        ("NT1", 61, 18, 0),
        ("C1", 55, 18, 0),
    ]:
        part(ref, x, y, a)
    for i in range(7):
        part("TP" + str(i + 1), 27 + 4 * i, 62)
    assert placed == set(parts)
    assert p.SaveBoard(str(output.resolve()), board, True)
    sys.exit(0)
# Stretch the PhucPhan R3 corners, keep the original top left and edge IDs.
for d in list(board.GetDrawings()):
    if d.GetLayer() != p.Edge_Cuts:
        board.Remove(d)
        continue
    a, b = d.GetStart(), d.GetEnd()
    dx = 25 if min(a.x, b.x) > mm(110) else 0
    dy = 55 if min(a.y, b.y) > mm(85) else 0
    d.Move(p.VECTOR2I_MM(dx, dy))
    if d.GetShape() == p.SHAPE_T_SEGMENT:
        if a.x != b.x:
            (d.SetStart if a.x > b.x else d.SetEnd)(p.VECTOR2I_MM(197, p.ToMM(a.y)))
        else:
            (d.SetStart if a.y > b.y else d.SetEnd)(p.VECTOR2I_MM(p.ToMM(a.x), 187))
for z in list(board.Zones()):
    board.Remove(z)
title = board.GetTitleBlock()
title.SetRevision("P10")
for i, t in enumerate(
    [
        "150 x 150 mm | 2 layers 2 oz | REVIEW ONLY",
        "INA228 R005 / EXT. SHUNT",
        "ESP32 USB / NT1 ground link",
        "F1, D50 HOLD",
    ]
):
    title.SetComment(i, t)
board.SetTitleBlock(title)
for x1, y1, x2, y2, t in [
    (1, 9, 24, 121, "PV 1-2"),
    (126, 9, 149, 121, "PV 3-4"),
    (25, 28, 125, 118, "SWITCH MATRIX"),
    (25, 1, 125, 27, "PROTECTION + INA228"),
    (24, 121, 126, 149, "ESP32-S3 / USB LEFT"),
]:
    d = p.PCB_SHAPE(board)
    d.SetShape(p.SHAPE_T_RECT)
    d.SetLayer(p.Cmts_User)
    d.SetStart(xy(x1, y1))
    d.SetEnd(xy(x2, y2))
    d.SetWidth(mm(0.12))
    board.Add(d)
    label(t, (x1 + x2) / 2, y1 + 1.5, 1, layer=p.Cmts_User)
label("PV 4x4    P10   /   150 x 150 mm   /   100%   /   REVIEW ONLY", 104, -5, 1.15, layer=p.Dwgs_User)
for a, b in [((0, -5), (50, -5)), ((0, -6), (0, -4)), ((50, -6), (50, -4))]:
    line = p.PCB_SHAPE(board)
    line.SetShape(p.SHAPE_T_SEGMENT)
    line.SetStart(xy(*a))
    line.SetEnd(xy(*b))
    line.SetWidth(mm(0.16))
    line.SetLayer(p.Dwgs_User)
    board.Add(line)
label("50 mm", 55, -5, 1, layer=p.Dwgs_User)

RAW, NEG, PROT, OUT = "PV_POS_RAW", "PV_NEG", "PV_PROT_POS", "PV_OUT_POS"
GND = "GND_LOGIC"
ROWS = [36, 66, 96]
XS = [42, 75, 108]


def drain_x(col, sign):
    # Leave the I2C and ALERT corridor clear beside the middle column.
    offset = 7.45 if col == 1 and sign < 0 else 7.7
    return XS[col] + sign * offset


def bank(n, x, y):
    for dx in [-1.1, 0, 1.1]:
        for dy in [-0.7, 0.7]:
            via(n, x + dx, y + dy, 1, 0.5)


# Eight inputs on each edge. Front copper joins each pair to its diode.
for sign, order in [
    (1, ["22", "12", "21", "11", "41", "31", "42", "32"]),
    (-1, ["13", "23", "14", "24", "34", "44", "33", "43"]),
]:
    j, d, bus, ret = [75 - sign * v for v in (69.7, 58.5, 63.8, 53.7)]
    for i, k in enumerate(order):
        y = 16 + i * 14
        part("J" + k, j, y, -90 * sign, (j + sign * 5.4, y, 90))
        part("D" + k, d, y + sign * 2.54, 90 * sign, (d + sign * 3.5, y, 90))
        for pin, pol in [(1, "-"), (2, "+")]:
            yp = y + sign * (pin - 1.5) * 5.08
            n = pins["J" + k, str(pin)][0].GetNetname().lstrip("/")
            label(pol, j + sign * 5.4, y + sign * (pin - 1.5) * 7.5, 1.2)
            path(n, F, 6 if n in [RAW, NEG] else 3, (j, yp), (d, yp))
            if n == RAW:
                path(n, B, 6, (j, yp), (bus, yp))
            if n == NEG:
                path(n, B, 6, (d, yp), (ret, yp))
    path(RAW, B, 6, (bus, 60.54 if sign > 0 else 41.46), (bus, 4))
    path(NEG, B, 6, (ret, 97.46 if sign > 0 else 116.54), (ret, 18))
path(RAW, B, 6, (11.2, 4), (138.8, 4))
path(NEG, B, 6, (21.3, 18), (128.7, 18))

# Series nodes and separate links to the back-layer drain rails.
for n, x, a, b in [
    ("N12", 16.5, 18.54, 27.46),
    ("N11", 16.5, 46.54, 55.46),
    ("N31", 16.5, 74.54, 83.46),
    ("N32", 16.5, 102.54, 111.46),
    ("N13", 133.5, 18.54, 27.46),
    ("N14", 133.5, 46.54, 55.46),
    ("N24", 133.5, 60.54, 69.46),
    ("N34", 133.5, 74.54, 83.46),
    ("N33", 133.5, 102.54, 111.46),
]:
    path(n, F, 3, (x, a), (x, b))
path("N12", F, 3.6, (16.5, 24), (45, 24), (51, 30))
path(
    "N22",
    F,
    3.6,
    (16.5, 13.46),
    (20.46, 13.46),
    (25, 18),
    (52.6, 18),
    (55.6, 21),
    (55.6, 115),
    (51, 119.6),
    (23.56, 119.6),
    (20.5, 116.54),
    (16.5, 116.54),
)
path("N32", F, 3.6, (16.5, 105), (20, 105), (28, 97), (28, 94), (30, 92), (49, 92), (51, 90))
path("N11", F, 3.2, (16.5, 48), (27.1, 48))
path("N11", B, 4, (27.1, 48), (27.1, 30))
path("N31", F, 3.2, (16.5, 80), (27.1, 80))
path("N31", B, 4, (27.1, 80), (27.1, 90))
path(
    "N21",
    F,
    3,
    (16.5, 41.46),
    (27.46, 41.46),
    (31.2, 45.2),
    (31.2, 49.5),
    (27.1, 53.6),
    (27.1, 74.5),
    (31.2, 78.6),
    (31.2, 81.5),
    (24.24, 88.46),
    (16.5, 88.46),
)
path("N13", F, 3.6, (133.5, 24), (98.5, 24), (92.5, 30))
path(
    "N23",
    F,
    3.6,
    (133.5, 32.54),
    (128, 32.54),
    (127.46, 32),
    (96.55, 32),
    (94.35, 34.2),
    (94.35, 45),
    (94.7, 45.35),
    (94.7, 62),
    (94.42, 62.28),
    (94.42, 70.07),
    (94.7, 70.35),
    (94.7, 88.35),
    (98.35, 92),
    (124, 92),
    (129.46, 97.46),
    (133.5, 97.46),
)
path("N33", F, 4, (133.5, 106), (122, 106))
path("N33", B, 4, (122, 106), (115.2, 112.8), (100.95, 112.8), (94.15, 106), (94.15, 90))
for n, y, v in [("N14", 49, 30), ("N24", 65, 60), ("N34", 81, 90)]:
    path(n, F, 4, (133.5, y), (122, y))
    path(n, B, 4, (122, y), (122, v))
for r, y in enumerate(ROWS):
    for c, (u, h) in enumerate(
        [
            [(27.1, 48), (51, 30), (92.5, 30), (122, 49)],
            [(27.1, 60), (55.6, 60), (94.7, 60), (122, 65)],
            [(27.1, 80), (51, 90), (122, 106), (122, 81)],
        ][r]
    ):
        n = "N" + str(r + 1) + str(c + 1)
        bank(n, u, h)
        rail = 94.15 if n == "N33" else u
        for direction in [-1, 1]:
            j = c if direction == 1 else c - 1
            if not 0 <= j < 3:
                continue
            q = drain_x(j, -direction)
            path(n, B, 3.5, (rail, y - 6), (q - direction * 1.5, y - 6), (q, y - 4.5), (q, y - 3))
            path(n, B, 2.5, (q, y - 3), (q, y - 1.7))

# Nine identical switch cells, gate outward, source inward, drain tabs opposed.
for row, y in enumerate(ROWS):
    for col, x in enumerate(XS):
        k = f"{row + 1}{col + 1}"
        local = "SW_S" + k + "/"
        src = local + "SRC_COMMON"
        drv = local + "GATE_DRV"
        ctrl = "SW_CTRL_" + k
        for side, digit, sign in [("A", "1", -1), ("B", "2", 1)]:
            angle = 0 if sign < 0 else 180
            gate = local + "GATE_" + side
            q = drain_x(col, sign)
            g, s = q + sign * 2.54, q - sign * 2.54
            part("Q" + k + digit, q, y, angle, (q, y - 3.6))
            part("CGS" + side + k, x + sign * 7.94, y + 4.6, angle, (x + sign * 13.7, y + 4.6))
            part("RG" + side + k, x + sign * 6, y + 8.8, 180 - angle, (x + sign * 12, y + 8.8))
            cg, cs = x + sign * 9.54, x + sign * 6.34
            path(gate, F, 0.5, (g, y), (g, y + 4.6 - abs(g - cg)), (cg, y + 4.6),
                 (cg, y + 6.86), (x + sign * 7.6, y + 8.8))
            path(src, F, 0.6, (s, y), (s, y + 4.6 - abs(s - cs)), (cs, y + 4.6))
            path(drv, F, 0.5, (x + sign * 4.4, y + 8.8), (x + sign * 2.6, y + 7), (x, y + 7))
        path(src, B, 3.2, (x - 4.25, y), (x + 4.25, y))
        rect("SRC_S" + k, x - 10.5, y + 2, x + 10.5, y + 9.5, src)
        rect("VOM_U" + k, x - 2.5, y + 9.55, x + 2.5, y + 14.45)
        path(src, B, 1, (x, y), (x, y + 4))
        part("U" + k, x, y + 12, 90, (x + 5, y + 12.4))
        path(drv, F, 0.5, (x - 1.27, y + 8.8), (x - 1.27, y + 7))
        path(src, F, 0.5, (x + 1.27, y + 8.8), (x + 2.45, y + 8.8))
        via(src, x + 2.45, y + 8.8)
        part("R" + k + "1", x - 5, y + 15.2, 0, (x - 11.4, y + 15.2))
        part("R" + k + "2", x - 5, y + 19.2, 0, (x - 12.8, y + 19.2))
        part("D" + k + "1", x + 1, y + 19.2, 180, (x + 6.7, y + 19.2))
        label("S" + k, x + 10.5, y + 14, 1.6)
        label("G D S", drain_x(col, -1), y - 5.6, 0.9)
        label("S D G", drain_x(col, 1), y - 5.6, 0.9)
        path(local + "OPTO_ANODE", F, 0.35, (x - 3.4, y + 15.2), (x - 1.27, y + 15.2))
        path(local + "LED_ANODE", F, 0.35, (x - 3.4, y + 19.2), (x - 0.55, y + 19.2))
        gnd_end = (112.5, 117) if k == "33" else (x + 4.5, y + (16.42 if row < 2 else 18.45))
        path(
            GND,
            F,
            0.6,
            (x + 1.27, y + 15.2),
            (x + 1.27, y + 16.8),
            (x + 2.55, y + 18.08),
            (x + 2.55, y + 19.2),
            *([(110.7, 115.2)] if k == "33" else []),
            gnd_end,
        )
        via(GND, *gnd_end)
        lead = [(99.4, 117.2), (99.4, 118.8)] if k == "33" else [(x - 8.6, y + 19.2)]
        path(ctrl, F, 0.35, (x - 6.6, y + 15.2), (x - 6.6, y + 19.2), *lead)
        via(ctrl, *lead[-1])

# Protection and sense bay. Both current terminals point out of the top edge.
part("F1", 43, 10.5, 0, (43, 3.6))
part("J51", 72.19, 10.5, 180, (72.19, 2.2))
part("J50", 92.19, 10.5, 180, (92.19, 2.2))
part("D50", 111.62, 10.5, 0, (111.62, 6))
for x, t in [(68.38, "VIN-"), (76, "VIN+"), (88.38, "OUT+"), (96, "OUT-")]:
    label(t, x, 18.5, 1)
label("HOLD", 43, 17.6)
label("HOLD", 116, 15.8)
path(RAW, B, 6, (30, 4), (30, 10.5))
path(PROT, F, 6, (56, 10.5), (62.5, 4), (99, 4), (104, 9), (104, 10.5))
path(PROT, F, 6, (76, 4), (76, 10.5))
path(OUT, F, 6, (68.38, 10.5), (68.38, 13.5), (72.38, 17.5), (84.38, 17.5), (88.38, 13.5), (88.38, 10.5))
for x in [96, 119.24]:
    path(NEG, B, 6, (x, 18), (x, 10.5))
for k, x, y, n, xp in [(1, 23, 8, RAW, 30), (2, 110, 16, PROT, 104), (3, 123, 11, NEG, 119.24)]:
    part("TP" + str(k), x, y, 0, (x, y + 2.3 if k == 2 else y - 2.2))
    path(n, F, 6, (xp, 10.5), (x + abs(y - 10.5) if x < xp else x - abs(y - 10.5), 10.5), (x, y))

part("J3", 60, 24, 90, (76, 24))
part("NT1", 62.54, 20.1, -90, (59, 20))
via(NEG, 62.54, 17.3, 1, 0.5)
path(NEG, F, 0.6, (62.54, 17.3), (62.54, 18.75))
path(GND, F, 0.6, (62.54, 21.5), (62.54, 24))
path(PROT, F, 0.3, (56, 10.5), (61, 15.5), (63, 15.5), (69, 21.5), (72.7, 21.5), (72.7, 24))
part("C1", 61.5, 28, 0, (56, 28))
part("J1", 102, 124, -90, (105.5, 124))
part("J2", 102, 146.86, -90, (105.5, 146.86))
rect("ESP32_ANT", 104.5, 121, 125, 149.5)
label("J51  /  INA228", 38, 22, 1.15)
label("J50  /  SUOER", 94, 22, 1.15)
label("RAW", 23, 3.4, 0.85)
label("PROT", 105, 16, 0.9)
label("PV-", 123, 6.5, 0.9)
label("1  3V3", 54, 24, 1)
label("6  PV!", 81, 24, 1)
label("2 GND   3 SCL   4 SDA   5 ALT", 78.5, 27.4, 0.85)
label("J3   /   INA228   R005", 41, 25.5, 1)
label("ANTENNA", 115, 134, 1.25)
label("NO COPPER", 115, 137, 1)
label("ESP32-S3   /   22.86 mm", 75, 136, 1.3)
label("USB   /   5V", 36, 135, 1.4)
label("PV 4x4   P10", 136, 129, 1.65)
label("REVIEW ONLY", 136, 133, 1.1)
label("2 LAYERS    2 oz", 136, 136, 1)
for i, x in enumerate([83, 99.46, 74.06, 66.44], 4):
    part("TP" + str(i), x, 130, 0, (x, 132.5))
    label(["GND", "3V3", "SDA", "SCL"][i - 4], x, 127.5, 0.95, layer=p.B_SilkS)
label("P10   /   ESP32-S3", 80, 138, 1.2, layer=p.B_SilkS)
label("COL 1 + 2", 12, 126, 1.2)
label("COL 3 + 4", 138, 123, 1.2)
label("PV     1 = -     2 = +", 24, 130, 1)
label("INDEPENDENT USB", 27, 140, 1)
# Serial bus on the front, with a continuous ground trace next to SCL.
path("3V3", F, 0.5, (60, 24), (60, 27.9), (59.9, 28), (59.9, 30), (59.35, 30.55), (59.35, 113.2))
path(GND, F, 0.55, (62.54, 24), (62.54, 27.44), (63.1, 28), (63.1, 29.5), (60.25, 32.35), (60.25, 115.5))
for i, (net, start, x, dest) in enumerate(
    [("I2C_SCL", 65.08, 61.03, 66.44), ("I2C_SDA", 67.62, 61.76, 74.06), ("INA_ALERT", 70.16, 62.3, 84.22)]
):
    top = 28.95 - i * 1.25
    y = 121.6 - i * 1.35
    path(
        net,
        F,
        0.3,
        (start, 24),
        (start, top),
        (x, top + start - x),
        (x, y - 2.5),
        (x + 2.5, y),
        (dest - 1, y),
        (dest, y + 1),
        (dest, 124),
    )
via("3V3", 59.35, 113.2)
path("3V3", B, 0.5, (59.35, 113.2), (95, 113.2), (98.7, 116.9), (101, 116.9), (102, 117.9), (102, 124), (99.46, 124))
via(GND, 60.25, 115.5)
for i, (net, pin) in enumerate([("3V3", 99.46), ("I2C_SDA", 74.06), ("I2C_SCL", 66.44)]):
    path(net, B, 0.4, (pin, 124), (pin, 130))
for row, y in enumerate(ROWS[:2]):
    for col, x in enumerate(XS):
        n = "SW_CTRL_" + str(row + 1) + str(col + 1)
        u = x - 8.6
        lead = y + 19.2
        lane = y + 15.5 + 1.85 * col
        v = 90.95 - 0.75 * (3 * row + col)
        path(n, B, 0.3, (u, lead), (u, lane), (v, lane))
        via(n, v, lane, 0.7, 0.35)
        index = row * 3 + col
        # Fan the six controls between Q322 and the N33 rail, then return to via pitch.
        narrow = 90.85 - index * 0.58
        delta = abs(narrow - v)
        entry = 88 + index * 0.5
        leave = 103 - index * 0.5
        trunk = [(v, lane), (v, entry), (narrow, entry + delta), (narrow, leave), (v, leave + delta)]
        if index < 4:
            dest = 94.38 - 2.54 * index
            z = 119 + index * 0.9 if index < 3 else 122
            path(n, F, 0.3, *trunk, (v, z), (dest, z + abs(dest - v)), (dest, 124))
        else:
            z = 121 if index == 4 else 119.5
            dest = 63.9 if index == 4 else 61.36
            path(n, F, 0.3, *trunk, (v, z))
            via(n, v, z, 0.7, 0.35)
            path(n, B, 0.3, (v, z), (dest + 1, z), (dest, z + 1), (dest, 124))
    rect("GND_ROW_" + str(row + 1), 31, y + 13, 120, y + 22.5, GND, notch_y=y + 14.5)
    via(GND, 60.25, y + 14)
    via(GND, 60.25, y + 20)
path("SW_CTRL_31", B, 0.3, (33.4, 115.2), (34.4, 116.2), (59.3, 116.2))
via("SW_CTRL_31", 59.3, 116.2)
path("SW_CTRL_31", F, 0.3, (59.3, 116.2), (59.3, 121), (58.82, 121.48), (58.82, 124))
path("SW_CTRL_32", B, 0.3, (66.4, 115.2), (63.4, 118.2), (58.8, 118.2), (56.28, 120.72), (56.28, 124))
path(
    "SW_CTRL_33",
    B,
    0.3,
    (99.4, 118.8),
    (95.8, 115.2),
    (80.9, 115.2),
    (79.9, 116.2),
    (69, 116.2),
    (67, 114.2),
    (64.2, 114.2),
    (61.2, 117.2),
    (55.74, 117.2),
    (53.74, 119.2),
    (53.74, 124),
)
rect("GND_CTRL_B", 29, 109, 121, 149, GND, B, notch_y=110.5)
rect("GND_CTRL_F", 28, 110, 120, 149, GND, F, notch_y=110.5)
for x, y in [(47, 127), (52, 143), (81, 139), (101, 141), (70, 128), (98, 132)]:
    via(GND, x, y)
assert placed == set(parts), set(parts) - placed
if not p.SaveBoard(str(output.resolve()), board, True):
    raise OSError(output)
