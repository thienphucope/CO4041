# Bàn giao PCB P10 ngày 17/12/2026

**Chưa duyệt đặt bo hoặc ghép dàn.** Mở [project KiCad 10](../../../kicad/PV_Reconfig_4x4.kicad_pro) trong `kicad/`. Dùng bản P10 150 × 150 mm, hai lớp đồng 2 oz. R8 và R9 chỉ để đối chiếu.

## Việc ngày 18/12/2026

**Giữ P10 ngày 17/12 làm nền cho GĐ2.** GĐ1 dừng ở thiết kế và mô phỏng. Phiên 17/12 đã kiểm lại bản sao bằng KiCad 10.0.6. BOM, tọa độ, kết quả kiểm hình học và sáu cảnh báo khớp bản lưu. Chưa sửa thêm sơ đồ, PCB hay BOM sau lần giãn MOSFET.

### 1. Cân nhắc mua linh kiện

- [ ] So [khảo sát tại Việt Nam](mua-hang-vn.md) với [BOM](bom.csv) và [dự toán cũ](du-toan-P10.xlsx). So sánh hai phương án theo đúng mã, số lượng tối thiểu, hàng dự phòng, phí giao và thuế. Tách chi phí mua mẫu với chi phí đủ một bo. Ghi riêng giá tạm tính và hàng chưa xác minh. Kỳ sau mới mua và đặt bo.
- [ ] Giữ INA228 **R005 (5 mΩ)** làm mốc. Kiểm nguồn module, công suất shunt, pinout J3, liên kết VBUS–VIN± và kích thước. Bản Adafruit 15 mΩ không đáp ứng dải kiểm 13,75 A. Kiểm thêm khoảng cách hai hàng ESP32-S3 22,86 mm, cọc KF và đế F1.
- [ ] Phương án A đề xuất MBR1060 thay STPS10L60D, cần đối chiếu chân và tính lại nhiệt trước khi đổi. Phương án B đang tính 180 Ω 5% trong khi BOM yêu cầu 1%. Có thể kiểm giá [Yageo RC1206FR-07180RL](https://www.digikey.com/en/products/detail/yageo/RC1206FR-07180RL/731544) cùng đơn DigiKey. F1 và D50 đã có trên PCB, vẫn giữ HOLD khi lập danh sách mua.

### 2. Rà lại báo cáo cuối kỳ

- [ ] Đọc [bàn giao báo cáo](../../../report/final/HANDOFF.md) và [bàn giao mô phỏng](../../../pvreconfig-sim/HANDOFF.md). Kiểm tra log và CSV của lượt quét đủ 4 × 4 trước khi điền `\dien` ở chương 04. Nếu chưa đủ kết quả, giữ chỗ chờ và tiếp tục rà các phần khác. Khi có kết quả, đối chiếu tóm tắt và chương 08.
- [ ] Đối chiếu chương 05, phụ lục C–D, hình và bảng với cùng một phiên bản P10. Bản 16/12 có 530 đoạn, Q–Q 3,60 mm, Q–D 12,20 mm. Bản 17/12 có 578 đoạn, Q–Q 4,75 mm, Q–D 11,50 mm. Cả hai có 121 via và 6 cảnh báo. Nếu cập nhật sang bản 17/12, thay đồng bộ hình và số liệu. Phân biệt dự toán với báo giá thực, giữ phạm vi GĐ1 và không đưa lịch đặt bo vào báo cáo.
- [ ] Đối chiếu số trang PDF thực tế vì [task 10](../../progress/undone/10-bao-cao-ket-qua.md) và bàn giao báo cáo đang ghi khác nhau. Sau khi sửa, dựng lại PDF và kiểm tra tham chiếu, bố cục, hình và bảng.

### Những việc để GĐ2

Từ review độc lập, chỉ giữ [hai ca thử nhiệt](README.md#giãn-cách-mosfet-ngày-1712) cho GĐ2. Thử riêng mã 233 và 194, so sánh lúc quét với lúc giữ mã. INA228 ở J51 chỉ đo dòng tổng, không cho biết dòng qua từng diode bypass. Các điều kiện kiểm mẫu và duyệt gia công của dự án vẫn nằm ở bảng bên dưới.

## Bản giãn cách ngày 17/12

[PCB hiện tại](../../../kicad/PV_Reconfig_4x4.kicad_pcb) có SHA-256 `D791F95679F2884589C7E6A9E18B93E621E94C800436D0D15B9F714173DE72AE`. Giữ hai dãy diode thẳng như cũ. Chỉ dời 18 MOSFET, chỉnh các đường liên quan và nhãn vị trí. Không thêm linh kiện. [Khe thân nhỏ nhất](audit.txt) D–D 3,60 mm, Q–Q 4,75 mm, Q–D 11,50 mm. Đã kiểm 578 đoạn và 121 via, 512/512 mặt nạ GPIO, ERC sạch, DRC còn đúng 6 cảnh báo cũ.

> [!WARNING]
> **Nhiệt diode và MOSFET** chưa được đo trên bo thật. Giữ nguyên hai dãy diode và BOM. Khi thử mẫu, [so sánh nhiệt lúc quét và khi giữ mã](README.md#giãn-cách-mosfet-ngày-1712).

Dùng [bản in mới](pdf/layout-P10.pdf), [tọa độ](assembly-map.csv), [ảnh 3D](P10-3D-top.png) và [đồng hai lớp](pdf/copper-P10.pdf). Báo cáo cuối kỳ, hai ảnh chú thích vị trí và số liệu 530 đoạn ở phần bàn giao cũ dùng mốc 16/12.

## Mốc 16/12 dùng cho báo cáo

[R7, R8, R9 và phương án 292 × 252 mm](../../archives/README.md) đã chuyển vào `docs/archives/`. Giữ `kicad/` làm nguồn thiết kế P10 và `pvreconfig-sim/` làm nguồn mô phỏng.

Đọc [bàn giao báo cáo](../../../report/final/HANDOFF.md) cùng mục này. Mốc P10 dùng để viết bài nằm trong commit `b04ba66`. Kiểm tra `git status --short --branch` trước khi đổi máy hoặc nhánh.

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
