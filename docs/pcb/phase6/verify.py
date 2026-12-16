"""Audit the routed P6 board with KiCad 10 Python. Never writes the design."""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import pcbnew as pcb

HERE = Path(__file__).resolve().parent
NAME = 'PV_Reconfig_4x4'
ROOT = HERE.parents[1] / 'archives' / NAME
PCB = ROOT / (NAME + '.kicad_pcb')
F, B = pcb.F_Cu, pcb.B_Cu


def require(ok, what):
    if not ok:
        raise ValueError(what)


def point(item):
    return pcb.ToMM(item.GetPosition())


def net(item):
    return item.GetNetname().split('/')[-1]


def inside(zone, x, y):
    return zone.HitTestFilledArea(zone.GetLayer(), pcb.VECTOR2I_MM(x, y))


def mechanical(board):
    parts = {f.GetReference(): f for f in board.GetFootprints()}
    anchors = {'HS' + str(r) + str(c) for r in range(1, 5) for c in range(1, 5)}
    mounts = {'H' + str(i) for i in range(1, 9)}
    require({r for r, f in parts.items() if f.IsBoardOnly()} == anchors | mounts, 'mechanical references')
    require(all(parts[r].IsDNP() for r in ['F1', 'D_TVS1', *anchors]), 'HOLD flags')
    rectangles = []
    for ref in sorted(anchors | mounts):
        fp = parts[ref]
        pads = list(fp.Pads())
        require(fp.IsExcludedFromBOM() and fp.IsExcludedFromPosFiles(), ref)
        require(not any(net(d) for d in pads), ref + ' carries a net')
        if ref in mounts:
            require(len(pads) == 1 and pads[0].GetAttribute() == pcb.PAD_ATTRIB_NPTH
                    and pcb.ToMM(pads[0].GetDrillSize().x) == 3.2, ref)
            continue
        require(len(pads) == 2 and abs(math.dist(*map(point, pads))-17.78) < .001, ref)
        require(all(d.GetAttribute() == pcb.PAD_ATTRIB_PTH
                    and pcb.ToMM(d.GetDrillSize().x) == 1.8 for d in pads), ref)
        x, y = point(fp)
        dx, dy = point(parts['D' + ref[2:]])
        sign = 1 if int(ref[2]) <= 2 else -1
        require(abs(x + sign*2.54 - dx) < .001 and abs(y - dy - sign*5.1) < .001, ref + ' offset')
        rectangles.append((x, y + 2*sign))
    for i, (x, y) in enumerate(rectangles):
        for x2, y2 in rectangles[:i]:
            require(abs(x2-x) >= 34 or abs(y2-y) >= 16, 'sink envelopes overlap')
    for r in range(1, 5):
        for c in range(1, 5):
            j = parts[f'J_P{r}{c}']
            x, y = point(j)
            require(abs(y-(8 if r <= 2 else 220)) < .001 and
                    j.GetOrientationDegrees() % 360 == (180 if r <= 2 else 0), j.GetReference())
    print('Mechanical: 16 edge inputs, 16 isolated anchor pairs, 8 M3 holes, HOLD flags OK')


