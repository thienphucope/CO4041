# So sánh Compact R8, PhucPhan và phương án R9

**15/12/2026 · Nhóm vẫn dùng Suoer ST-S1230 để sạc ắc quy.** ESP32-S3 lấy USB 5 V độc lập. Cổng USB 5 V của Suoer không cấp nguồn cho ESP32. Các bài kiểm PWM, xung chuyển mạch và đường về BAT− vẫn cần thực hiện.

[Bản R9 để rà soát](r9/README.md) · [Sơ đồ KiCad](../../PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_sch) · [BOM trên bo](r9/bom.csv) · [R8 gốc](r8/README.md)

R9 lấy sơ đồ và thư viện từ `origin/PhucPhan` tại `2ac185e`, dùng footprint diode của R8 và quy ước [MATLAB](4x4-plan.md#quy-ước-matlab). Giữ riêng R8 và nhánh PhucPhan. R9 có [DRC riêng](r9/check.rpt). Kết quả DRC và hình 3D của R8 chỉ áp dụng cho R8.

## Các lựa chọn

Cả ba dùng ESP32-S3 44 chân, 9 khóa ngang, 18 STP55NF06L đấu ngược chung source, 9 VOM1271T và module INA228 rời. Cột rà soát cũ ghi lại đề xuất trước khi nhóm xác nhận cách cấp nguồn.

| Hạng mục | Compact R8 | PhucPhan gốc | Rà soát cũ | R9 ngày 15/12 |
|---|---|---|---|---|
| Nguồn đo và mass | B0505S, MCP1702, ISO1640, tách hai mass | 3V3 từ DevKit, I²C trực tiếp, NT1 | Hiểu nhầm phạm vi đổi nguồn USB | Theo PhucPhan. Kiểm đường mass với Suoer, máy tính và dụng cụ đo trước khi dùng |
| VOM và đèn báo | Đệm DMN2056U, 270 Ω từ 5 V, LED báo DNP | GPIO qua 180 Ω, LED báo song song qua 1 kΩ | Giữ DMN | Kích trực tiếp, lắp 9 LED. Để ngỏ phương án đệm đến khi đo đủ chín kênh |
| Mỗi gate | 100 Ω, tụ 1 nF để trống | Nối thẳng | Giữ R8 | Lắp cả Rg và Cgs. Trị số thử 10 Ω và 1 nF, hai bộ mỗi khóa. Không thêm Rgs |
| Bypass | STPS10L60D | 1N5822 dựng đứng | Đổi sang 1N5822 | 16 STPS10L60D, TO-220AC, chưa lắp tản rời |
| INA228 | Chưa chọn module cụ thể | R015, header 6 chân | Ưu tiên R005 | R005, header 6 chân. Xác minh pinout module và hiệu chuẩn |
| Bảo vệ | F1 và D_TVS1 HOLD, F1 sau shunt | F1 trước shunt, TVS sau F1 | Chốt ngay 15 A và 1.5KE43A | Theo thứ tự PhucPhan. F1 sứ 15 A 6 × 30 mm và D50 1.5KE43A chỉ là ứng viên |
| Cọc và điểm đo | 18 MKDS 5.08, 36 điểm đo | 16 KF301 5.08, 2 KF7.62, 7 điểm đo | Chưa xét | Theo PhucPhan. Cọc PV chân 1 âm, 2 dương, ngược R8 |
| Hàng tấm và bit | Hàng 1 ở PV+, S11 bit 8 | Hàng 1 ở PV−, S11 bit 0 | Chưa xét | Hàng 1 ở PV+, S11 bit 8, S33 bit 0 |
| GPIO theo S11…S33 | 4, 5, 6, 7, 10, 11, 12, 13, 14 | 8, 16, 6, 18, 15, 5, 17, 7, 4 | Chưa xét | Giữ dãy Compact, kiểm cả 512 mã |
| SDA / SCL / ALERT | 8 / 9 / chưa dùng | 10 / 11 / 9 | Chưa xét | 8 / 9 / 15. GPIO15 là lựa chọn tạm để tránh trùng SCL |
| BL / HC | 341 / 170 | 170 / 133 hoặc 341 | Chưa xét | BL 341, HC 170 theo MATLAB, SP 0 và TCT 511 |
| Layout | 200 × 150 mm đã đi dây | Mục tiêu 125 × 95 mm, chưa đi dây | Thu nhỏ sau khi đổi diode | [264 × 180 mm đã đi dây](../../output/pdf/layout-R9.pdf), hai lớp 2 oz, chờ kiểm mẫu |

## Căn cứ thay đổi

- **Bypass.** Một diode có thể nhận dòng từ nhiều cột. [Ca D22](4x4-ca-thu.md#kiểm-nhiệt-diode) cho 5,416 A ở mã 233 với bộ thông số P6. Không dùng riêng Isc 2,60 A của một tấm để chọn diode 3 A. Kiểm lại nhiệt nhiều diode cùng dẫn và các tab ở điện thế khác nhau.
- **Đo dòng.** Ở mốc dự phòng 13,75 A, R015 cho 206,25 mV, vượt dải ±163,84 mV. R005 cho 68,75 mV và tỏa khoảng 0,945 W. Kiểm riêng công suất shunt, dây, cọc và đồng trên module. [Hệ số firmware](r9/README.md#ina228-và-đường-công-suất) thay đổi dù cùng ghi `SHUNT_CAL = 0x1000`.
- **Gate.** [So sánh 220 lượt Miller và 20 lượt đóng khóa](r8/gate/README.md) cho đỉnh 1,068 V với R8 và 0,443 V với 10 Ω + 1 nF ở bước 34,2 V / 100 ns, 5 nH. Bài đóng khóa dùng ngõ vào 5 V qua 270 Ω. R9 dùng GPIO 3,3 V qua 180 Ω nên phải đo lại thời gian trước khi chốt firmware.
- **Nguồn và bảo vệ.** [Đường mass](4x4-nguon-do.md) phải được kiểm cả khi nạp và đo. Nếu chưa loại trừ đường nối ngoài ý muốn từ PV− về BAT−, giữ phương án cách ly và chưa ghép dàn với R9. Đối chiếu [Voc, xung PWM và F1](4x4-phan-tich-phase-1.md#tvs-và-xung-chuyển-mạch) với nhiệt độ và thiết bị thực tế. Không suy ra bảo vệ đạt từ riêng điện áp kẹp danh định.

## Nguồn đối chiếu

Xem `git show 2ac185e:kicad/project_log.md` để tra nhật ký gốc. Nhánh có bốn bài LTspice về khóa hai chiều, PWM Suoer và TVS, Miller, thời gian đóng và LED. Script `kicad/scripts/verify_schematic.py` gốc trống. R9 có [kiểm tra netlist riêng](r9/verify.py). Các file raw LTspice vẫn ở commit gốc.
