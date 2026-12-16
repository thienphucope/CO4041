"""Verify a fresh KiCad XML netlist, then write the P10 board BOM."""

from collections import defaultdict
import csv
from pathlib import Path
import subprocess
import tempfile
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
NAME = "PV_Reconfig_4x4"
PROJECT = HERE.parents[2] / "kicad"
CLI = Path(sys.executable).with_name("kicad-cli.exe")


def phase3(name):
    with (HERE.parent / "phase3" / (name + ".csv")).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def require(ok, label):
    if not ok:
        raise ValueError(label)


with tempfile.TemporaryDirectory() as tmp:
    xml = Path(tmp) / "p10.xml"
    subprocess.run(
        [CLI, "sch", "export", "netlist", "--format", "kicadxml", "-o", xml, PROJECT / (NAME + ".kicad_sch")],
        check=True,
    )
    tree = ET.parse(xml)

parts = {p.get("ref"): p for p in tree.findall("./components/comp")}
nets = {}
for n in tree.findall("./nets/net"):
    for x in n.findall("node"):
        pin = x.get("ref") + "." + x.get("pin")
        require(pin not in nets, pin)
        nets[pin] = n.get("name").lstrip("/")


def check(net, pins):
    for pin in pins.split():
        require(nets.get(pin) == net, (pin, nets.get(pin), net))


def value(ref, expected):
    require(parts[ref].findtext("value") == expected, ref)


require(len(parts) == 142, "unexpected component count")
groups = defaultdict(list)
for ref, part in parts.items():
    footprint = part.findtext("footprint")
    lib, module = footprint.split(":")
    require((PROJECT / "libs" / (lib + ".pretty") / (module + ".kicad_mod")).is_file(), footprint)
    groups[part.findtext("value"), footprint].append(ref)

for col in "1234":
    high = "PV_POS_RAW"
    for row in "1234":
        k = row + col
        low = "PV_NEG" if row == "4" else "N" + k
        check(high, f"J{k}.2 D{k}.1")
        check(low, f"J{k}.1 D{k}.2")
        value("D" + k, "STPS10L60D")
        require(parts["D" + k].findtext("footprint") == NAME + ":TO220AC_STPS10L60D", k)
        high = low

check("PV_POS_RAW", "F1.1 TP1.1")
check("PV_PROT_POS", "F1.2 J51.1 J3.6 D50.1 TP2.1")
check("PV_OUT_POS", "J51.2 J50.2")
check("PV_NEG", "D50.2 J50.1 NT1.1 TP3.1")
check("GND_LOGIC", "NT1.2 J3.2 TP4.1 J1.22")
check("3V3", "J3.1 J1.1 J1.2 TP5.1")
check("I2C_SDA", "J1.12 J3.4 TP6.1")
check("I2C_SCL", "J1.15 J3.3 TP7.1")
check("INA_ALERT", "J1.8 J3.5")
value("TP6", "SDA:IO8")
value("TP7", "SCL:IO9")

pins = {p["header"] + "." + p["pin"]: int(p["label"]) for p in phase3("pinout") if p["label"].isdigit()}
bits = {}
for row in phase3("switches"):
    k = row["switch_id"][1:]
    bit = int(row["bit"])
    gpio = pins[row["socket"]]
    require(gpio == int(row["gpio"]) and gpio not in (8, 9, 15), k)
    require(bit == 8 - (int(k[0]) - 1) * 3 - (int(k[1]) - 1), k)
    bits[bit] = gpio
    local = f"SW_S{k}/"
    check("SW_CTRL_" + k, row["socket"] + f" R{k}1.1 R{k}2.1")
    check(local + "OPTO_ANODE", f"R{k}1.2 U{k}.1")
    check(local + "LED_ANODE", f"R{k}2.2 D{k}1.2")
    check("GND_LOGIC", f"U{k}.2 D{k}1.1")
    value("U" + k, "VOM1271T")
    value("R" + k + "1", "180R 1%")
    value("R" + k + "2", "1.0k 1%")
    for side, q, node in [("A", "1", "left"), ("B", "2", "right")]:
        rg, cg, mos = "RG" + side + k, "CGS" + side + k, "Q" + k + q
        value(rg, "10R")
        value(cg, "1nF")
        value(mos, "STP55NF06L")
        check(local + "GATE_DRV", f"U{k}.4 {rg}.1")
        check(local + "GATE_" + side, f"{rg}.2 {mos}.1 {cg}.1")
        check(local + "SRC_COMMON", f"U{k}.3 {mos}.3 {cg}.2")
        check(row[node].replace("_", ""), mos + ".2")

states = phase3("states")
require(set(bits) == set(range(9)) and len(set(bits.values())) == 9, "switch mapping")
require([int(s["s"]) for s in states] == list(range(512)), "state range")
for index, state in enumerate(states):
    mask = sum(1 << pin for bit, pin in bits.items() if index & (1 << bit))
    require(mask == int(state["gpio_high"], 16) and state["bits"] == f"{index:09b}", index)
for index, name in [(0, "SP"), (341, "BL"), (170, "HC"), (511, "TCT")]:
    require(states[index]["name"] == name, name)

with (HERE / "bom.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["References", "Qty", "Value", "Footprint", "Review"])
    for (part, fp), refs in sorted(groups.items()):
        flag = "HOLD" if refs[0] in ("F1", "D50") else "REVIEW"
        w.writerow([" ".join(sorted(refs)), len(refs), part, fp, flag])
print(
    "P10: 142 references with local footprints, 16 PV pairs, 9 gates, INA228 and 512/512 GPIO masks passed."
)
