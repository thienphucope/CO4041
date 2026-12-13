"""Generate the Phase 3 design tables. Default mode only checks existing files."""
import argparse
import csv
import io
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Component side, antenna up. GPIO numbers are distinct from socket numbers.
HEADERS = {
    "J1": ("3V3", "3V3", "EN", 4, 5, 6, 7, 15, 16, 17, 18, 8, 3, 46, 9,
           10, 11, 12, 13, 14, "5V", "GND"),
    "J3": ("GND", 43, 44, 1, 2, 42, 41, 40, 39, 38, 37, 36, 35, 0, 45,
           48, 47, 21, 20, 19, "GND", "GND"),
}
# From bit 8 (S11) down to bit 0 (S33).
GPIO = (4, 5, 6, 7, 10, 11, 12, 13, 14)
I2C = {8: "SDA_USB", 9: "SCL_USB"}
NAMES = {0: "SP", 511: "TCT", 341: "BL", 170: "HC"}


def build():
    controls = {pin: f"{i // 3 + 1}{i % 3 + 1}" for i, pin in enumerate(GPIO)}
    nets = defaultdict(list)
    parts = {}
    pinout, switches, states = [], [], []

    def part(group, ref, *signals):
        if ref in parts:
            raise ValueError(f"Duplicate reference {ref}")
        parts[ref] = group
        for number, signal in enumerate(signals, 1):
            nets[signal].append(f"{ref}.{number}")

    roles = {"3V3": "3V3_USB", "5V": "5V_USB", "GND": "GND_USB", **I2C}
    roles.update({pin: "CMD_S" + code for pin, code in controls.items()})
    sockets = {}
    for header, pins in HEADERS.items():
        signals = []
        for number, pin in enumerate(pins, 1):
            pad = number if header == "J1" else 45 - number
            signal = roles.get(pin, "NC")
            pinout.append((header, number, pad, pin, signal))
            signals.append(signal)
            if isinstance(pin, int):
                sockets[pin] = f"{header}.{number}"
        part("HDR", header, *signals)

    for r in range(1, 5):
        for c in range(1, 5):
            plus = "PV_ARRAY_PLUS" if r == 1 else f"N{r-1}_{c}"
            minus = "PV_MINUS" if r == 4 else f"N{r}_{c}"
            part("J", f"J_P{r}{c}", plus, minus)
            # The diode drawing uses K/A until the physical pin numbers are verified.
            nets[plus].append(f"D{r}{c}.K")
            nets[minus].append(f"D{r}{c}.A")
            parts[f"D{r}{c}"] = "D"

    for index, gpio in enumerate(GPIO):
        key = controls[gpio]
        l, c = map(int, key)
        left, right = f"N{l}_{c}", f"N{l}_{c+1}"
        cmd, src, drive = "CMD_S" + key, "SRC_" + key, "DRV_" + key
        gate, sink = "BUF_" + key, "SINK_" + key
        switches.append((8-index, "S"+key, gpio, sockets[gpio], cmd, left, right))
        part("RIN", "RIN"+key, cmd, gate)
        part("RPD", "RPD"+key, gate, "GND_USB")
        part("QB", "QB"+key, gate, "GND_USB", sink)  # G S D
        part("RIF", "R_S"+key, "5V_USB", "IF_"+key)
        part("U", "U_S"+key, "IF_"+key, sink, src, drive)  # A K OUT- OUT+
        part("RLED", "RLED"+key, "5V_USB", "LED_A_"+key)
        part("LED", "LED"+key, sink, "LED_A_"+key)  # K A
        for side, node in (("A", left), ("B", right)):
            k = key + side
            part("RG", "RG"+k, drive, "G_"+k)
            part("Q", "Q"+k, "G_"+k, node, src)  # G D S
            part("CG1", "CGS"+k, "G_"+k, src)

    part("SH", "R_SHUNT", "PV_ARRAY_PLUS", "PV_SHUNT_OUT")
    part("F15", "F1", "PV_SHUNT_OUT", "PV_OUT_PLUS")  # rating still open
    part("J", "J_OUT", "PV_OUT_PLUS", "PV_MINUS")
    part("TVS", "D_TVS", "PV_OUT_PLUS", "PV_MINUS")  # K A, not approved
    part("RF", "R_F1", "PV_ARRAY_PLUS", "SENSE_P")
    part("RF", "R_F2", "PV_SHUNT_OUT", "SENSE_N")
    part("CF", "C_F1", "SENSE_P", "SENSE_N")
    part("INA", "U_MEAS", "PV_MINUS", "PV_MINUS", "NC", "SDA_PV", "SCL_PV",
         "3V3_PV", "PV_MINUS", "PV_ARRAY_PLUS", "SENSE_N", "SENSE_P")
    part("ISO", "U_ISO", "3V3_USB", "SDA_USB", "SCL_USB", "GND_USB",
         "PV_MINUS", "SCL_PV", "SDA_PV", "3V3_PV")
    for i, region in enumerate(("USB", "PV")):
        for j, line in enumerate(("SDA", "SCL")):
            part("RPD", f"RPU{2*i+j+1}", "3V3_"+region, line+"_"+region)
    part("PS", "PS_ISO", "GND_USB", "5V_USB", "PV_MINUS", "V_RAW")
    part("LDO", "U_LDO", "PV_MINUS", "V_RAW", "3V3_PV")
    part("RL", "R_LOAD", "V_RAW", "PV_MINUS")
    part("CI", "C_PS_IN", "5V_USB", "GND_USB")
    part("CO", "C_PS_OUT", "V_RAW", "PV_MINUS")
    part("CL", "C_LDO_IN", "V_RAW", "PV_MINUS")
    part("CL", "C_LDO_OUT", "3V3_PV", "PV_MINUS")
    part("CB", "C_INA", "3V3_PV", "PV_MINUS")
    part("CB", "C_ISO1", "3V3_USB", "GND_USB")
    part("CB", "C_ISO2", "3V3_PV", "PV_MINUS")

    with (HERE.parent / "4x4-bom-phase-2.csv").open(encoding="utf-8-sig") as f:
        bom = list(csv.DictReader(f))
    # A1 plugs into J1/J3. HS and FH are mechanical. F1 is a single logical position.
    expected = {row["ID"]: int(row["SL_bo"]) for row in bom
                if row["Nhom"] != "ALT" and row["ID"] not in ("MCU", "HS", "FH")}
    if Counter(parts.values()) != expected:
        raise ValueError("Netlist positions disagree with Phase 2 BOM")
    connections = []
    for net, pins in sorted(nets.items()):
        if net == "NC":
            continue  # no-connect pins are never shorted together
        if len(pins) < 2:
            raise ValueError(f"Single-ended net {net}")
        connections.append((net, " ".join(pins)))

    for s in range(512):
        mask = sum(1 << gpio for bit, _, gpio, *_ in switches if s & (1 << bit))
        states.append((s, NAMES.get(s, "-"), f"{s:09b}", f"0x{mask:08X}"))
    return {
        "pinout.csv": ("header,pin,pad44,label,net", pinout),
        "switches.csv": ("bit,switch_id,gpio,socket,cmd,left,right", switches),
        "netlist.csv": ("net,pins", connections),
        "states.csv": ("s,name,bits,gpio_high", states),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace the four derived CSVs")
    args = parser.parse_args()
    for name, (header, rows) in build().items():
        out = io.StringIO()
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(header.split(","))
        writer.writerows(rows)
        path = HERE / name
        if args.write:
            path.write_bytes(out.getvalue().encode("ascii"))
        elif not path.exists() or path.read_text(encoding="ascii") != out.getvalue():
            raise SystemExit(f"{name} differs. Review changes before using --write.")
        print(f"{name}: {len(rows)}")


if __name__ == "__main__":
    main()
