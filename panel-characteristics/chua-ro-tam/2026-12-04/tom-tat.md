# Số liệu đo tấm PV, 04/12/2026

Bảng đã chắt lọc: chỉ giữ các số dùng được. Số liệu thô, kể cả các điểm đã bỏ và lý do bỏ, xem [`so-lieu-tho.csv`](so-lieu-tho.csv) (lượt 12:42 là `nóng 2`). File thô dùng định dạng cũ, mỗi dòng một số đọc, có trước [quy ước hiện tại](../../README.md#định-dạng-csv).

- Mục B (đường I–V), đo ở TP.HCM, chưa ghi số tấm.
- **Đồng hồ V kẹp ở hai đầu tải**, không phải ở cực tấm (nhóm xác nhận 07/12); dây khoảng 50 cm. Áp tại cực tấm cao hơn số ghi một khoảng bằng I × (điện trở dây và đồng hồ A).
- Voc, Isc chỉ đo ở đầu lượt, không đo theo từng điểm.

## 1. Voc, Isc

| Lượt | Giờ | T mặt sau (°C) | Voc (V) | Isc (A) | Ghi chú |
|---|---|---|---|---|---|
| Mát | – | – | 8,55 | – | Báo ngày 04/12 |
| **Nóng** | 12:42 | 60 | **8,02–8,03** | **2,21** | Phơi nắng từ 10:45; Isc đo đầu lượt |

## 2. Đường I–V, lượt nóng 12:42 (mặt sau 60 °C)

| Điểm | R tải (Ω) | V (V) | I (A) | P (W) | V/I (Ω) |
|---|---|---|---|---|---|
| Voc | hở mạch | 8,025 | 0 | 0 | – |
| 1 | 15 | 7,41 | 0,47 | 3,48 | 15,77 |
| 2 | 10 | 7,12 | 0,69 | 4,91 | 10,32 |
| 3 | 6,8 | 6,69 | 0,96 | 6,42 | 6,97 |
| 6 | 6 | 6,24 | 1,02 | 6,36 | 6,12 |
| 7 | 5 | 5,88 | 1,15 | 6,76 | 5,11 |
| 8 | 4,7 | 5,80 | 1,22 | 7,08 | 4,75 |
| **9** | **3,75** | **5,39** | **1,42** | **7,65** | 3,80 |
| 10 | 3,2 | 4,70 | 1,47 | 6,91 | 3,20 |
| Isc | ngắn mạch | ≈ 0 | 2,21 | 0 | – |

Không dùng:

- Điểm 4 (6 Ω; 6,42 V; 2,20 A): cắm nhầm thành đo Isc.
- Điểm 5 (ghi 6 Ω; 6,23 V; 1,90 A): V/I = 3,28 Ω, không khớp tải nào; nghi 6,8 Ω còn nối song song.
