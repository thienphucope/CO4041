"""Check the saved, filled R9 review board with KiCad 10 Python."""
from collections import Counter
import csv
from itertools import combinations
from math import dist, hypot
from pathlib import Path
import pcbnew as p

HERE = Path(__file__).resolve().parent
PCB = HERE.parents[1] / 'archives' / 'PV_Reconfig_4x4_R9' / 'PV_Reconfig_4x4.kicad_pcb'
b = p.LoadBoard(str(PCB))
F, B = p.F_Cu, p.B_Cu
parts = {f.GetReference(): f for f in b.GetFootprints()}
zones = {z.GetZoneName(): z for z in b.Zones()}
tracks = [t for t in b.GetTracks() if t.GetClass() == 'PCB_TRACK']
vias = [t for t in b.GetTracks() if t.GetClass() == 'PCB_VIA']
report = []


def check(ok, label):
    if not ok:
        raise ValueError(label)


def pad(ref, i):
    return parts[ref].FindPadByNumber(str(i))


def pos(item):
    return p.ToMM(item.GetPosition())


def gap(a, c):
    return max(0, a[0]-c[1], c[0]-a[1])


def body(ref):
    # F.Fab body rectangle, excluding the smaller tab stripe.
    boxes = []
    for g in parts[ref].GraphicalItems():
        if g.GetLayer() == p.F_Fab and g.GetClass() == 'PCB_SHAPE' and g.GetShape() == p.SHAPE_T_RECT:
            boxes.append([sorted(axis) for axis in zip(p.ToMM(g.GetStart()), p.ToMM(g.GetEnd()))])
    return max(boxes, key=lambda r: r[1][1]-r[1][0])


def separation(a, c):
    return hypot(*(gap(u,v) for u,v in zip(body(a),body(c))))


def copper(t, layer, point):
    return (t.GetLayer() == layer and t.HitTest(point))


edges = [d for d in b.GetDrawings() if d.GetLayer() == p.Edge_Cuts]
check(len(edges) == 1 and edges[0].GetShape() == p.SHAPE_T_RECT, 'outline')
ox, oy = p.ToMM(edges[0].GetStart())
check(p.ToMM(edges[0].GetEnd()) == (ox+264,oy+180), 'dimensions')
check(b.GetCopperLayerCount() == 2 and PCB.read_text().count('(thickness 0.07)') == 2, 'stack')
check(len(parts) == 142 and len(list(b.GetFootprints())) == 142 and
      sum(bool(d.GetNumber()) for d in b.GetPads()) == 349, 'population')
report.append(f'264 x 180 mm, 2 x 70 um. 142 footprints, 349 electrical pads, {len(tracks)} tracks, {len(vias)} vias.')

ink = [(d.GetText(), pos(d)) for d in b.GetDrawings()
       if d.GetClass() == 'PCB_TEXT' and d.GetLayer() == p.F_SilkS]
for row in '1234':
    for col in '1234':
        j = 'J'+row+col
        for i, mark in [(1,'-'),(2,'+')]:
            x, y = pos(pad(j,i))
            check(any(txt == mark and abs(px-x) < 1.3 and abs(py-y) < 5.5
                      for txt,(px,py) in ink), (j,i,mark))
check([f.GetReference() for f in parts.values() if f.IsNetTie()] == ['NT1'], 'net tie')
tie = dist(pos(parts['NT1']), pos(pad('J3',2)))
check(tie <= 5 and pad('J3',6).GetNetname() == 'PV_PROT_POS', 'J3')
check(abs(dist(pos(parts['J1']),pos(parts['J2']))-22.86) < .001, 'socket span')
ant = zones['ESP32_ANT']
check(ant.GetIsRuleArea() and set(ant.GetLayerSet().Seq()) == {F,B}
      and ant.GetDoNotAllowTracks() and ant.GetDoNotAllowPads()
      and ant.GetDoNotAllowVias() and ant.GetDoNotAllowZoneFills(), 'RF keepout')
report.append(f'16 KF301 polarity pairs. Only NT1 ties nets, {tie:.2f} mm centre to J3.2. J1-J2 22.86 mm. RF keepout F+B.')

