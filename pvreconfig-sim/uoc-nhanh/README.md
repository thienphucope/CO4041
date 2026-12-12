# Ước nhanh bằng Python theo đường I–V đo (09/12/2026)

Đây là ước nhanh, **không phải sim MATLAB chính thức**. Mục đích: xem với đường I–V đo của tấm thật thì 3x3 và 4x4 còn lợi khi đổi cấu hình hay không, trước khi viết script khớp mô hình vào MATLAB và chạy lại quét đủ. Kết quả và cách đọc ghi ở [`docs/progress/undone/11-phan-hoa-cau-hinh.md`](../../docs/progress/undone/11-phan-hoa-cau-hinh.md) (mục 09/12) và [`03-xac-nhan-thong-so.md`](../../docs/progress/undone/03-xac-nhan-thong-so.md) (mục khớp 1 diode).

## File

| File | Nội dung |
|---|---|
| `duong_do.py` | Đọc `panel-characteristics/tam-1/2026-12-09/diem.csv` (lượt `20261209-1`, nóng, vuông góc), quy I về Isc 2,05 A. Các dạng đường dùng chung: nhãn, giả định 01/12, đường đo (2 cách dựng nắng yếu), hai nghiệm khớp A, B |
| `khop_1diode.py` | Khớp mô hình 1 diode (Lambert W). A: n ≤ 2; B: n tự do. So A, B ở nắng 100 / 70 / 42 % |
| `uoc_3x3.py` | 3x3, 512 kiểu che: max(SP, TCT) so với giữ TCT, ở 13 V và dải 12–14,3 V |
| `uoc_4x4.py` | 4x4, mạng 9 công tắc, đủ 2^16 kiểu che: cấu hình tốt nhất trong họ song song–nối tiếp (92/512 trạng thái) so với giữ TCT; kèm lợi theo số tấm che |

Chạy trong thư mục này: `py -I khop_1diode.py`, `py -I uoc_3x3.py`, `py -I uoc_4x4.py` (cần numpy, scipy; mỗi dòng 4x4 khoảng 8 s).

## Giả định

- Mọi tấm dùng chung một đường (tấm 1, mặt sau 52–58 °C); không xét lệch giữa các tấm, không đổi nhiệt độ.
- Bộ sạc PWM ghim áp dàn bằng áp pin (13 V nếu không ghi khác); bỏ qua điện trở dây và công tắc.
- Mỗi tấm có diode bypass sụt cố định 0,52 V. Tấm bị che nhận 30 % nắng (300 W/m², như `run_exhaustive`). 512 hoặc 2^16 kiểu che tính đều trọng số.
- Nắng yếu: đường đo chỉ có ở nắng mạnh nên dựng bằng hai cách tay ("tỉ lệ nắng", "rò 12 Ω") để bao; hai nghiệm khớp A, B thì nhân Iph theo nắng.
- 3x3 chỉ so SP và TCT (2/16 trạng thái), nên là cận dưới. 4x4 dò họ song song–nối tiếp: chia cột thành nhóm cột kề; trong nhóm, ở mỗi tầng đóng hết hoặc mở hết. Trạng thái tạo mạch cầu bị bỏ.

## Hiệu chỉnh cách ước với kết quả MATLAB cũ (tấm nóng, 13 V)

| | Cách ước này | Sim MATLAB |
|---|---|---|
| 3x3, đường nhãn | 0 % | 0 % (16 trạng thái) |
| 3x3, giả định 01/12 (Vmp/Voc 0,833) | +5,3 % (chỉ SP, TCT) | +7,1 % (16 trạng thái) |
| 4x4, đường nhãn | +7,7 %, 25 % kiểu > 5 %, max 52 % | +8,2 %, 27 % kiểu > 5 %, max 49 % (512 trạng thái) |

Đường nhãn và giả định 01/12 ở đây là đường 1 diode lý tưởng dựng lại (Voc nóng 6,3 V và 7,8 V), không phải `pv_module_params.m`.