def check_copper(board):
    tracks = list(board.GetTracks())
    vias = [t for t in tracks if t.GetClass() == 'PCB_VIA']
    segments = [t for t in tracks if t.GetClass() == 'PCB_TRACK']
    require(len(vias)+len(segments) == len(tracks), 'Review arcs before using straight-line tests')
    pours = [z for z in board.Zones() if not z.GetIsRuleArea()]
    zones = {z.GetZoneName(): z for z in pours}
    for z in pours:
        require(z.IsFilled() and z.GetFilledArea() > 0, 'empty copper ' + z.GetZoneName())
    rules = {z.GetZoneName(): z for z in board.Zones() if z.GetIsRuleArea()}
    for label in ('S3_ANTENNA', 'S3_RF'):
        z = rules[label]
        require(z.GetDoNotAllowTracks() and z.GetDoNotAllowVias() and z.GetDoNotAllowZoneFills()
                and set(z.GetLayerSet().Seq()) == {F, B}, label)
    sensitive = ('G_', 'DRV_', 'SENSE_')
    require(not any(net(t).startswith(sensitive) for t in vias), 'gate/sense via')
    require(all(t.GetLayer() == F for t in segments if net(t).startswith(sensitive)), 'gate/sense layer')
    pads = [d for d in board.GetPads() if d.GetAttribute() == pcb.PAD_ATTRIB_SMD]
    gap = math.inf
    for t in vias:
        x, y = point(t)
        power = net(t).startswith(('N1_', 'N2_', 'N3_', 'PV_', 'SRC_'))
        limits = (1.1, .5) if power else (1, .4)
        diameter = pcb.ToMM(t.GetWidth(F))
        require(diameter >= limits[0] and pcb.ToMM(t.GetDrillValue()) >= limits[1], str(point(t)))
        for d in pads:
            if d.GetNetCode() != t.GetNetCode():
                continue
            dx, dy = point(d)
            a, b = pcb.ToMM(d.GetSize())
            if round(d.GetOrientationDegrees()/90) % 2:
                a, b = b, a
            gap = min(gap, math.hypot(max(abs(x-dx)-a/2, 0), max(abs(y-dy)-b/2, 0))-diameter/2)
    require(gap >= .30-1e-5, f'Same-net via to SMD gap {gap}')
    print(f'{len(segments)} segments, {len(vias)} vias, {len(pours)} copper zones, '
          f'min. same-net via to SMD bounding box {gap:.3f} mm')

    # Sample the actual fill, not just the zone outline. Through holes interrupt
    # the projection at each gate. The long legs and the resistor feeds must be covered.
    for row in csv.DictReader((HERE.parent / 'phase3/switches.csv').read_text().splitlines()):
        k = row['switch_id'][1:]
        z = zones['RETURN_' + k]
        require(net(z) == 'SRC_' + k and z.GetLayer() == B, k + ' source polygon')
        lengths = []
        for n in ('DRV_' + k, 'G_' + k + 'A', 'G_' + k + 'B'):
            length = covered = 0.
            for t in segments:
                if net(t) != n:
                    continue
                (x, y), (r, b) = pcb.ToMM(t.GetStart()), pcb.ToMM(t.GetEnd())
                size = math.hypot(x-r, y-b)
                steps = math.ceil(size/.05)
                length += size
                for a in range(steps):
                    f = (a+.5)/steps
                    covered += size/steps * inside(z, x + (r-x)*f, y + (b-y)*f)
            require(length > 0 and length-covered <= 2.01, f'{n} missing return {length-covered:.2f}')
            lengths.append((round(length, 3), round(covered, 3)))
        print(f'S{k} gate length / B.Cu overlap (mm) DRV, A, B: {lengths}')

    # Check the full-current layer changes and sample uninterrupted bus sections.
    for i, x in enumerate([38, 108, 178, 248], 1):
        for n, cx, cy in [(f'N2_{i}', x-15, 93), (f'N3_{i}', x, 141), (f'N3_{i}', x, 200)]:
            cluster = [t for t in vias if net(t) == n and math.dist(point(t), (cx, cy)) < 5]
            require(len(cluster) == 12, (n, cx, cy))
    require(sum(net(t) == 'PV_ARRAY_PLUS' for t in vias) == 20, 'array bus bank')
    for label, x, y, ex, ey in [('ARRAY_POS', 60, 17.75, 284, 17.75),
                                ('ARRAY_NEG', 60, 210.25, 346, 210.25),
                                ('ARRAY_NEG', 359, 27, 359, 197)]:
        # KiCad partitions overlapping zones by priority even on the same net.
        copper = [z for z in pours if z.GetLayer() == B and net(z) == net(zones[label])]
        for i in range(501):
            for d in range(-5, 6):
                xx = x + (ex-x)*i/500 + d*(x == ex)
                yy = y + (ey-y)*i/500 + d*(y == ey)
                require(any(inside(z, xx, yy) for z in copper), f'bus {label} at {xx}, {yy}')
    for n in ('SENSE_P', 'SENSE_N'):
        length = sum(pcb.ToMM(t.GetLength()) for t in segments if net(t) == n)
        print(f'{n} including test pad: {length:.3f} mm')
    for n in ('PV_ARRAY_PLUS', 'PV_SHUNT_OUT'):
        kelvin = [t for t in segments if net(t) == n and 299 < point(t)[0] < 305 and point(t)[1] < 22]
        require(len(kelvin) == 2 and all(t.GetLayer() == F for t in kelvin), n+' shunt pickup')
    print('Power via banks, Kelvin taps, sampled 10 mm bus corridors and antenna rules OK')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--matlab', action='store_true')
    args = parser.parse_args()
    cli = str(Path(sys.executable).with_name('kicad-cli.exe'))
    for phase, script in [('phase3', 'generate.py'), ('phase4', 'pv_rules.py'), ('phase5', 'check.py')]:
        cmd = [sys.executable, '-B', str(HERE.parent / phase / script)]
        if phase == 'phase5' and args.matlab:
            cmd.append('--matlab')
        subprocess.run(cmd, check=True)
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / 'refill.json'
        env = os.environ.copy()
        env.setdefault('KICAD_DOCUMENTS_HOME', tmp)
        subprocess.run([cli, 'pcb', 'drc', '--refill-zones', '--schematic-parity', '--format', 'json',
                        '-o', str(output), str(PCB)], check=True, env=env)
        report = json.loads(output.read_text(encoding='utf8'))
        for key in ('violations', 'unconnected_items', 'schematic_parity'):
            require(not report[key], report[key][:3])
    board = pcb.LoadBoard(str(PCB))
    require(board.GetCopperLayerCount() == 2, 'layer count')
    require(PCB.read_text(encoding='utf8').count('(thickness 0.07)') == 2, '2 oz stackup')
    mechanical(board)
    check_copper(board)
    print('PASS P6 layout. Bench and fabrication approval remain open.')


if __name__ == '__main__':
    main()