for z in zones.values():
    if not z.GetIsRuleArea():
        check(z.IsFilled() and z.GetFilledArea() > 0, z.GetZoneName())
for t in tracks:
    if '/GATE_' in t.GetNetname():
        check(t.GetLayer() == F and t.GetWidth() >= p.FromMM(.5), 'gate')
for v in vias:
    net = v.GetNetname()
    check('/GATE_' not in net, net)
    for layer in (F,B):
        check(any(t.GetNetname() == net and copper(t,layer,v.GetPosition()) for t in tracks)
              or any(z.GetNetname() == net and z.GetLayer() == layer
                     and z.HitTestFilledArea(layer,v.GetPosition()) for z in zones.values()), (net,pos(v),layer))
for row in '123':
    for col in '123':
        k = row+col
        name = '/SW_S'+k+'/SRC_COMMON'
        z = zones['SRC_S'+k]
        check(z.GetNetname() == name and z.GetLayer() == B, k)
        left, right = [pad('Q'+k+q,3) for q in '12']
        lx, y = pos(left)
        rx, _ = pos(right)
        center = (lx+rx)/2
        bridges = [t for t in tracks if t.GetNetname() == name and t.GetLayer() == B
                   and t.GetWidth() >= p.FromMM(3.2)]
        check(len(bridges) == 1 and all(bridges[0].HitTest(d.GetPosition()) for d in [left,right]), k)
        check(sum(v.GetNetname() == name for v in vias) == 1, k)
        for dx in range(-9,10):
            for dy in range(3,11):
                check(z.HitTestFilledArea(B,p.VECTOR2I_MM(center+dx,y+dy)), (k,dx,dy))
report.append('9 source bridges 3.2 mm on B.Cu. All 1368 samples in source fills. All gates F.Cu without vias.')

power = [v for v in vias if v.GetNetname().startswith(('/N','PV_'))]
expected = Counter({'/N'+r+c:6 for r in '123' for c in '1234'})
expected['PV_NEG'] = 16
check(Counter(v.GetNetname() for v in power) == expected, 'power transitions')
check(all(v.GetWidth(F) == p.FromMM(1) and v.GetDrillValue() == p.FromMM(.5) for v in power), 'via sizes')
taps = []
for t in tracks:
    net = t.GetNetname().strip('/')
    width = p.ToMM(t.GetWidth())
    if net.startswith('PV_') and width < 6:
        taps.append((net,width,round(p.ToMM(t.GetLength()),2)))
    if net.startswith('N'):
        check(width >= 2.5, net)
check(sorted(taps) == [('PV_NEG',.6,13.48),('PV_PROT_POS',.3,40)], taps)
report.append('12 x 6 branch vias and 16 PV_NEG vias, 1.0/0.5 mm. All via centres touch copper on both layers.')
report.append(f'PWR_MAIN below 6 mm (net, width, length in mm): {sorted(taps)}')
for prefix in ['Q','D']:
    refs = sorted(r for r in parts if r.startswith(prefix) and
                  parts[r].GetValue() in ['STP55NF06L','STPS10L60D'])
    check(len(refs) == (18 if prefix == 'Q' else 16), prefix)
    d,a,c = min((separation(a,c),a,c) for a,c in combinations(refs,2))
    check(d >= 3.5, (a,c))
    report.append(f'{prefix} minimum same-family F.Fab gap {d:.2f} mm ({a}, {c}).')
report.append('Nominal geometry only. No thermal, transient, fault, external ground or mechanical approval.')
with (HERE/'assembly-map.csv').open('w',newline='',encoding='utf8') as stream:
    out = csv.writer(stream,lineterminator='\n')
    out.writerow(['Ref','Value','Footprint','X_mm_from_left','Y_mm_from_top','Rotation_deg'])
    for ref,f in sorted(parts.items()):
        x,y = pos(f)
        out.writerow([ref,f.GetValue(),f.GetFPIDAsString(),round(x-ox,3),round(y-oy,3),f.GetOrientationDegrees()])
print(*report, sep='\n')
(HERE/'audit.txt').write_text('\n'.join(report)+'\n', encoding='utf8',newline='\n')
