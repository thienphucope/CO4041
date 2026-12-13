"""Exercise KiCad DRC on isolated test boards. No edits to the design board."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from pv_rules import GROUPS, NAME, mapping, write, PRO, DRU


def fixture(oz):
    # KiCad 9-compatible file syntax is readable in KiCad 10.
    body = ['(kicad_pcb (version 20241229) (generator "pcbnew")',
            '(general (thickness 1.6))',
            '(layers (0 "F.Cu" signal) (2 "B.Cu" signal) (25 "Edge.Cuts" user))',
            '(gr_rect (start 0 0) (end 500 400) (stroke (width 0.1) (type solid))'
            ' (fill no) (layer "Edge.Cuts"))']
    nets = mapping()
    ids = {name: i for i, name in enumerate(nets, 1)}
    ids["/Sheet/G_11A"] = 109
    ids["/PV_ARRAY_PLUS"] = 110
    for name, number in ids.items():
        body.append(f'(net {number} "{name}")')

    def track(net, x, y, w, side="F"):
        body.append(f'(segment (start {x} {y}) (end {x+4} {y}) (width {w})'
                    f' (layer "{side}.Cu") (net {ids[net]}))')

    def via(net, x, size, drill):
        body.append(f'(via (at {x} 350) (size {size}) (drill {drill})'
                    f' (layers "F.Cu" "B.Cu") (net {ids[net]}))')

    def area(name, x, y, side="F", margin=2):
        a, b, c, d = x-margin, y-margin, x+4+margin, y+margin
        body.append(f'(zone (net 0) (net_name "") (layer "{side}.Cu") (name "{name}")'
                    ' (hatch edge 0.5) (connect_pads (clearance 0)) (min_thickness 0.2)'
                    ' (keepout (tracks allowed) (vias allowed) (pads allowed)'
                    ' (copperpour allowed) (footprints allowed))'
                    f' (polygon (pts (xy {a} {b}) (xy {c} {b}) (xy {c} {d}) (xy {a} {d}))))')

    # Each pair has one conforming line and one line just below the minimum.
    for i, (net, group) in enumerate(nets.items()):
        x, y = 20 + (i % 18)*26, 22 + (i // 18)*50
        nominal, minimum, _, _ = GROUPS[group]
        scale = 2 if oz == 1 and group.startswith("PWR_") else 1
        side = "B" if group == "PWR_SWITCH" else "F"
        track(net, x, y, nominal*scale, side)
        track(net, x, y+22, minimum*scale-.01, side)
    track("/Sheet/G_11A", 20, 325, .3, "B")
    track("/PV_ARRAY_PLUS", 50, 325, 5)
    track("SRC_11", 80, 325, 8)
    track("SENSE_P", 110, 325, .2, "B")
    track("SENSE_N", 140, 325, .4)
    track("SDA_USB", 170, 325, .25)
    track("SDA_PV", 170, 326, .25)  # 0.75 mm gap
    track("SCL_PV", 200, 325, .25)
    track("SCL_USB", 200, 326.35, .25)  # 1.10 mm gap
    track("PV_MINUS", 230, 325, .25)
    area("PV_TAP_U1", 230, 325)
    track("SRC_12", 260, 325, .3)
    area("SRC_ESCAPE_12", 260, 325)
    track("SRC_13", 290, 325, .3, "B")
    area("SRC_TAP_13", 290, 325, "B")
    via("G_12A", 20, 1, .4)
    via("SENSE_P", 50, 1, .4)
    via("PV_OUT_PLUS", 80, 1, .4)
    via("PV_SHUNT_OUT", 110, 1.1, .5)
    via("BUF_11", 140, 1, .5)  # annulus 0.25
    via("PV_MINUS", .8+1.1/2, 1.1, .5)
    track("PV_ARRAY_PLUS", 320, 325, .2, "B")
    area("PV_TAP_K1", 320, 325, "B")
    track("PV_MINUS", 350, 325, .25)
    track("PV_ARRAY_PLUS", 350, 325.45, .25)
    area("PV_TAP_INA", 350, 325)
    area("INA_FINE", 350, 325)
    track("PV_MINUS", 380, 325, .25)
    track("PV_ARRAY_PLUS", 380, 325.45, .25)
    area("PV_TAP_OTHER", 380, 325)
    for x, w in ((170, 5/oz), (200, 5/oz-.01)):
        track("PV_ARRAY_PLUS", x, 350, w)
        area(f"PV_FEED_{x}", x, 350, margin=5)
    for ref, x in (("PS_ISO1",410), ("PS_OTHER",440)):
        body.append(f'(footprint "Test:SIP" (layer "F.Cu") (at {x} 325)'
                    f' (property "Reference" "{ref}" (at 0 -2) (layer "F.SilkS"))'
                    ' (pad "2" thru_hole circle (at 0 0) (size 1.7 1.7) (drill 1)'
                    f' (layers "*.Cu" "*.Mask") (net {ids["5V_USB"]} "5V_USB"))'
                    ' (pad "3" thru_hole circle (at 2.54 0) (size 1.7 1.7) (drill 1)'
                    f' (layers "*.Cu" "*.Mask") (net {ids["PV_MINUS"]} "PV_MINUS")))')
    return "\n".join(body)+")\n"


def run(cli, oz, path):
    if oz == 2:
        shutil.copy(PRO, path)
        shutil.copy(DRU, path)
    else:
        write(path, oz)
    board = path / (NAME+".kicad_pcb")
    board.write_text(fixture(oz), encoding="utf-8")
    output = path / "drc.json"
    subprocess.run([cli, "pcb", "drc", "--format", "json", "--severity-error",
                    "--all-track-errors", "-o", str(output), str(board)], check=True, timeout=180)
    report = json.loads(output.read_text(encoding="utf-8"))
    errors = report["violations"]
    # Each intentionally invalid segment must hit its own rule. No valid
    # segment may trigger it. Connectivity is outside this geometry fixture.
    expected = [(20+i%18*26, 44+i//18*50, "track_width", "Width "+group)
                for i, group in enumerate(mapping().values())]
    expected.extend([
        (20, 325, "items_not_allowed", "Gate and Kelvin front only"),
        (80, 325, "items_not_allowed", "Source return on back"),
        (110, 325, "items_not_allowed", "Gate and Kelvin front only"),
        (320, 325, "items_not_allowed", "Gate and Kelvin front only"),
        (20, 350, "items_not_allowed", "No gate or Kelvin via"),
        (50, 350, "items_not_allowed", "No gate or Kelvin via"),
        (80, 350, "drill_out_of_range", "Power via"),
        (80, 350, "via_diameter", "Power via"),
        (140, 350, "annular_width", "Plated ring"),
        (1.35, 350, "copper_edge_clearance", "Power edge"),
        (50, 325, "track_width", "Width PWR_BUS"),
        (140, 325, "track_width", "Width KELVIN"),
        (200, 350, "track_width", "Single panel or bypass"),
        (170, 325, "clearance", "USB domain separation"),
        (380, 325, "clearance", "PWR_BUS"),
        (440, 325, "clearance", "USB domain separation"),
    ])
    def matches(e, x, y, kind, rule):
        return (e["type"] == kind and f"'{rule}'" in e["description"] and
                any(item["pos"] == {"x": x, "y": y} for item in e["items"]))

    # PTH pads appear on both sides and may be reported twice.
    remaining = errors
    for case in expected:
        other = [e for e in remaining if not matches(e, *case)]
        if len(other) == len(remaining):
            raise AssertionError(f"No DRC finding at {case}: {remaining[:2]}")
        remaining = other
    if remaining:
        raise AssertionError(f"Unexpected DRC findings: {remaining[:3]}")
    print(f"PASS KiCad {report['kicad_version']} {oz} oz: {len(expected)} expected cases, "
          f"{len(errors)} DRC findings, no unexpected violations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default=shutil.which("kicad-cli"))
    args = parser.parse_args()
    if not args.cli:
        parser.error("Specify --cli PATH_TO_KICAD_CLI")
    for weight in (2, 1):
        with TemporaryDirectory() as tmp:
            run(args.cli, weight, Path(tmp))
