"""Run with KiCad 10 Python from repo root. Read the committed PhucPhan models."""
import ctypes as c
import csv
import itertools
import os
from pathlib import Path
import re
import struct
import subprocess
import sys

BIN = Path(sys.executable).parent
os.add_dll_directory(str(BIN))
dll = c.CDLL(str(BIN / 'ngspice.dll'))
log = []


@c.CFUNCTYPE(c.c_int, c.c_char_p, c.c_int, c.c_void_p)
def notify(msg, *_):
    log.append(msg.decode(errors='replace'))
    return 0


@c.CFUNCTYPE(c.c_int, c.c_int, c.c_bool, c.c_bool, c.c_int, c.c_void_p)
def on_exit(status, *_):
    log.append('Exit code %d' % status)
    return 0


class Vec(c.Structure):
    _fields_ = [('name', c.c_char_p), ('kind', c.c_int), ('flags', c.c_short),
                ('real', c.POINTER(c.c_double)), ('complex', c.c_void_p), ('size', c.c_int)]


dll.ngSpice_Init(notify, None, on_exit, None, None, None, None)
dll.ngGet_Vec_Info.restype = c.POINTER(Vec)
cmd = dll.ngSpice_Command
cmd(b'set noaskquit')
cmd(b'set nomoremode')
cmd(b'version')
print(next((s for s in log if 'ngspice-' in s),'ngspice'))


def simulate(deck, names):
    log.clear()
    cards = [x.encode() for x in deck.splitlines() if x.strip() and not x.startswith('*')]
    dll.ngSpice_Circ((c.c_char_p * (len(cards)+1))(*cards, None))
    cmd(b'run')
    if any(re.search('fatal|error|aborted|too small|unknown|unrecognized', x, re.I) for x in log):
        cmd(b'destroy all')
        cmd(b'remcirc')
        raise ValueError(log[-2:])
    result = []
    for name in names.split():
        ptr = dll.ngGet_Vec_Info(name.encode())
        if not ptr:
            raise ValueError((name, log[-10:]))
        v = ptr.contents
        result.append(v.real[:v.size])
    cmd(b'destroy all')
    cmd(b'remcirc')
    return result


def read(file):
    return subprocess.check_output(['git', 'show', '2ac185e:kicad/simulation/' + file])


# E3: coefficient 0.151 multiplies x1*x2 in POLY(2).
mos = read('stp55nf06l.lib').decode().replace(
    'E3  8 13 POLY(2) 6 8 6 12 0 0 0 0  0.151', 'B3 8 13 V=0.151*V(6,8)*V(6,12)')
# D2 is 13 identical diodes in series in the LTspice model.
driver = read('VOM1271_miller.lib').decode().replace('PD n=13', 'PD').replace(
    'N=1.7321 RS=16', 'N=22.5173 RS=208')


def miller(r, cap, ind, rise, step, roff, dt=0.5, temp=25, floating=False):
    src = 's' if floating else '0'
    drv = driver.replace('Roff=20k', f'Roff={roff}')
    net = f"""Miller
{mos}
{drv}
Xdrv 0 0 ctrl {src} VOM1271_MILLER
V1 step 0 PULSE(0 {step} 0.1u {rise}n {rise}n 15u 40u)
V2 d2 0 {0 if floating else 15}
Rload step d1 5
"""
    for i in [1, 2]:
        net += f"""L{i} ctrl j{i} {ind}n
Rg{i} j{i} g{i} {r}
Xq{i} d{i} g{i} {src} STP55NF06L
"""
        if cap:
            net += f'C{i} g{i} {src} {cap}n\n'
    if floating:
        net += 'Rsrc s 0 1G\n.ic v(s)=0\n'
    net += f""".temp {temp}
.options method=gear reltol=.001 abstol=10n vntol=10u chgtol=1e-13
.save time v(g1) v(g2) v(d1) {'v(s)' if floating else ''}
.tran {dt}n 3u 0 {dt}n
.end"""
    t, a, b, d, *s = simulate(net, 'time g1 g2 d1' + (' s' if floating else ''))
    if s:
        assert abs(s[0][0]) < .001 and max(abs(x) for x in s[0]) < 2
        a, b = [[x-y for x, y in zip(vec, s[0])] for vec in (a, b)]
    assert t[-1] > 2.99e-6 and abs(a[0])+abs(b[0]) < .01 and abs(d[-1]-step) < .1
    # Reversal of the gate-to-gate difference following the rising ramp.
    end = 1e-7 + rise*1e-9
    reverse = max([0.] + [v-u for x,u,v in zip(t,a,b) if end <= x < end+400e-9])
    return max(a), max(b), min(a), min(b), reverse


