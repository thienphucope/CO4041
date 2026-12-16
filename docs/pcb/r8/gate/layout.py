"""Measure R8 gate paths, excluding the resistor body and test-point stubs."""
from pathlib import Path
import csv
import math
import pcbnew as pcb

here = Path(__file__).resolve().parent
board = pcb.LoadBoard(str(here.parents[2] / 'archives' / 'PV_Reconfig_4x4_compact' / 'PV_Reconfig_4x4.kicad_pcb'))
parts = {f.GetReference():f for f in board.GetFootprints()}
graph = {}
for t in board.GetTracks():
    if not t.GetNetname().split('/')[-1].startswith(('DRV_', 'G_')):
        continue
    assert t.GetLayer() == pcb.F_Cu and not isinstance(t, pcb.PCB_VIA)
    a, b = pcb.ToMM(t.GetStart()), pcb.ToMM(t.GetEnd())
    graph.setdefault(a,[]).append(b)
    graph.setdefault(b,[]).append(a)


def pad(ref, num):
    return pcb.ToMM(parts[ref].FindPadByNumber(str(num)).GetPosition())


def length(a,b):
    # The nine gate networks are trees. Each pad is a segment endpoint.
    queue = [(a,0)]
    seen = set()
    while queue:
        p, dist = queue.pop()
        if p == b:
            return round(dist,4)
        assert p not in seen
        seen.add(p)
        queue.extend((q, dist+math.dist(p,q)) for q in graph[p] if q not in seen)
    raise ValueError((a,b))


with (here/'layout.csv').open('w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['gate','VOM4_to_Rg1_mm','Rg2_to_G_mm','sum_tracks_mm','Cgs1_to_G_mm','Rg_ohm','Cgs','Cgs_DNP'])
    for k in ('11','12','13','21','22','23','31','32','33'):
        for side in 'AB':
            rg, cg = 'RG'+side+k, 'CGS'+side+k
            gate = pad('QM'+side+k,1)
            before = length(pad('U_S'+k,4),pad(rg,1))
            after = length(pad(rg,2),gate)
            w.writerow([k+side,before,after,round(before+after,4),length(pad(cg,1),gate),
                        parts[rg].GetValue(),parts[cg].GetValue(),parts[cg].IsDNP()])
