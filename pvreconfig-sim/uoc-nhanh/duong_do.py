"""Đường I-V đo của tấm thật và các dạng đường cong dùng chung cho các script ước nhanh.

Ước nhanh bằng Python (không phải sim MATLAB): mỗi tấm là một đường I(V), có diode bypass
sụt cố định VBP; tấm bị che nhận GSH lần nắng. Xem README.md cùng thư mục.
"""
import csv
import os
import numpy as np
from scipy.special import lambertw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DIEM = os.path.join(ROOT, 'panel-characteristics', 'tam-1', '2026-12-09', 'diem.csv')

NS = 12            # số cell nối tiếp
T_DO = 54.0        # °C, mặt sau trung bình lượt 20261209-1
VBP = 0.52         # V, sụt trên diode bypass (như sim MATLAB)
GSH = 0.3          # tấm bị che nhận 300 W/m² (như run_exhaustive)
ISC = 2.05         # A, Isc quy chiếu của lượt 20261209-1
VT = 1.380649e-23 * (273.15 + T_DO) / 1.602177e-19

# Hai nghiệm khớp 1 diode (khop_1diode.py, 09/12/2026), ở 54 °C, Isc 2,05 A
FIT_A = dict(Iph=2.239, I0=9.55e-6, n=2.0, Rs=1.044, Rsh=11.7)    # n <= 2: rò lớn, Rs lớn
FIT_B = dict(Iph=2.053, I0=0.0881, n=7.48, Rs=0.011, Rsh=1000.0)  # n tự do: diode mềm, không rò


def doc_diem(path=DIEM):
    """Đọc diem.csv (ghi theo hàng). Trả V, I quy về Isc = ISC, kèm điểm Isc (0 V) và Voc (0 A)."""
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = {r[0]: r[1:] for r in csv.reader(f) if r}
    num = lambda k: np.array([float(x) for x in rows[k]])
    V, I, voc = num('V (V)'), num('I (A)'), num('Voc (V)')
    isc_tb = (num('Isc (A)') + num('Isc sau (A)')) / 2
    Iq = I * ISC / isc_tb
    V = np.concatenate(([0.0], V, [voc.mean()]))
    Iq = np.concatenate(([ISC], Iq, [0.0]))
    o = np.argsort(V)
    return V[o], Iq[o]


def i_1diode(V, Iph, I0, n, Rs, Rsh):
    """Dòng mô hình 1 diode (nghiệm tường minh qua Lambert W), cắt ở 0."""
    a = n * NS * VT
    arg = np.minimum(Rsh * (Rs * Iph + Rs * I0 + V) / (a * (Rs + Rsh)), 700)
    x = Rs * I0 * Rsh / (a * (Rs + Rsh)) * np.exp(arg)
    return np.maximum((Rsh * (Iph + I0) - V) / (Rs + Rsh) - a / Rs * np.real(lambertw(x)), 0)


# Mỗi "đường" là hàm f(g, vg) -> I trên lưới áp vg, g = tỉ lệ nắng (1 = nắng của lượt đo)
def duong_do(kieu='ti-le'):
    """Nội suy thẳng đường đo. Nắng yếu: 'ti-le' = dòng nhân g; 'ro' = coi phần mềm là rò 12 Ω
    (dòng rò không đổi theo nắng). Hai cách dựng tay để bao, không phải mô hình khớp."""
    V, I = doc_diem()
    voc = V[-1]
    def f(g, vg):
        base = np.interp(vg, V, I)
        if kieu == 'ro':
            return np.maximum(g * (base + vg / 12) - vg / 12, 0) * (vg < voc)
        return g * base
    return f


def duong_diode(Voc, a=0.42):
    """Đường 1 diode lý tưởng (Rs = 0, Rsh vô cùng), Isc = ISC; dùng để dựng lại mô hình nhãn
    (Voc nóng 6,3 V) và giả định 01/12 (Voc nóng 7,8 V, Vmp/Voc 0,833) để hiệu chỉnh cách ước."""
    def f(g, vg):
        voc = Voc + a * np.log(g)
        return np.maximum(g * ISC * (1 - np.expm1(vg / a) / np.expm1(voc / a)), 0)
    return f


def duong_khop(p):
    """Đường theo bộ thông số khớp (FIT_A / FIT_B); nắng yếu: Iph nhân g, các thông số khác giữ."""
    def f(g, vg):
        return i_1diode(vg, g * p['Iph'], p['I0'], p['n'], p['Rs'], p['Rsh'])
    return f


DUONG = {
    'nhan (Voc nong 6,3 V)': duong_diode(6.3),
    'gia dinh 01/12 (Voc nong 7,8 V)': duong_diode(7.8),
    'do 09/12, ti le nang': duong_do('ti-le'),
    'do 09/12, ro 12 ohm': duong_do('ro'),
    'khop A (n 2, Rsh 11,6)': duong_khop(FIT_A),
    'khop B (n 7,5)': duong_khop(FIT_B),
}
