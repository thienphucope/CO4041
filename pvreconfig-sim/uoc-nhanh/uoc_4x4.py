"""Ước nhanh 4x4 dưới PWM, mạng 9 công tắc (3 tầng x 3 cặp cột kề), trên đủ 2^16 kiểu che.

Chỉ dò họ cấu hình "song song - nối tiếp": chia 4 cột thành nhóm cột kề nhau; trong một nhóm,
ở mỗi tầng hoặc đóng hết công tắc của nhóm, hoặc mở hết. Họ này có SP, TCT và khoảng 100
trong 512 trạng thái; các trạng thái còn lại tạo mạch cầu nên bỏ qua. Với đường nhãn, họ này
ra gần bằng quét MATLAB đủ 512 trạng thái (+7,7 % so với +8,2 %), xem README.md.
Chạy:  py -I uoc_4x4.py
"""
import os, sys, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from duong_do import DUONG, VBP, GSH, ISC

vg = np.linspace(0, 9, 3000)
ig = np.linspace(0, 4 * ISC, 5000)
vv = np.linspace(-4 * VBP - 0.01, 4 * 8.3, 6000)
TSETS = [T for r in range(4) for T in itertools.combinations((1, 2, 3), r)]   # tầng nối trong nhóm
PARTS = []                                                                    # 8 cách chia cột kề
for cut in itertools.product([0, 1], repeat=3):
    groups, cur = [], [0]
    for j in range(3):
        if cut[j]:
            groups.append(cur); cur = [j + 1]
        else:
            cur.append(j + 1)
    groups.append(cur); PARTS.append(groups)


def uoc(f, Vbat):
    c = {g: f(g, vg) for g in (1.0, GSH)}
    mod = {g: np.where(ig > c[g][0], -VBP, np.interp(-ig, -c[g], vg)) for g in c}
    Istr = {(L, s): np.interp(-vv, -(s * mod[GSH] + (L - s) * mod[1.0]), ig)
            for L in range(1, 5) for s in range(L + 1)}          # I(V) của chuỗi L tấm, s tấm che

    def group_I(cols, T):                                         # dòng của nhóm cột tại Vbat
        cuts = (0,) + T + (4,)
        Vg = np.zeros_like(ig)
        for a, b in zip(cuts[:-1], cuts[1:]):
            Iseg = sum(Istr[(b - a, sum(col[a:b]))] for col in cols)
            Vg += np.interp(-ig, -Iseg, vv)
        return np.interp(-Vbat, -Vg, ig)

    best = {}
    def gbest(cols):
        key = tuple(sorted(cols))
        if key not in best:
            best[key] = group_I(key, ()) if len(key) == 1 else max(group_I(key, T) for T in TSETS)
        return best[key]

    tct_c, k_che, gain, gain_sp = {}, [], [], []
    for b in range(1, 2 ** 16):
        bits = [(b >> j) & 1 for j in range(16)]
        cols = [tuple(bits[4 * r + cc] for r in range(4)) for cc in range(4)]
        key = tuple(sorted(cols))
        if key not in tct_c:
            tct_c[key] = group_I(key, (1, 2, 3))
        it = tct_c[key]
        isp = sum(gbest([cl]) for cl in cols)
        ib = max(it, max(sum(gbest([cols[j] for j in g]) for g in p) for p in PARTS))
        k_che.append(sum(bits)); gain.append(ib / it - 1); gain_sp.append(max(isp / it - 1, 0))
    pm = (vg * c[1.0]).max()
    return (np.array(k_che), np.array(gain), np.array(gain_sp),
            np.interp(Vbat / 4, vg, vg * c[1.0]) / pm)


def in_dong(ten, Vbat, f, theo_k=False):
    t0 = time.time()
    k, g, gsp, ptct = uoc(f, Vbat)
    print(f"{ten:32s} {Vbat:4.1f} V | TCT khong che {ptct*100:3.0f}% Pmax/tam | chi SP/TCT: TB {gsp.mean()*100:4.1f}% | "
          f"ho SP-NT: TB {g.mean()*100:4.1f}%, >5% o {np.mean(g > 0.05)*100:4.1f}% kieu, max {g.max()*100:4.1f}%"
          f"  ({time.time()-t0:.0f} s)", flush=True)
    if theo_k:
        print("      TB theo so tam che k:", " ".join(f"{kk}:{g[k == kk].mean()*100:.1f}" for kk in range(1, 16)), flush=True)


if __name__ == '__main__':
    print("4x4, tam nong, doi cau hinh (ho SP-NT) so voi giu TCT")
    for ten, f in DUONG.items():
        if ten.startswith('gia dinh'):
            continue
        in_dong(ten, 13.0, f, theo_k=True)
    print("\nTheo ap pin:")
    for ten in ('do 09/12, ti le nang', 'khop A (n 2, Rsh 11,6)', 'khop B (n 7,5)'):
        for vb in (12.5, 14.3):
            in_dong(ten, vb, DUONG[ten])
