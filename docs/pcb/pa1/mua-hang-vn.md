# Linh kiện và dự toán PA1 cho dàn 3 × 3

[Bảng tính PA1](du-toan-PA1.xlsx) · [BOM KiCad](bom.csv) · [Vị trí lắp](assembly-map.csv) · [Bản in 1:1](../../../output/pdf/pa1/layout-PA1.pdf) · [Bảng so sánh hai bo](../../../report/final/report.pdf#page=65)

## Phạm vi và giá

Tính cho một bo, chưa có tồn kho. Dùng cùng giá tham khảo ngày 16/12/2026 và tỷ giá 26.000 đ/USD với [bảng PA2](../p10/du-toan-P10.xlsx). Có thể đổi tỷ giá ở C11 và tồn kho ở D15:D27. Với nhóm có nhiều giá trị hoặc kích thước, chỉ nhập số có sẵn dùng đúng cho vị trí cần lắp. Kiểm tra lại đơn giá, số lượng tối thiểu và hàng còn bán trước khi mua. [Khảo sát nhà cung cấp theo mã](../p10/mua-hang-vn.md) dùng để tra nguồn thay thế, có giá và số lượng dự phòng khác.

| Vị trí PA1 | Linh kiện | Lắp | Mua | Thành tiền (đ) |
|---|---|---:|---:|---:|
| Q111, Q112, Q121, Q122, Q211, Q212, Q221, Q222 | [STP55NF06L](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf), TO-220, element14 2101463 | 8 | 10 | 377.000 |
| D11–D13, D21–D23, D31–D33 | [STPS10L60D](https://www.st.com/resource/en/datasheet/stps10l60.pdf), TO-220AC, element14 2353663 | 9 | 10 | 309.400 |
| U11, U12, U21, U22 | [VOM1271T](https://www.vishay.com/docs/83469/vom1271.pdf), SOP-4, element14 2395899 | 4 | 4 | 221.520 |
| J11–J13, J21–J23, J31–J33 | KF301-2, bước 5,08 mm | 9 | 9 | 18.000 |
| J50, J51 | KF7.62-2, bước 7,62 mm | 2 | 2 | 6.400 |
| J1, J2 và J3 | Hai đế 1×22 và một đế 1×6, bước 2,54 mm | 3 | 3 | 12.000 |
| RGA, RGB mỗi kênh | 10 Ω, 1206 | 8 | 8 | 800 |
| R111, R121, R211, R221 | 180 Ω, 1%, 1206 | 4 | 4 | 400 |
| R112, R122, R212, R222 | 1 kΩ, 1%, 1206 | 4 | 4 | 400 |
| CGSA, CGSB mỗi kênh | 1 nF, 1206 | 8 | 8 | 2.400 |
| C1 | 100 nF, 1206 | 1 | 1 | 300 |
| D111, D121, D211, D221 | LED đỏ, 1206 | 4 | 4 | 2.000 |
| F1 | **HOLD**. Dự trù một bộ đế và ống sứ 6×30 mm, trị số trên sơ đồ 15 A | 1 | 1 | 30.000 |
| D50 | **HOLD**. [1.5KE43A](https://www.vishay.com/docs/88301/15ke.pdf), DO-201AD, dự trù | 1 | 1 | 10.000 |
| **Trên bo** | **Chưa gồm gia công PCB** | **66** | **69** | **990.620** |
| Module J1/J2 | ESP32-S3 DevKitC N16R8, 44 chân | 1 | 1 | 120.000 |
| Module J3/J51 | [INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf) với shunt R005, giá dự trù | 1 | 1 | 200.000 |
| **Tổng gồm hai module** | | **68** | **71** | **1.310.620** |

BOM có 78 vị trí. Bảy pad đo TP1–TP7, cầu đồng NT1 và bốn lỗ H1–H4 có sẵn trên PCB. Không cộng các vị trí này vào số lượng mua. Hai dòng HOLD chỉ giữ ngân sách, chưa duyệt mua. Các dòng REVIEW vẫn cần kiểm tra linh kiện thật.

- MOSFET mua lẻ 8 × 2,33 = 18,64 USD. Mua 10 × 1,45 = 14,50 USD.
- Diode mua lẻ 9 × 1,80 = 16,20 USD. Mua 10 × 1,19 = 11,90 USD.
- Bộ kích mua lẻ 4 × 2,13 = 8,52 USD. Lô 10 giá 15,80 USD.
- Với hai module, PA1 thấp hơn PA2 **698.020 đ**. Nếu đặt cùng lúc hai bo, phải tính lại bậc giá và dùng chung phần dư. Chưa gồm công hàn, thuế, giao hàng, [tấm PV 9 V](../khao-sat-tam-pv-3x3.md), Suoer, ắc quy hoặc [thiết bị IoT bổ sung](../../progress/undone/13-du-lieu-suoer-va-acquy.md).

## Kiểm tra trước khi chốt mã

| Nhóm | Đối chiếu trên mẫu |
|---|---|
| Khóa | Kiểm tra chân G–D–S, hướng tab và chiều lắp U11–U22. Mỗi kênh dùng hai MOSFET chung source. Không đổi sang bản FP hoặc D²PAK khi chưa kiểm lại vỏ và nhiệt. |
| Diode và cọc | Kiểm tra chân K nối dương tấm, cọc PV chân 1 âm, chân 2 dương. Đo khe hở thân, thử cáp USB cạnh D31 và xác nhận dòng cho phép của mã cọc mua thực tế. |
| Logic và khối đo | Hai hàng chân DevKit cách 22,86 mm. J1.21 để hở. Xác minh VBUS độc lập trước khi nối J3.6. Hai cực J51 đều nằm trên đường dương. Kiểm tra đường hồi USB và NT1. |
| Bảo vệ | Xác minh điện áp lạnh, giới hạn Suoer, xung, dòng sự cố và khả năng cắt DC. Giữ F1 và D50 ở HOLD. Không nối tắt F1. |

## Dòng và nhiệt

Chạy `addpath grid; stress_3x3_9v();` từ thư mục `pvreconfig-sim`. [Mã tính](../../../pvreconfig-sim/grid/stress_3x3_9v.m) dùng bộ giả định 9 V, 20 W, STPS10L60D ở 25 °C và khóa lý tưởng. [Bảng cực trị](../../../pvreconfig-sim/results/stress_3x3_9v.csv) giữ một ví dụ cho từng cực trị. `shade_mask` đọc từ bit cao nhất theo hàng, 1 là 300 W/m² và 0 là 1.000 W/m². `code` là mã bốn khóa theo [bảng GPIO](states.csv). Không dùng hai cột này thay cho nhau.

| Đại lượng | Cực trị khi sạc | Ở 0 V | Mức khảo sát sau dự phòng 25% |
|---|---:|---:|---:|
| Dòng bus | 7,285 A | 7,332 A | 9,17 A |
| Một khóa | 2,543 A | 2,577 A | 3,23 A |
| Một diode | 3,327 A | 3,428 A | 4,29 A |
| Nhánh tấm và diode | 4,056 A | 4,155 A | 5,20 A |
| Áp khóa mở | 10,991 V | 1,367 V | Cần thêm hở mạch lạnh và xung |

Ở 12,5 V theo NOCT, dùng bóng 92 với mã 11 để kiểm S21, bóng 124 với mã 9 để kiểm D22 và bóng 56 với mã 0 để kiểm tổng nhiệt diode. Điểm 0 V chỉ thuộc phép tính tĩnh. Chưa có đo đạc trên bo. Với R005 ở 9,17 A, sụt áp 45,85 mV vượt dải ±40,96 mV. Khi chọn dải ±163,84 mV vẫn cần xác nhận công suất shunt, tản nhiệt và cọc nối.