def switching(r, cap, voltage=5, resistor=270, shared=0, stop='20m'):
    drv = driver.replace('Roff=20k', 'Roff=1')
    net = f"""Switching
{mos}
{drv}
Vp vp 0 PULSE(0 {voltage} 1m 10u 10u 25m 40m)
Rled vp led {resistor}
Xdrv led 0 ctrl s VOM1271_MILLER
Vbus bus 0 25.65
Rload bus d1 4.75
R1 ctrl g1 {r}
R2 ctrl g2 {r}
Xq1 d1 g1 s STP55NF06L
Xq2 0 g2 s STP55NF06L
"""
    if cap:
        net += f'C1 g1 s {cap}n\nC2 g2 s {cap}n\n'
    if shared:
        net += f'Cx ctrl s {shared}n\n'
    net += f""".temp 25
.options method=gear reltol=.001 abstol=1n chgtol=1e-13
.save time v(g1) v(g2) v(s) v(d1) i(Vp)
.tran 2u {stop} 0 2u
.end"""
    t, a, b, s, d, led = simulate(net,'time g1 g2 s d1 vp#branch')
    return measures(t, [min(u,v)-w for u,v,w in zip(a,b,s)],d, -min(led))


def measures(t, g, d, led):
    def first(y, level):
        return next((1e3*(x-.001) for x,v in zip(t,y) if x>=.001 and v>=level), None)
    current = [(25.65-x)/4.75 for x in d]
    power = [v*i for v,i in zip(d,current)]
    first5 = first(g,5)
    assert first5 is not None
    energy = sum((v+w)*.5*(y-x)*1000 for x,y,v,w in zip(t,t[1:],power,power[1:])
                 if .001 <= x < .001+first5*1e-3)
    return (led*1000, first(current,4.86),first5,energy,max(g))


def raw(file, cols):
    data = read(file+'.raw')
    header, binary = data.split('Binary:\n'.encode('utf-16-le'))
    head = header.decode('utf-16-le')
    names = [line.split()[1].lower() for line in head.split('Variables:')[-1].splitlines() if line.strip()]
    indices = [names.index(n) for n in cols.split()]
    pts = struct.iter_unpack('<d%df'%(len(names)-1),binary)
    return [[row[i] for i in indices] for row in pts]


def reference():
    off = raw('03_miller_coupling_mitigation', 'time v(g1_no) v(g2_no) v(g1_ok) v(g2_ok)')
    print('LTspice off',len(off),[max(v) for v in list(zip(*off))[1:]])
    on = raw('04_extra_checks_ton_Rgs_LED','time v(g_4a) v(src_4a) v(d1_4a) i(r_led_4a)')
    cut = next(i for i in range(1,len(on)) if on[i][0]<on[i-1][0])
    for step in [on[:cut],on[cut:]]:
        t,g,s,d,led = zip(*step)
        print('LTspice on',measures(t,[x-y for x,y in zip(g,s)],d,-min(led)))



def write_csv(name, rows):
    with (Path(__file__).parent / name).open('w',newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        for row in rows:
            writer.writerow([round(v,6) if isinstance(v,float) else v for v in row])


def main():
    reference()
    for sh in [.001, 4.7]:
        print('Matching original 4A', sh, switching(100,0,3.2,180,sh))
    cases = [
        # L in nH, edge in ns, drive step in V, assumed driver off resistance, temp, floating pair
        (5, 100, 34.2, 20000, 25, False),
        (50, 100, 34.2, 20000, 25, False),
        (5, 100, 17.1, 20000, 25, False),
        (5, 100, 34.2, 1, 25, False),
        (5, 100, 34.2, 20000, 25, True),
        (5, 100, 17.1, 20000, 25, True),
        (5, 20, 34.2, 20000, 25, False),
        (5, 1000, 34.2, 20000, 25, False),
        (5, 100, 34.2, 20000, 85, False),
        (50, 20, 34.2, 20000, 25, False),
    ]
    rows = [['Rg_ohm','Cgs_each_nF','L_each_nH','rise_ns','step_V','Roff_ohm','temp_C',
             'floating_D2_zero','dt_max_ns','G1_max_V','G2_max_V','G1_min_V','G2_min_V','reverse_diff_V','peak_V']]
    times = [['Rg_ohm','Cgs_each_nF','IF_mA','t4.86A_ms','t5V_ms','energy_to5V_mJ','max_gate_V']]
    for r, cap in itertools.product([.1,10,22,33,100],[0,1,2.2,4.7]):
        print(r,cap,flush=True)
        times.append([r,cap,*switching(r,cap)])
        for ind,rise,step,roff,temp,floating in cases:
            dts = [.5,.25] if (ind,rise,step,roff,temp,floating)==cases[0] else [.5]
            for dt in dts:
                try:
                    result = miller(r,cap,ind,rise,step,roff,dt,temp,floating)
                except ValueError as err:
                    if 'Timestep too small' not in str(err):
                        raise
                    print('Retry with 0.2 ns', r,cap,ind,rise,step,roff,temp,floating)
                    dt = .2
                    result = miller(r,cap,ind,rise,step,roff,dt,temp,floating)
                rows.append([r,cap,ind,rise,step,roff,temp,int(floating),dt,*result,max(result[:2])])
    assert len(rows)==221
    write_csv('miller.csv',rows)
    write_csv('turn-on.csv',times)
    print(len(rows)-1,'Miller runs and',len(times)-1,'turn-on runs')



if __name__ == '__main__':
    main()
