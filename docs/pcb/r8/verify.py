"""Run with KiCad 10 Python. Audit the saved R8 fill against R7 and Phase 3."""
import csv
import math
from pathlib import Path
import pcbnew as pcb

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / 'archives'
NAME = 'PV_Reconfig_4x4'
R7 = ROOT / NAME
R8 = ROOT / (NAME + '_compact')
BOARD = NAME + '.kicad_pcb'
F, B = pcb.F_Cu, pcb.B_Cu


def require(ok, what):
    if not ok:
        raise ValueError(what)


def signature(board):
    return {
        f.GetReference(): (
            f.GetFPIDAsString(), f.GetValue(), f.IsDNP(), f.IsBoardOnly(),
            f.IsExcludedFromBOM(), f.IsExcludedFromPosFiles(), f.GetLayer(),
            sorted((d.GetNumber(), d.GetNetname()) for d in f.Pads())
        ) for f in board.GetFootprints()
    }


def rows(name):
    path = HERE.parent / 'phase3' / (name + '.csv')
    return list(csv.DictReader(path.read_text(encoding='utf-8-sig').splitlines()))


def net(item):
    return item.GetNetname().split('/')[-1]


def check_design(board):
    for path in [*R7.glob('*.kicad_sch'), *R7.glob('*.kicad_dru'), *R7.glob('*.kicad_pro')]:
        require(path.read_bytes() == (R8 / path.name).read_bytes(), path.name)
    original = pcb.LoadBoard(str(R7 / BOARD))
    require(signature(board) == signature(original), 'R7 and R8 footprint, BOM, side or pad mismatch')
    edges = [i for i in board.GetDrawings() if i.GetLayer() == pcb.Edge_Cuts]
    require(len(edges) == 1 and pcb.ToMM(edges[0].GetStart()) == (0, 0)
            and pcb.ToMM(edges[0].GetEnd()) == (200, 150), 'outline')
    require(board.GetCopperLayerCount() == 2 and
            (R8 / BOARD).read_text(encoding='utf8').count('(thickness 0.07)') == 2, 'stackup')
    parts = {f.GetReference(): f for f in board.GetFootprints()}
    require(len(parts) == 214 and sum(bool(d.GetNumber()) for d in board.GetPads()) == 494, 'pad count')
    for ref in ('F1', 'D_TVS1'):
        require(parts[ref].IsDNP(), ref)
    print('R8: 200 x 150 mm, 2 x 70 um, 214 footprints, 494 electrical pads. R7 comparison passed.')
    bits = {}
    pins = {r['header'] + '.' + r['pin']: int(r['label']) for r in rows('pinout')
            if r['label'].isdigit()}
    for r in rows('switches'):
        k = r['switch_id'][1:]
        header, pin = r['socket'].split('.')
        bits[int(r['bit'])] = pins[r['socket']]
        require(net(parts[header].FindPadByNumber(pin)) == 'CMD_S' + k, r['socket'])
        require(net(parts['RIN' + k].FindPadByNumber('1')) == 'CMD_S' + k, k)
        for side, node in zip('AB', ['left', 'right']):
            f = parts['QM' + side + k]
            require([net(f.FindPadByNumber(i)) for i in '123'] ==
                    ['G_' + k + side, r[node], 'SRC_' + k], f.GetReference())
    states = rows('states')
    require(set(bits) == set(range(9)) and {int(r['s']) for r in states} == set(range(512)), 'states')
    for r in states:
        mask = sum(1 << g for bit, g in bits.items() if int(r['s']) & (1 << bit))
        require(mask == int(r['gpio_high'], 16), r)
    print('All 512 GPIO masks agree with the switch and socket assignments.')


