"""Generate the initial R9 review layout from KiCad XML. Output must be a new file."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import pcbnew as p

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1] / 'archives' / 'PV_Reconfig_4x4_R9'
xml, output = map(Path, sys.argv[1:])
if output.exists():
    raise FileExistsError(output)
tree = ET.parse(xml)
parts = {e.get('ref'): e for e in tree.findall('./components/comp')}
board = p.BOARD()
board.SetCopperLayerCount(2)
mm = p.FromMM
F, B = p.F_Cu, p.B_Cu
settings = board.GetDesignSettings()
settings.m_SolderMaskExpansion = mm(.05)
settings.m_SolderMaskMinWidth = mm(.15)
nets, pins, placed = {}, {}, set()
for n in tree.findall('./nets/net'):
    name = n.get('name')
    net = p.NETINFO_ITEM(board, name)
    board.Add(net)
    nets[name.lstrip('/')] = net
    for node in n.findall('node'):
        pins[node.get('ref'), node.get('pin')] = net, node

# Keep the 264 x 180 board centred on A4. All layout coordinates below are local.
W, H = 264, 180


def xy(x, y):
    return p.VECTOR2I_MM(x + 16.5, y + 15)


def label(t, x, y, size=1, angle=0, layer=p.F_SilkS):
    item = p.PCB_TEXT(board)
    item.SetLayer(layer)
    item.SetText(t)
    item.SetPosition(xy(x, y))
    item.SetTextSize(p.VECTOR2I_MM(size, size))
    item.SetTextThickness(mm(max(.15, size * .15)))
    item.SetTextAngleDegrees(angle)
    board.Add(item)


def part(ref, x, y, angle=0, at=None):
    assert ref not in placed
    placed.add(ref)
    comp = parts[ref]
    lib, name = comp.findtext('footprint').split(':')
    f = p.FootprintLoad(str(PROJECT / 'libs' / (lib + '.pretty')), name)
    f.SetFPID(p.LIB_ID(lib, name))
    f.SetReference(ref)
    f.SetValue(comp.findtext('value'))
    for key, field in [('datasheet', p.FIELD_T_DATASHEET), ('description', p.FIELD_T_DESCRIPTION)]:
        f.GetField(field).SetText(comp.findtext(key, ''))
    f.SetPath(p.KIID_PATH(comp.find('sheetpath').get('tstamps') + comp.findtext('tstamps')))
    props = {e.get('name'): e.get('value') for e in comp.findall('property')}
    f.SetSheetfile(props['Sheetfile'])
    f.SetSheetname(props['Sheetname'])
    f.SetExcludedFromBOM('exclude_from_bom' in props)
    f.SetOrientationDegrees(angle)
    f.SetPosition(xy(x, y))
    f.Value().SetVisible(False)
    r = f.Reference()
    if at:
        r.SetPosition(xy(*at[:2]))
        r.SetTextAngleDegrees((at[2] if len(at) > 2 else 0) - angle)
    r.SetTextSize(p.VECTOR2I_MM(.9, .9))
    r.SetTextThickness(mm(.15))
    board.Add(f)
    for pad in f.Pads():
        if pad.GetNumber():
            n, node = pins[ref, pad.GetNumber()]
            pad.SetNet(n)
            pad.SetPinFunction(node.get('pinfunction', ''))
            pad.SetPinType(node.get('pintype', ''))


def path(net, layer, width, *pts):
    for a, b in zip(pts, pts[1:]):
        if xy(*a) == xy(*b):
            continue
        t = p.PCB_TRACK(board)
        t.SetLayer(layer)
        t.SetNet(nets[net])
        t.SetWidth(mm(width))
        t.SetStart(xy(*a))
        t.SetEnd(xy(*b))
        board.Add(t)


def via(net, x, y, size=.8, drill=.4):
    v = p.PCB_VIA(board)
    v.SetNet(nets[net])
    v.SetPosition(xy(x, y))
    v.SetWidth(mm(size))
    v.SetDrill(mm(drill))
    v.SetLayerPair(F, B)
    board.Add(v)


def rect(name, x1, y1, x2, y2, net=None, layer=B):
    z = p.ZONE(board)
    z.SetZoneName(name)
    if net:
        if name == 'GND_CTRL_B':
            z.SetAssignedPriority(1)
        z.SetLayer(layer)
        z.SetNet(nets[net])
        z.SetLocalClearance(mm(.35))
        z.SetMinThickness(mm(.25))
        z.SetPadConnection(p.ZONE_CONNECTION_FULL)
        z.SetIslandRemovalMode(p.ISLAND_REMOVAL_MODE_ALWAYS)
    else:
        z.SetIsRuleArea(True)
        z.SetLayerSet(p.LSET.AllCuMask(2))
        z.SetDoNotAllowTracks(True)
        z.SetDoNotAllowVias(True)
        z.SetDoNotAllowZoneFills(True)
        z.SetDoNotAllowPads(True)
    z.AddPolygon(p.VECTOR_VECTOR2I([xy(x1,y1), xy(x2,y1), xy(x2,y2), xy(x1,y2)]))
    board.Add(z)


edge = p.PCB_SHAPE(board)
edge.SetShape(p.SHAPE_T_RECT)
edge.SetStart(xy(0, 0))
edge.SetEnd(xy(W, H))
edge.SetLayer(p.Edge_Cuts)
edge.SetWidth(mm(.1))
board.Add(edge)
for i, (x, y) in enumerate([(5,5), (259,5), (259,175), (5,175)], 1):
    part(f'H{i}', x, y, at=(x, y + (4.6 if y < 90 else -4.6)))
    # NPTH clearance is set separately in the project rules.

RAW, NEG, PROT, OUT = 'PV_POS_RAW', 'PV_NEG', 'PV_PROT_POS', 'PV_OUT_POS'
GND = 'GND_LOGIC'
ROWS = [43, 81, 119]
COLS = [26, 78, 130, 182]
path(RAW, B, 10, (15.96,26), (206,26))
path(NEG, B, 10, (15.96,154), (199.8,154))

# Power flows along F.Cu columns and across B.Cu rows. Every transition uses
# six 1.0/0.5 mm vias in the overlap. No signal via shares a power transition.
for c, x in enumerate(COLS, 1):
    for r, dx in [(1,-7.5),(2,7.5),(3,7.5),(4,-7.5)]:
        k = f'{r}{c}'
        top = r <= 2
        a = x + dx
        j, d, s = (6,17.5,1) if top else (174,162.5,-1)
        part('J'+k, a, j, 180 if top else 0, (a, j+s*5.4))
        label('+' if top else '-', a-3.75, j+s*5.4, 1.25)
        label('-' if top else '+', a+3.75, j+s*5.4, 1.25)
        part('D'+k, a-s*2.54, d, 0 if top else 180, (a, d+s*3.1))
        for pin, n in [(a-s*2.54, RAW if r == 1 else f'N{r-1}{c}'),
                       (a+s*2.54, NEG if r == 4 else f'N{r}{c}')]:
            path(n, F, 6 if n in (RAW,NEG) else 3, (pin,j),(pin,d))
            if n in (RAW,NEG):
                path(n, B, 6, (pin,d),(pin,d+s*8.5))
    path(f'N2{c}', F, 4, (x+10.04,17.5),(x+10.04,162.5))
    for r, y in enumerate(ROWS, 1):
        n = f'N{r}{c}'
        u, v = x + (10.04 if r == 2 else 0), y-6
        if r != 2:
            d, s = (17.5,1) if r == 1 else (162.5,-1)
            path(n,F,3,(x-4.96,d),(x+4.96,d))
            path(n,F,4,(x,d),(x,v+s*1))
        for dx in (-1.25,0,1.25):
            for dy in (-.7,.7):
                via(n,u+dx,v+dy,1,.5)
        for sign in (-1,1):
            if not 1 <= c + sign <= 4:
                continue
            q = x + sign*19
            path(n,B,4,(u,v),(q-sign*2,v),(q,v+2),(q,y-3))
            # Taper for 2.54 mm TO-220 pitch. Keep 0.50 mm to G and S.
            path(n,B,2.5,(q,y-3),(q,y-1.7))

# Nine identical switch cells, gate outward, source inward, drain tabs opposed.
for row, y in enumerate(ROWS):
    for col, x in enumerate([52,104,156]):
        k = f'{row+1}{col+1}'
        local = 'SW_S'+k+'/'
        src = local+'SRC_COMMON'
        drv = local+'GATE_DRV'
        ctrl = 'SW_CTRL_'+k
        for side, digit, sign in [('A','1',-1),('B','2',1)]:
            angle = 0 if sign < 0 else 180
            gate = local+'GATE_'+side
            q = x+7*sign
            g, s = q+sign*2.54, q-sign*2.54
            part('Q'+k+digit,q,y,angle,(q,y-3.6))
            part('CGS'+side+k,x+sign*7.94,y+4.6,angle,(x+sign*14,y+4.6))
            part('RG'+side+k,x+sign*6,y+8.8,180-angle,(x+sign*12,y+8.8))
            path(gate,F,.5,(g,y),(g,y+4.6),(g,y+6.86),(x+sign*7.6,y+8.8))
            path(src,F,.6,(s,y),(s,y+2.72),(x+sign*6.34,y+4.6))
            path(drv,F,.5,(x+sign*4.4,y+8.8),(x+sign*2.6,y+7),(x,y+7))
        path(src,B,3.2,(x-3.8,y),(x+3.8,y))
        rect('SRC_S'+k,x-10.5,y+2,x+10.5,y+11.4,src)
        path(src,B,1,(x,y),(x,y+4))
        part('U'+k,x,y+12,90,(x+5,y+12.4))
        path(drv,F,.5,(x-1.27,y+8.8),(x-1.27,y+7))
        path(src,F,.5,(x+1.27,y+8.8),(x+1.27,y+10.4))
        via(src,x+1.27,y+10.4)
        part('R'+k+'1',x-6,y+15.2,0,(x-11.4,y+15.2))
        part('R'+k+'2',x-6,y+19.2,0,(x-12.8,y+19.2))
        part('D'+k+'1',x+1,y+19.2,180,(x+6.7,y+19.2))
        label('S'+k,x+10.5,y+14,1.6)
        label('G D S',x-7,y-5.6,.9)
        label('S D G',x+7,y-5.6,.9)
        path(local+'OPTO_ANODE',F,.35,(x-4.4,y+15.2),(x-1.27,y+15.2))
        path(local+'LED_ANODE',F,.35,(x-4.4,y+19.2),(x-.55,y+19.2))
        path(GND,F,.6,(x+1.27,y+15.2),(x+1.27,y+16.8),(x+2.55,y+18.08),
             (x+2.55,y+19.2),(x+2.55,y+21.4))
        via(GND,x+2.55,y+21.4)
        path(ctrl,F,.35,(x-7.6,y+15.2),(x-7.6,y+19.2),(x-9.6,y+19.2))
        via(ctrl,x-9.6,y+19.2)
        i = 3*row+col
        lane = y+16+col
        dest = 122+2.54*([4,5,6,7,16,17,18,19,20][i]-1)
        turn = 218-i*1.25
        path(ctrl,B,.3,(x-9.6,y+19.2),(x-9.6,lane+.7),(x-8.9,lane),
             (turn-3,lane),(turn,lane+3),(turn,dest-4),(turn+4,dest),(228,dest))
    rect('GND_ROW_'+str(row+1),35,y+13,208,y+26,GND)
    via(GND,207,y+22)


# Right hand power bay. J51 is a positive-side loop through the remote shunt.
part('F1',219,26,0,(219,19.5))
part('D50',240.5,34.62,-90,(236,36))
part('J51',256,18.81,90,(247.8,18.81))
part('J50',256,42.81,90,(247.8,42.81))
label('VIN-',246,15)
label('VIN+',246,22.62)
label('OUT +',246,39)
label('OUT -',246,46.62)
label('J51   /   INA228 SHUNT',229,9,1.15)
label('J50   /   SUOER PV',249,54,1.15)
label('HOLD',219,32.8)
label('HOLD',235,33.5)
label('RAW',205,14.4)
label('PROT',235,11.4)
label('PV-',214,41.9)
label('GND',213,82.5)
label('3V3',210,73)
label('SDA',227.62,78.2,.85)
label('SCL',224.2,78.2,.85)
path(PROT,B,8,(232,26),(238,26),(241.38,22.62),(251,22.62))
path(PROT,B,6,(251,22.62),(256,22.62))
path(PROT,B,6,(238,26),(240.5,27))
path(OUT,F,6,(256,15),(250,15),(246,19),(246,35),(250,39),(256,39))
path(NEG,F,10,(199.8,154),(199.8,57),(210.18,46.62),(245,46.62))
path(NEG,F,6,(245,46.62),(256,46.62))
path(NEG,F,6,(240.5,46.62),(240.5,42.24))
for i in range(4):
    for j in range(4):
        via(NEG,199.8+1.65*(i-1.5),154+1.65*(j-1.5),1,.5)
part('TP1',205,19,0,(205,16.6))
part('TP2',235,16,0,(235,13.5))
part('TP3',214,46.62,0,(214,44))
path(RAW,F,6,(205,19),(206,26))
path(PROT,F,6,(232,26),(235,16))

# Star and sense. Two low-current taps on PWR_MAIN are audited separately.
part('NT1',222.54,61.5,-90,(218.7,61.5))
part('J3',220,66,90,(215,66))
path(NEG,F,.6,(222.54,46.62),(222.54,60.1))
path(GND,F,.6,(222.54,62.5),(222.54,66))
path(PROT,B,.3,(232.7,26),(232.7,66))
label('6  PV!',238,66,1.2)
label('1  3V3',214,68.5)
label('INA228   /   J3',234,58,1.2)
for pin, signal in enumerate(('GND','SCL','SDA','ALT'), 1):
    label(signal,220+2.54*pin,69.9,.85,90)
part('C1',218.4,73,0,(218.4,75))
part('TP4',213,80,0,(213,77.8))
part('TP5',213,73,0,(213,70.8))
part('TP6',227.62,74,0,(227.62,76.2))
part('TP7',224.2,74,0,(224.2,76.2))
path('3V3',F,.5,(220,66),(220,68),(216.8,71.2),(216.8,73),(213,73))
path('3V3',B,.5,(220,66),(220,119),(223,122),(228,122),(228,124.54))
path('I2C_SCL',F,.3,(225.08,66),(225.08,73.12),(224.2,74),(214,84.2),
     (214,151.56),(220,157.56),(228,157.56))
path('I2C_SDA',F,.3,(227.62,66),(227.62,74),(216,85.62),(216,143.94),
     (222,149.94),(228,149.94))
path('INA_ALERT',F,.3,(230.16,66),(230.16,74),(218,86.16),(218,133.78),
     (224,139.78),(228,139.78))
part('J1',228,122,0,(224.5,122))
part('J2',250.86,122,0,(254.5,122))
rect('ESP32_ANT',223,96,256,120)
label('ANTENNA',239.43,111,1.3)
label('NO COPPER',239.43,114,.9)
label('ESP32-S3',239.43,140,1.5,90)
label('22.86 mm',243,140,1,90)
label('USB   /   5V',239.43,177,1.2)
label('PV   4 x 4     /     R9',239.4,83,2)
label('REVIEW ONLY',239.4,88,1.1)
label('2 LAYERS     /     2 oz',239.4,91,.9)
rect('GND_CTRL_F',206.5,57,261,179,GND,F)
rect('GND_CTRL_B',208,57,261,179,GND,B)
for x,y in [(211,57.9),(211,82),(211,120),(215,174),
            (221,92),(254,130),(254,162),(234,169)]:
    via(GND,x,y)
# Scale checks outside the PCB on the assembly print only.
for a, b in [((0,-5),(50,-5)),((0,-6),(0,-4)),((50,-6),(50,-4))]:
    line = p.PCB_SHAPE(board)
    line.SetShape(p.SHAPE_T_SEGMENT)
    line.SetStart(xy(*a))
    line.SetEnd(xy(*b))
    line.SetWidth(mm(.16))
    line.SetLayer(p.Dwgs_User)
    board.Add(line)
label('50 mm',55,-5,1.25,layer=p.Dwgs_User)
label('PV 4x4   /   R9     +     264 x 180 mm     +     A4    1:1    100%     +     REVIEW ONLY',189,-5,1.45,layer=p.Dwgs_User)
assert placed == set(parts), set(parts)-placed
assert p.SaveBoard(str(output.resolve()), board, True)

# KiCad 10 SWIG does not expose the stackup item setters.
data = output.read_text(encoding='utf-8')
stack = """(stackup
    (layer "F.SilkS" (type "Top Silk Screen"))
    (layer "F.Paste" (type "Top Solder Paste"))
    (layer "F.Mask" (type "Top Solder Mask") (thickness 0.01))
    (layer "F.Cu" (type "copper") (thickness 0.07))
    (layer "dielectric 1" (type "core") (thickness 1.44) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
    (layer "B.Cu" (type "copper") (thickness 0.07))
    (layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.01))
    (layer "B.Paste" (type "Bottom Solder Paste"))
    (layer "B.SilkS" (type "Bottom Silk Screen"))
    (copper_finish "None") (dielectric_constraints no))"""
assert '(stackup' not in data and data.count('(setup') == 1
output.write_text(data.replace('(setup', '(setup\n'+stack), encoding='utf-8', newline='\n')
