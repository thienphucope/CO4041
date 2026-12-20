"""Screen PA1 placement using P10 library courtyards, without writing KiCad files."""
import csv
import itertools
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = HERE.parents[2] / "kicad" / "libs" / "PV_Reconfig_4x4.pretty"
with (HERE.parent / "p10" / "assembly-map.csv").open(encoding="utf-8-sig") as source:
    parts = {r["Ref"]: r for r in csv.DictReader(source)}


def box(ref, x, y, rotation):
    name = parts[ref]["Footprint"].split(":")[1]
    lines = (LIB / (name + ".kicad_mod")).read_text(encoding="utf-8").splitlines()
    line, = [s for s in lines if '"F.CrtYd"' in s]
    a, b, c, d = map(float, re.findall(r"-?\d+(?:\.\d+)?", line.split("(stroke")[0]))
    if "fp_circle" in line:
        assert a == b == d == 0
        a, b, d = -c, -c, c
    else:
        assert "fp_rect" in line
    assert rotation % 90 == 0
    for _ in range(int(rotation % 360 / 90)):
        a, b, c, d = b, -c, d, -a
    return (x+a, y+b, x+c, y+d)


def trial(width):
    # Heights fixed at 100 mm. Keep the P10 antenna window and four mounting holes.
    shift = width - 140
    boxes = {"ANT": (104.5+shift, 71, 125+shift, 99.5)}
    rows = []

    def place(ref, x, y, angle=None):
        part = parts[ref]
        if angle is None:
            angle = float(part["Rotation_deg"])
        assert ref not in boxes
        boxes[ref] = box(ref, x, y, angle)
        status = "HOLD" if ref in ("F1", "D50") else "REVIEW"
        rows.append([ref, part["Value"], part["Footprint"], round(x, 3),
                     round(y, 3), angle, part["Side"], status])

    for i, (x, y) in enumerate([(5, 5), (width-5, 5), (5, 95), (width-5, 95)], 1):
        place(f"H{i}", x, y)
    for sign, order in [(1, ["12", "11", "21", "31", "32"]), (-1, ["13", "23", "33", "22"])]:
        for i, key in enumerate(order):
            y = 16 + 13*i
            place("J"+key, 5.3 if sign == 1 else width-5.3, y, -90*sign)
            place("D"+key, 16.5 if sign == 1 else width-16.5, y+sign*2.54, 90*sign)
    # Keep the relative positions within the P10 S11 channel.
    for r, c in itertools.product([1, 2], repeat=2):
        x = width/2 + (2*c-3)*16.5
        y = 27 + (r-1)*23.5
        for template in ("Q111", "Q112", "U11", "CGSA11", "CGSB11", "RGA11",
                         "RGB11", "R111", "R112", "D111"):
            part = parts[template]
            place(template.replace("11", f"{r}{c}", 1),
                  x + float(part["X_mm_from_left"])-42,
                  y + float(part["Y_mm_from_top"])-36, float(part["Rotation_deg"]))
    for ref in ("J1", "J2", "TP4", "TP5", "TP6", "TP7"):
        part = parts[ref]
        place(ref, float(part["X_mm_from_left"])+shift, float(part["Y_mm_from_top"])-50)
    for ref, x, y in [("F1", 39, 7.5), ("J51", 67, 8), ("J50", 86, 8),
                      ("D50", 33, 18.5), ("J3", 53, 21), ("NT1", 55.54, 17.1),
                      ("C1", 48, 21), ("TP1", 10.5, 6), ("TP2", 45, 16),
                      ("TP3", 75, 19)]:
        place(ref, x, y)
    assert len(rows) == 78
    hits = []
    for ref, (a, b, c, d) in boxes.items():
        if min(a, b, width-c, 100-d) < 0:
            hits.append((ref, "edge"))
    for left, right in itertools.combinations(boxes, 2):
        a, b, c, d = boxes[left]
        e, f, g, h = boxes[right]
        if max(a, e) < min(c, g) and max(b, f) < min(d, h):
            hits.append((left, right))
    print(width, "x 100 mm:", len(rows), "footprints. Conflicts:", hits)
    return rows, hits


if __name__ == "__main__":
    for w in (100, 120):
        rows, hits = trial(w)
        if not hits:
            with (HERE / f"trial-{w}x100.csv").open("w", newline="", encoding="utf-8") as out:
                writer = csv.writer(out, lineterminator="\n")
                writer.writerow(["Ref", "P10_value", "Footprint", "X_mm_from_left",
                                 "Y_mm_from_top", "Rotation_deg", "Side", "Status"])
                writer.writerows(sorted(rows))
