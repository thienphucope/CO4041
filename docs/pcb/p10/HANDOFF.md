# Bàn giao PCB P10 ngày 16/12/2026

**Chưa duyệt đặt bo hoặc ghép dàn.** Mở [project KiCad 10](../../../kicad/PV_Reconfig_4x4.kicad_pro) trong `kicad/`. Dùng bản P10 150 × 150 mm, hai lớp đồng 2 oz. R8 và R9 chỉ để đối chiếu.

## Phiên sau viết báo cáo

[R7, R8, R9 và phương án 292 × 252 mm](../../archives/README.md) đã chuyển vào `docs/archives/`. Giữ `kicad/` làm nguồn thiết kế P10 và `pvreconfig-sim/` làm nguồn mô phỏng.

Đọc [bàn giao báo cáo](../../../report/final/HANDOFF.md) cùng mục này. Bản P10 dùng để viết bài nằm ở nhánh `main`. Các sửa đổi vùng cấm, sơ đồ, PDF xuất và việc chuyển R7, R8, R9 vào `docs/archives/` đã commit ngày 17/12/2026, chưa push. Kiểm tra `git status --short --branch` trước khi đổi máy hoặc nhánh.

**Tránh ghi đè từ cửa sổ KiCad cũ.** Tệp khóa của PCB và sơ đồ có từ trước lần sửa trên đĩa. Nếu cửa sổ đó còn mở, lưu riêng thay đổi chưa lưu nếu có, rồi mở lại project từ đĩa. Bản đã kiểm có chín vùng `VOM_U11`…`VOM_U33`. SHA-256 của [PCB](../../../kicad/PV_Reconfig_4x4.kicad_pcb) tại mốc này là `E99D0587784E5DF52F2067CDB5827AEB1EA8E5AB3ED0813A79FFA1CCBDE0B36C`. Nếu thiết kế đã thay đổi, chạy lại [bộ kiểm](README.md#kiểm-lại-từ-thư-mục-gốc) rồi xuất lại hình liên quan trước khi chép số.

| Nội dung đưa vào bài | Kết quả và nguồn |
|---|---|
| Quy mô và linh kiện | 4 × 4, 16 tấm, 9 khóa, 512 trạng thái. [BOM](bom.csv) và [tọa độ](assembly-map.csv) có 142 vị trí. 130 vị trí có model, gồm 18 STP55NF06L, 9 VOM1271T, 16 STPS10L60D và 9 LED. 12 vị trí còn lại là 4 lỗ M3, 7 điểm đo và NT1. |
| Hình học | [Kiểm sau đổ đồng](audit.txt) ghi 349 pad điện, 530 đoạn, 121 via. Bus 6 mm, nhánh vào drain từ 2,5 mm, 12 nút trung gian mỗi nút 6 via 1,0/0,5 mm. Chín cầu source B.Cu rộng 3,2 mm, kiểm 1.368 điểm trong các vùng source. Gate chỉ đi F.Cu, không via. Khe F.Fab nhỏ nhất Q–Q và D–D đều 3,60 mm, Q–D là 12,20 mm. |
| Điều khiển | [Netlist P10](verify.py) và [bảng khóa](../phase3/switches.csv) dùng S11 đến S33 theo hàng, bit 8 đến 0, GPIO 4, 5, 6, 7, 10, 11, 12, 13, 14. SP = 0, BL = 341, HC = 170, TCT = 511. GPIO qua 180 Ω tới VOM, LED riêng qua 1 kΩ. Mỗi gate có 10 Ω và 1 nF. |
| Đo và nguồn | USB riêng cho ESP32-S3, I²C trực tiếp. GPIO8 = SDA, GPIO9 = SCL, GPIO15 dự kiến = ALERT tại J1.8, thay dòng NC trong bảng Phase 3 cũ. NT1 nối GND_LOGIC với PV_NEG, cách J3.2 3,90 mm. Sau F1, D50 mắc song song giữa PV_PROT_POS và PV_NEG. Hai chân J51 cùng trên đường dương qua shunt ngoài, J50 là đầu ra tới Suoer. |
| Phạm vi kiểm | KiCad 10.0.6, báo cáo lúc 22:00 ngày 16/12. [ERC](erc.rpt) có 0 lỗi và 0 cảnh báo. [DRC](check.rpt) có 0 lỗi, 0 hở, 0 sai khác sơ đồ và **6 cảnh báo**. Xem các mục bỏ qua ở cuối từng tệp. Kiểm 512/512 mặt nạ chỉ xác nhận ánh xạ GPIO với netlist. Chưa có kết quả firmware, đóng cắt hay tăng công suất trên bo thật. |

## Đã kiểm trên máy ngày 16/12

- [x] Giữ khe 4,90 mm theo sơ đồ. Thêm [chín vùng cấm đồng](README.md#vùng-cấm-đồng-tại-vom1271t) 5,00 × 4,90 mm trên cả hai lớp, chuyển chín via source, chỉnh vùng đổ và đưa N33 vòng qua U33. Giữ luật logic–PV 1,50 mm ngoài vùng cấm. NT1 vẫn nối hai mass.
- [x] Sửa chữ MOSFET, điện trở, TP1 và khung tên. Kiểm cả chín trang kênh trong [PDF mới](pdf/schematic-P10.pdf).
- [x] Đổ đồng lại, kiểm [ERC](erc.rpt), [DRC](check.rpt), [netlist](verify.py) và [hình học](audit.txt). Có 530 đoạn và 121 via. Không có đa giác đồng đổ lấn vào chín vùng cấm. Dựng thử từ script cho cùng các đoạn mạch và via.
- [x] Truy từng đoạn trong sáu cảnh báo. Một đoạn PV_NEG 0,60 × 1,45 mm đi từ via tới NT1.1. Năm đoạn PV_PROT_POS rộng 0,30 mm dài tổng cộng 23,76 mm đi từ F1.2 tới J3.6. Không tắt cảnh báo hay nới luật 6 mm.
- [x] Cập nhật [lớp đồng](pdf/copper-P10.pdf), 3D và [báo cáo](../../../report/final/report.pdf), gồm bảng 5.2 và D.2. BOM, tọa độ và vị trí lắp không đổi.

## Cần xác nhận trước khi duyệt

| Hạng mục | Kết quả hiện tại và bằng chứng còn thiếu |
|---|---|
| Khe VOM | Nhóm cần xác nhận cách hiểu 4,90 mm là dải cấm đồng cục bộ giữa hai hàng pad. Không có kết luận cách ly toàn hệ thống. |
| D50 | **HOLD**. [Vishay 1.5KE43A](https://www.vishay.com/docs/88301/15ke.pdf) có điện áp làm việc ngược 36,8 V, thấp hơn [kịch bản lạnh 38,85 V](../4x4-phan-tich-phase-1.md) 2,05 V. Áp kẹp tối đa 59,3 V tại 25,3 A chưa bảo đảm giới hạn 50 V của bộ sạc. Cần dữ liệu Voc lạnh, xung PWM và giới hạn đầu vào đúng mẫu. |
| F1 và đế | **HOLD**. Dòng ngắn mạch PV ước khoảng 11 A có thể không làm đứt cầu chì 15 A. Chưa có mã, đặc tuyến thời gian–dòng, [điện áp và khả năng cắt DC](https://www.littelfuse.com/assetdocs/littelfuse-fuseology?assetguid=c81c1a21-b903-44b6-b46d-180c48f7c3c5) theo dòng sự cố và đường hồi thực. Không nối tắt F1. |
| NT1 và J3.6 | Xác minh [đường hồi về BAT−](../4x4-nguon-do.md) khi chạy bằng USB riêng, nạp và đo. Loại trừ dòng tải đi qua nhánh NT1 và nhánh VBUS. Giữ sáu cảnh báo đến khi có kết quả. |
| INA228 | J3.1–6 dự kiến là 3V3, GND, SCL, SDA, ALERT, VBUS. Đối chiếu với mẫu, điện trở kéo lên và điểm lấy VBUS trước shunt. Xác nhận J51.1 đến VIN+, J51.2 đến VIN−. [Datasheet IC](https://www.ti.com/lit/ds/symlink/ina228.pdf) không xác nhận thứ tự chân module. R005 dự kiến 5 mΩ, 68,75 mV và 0,945 W ở 13,75 A. Cần xác nhận công suất và nhiệt của shunt thực. |
| Cơ khí | Đặt mẫu lên [bản in 100%](pdf/layout-P10.pdf), đo vạch 50 mm. Kiểm cọc, tab, đế F1, socket, USB, anten, lối dây và [TP4–TP7 mặt sau](pdf/back-P10.pdf). Mô hình cọc và F1 chỉ minh họa. ESP32-S3 và INA228 mới thể hiện socket. |

## Báo giá và dự toán

Cấu hình tham khảo để hỏi giá là 5 bo rời (số lượng chưa chốt), FR-4 dày 1,6 mm, 150 × 150 mm, hai lớp đồng 70 µm mỗi lớp, bốn góc R3. Yêu cầu xưởng xác nhận độ dày đồng thành phẩm, lớp phủ, kiểm điện, giá cả lô, thời gian, thuế và vận chuyển. Không dùng giá mẫu 100 × 100 mm hay giá sản xuất đại trà. Chưa gửi file hoặc đặt hàng.

Cập nhật [dự toán](du-toan-P10.xlsx) khi có tồn kho, đơn giá thực và báo giá đúng cấu hình. Tách công hàn, thuế, vận chuyển và số bo sử dụng. Chuyển số liệu sang chương 05 và phụ lục D. Kiểm lại [bộ kiểm P10](README.md#kiểm-lại-từ-thư-mục-gốc) sau mỗi lần sửa.

## Kiểm chứng phần cứng

Theo dõi [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) và [task 05](../../progress/undone/05-thiet-ke-pcb.md). Thử một khóa trước khi thử cả chín kênh. Ghi dòng GPIO, VGS, thời gian đóng cắt, đáp ứng lúc boot/reset/Wi-Fi, xung PWM và nhiệt ở MOSFET, diode, shunt và đầu nối. Dùng [hai lớp đồng P10](pdf/copper-P10.pdf) khi rà các ca tải.

## Hình và số liệu đã thay đổi

- Dùng [ảnh mặt trên](P10-3D-top.png), [góc nghiêng](P10-3D.png), [GLB](P10-3D.glb) và [bản đồ linh kiện](P10-vi-tri-linh-kien.png). Tệp `doi-chieu-D-Q.pdf` ghi nhận thời điểm trước khi bổ sung model và sửa đồng. Không dùng ảnh đó để mô tả khe U33 hiện tại.
- Mốc 525 đoạn, khe 1,60 mm, via cách pad 2 khoảng 3,70 mm và N33 đi qua tâm U33 đều thuộc bản trước. [Thay đổi bố trí](README.md#vùng-cấm-đồng-tại-vom1271t) gồm cả 3V3, SW_CTRL_33 và via GND gần U33. Đã chuyển hàng điểm kiểm source cuối từ 10 sang 9,25 mm vì 10 mm nằm trong dải cấm mới.
- Dự toán một bo khi mua mới là **1.688.640 đ** linh kiện trên bo, cộng **320.000 đ** cho hai module, tổng **2.008.640 đ**. Lắp 9 VOM1271T, mua 10 theo bậc giá. Chi phí F1 và D50 chỉ là dự trù. Chưa gồm PCB, công hàn, thuế và vận chuyển.
