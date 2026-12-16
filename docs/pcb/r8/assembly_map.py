"""List R8 footprint origins and model references for the assembly scene."""
import csv
from pathlib import Path

import pcbnew as pcb

HERE = Path(__file__).resolve().parent
BOARD = HERE.parents[1] / 'archives' / 'PV_Reconfig_4x4_compact' / 'PV_Reconfig_4x4.kicad_pcb'


def write_map():
    with (HERE.parent / 'r7' / 'bom-R7.csv').open(encoding='utf-8-sig') as source:
        status = {ref: row['Status'] for row in csv.DictReader(source) for ref in row['Refs'].split()}
    board = pcb.LoadBoard(str(BOARD))
    rows = []
    for fp in sorted(board.GetFootprints(), key=lambda item: item.GetReference()):
        ref = fp.GetReference()
        if ref.startswith('TP'):
            kind = 'TEST_PAD'
        elif fp.IsBoardOnly() and ref.startswith('H'):
            kind = 'MOUNT'
        else:
            kind = status.pop(ref)
            if fp.IsDNP() != (kind in ('DNP', 'HOLD')):
                raise ValueError(f'Check BOM flags for {ref}')
        x, y = pcb.ToMM(fp.GetPosition())
        models = '|'.join(model.m_Filename for model in fp.Models())
        rows.append((ref, kind, fp.GetValue(), fp.GetFPIDAsString(), fp.GetLayerName(),
                     x, y, fp.GetOrientationDegrees(), models))
    if status or len(rows) != 214:
        raise ValueError('Reconcile R8 footprints with the BOM first')
    with (HERE / 'assembly-map.csv').open('w', newline='', encoding='utf-8') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['ref', 'status', 'value', 'footprint', 'side', 'x_mm', 'y_mm',
                         'kicad_deg', 'model_reference'])
        writer.writerows(rows)


if __name__ == '__main__':
    write_map()