def check_routing(board):
    zones = [z for z in board.Zones() if not z.GetIsRuleArea()]
    areas = {z.GetZoneName(): z for z in board.Zones() if z.GetIsRuleArea()}
    for key in ['S3_ANTENNA', 'S3_RF'] + ['M3_' + str(i) for i in range(1, 9)]:
        z = areas[key]
        require(z.GetDoNotAllowTracks() and z.GetDoNotAllowVias() and z.GetDoNotAllowZoneFills()
                and set(z.GetLayerSet().Seq()) == {F, B}, key)
    for z in zones:
        require(z.IsFilled() and z.GetFilledArea() > 0, z.GetZoneName())

    def filled(n, layer, x, y):
        return any(z.HitTestFilledArea(layer, pcb.VECTOR2I_MM(x, y)) for z in copper[n, layer])

    copper = {}
    for z in zones:
        copper.setdefault((net(z), z.GetLayer()), []).append(z)
    vias = [t for t in board.GetTracks() if t.GetClass() == 'PCB_VIA']
    segments = [t for t in board.GetTracks() if t.GetClass() == 'PCB_TRACK']
    require(len(segments) + len(vias) == len(list(board.GetTracks())), 'check new track types')
    print(len(segments), 'segments,', len(vias), 'vias,', len(zones), 'filled zones')
    smd = [d for d in board.GetPads() if d.GetAttribute() == pcb.PAD_ATTRIB_SMD]
    gap = math.inf
    for via in vias:
        require(not net(via).startswith(('G_', 'DRV_')), 'gate via')
        x, y = pcb.ToMM(via.GetPosition())
        for d in smd:
            if d.GetNetCode() != via.GetNetCode():
                continue
            px, py = pcb.ToMM(d.GetPosition())
            a, b = pcb.ToMM(d.GetSize())
            if round(d.GetOrientationDegrees() / 90) % 2:
                a, b = b, a
            distance = math.hypot(max(0, abs(px-x)-a/2), max(0, abs(py-y)-b/2))
            gap = min(gap, distance - pcb.ToMM(via.GetWidth(F))/2)
    require(gap >= .3, 'same-net via clearance to SMD')
    print(f'Min. via gap to same-net SMD bounding box: {gap:.3f} mm')
    for r in rows('switches'):
        k = r['switch_id'][1:]
        for n in ('DRV_' + k, 'G_' + k + 'A', 'G_' + k + 'B'):
            length = covered = 0
            for t in segments:
                if net(t) != n:
                    continue
                require(t.GetLayer() == F, n)
                (x, y), (u, v) = pcb.ToMM(t.GetStart()), pcb.ToMM(t.GetEnd())
                size = math.hypot(x-u, y-v)
                steps = math.ceil(size / .05)
                length += size
                for i in range(steps):
                    f = (i + .5) / steps
                    covered += size / steps * filled('SRC_' + k, B, x+(u-x)*f, y+(v-y)*f)
            require(length > 0 and length-covered <= 2.01, n)
    print('9 gate loops: front layer only, sampled source overlap passed.')
    banks = [('PV_ARRAY_PLUS', 141, 12.75, 16)]
    for i, x in enumerate([15, 50, 85, 120], 1):
        banks.extend([(f'N2_{i}', x-3.25, 58.95, 6), (f'N3_{i}', x+1.75, 94.95, 6),
                      (f'N3_{i}', x+1.225, 131.35, 6)])
    for n, x, y, count in banks:
        bank = [t for t in vias if net(t) == n and math.dist(pcb.ToMM(t.GetPosition()), (x, y)) < 4]
        require(len(bank) == count, (n, x, y))
        for t in bank:
            require(pcb.ToMM(t.GetWidth(F)) >= 1.1 and pcb.ToMM(t.GetDrillValue()) >= .5, n)
            for layer in (F, B):
                require(filled(n, layer, *pcb.ToMM(t.GetPosition())), (n, layer, pcb.ToMM(t.GetPosition())))
    print('12 branch banks x 6 vias and 16 positive bus vias, both fills checked.')
    # Samples of the filled polygons before subtracting drill bores. Not a thermal rating.
    windows = [
        ('PV_ARRAY_PLUS', B, (24, 12.6), (141, 12.6), 6.8),
        ('PV_MINUS', B, (24, 137.4), (129, 137.4), 6.7),
        ('PV_MINUS', B, (139, 145.6), (181, 145.6), 6.3),
        ('PV_MINUS', B, (195.25, 28), (195.25, 130), 7),
        ('PV_MINUS', B, (129, 137.4), (137.5, 145.6), 6.0),
        ('PV_MINUS', B, (181, 145.6), (195.25, 131.35), 6.0),
        ('PV_ARRAY_PLUS', F, (141.8, 13), (141.8, 7), 7.8),
        ('PV_SHUNT_OUT', F, (152, 10.5), (161, 13.5), 6.1),
        ('PV_OUT_PLUS', F, (170, 12), (170, 17), 6.1),
        ('PV_OUT_PLUS', F, (177, 23.5), (194, 23.5), 7.0)
    ]
    for i, x in enumerate([15, 50, 85, 120], 1):
        windows.append((f'N2_{i}', B, (x-3.25, 28), (x-3.25, 122), 3.8))
        windows.append((f'N3_{i}', B, (x+1.75, 94), (x+1.75, 131), 3.65))
    for n, layer, (x, y), (u, v), width in windows:
        dx, dy = u-x, v-y
        length = math.hypot(dx, dy)
        steps = math.ceil(length * 5)
        for i in range(steps + 1):
            for j in range(-5, 6):
                xx = x + dx*i/steps - dy*j*width/(10*length)
                yy = y + dy*i/steps + dx*j*width/(10*length)
                require(filled(n, layer, xx, yy), (n, xx, yy))
    print('18 sampled copper corridors passed.')


if __name__ == '__main__':
    design = pcb.LoadBoard(str(R8 / BOARD))
    check_design(design)
    check_routing(design)
