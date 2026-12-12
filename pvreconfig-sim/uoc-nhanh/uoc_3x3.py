"""Ước nhanh 3x3 dưới PWM: max(SP, TCT) hơn giữ TCT bao nhiêu, trên 512 kiểu che.

Chỉ so 2 trong 16 trạng thái (SP, TCT), nên là cận dưới của mức lợi đổi cấu hình.
Chạy:  py -I uoc_3x3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from duong_do import DUONG, VBP, GSH, ISC

vg = np.linspace(0, 9, 3000)
ig = np.linspace(0, 3 * ISC, 4000)


def V_of_I(Isum):            # Isum(vg) giảm dần -> V(i); vượt Isc thì bypass
    return np.where(ig > Isum[0], -VBP, np.interp(-ig, -Isum, vg))


def I_at(Vsum, Vbat):
    return np.interp(-Vbat, -Vsum, ig)


def uoc(f, Vbat):
    c = {g: f(g, vg) for g in (1.0, GSH)}
    mod = {g: V_of_I(c[g]) for g in c}
    row = {k: V_of_I(k * c[GSH] + (3 - k) * c[1.0]) for k in range(4)}   # hàng TCT: 3 tấm song song
    col = {k: k * mod[GSH] + (3 - k) * mod[1.0] for k in range(4)}       # cột SP: 3 tấm nối tiếp
    gains = []
    for b in range(512):
        s = np.array([(b >> j) & 1 for j in range(9)]).reshape(3, 3)
        pt = Vbat * I_at(sum(row[k] for k in s.sum(1)), Vbat)
        ps = Vbat * sum(min(I_at(col[k], Vbat), ISC) for k in s.sum(0))
        gains.append(max(ps / pt - 1, 0) if pt > 0 else 0)
    g = np.array(gains)
    pm = (vg * c[1.0]).max()
    p_tct = np.interp(Vbat / 3, vg, vg * c[1.0]) / pm
    p_sp1 = np.interp((Vbat + VBP) / 2, vg, vg * c[1.0]) / pm
    return g, p_tct, p_sp1


def in_dong(ten, Vbat, f):
    g, a, b = uoc(f, Vbat)
    print(f"{ten:32s} {Vbat:4.1f} V | tam o Vbat/3: {a*100:3.0f}% Pmax, o (Vbat+Vbp)/2: {b*100:3.0f}% Pmax | "
          f"loi TB {g.mean()*100:4.1f}%, >5% o {np.mean(g > 0.05)*100:4.1f}% kieu, max {g.max()*100:4.1f}%", flush=True)


if __name__ == '__main__':
    print("3x3, tam nong, max(SP,TCT) so voi giu TCT")
    for ten, f in DUONG.items():
        in_dong(ten, 13.0, f)
    print("\nTheo ap pin, duong do (ti le nang):")
    for vb in (12.0, 12.5, 13.0, 13.5, 14.3):
        in_dong('do 09/12, ti le nang', vb, DUONG['do 09/12, ti le nang'])
