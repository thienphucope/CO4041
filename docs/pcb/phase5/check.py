"""Verify Phase 5 against the design tables. Run with KiCad 10's Python."""
import argparse
from collections import Counter, defaultdict
import csv
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

import pcbnew

HERE = Path(__file__).resolve().parent
TABLES = HERE.parent / "phase3"
sys.path.insert(0, str(HERE.parent / "phase4"))
from pv_rules import NAME, ROOT, mapping

SINGLE = set("PS_ISO U_ISO U_LDO U_MEAS C_INA C_LDO_IN C_LDO_OUT C_PS_IN C_PS_OUT "
             "D_TVS J_OUT R_SHUNT R_LOAD".split())


def check(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def logical(ref, pin):
    """Convert annotated KiCad references and ST cathode/anode to Phase 3."""
    if ref.endswith("1") and ref[:-1] in SINGLE:
        ref = ref[:-1]
    match = re.fullmatch(r"(QM|RG|CGS)([AB])([123]{2})", ref)
    if match:
        prefix, side, channel = match.groups()
        ref = ("Q" if prefix == "QM" else prefix) + channel + side
    if re.fullmatch(r"D[1-4]{2}", ref):
        pin = {"1": "K", "2": "A"}[pin]
    return ref + "." + pin


def compare(actual, expected, what):
    for key in sorted(set(actual) | set(expected)):
        if key not in actual or key not in expected or actual[key] != expected[key]:
            raise ValueError(f"{what} {key}: got {actual.get(key)}, expected {expected.get(key)}")


def netlist(xml):
    headers = rows(TABLES / "pinout.csv")
    targets = {p: row["net"] for row in rows(TABLES / "netlist.csv") for p in row["pins"].split()}
    classes = mapping()
    nc = {"U_MEAS.3"}
    for row in headers:
        terminal = row["header"] + "." + row["pin"]
        if row["net"] == "NC":
            nc.add(terminal)
        else:
            check(targets[terminal] == row["net"], terminal)
    probes = "5V_USB 3V3_USB GND_USB V_RAW 3V3_PV PV_MINUS SENSE_P SENSE_N PV_OUT_PLUS".split()
    paths = {n: "/" + n for n in classes}
    for sw in rows(TABLES / "switches.csv"):
        s = sw["switch_id"]
        k = s[1:]
        check(targets[sw["socket"]] == sw["cmd"], s)
        for side, field in [("A", "left"), ("B", "right")]:
            check(targets[f"Q{k}{side}.2"] == sw[field], s + side)
        for prefix in ["BUF", "DRV", "IF", "LED_A", "SINK", "SRC"]:
            n = f"{prefix}_{k}"
            paths[n] = f"/{s}/{n}"
        for n in (f"G_{k}A", f"G_{k}B"):
            paths[n] = f"/{s}/{n}"
            probes.append(n)
        probes.append("SRC_" + k)

    actual, pads, points, unused = {}, {}, {}, set()
    nets = set()
    for net in xml.findall("nets/net"):
        full = net.get("name")
        free = full.startswith("unconnected-")
        name = full.split("/")[-1]
        if free:
            check(len(net) == 1, full)
            group = "Default" if full.startswith("unconnected-(U_MEAS1-") else "USB_CTRL"
        else:
            check(full == paths[name] and name not in nets, full)
            nets.add(name)
            group = classes[name]
        check(net.get("class").split(",")[0] == group, full + " net class")
        for node in net:
            ref, pin = node.get("ref"), node.get("pin")
            p = logical(ref, pin)
            check((ref, pin) not in pads, p + " duplicated")
            pads[ref, pin] = full
            check(("no_connect" in node.get("pintype")) == free, p + " NC")
            if free:
                unused.add(p)
            elif ref.startswith("TP"):
                points[p] = name
            else:
                check(p not in actual, p)
                actual[p] = name
    compare(actual, targets, "net")
    compare(points, {f"TP{i}.1": n for i, n in enumerate(probes, 1)}, "test point")
    check(unused == nc, f"NC mismatch: {unused ^ nc}")
    check((len(nets), len(actual), len(points), len(nc)) == (108, 423, 36, 27), "counts")
    return actual, pads


def board_and_bom(xml, pads):
    board = pcbnew.LoadBoard(str(ROOT / (NAME + ".kicad_pcb")))
    # Phase 6 adds board-only supports and isolated heatsink anchors.
    # Their geometry and drill counts are checked by the Phase 6 audit.
    electrical = [fp for fp in board.GetFootprints() if not fp.IsBoardOnly()]
    footprints = {fp.GetReference(): fp for fp in electrical}
    check(len(footprints) == len(electrical) == 210, "PCB electrical references")
    bom = {r["ID"]: r for r in rows(HERE.parent / "4x4-bom-phase-2.csv")}
    groups = defaultdict(list)
    signals, count = {}, Counter()
    sockets = defaultdict(list)
    functions = {(part.get("part"), p.get("num")): p.get("name", "").replace("~", "")
                 for part in xml.findall("libparts/libpart") for p in part.findall("pins/pin")}
    for c in xml.findall("components/comp"):
        ref = c.get("ref")
        fp = footprints.pop(ref)
        props = {p.get("name"): p.get("value") for p in c.findall("property")}
        key = props["BOM_ID"]
        path = c.find("sheetpath").get("tstamps") + c.findtext("tstamps")
        check(fp.GetPath().AsString() == path, ref + " UUID path")
        check(fp.GetFPIDAsString() == c.findtext("footprint") and fp.GetValue() == c.findtext("value"),
              ref + " footprint/value")
        check(fp.GetFieldText("BOM_ID") == key, ref + " BOM_ID")
        check(fp.IsExcludedFromBOM() == ("exclude_from_bom" in props) == (key == "TP"), ref + " BOM")
        if key != "TP":
            row = bom[key]
            dnp = row["Nhom"] in ("HOLD", "DNP")
            check(fp.IsDNP() == ("dnp" in props) == dnp, ref + " DNP flag")
            mpn = "HOLD" if row["Nhom"] == "HOLD" else row["Ma_dat"]
            check(fp.GetFieldText("MPN") == props["MPN"] == mpn, ref + " MPN")
            groups[key, fp.GetValue(), fp.GetFPIDAsString()].append(ref)
        for pad in fp.Pads():
            n = pad.GetNumber()
            if not n:
                check(ref == "F1" and not pad.GetNetname() and
                      pad.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH, ref + " unnumbered pad")
                continue
            terminal = (ref, n)
            check(pad.GetNetname() == pads[terminal], f"{ref}.{n} PCB net {pad.GetNetname()}")
            signals[terminal] = pad.GetNetname()
            count[terminal] += 1
            fn = functions[c.find("libsource").get("part"), n]
            check(pad.GetPinFunction() == fn, f"{ref}.{n} function {fn}")
            if ref in ("J1", "J3"):
                sockets[terminal].append(pcbnew.ToMM(pad.GetPosition()))
    check(not footprints, str(footprints))
    compare(signals, pads, "PCB")
    compare(count, {t: 2 if t[0] == "J3" else 1 for t in pads}, "pad count")
    x, y = sockets["J1", "1"][0]
    for row in rows(TABLES / "pinout.csv"):
        h, n, label = row["header"], row["pin"], row["label"]
        check(functions["Socket_" + h, n] == ("IO" if label.isdigit() else "") + label, h + "." + n)
        offsets = [0] if h == "J1" else [22.86, 25.4]
        for (px, py), dx in zip(sorted(sockets[h, n]), offsets):
            check(abs(px-x-dx) < .001 and abs(py-y-(int(n)-1)*2.54) < .001, h + "." + n)
    expected = {k: int(r["SL_bo"]) for k, r in bom.items()
                if r["Nhom"] != "ALT" and k not in ("MCU", "HS", "FH")}
    compare({k: sum(len(v) for (g, _, _), v in groups.items() if g == k)
             for k, _, _ in groups}, expected, "BOM quantity")
    print(f"{sum(count.values())} electrical pads, 210 footprints, J1/J3 and both pitches OK")
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["Status", "ID", "Refs", "Qty", "Value", "Footprint", "Manufacturer", "MPN", "Notes"])
    for (key, value, fp), refs in sorted(groups.items()):
        row = bom[key]
        writer.writerow([row["Nhom"], key, " ".join(sorted(refs)), len(refs), value, fp, row["Hang"],
                         row["Ma_dat"] if row["Nhom"] != "HOLD" else "", row["Ghi_chu"]])
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default=shutil.which("kicad-cli") or str(Path(sys.executable).with_name("kicad-cli.exe")))
    parser.add_argument("--write-bom", action="store_true")
    parser.add_argument("--matlab", action="store_true", help="test the normalized KiCad nets against SmAll")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        env = os.environ.copy()
        env.setdefault("KICAD_DOCUMENTS_HOME", tmp)

        def run(kind, *options, output):
            filename = work / output
            subprocess.run([args.cli, kind, *options, "-o", str(filename),
                            str(ROOT / (NAME + ".kicad_" + kind))], check=True, env=env, timeout=180)
            return filename

        erc = json.loads(run("sch", "erc", "--format", "json", output="erc.json").read_text(encoding="utf8"))
        for sheet in erc["sheets"]:
            check(not sheet["violations"], sheet["violations"][:3])
        xml = ET.parse(run("sch", "export", "netlist", "--format", "kicadxml", output="nets.xml"))
        actual, pads = netlist(xml)
        print("108 nets, 423 terminals, 27 NC, 36 test points and net classes OK")
        content = board_and_bom(xml, pads)
        drc = json.loads(run("pcb", "drc", "--schematic-parity", "--format", "json",
                             output="drc.json").read_text(encoding="utf8"))
        for field in ("schematic_parity", "violations"):
            check(not drc[field], drc[field][:3])
        print(f"PCB: {len(drc['unconnected_items'])} unconnected items")
        if args.matlab:
            for table in ["pinout", "states", "switches"]:
                shutil.copy(TABLES / (table + ".csv"), work)
            with (work / "netlist.csv").open("w", newline="", encoding="ascii") as stream:
                writer = csv.writer(stream)
                writer.writerow(["net", "pins"])
                for n in sorted(set(actual.values())):
                    writer.writerow([n, " ".join(sorted(p for p in actual if actual[p] == n))])
            folder = work.as_posix().replace("'", "''")
            subprocess.run(["matlab", "-batch", f"addpath('pvreconfig-sim/grid'); test_pinout_4x4('{folder}')"],
                           check=True, cwd=HERE.parents[2], timeout=240)
        dest = HERE / "bom.csv"
        if args.write_bom:
            dest.write_bytes(content.encode("utf-8-sig"))
        check(dest.read_text(encoding="utf-8-sig") == content, "Review changes before using --write-bom")
        print("PASS Phase 5. BOM is for design review only.")


if __name__ == "__main__":
    main()
