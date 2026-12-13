"""Regenerate or verify the DC screening calculations (mm, A, mOhm)."""
import argparse
import csv
import io
import math

from pv_rules import GROUPS, HERE

RHO = .021  # ohm mm^2/m, hot copper estimate
# Net class, use, design A, representative one-way length mm
LOADS = [
    ("PWR_BUS", "trunk", 13.75, 100),
    ("PWR_BRANCH", "node", 6.875, 30),
    ("PWR_BRANCH", "bypass", 6.775, 30),
    ("PWR_SWITCH", "source_pair", 6.875, 30),
    ("USB_POWER", "USB", 1, 100),
    ("PV_AUX", "raw", .060, 50),
    ("USB_CTRL", "LED", .018, 100),
    ("USB_I2C", "I2C_1", .00166, 100),
    ("PV_I2C", "I2C_2", .00166, 50),
    ("GATE", "charge_only", .000015, 30),
    ("KELVIN", "sense_example", .000001, 30),
]


def calculate():
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow("oz,group,use,A,length_mm,width_mm,min_mm,IPC2221_10K_mm,R_mOhm,drop_mV,loss_mW,rise_K,rise_at_min_K".split(","))
    for oz in (2, 1):
        copper = oz * .035
        for group, use, amp, length in LOADS:
            w, minimum = GROUPS[group][:2]
            if oz == 1 and group.startswith("PWR_"):
                w, minimum = w * 2, minimum * 2

            def rise(width):
                mil2 = width * copper / .0254**2
                return (amp / (.048 * mil2**.725))**(1/.44)

            estimate = (amp / (.048 * 10**.44))**(1/.725) * .0254**2 / copper
            if estimate > minimum or minimum > w:
                raise ValueError(f"Review widths for {group}")
            r = RHO * length / (copper * w)
            writer.writerow([oz, group, use, f"{amp:g}", length, w, minimum,
                             *[f"{v:.5f}" for v in (estimate, r, r*amp, r*amp**2, rise(w), rise(minimum))]])
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    path = HERE / "losses.csv"
    result = calculate()
    if args.write:
        path.write_bytes(result.encode("ascii"))
    if path.read_text(encoding="ascii") != result:
        raise SystemExit("Check losses.csv against pv_rules.py")
    for amp in (13.75, 6.875, 6.775):
        # Conservative barrel cross-section pi*d*t. Ideal current sharing.
        count = math.ceil(amp/1.5) + 1
        r = RHO * 1.6 / (math.pi*.5*.015) / count
        print(f"{amp} A: {count} vias, {r:.4f} mOhm, {amp*r:.3f} mV, {amp**2*r:.3f} mW")
