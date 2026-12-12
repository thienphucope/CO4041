"""Khớp mô hình 1 diode cho lượt 20261209-1 (tấm 1, nóng, vuông góc), rồi so hai nghiệm ở nắng yếu.

Chạy:  py -I khop_1diode.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import least_squares
from duong_do import doc_diem, i_1diode, NS, VT

V, I = doc_diem()


def khop(nmax):
    def res(p):
        Iph, lI0, n, Rs, Rsh = p
        return i_1diode(V, Iph, np.exp(lI0), n, Rs, Rsh) - I
    best = None
    for n0 in (1.0, 1.5, 2.0, 3.0):
        if n0 >= nmax:
            continue
        for Rs0 in (0.05, 0.3, 0.8):
            p0 = [2.06, np.log(2.05 / np.expm1(V[-1] / (n0 * NS * VT))), n0, Rs0, 12]
            r = least_squares(res, p0, bounds=([1.9, -60, 0.8, 0.001, 1], [2.3, 0, nmax, 3, 1000]))
            if best is None or r.cost < best.cost:
                best = r
    Iph, lI0, n, Rs, Rsh = best.x
    return dict(Iph=Iph, I0=np.exp(lI0), n=n, Rs=Rs, Rsh=Rsh), res(best.x)


vv = np.linspace(0, 8.3, 4000)
kq = {}
for ten, nmax in (('A (n <= 2)', 2.0), ('B (n <= 12)', 12.0)):
    p, e = khop(nmax)
    kq[ten] = p
    i = i_1diode(vv, **p); P = vv * i; k = P.argmax()
    print(f"{ten}: Iph {p['Iph']:.3f} A, I0 {p['I0']:.3g} A, n {p['n']:.2f}, Rs {p['Rs']:.3f} ohm, Rsh {p['Rsh']:.1f} ohm")
    print(f"   sai so I: RMS {np.sqrt(np.mean(e**2))*1000:.0f} mA, max {np.abs(e).max()*1000:.0f} mA;",
          " ".join(f"{v:.2f}V:{d*1000:+.0f}" for v, d in zip(V, e)))
    print(f"   Pmax {P[k]:.2f} W tai {vv[k]:.2f} V, {i[k]:.2f} A")

print("\nSo hai nghiem o nang yeu (Iph nhan g, thong so khac giu):")
for g in (1.0, 0.7, 0.42):
    for ten, p in kq.items():
        q = dict(p, Iph=g * p['Iph'])
        i = i_1diode(vv, **q); P = vv * i; k = P.argmax()
        voc = vv[np.argmax(i <= 1e-4)]
        at = " ".join(f"{v}V:{np.interp(v, vv, i):.2f}A" for v in (3.0, 4.5, 6.0))
        print(f"  nang {g*100:3.0f}% {ten:11s}: Isc {i[0]:.2f} A, Voc {voc:.2f} V, "
              f"Pmax {P[k]:.2f} W tai {vv[k]:.2f} V | {at}")
