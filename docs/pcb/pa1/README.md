# PA1 · PCB tái cấu hình 3 × 3 cho tấm PV 9 V

**20/12/2026 · Đã đi dây PA1 trên bo 120 × 120 mm. Chưa duyệt đặt bo hoặc ghép dàn.** Mở [project KiCad 10](../../../kicad-pa1/PV_Reconfig_3x3.kicad_pro) cùng thư mục `libs` riêng. [P10 của PA2](../p10/HANDOFF.md) vẫn là mốc đối chiếu.

[Sơ đồ 5 trang](../../../output/pdf/pa1/schematic-PA1.pdf) · [Bản in 1:1](../../../output/pdf/pa1/layout-PA1.pdf) · [Hai lớp đồng](../../../output/pdf/pa1/copper-PA1.pdf) · [Mặt trên](PA1-3D.png) · [Góc nghiêng](PA1-angle.png) · [BOM rà soát](bom.csv) · [Linh kiện và nguồn mua](mua-hang-vn.md) · [Dự toán PA1](du-toan-PA1.xlsx) · [Tọa độ thực trên PCB](assembly-map.csv) · [16 mã GPIO](states.csv)

[Mục 5.2](../../../report/final/report.pdf#page=30) trình bày dòng nhánh và chọn linh kiện. [Mục 5.3, trang 36–39](../../../report/final/report.pdf#page=36) trình bày sơ đồ và PCB. [Phụ lục D](../../../report/final/report.pdf#page=64) so sánh hai BOM và chi phí. [Kế hoạch IoT](../../progress/undone/13-du-lieu-suoer-va-acquy.md) dùng kênh PV hiện có và đề xuất thêm khối đo bình cách ly. Khối này và hai đầu đo nhiệt chưa có trong BOM. Khi thử bản tin, chọn PA1, mã 0–15 và TCT = 15.

### Bản đã đi dây

**Cập nhật 20/12/2026.** Cả 18 đoạn từ cọc J11–J33 đến diode bypass tương ứng trên F.Cu đều rộng **4 mm**, dài 11,20 mm. Hai đường song song cách tâm 5,08 mm, khe đồng danh định 1,08 mm. Bus gom dòng giữ 6 mm. [Bản KiCad đóng gói](../../../output/PA1-KiCad-3x3-review.zip) · [Bàn giao phiên sau](../p10/HANDOFF.md#pa1-3--3--bàn-giao-ngày-20122026).

Bốn hàng cọc và diode thẳng nhau ở hai cạnh, tâm cách mép trên 28, 44, 60 và 76 mm. Hàng thứ năm bên trái đặt J31 và D31 ở 92 mm cạnh đầu USB của ESP32. Bước giữa các hàng là 16 mm. Diện tích khung giảm 36% so với P10. Bus chính rộng 6 mm. FR-4 dày 1,6 mm, 2 lớp đồng 70 µm. Bốn góc R3, tâm lỗ M3 cách cạnh bên 5 mm, cách cạnh trên 4 mm hoặc cạnh dưới 5 mm.

- Nhìn từ mặt linh kiện, đọc từ trên xuống. Bên trái là **J22, J12, J21, J11, J31**. Bên phải là **J13, J23, J33, J32**. Mỗi cọc có chân 1 âm và chân 2 dương. Ở cạnh trái, chân âm nằm trên. Ở cạnh phải, chân dương nằm trên. Diode có chân 1 và tab là cathode. Cực âm hàng 3 về PV_NEG.
- J51.1 và J51.2 dành cho VIN+ và VIN− của module INA228 ngoài. J50.1 là OUT−, J50.2 là OUT+. J3.1–6 dự kiến là 3V3, GND, SCL, SDA, ALERT, VBUS. J3.6 lấy áp sau F1, trước shunt. TP4–TP7 ở mặt sau.
- Mô hình 3D chỉ thể hiện socket và đầu nối cho ESP32-S3 và INA228. Cọc, đế F1 và vỏ SO-4 minh họa cho VOM1271T cần đối chiếu mẫu. Mô hình chuẩn dùng thư viện 3D KiCad 10. Hai hàng J1–J2 cách nhau 22,86 mm.

### Kiểm tra trên KiCad 10.0.6

[ERC](erc.rpt) có 0 lỗi và 0 cảnh báo. [DRC](check.rpt) có 0 lỗi, 0 chân chưa nối, 0 sai khác với sơ đồ và **12 cảnh báo độ rộng**. Giữ luật 6 mm cho toàn bộ net thuộc `PWR_MAIN`.

| Số cảnh báo | Đoạn cần rà | Việc cần xác minh |
|---:|---|---|
| 3 | J11, J12, J13 chân 2 đến chân 1 của diode tương ứng trên `PV_POS_RAW` | Kiểm dòng cực đại, sụt áp và nhiệt trên đoạn 4 mm khi chuyển mã và khi diode dẫn. |
| 3 | J31, J32, J33 chân 1 đến chân 2 của diode tương ứng trên `PV_NEG` | Kiểm tương tự trên nhánh âm 4 mm, gồm cả đường hồi về bus. |
| 1 | Via `PV_NEG` đến NT1.1, rộng 0,60 mm | Loại trừ dòng tải đi qua mass logic và USB. |
| 5 | F1.2 đến J3.6 đo VBUS, rộng 0,30 mm | Xác minh đây chỉ là nhánh đo áp. |

[Kiểm hình học](audit.txt) xác nhận 78 footprint, 201 pad có số, 279 đoạn đi dây và 67 via. Bốn vùng cấm đồng 5,00 × 4,90 mm dưới VOM trên hai lớp không có đồng đổ lấn vào. Khe thân theo F.Fab nhỏ nhất giữa hai diode là 5,60 mm, giữa hai MOSFET là 5,00 mm. Chưa kiểm nhiệt và dung sai lắp ráp thực.

Theo [kích thước DevKitC-1 tham chiếu](../esp32-s3-n16r8.md), thân D31 cách mép PCB con phía USB 3,06 mm theo chiều ngang. Cần thử cả hai cổng với đầu cáp thật, đặc biệt cổng gần J31 và D31. Khoảng cách trên chưa tính vỏ đầu cáp.

Chạy từ thư mục gốc dự án. Hai script cập nhật BOM, bảng mã, báo cáo hình học và tọa độ. Lưu PCB đã đổ đồng trước khi chạy kiểm hình học.

```powershell
$bin = 'D:/Programs/KiCad/10.0/bin'
$pa = 'kicad-pa1/PV_Reconfig_3x3'
& "$bin/kicad-cli.exe" sch erc -o docs/pcb/pa1/erc.rpt "$pa.kicad_sch"
& "$bin/python.exe" -B docs/pcb/pa1/verify.py
& "$bin/kicad-cli.exe" pcb drc --refill-zones --all-track-errors --schematic-parity -o docs/pcb/pa1/check.rpt "$pa.kicad_pcb"
& "$bin/python.exe" -B docs/pcb/pa1/audit.py
```

## Cơ sở lựa chọn

Nhóm đã đo tấm TEKI 6 V do giảng viên hướng dẫn đề xuất và thiết kế PA2 trước. Sau khi xác nhận có thể giữ quy mô 3 × 3, nhóm khảo sát [các tấm 9 V](../khao-sat-tam-pv-3x3.md). PA1 cần bốn khóa và 16 mã. Quét đủ mã kèm hai lần đo TCT mất khoảng 0,54 s nếu mỗi lần mất 30 ms. Thời gian thực tế chưa đo.

## Thông số tấm ảnh hưởng đến đâu?

| Dữ liệu | Quyết định thiết kế |
|---|---|
| Đầu ra PV trực tiếp, cực tính, diode tích hợp | Xác minh 9 V là Vmp của tấm. Nếu có mạch ổn áp hoặc bộ sạc tích hợp, phải xét lại khả năng ghép chuỗi. Kiểm tra đầu dây, tiết diện và hướng vào cọc. |
| Đặc tuyến I–V nóng, Vmp và Imp | Quyết định khả năng tăng công suất so với TCT. Nếu đặc tuyến khác dự kiến nhưng vẫn nằm trong giới hạn điện và nhiệt của bo, có thể chạy lại mô phỏng và đổi cách chọn mã mà giữ nguyên ma trận khóa. |
| Voc lạnh, dung sai và xung đóng cắt | Kiểm tra điện áp toàn chuỗi, đầu vào Suoer, bảo vệ quá áp và khoảng cách đồng. Tính riêng áp giữa hai nút của khóa mở và áp ngược của diode. |
| Isc, dòng ngược từ các nhánh khác và dòng sự cố phía bình | Ảnh hưởng đến đường đồng, via, cọc, dây, shunt, cầu chì và tản nhiệt. Đổi vỏ linh kiện hoặc tăng diện tích đồng có thể buộc sửa bố trí. |

### Các mốc để thử thiết kế

Khi chiếu đều trên chín tấm giống nhau, ước tính Voc chuỗi bằng 3 × Voc một tấm và Isc dàn bằng 3 × Isc một tấm.

| Đầu vào một tấm | Voc / Isc một tấm | Voc chuỗi | Isc dàn | Mốc tính nhiệt 1,25 × Isc dàn |
|---|---:|---:|---:|---:|
| Hames HM15Wp-18M, số nhà bán | 11,3 V / 2,12 A | 33,9 V | 6,36 A | 7,95 A |
| 9 V 20 W, giả định | 10,8 V / 2,40 A | 32,4 V | 7,20 A | 9,00 A |
| 9 V 25 W, giả định thử biên dòng | 10,8 V / 3,00 A | 32,4 V | 9,00 A | 11,25 A |

Đầu vào lấy từ [khảo sát](../khao-sat-tam-pv-3x3.md) và [mô hình MATLAB](../../../pvreconfig-sim/grid/screen_3x3_9v.m). Hệ số 1,25 chỉ dùng để khảo sát tương tự P10. Chưa tính Voc lạnh, xung, sai khác tấm hoặc dòng sự cố. Không dùng các số này để chốt cầu chì hoặc kết luận bo chịu được tải.

- **Điện áp.** Với Hames, chỉ cần Voc tăng khoảng 8,6% so với 33,9 V là chuỗi chạm 36,8 V, điện áp làm việc ngược của [TVS 1.5KE43A](https://www.vishay.com/docs/88301/15ke.pdf). Chưa biết mức tăng thật khi lạnh. Giữ D50 và F1 ở trạng thái HOLD. Kiểm tra giới hạn đúng mẫu Suoer, áp kẹp theo dòng xung và khả năng cắt DC của cầu chì trước khi chốt mã và kích thước.
- **Dòng và nhiệt.** Giữ hai lớp đồng 2 oz và bus chính 6 mm của P10 làm điểm xuất phát. Ở 11,25 A, shunt 5 mΩ trên module ngoài sụt 56,25 mV và tỏa khoảng 0,63 W. Mức này vượt dải ±40,96 mV của [INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf), cần dải ±163,84 mV khi kiểm tra mức này. Kiểm lại công suất shunt, đầu nối và nhiệt độ module. Với tấm 20 W, [quét tĩnh](mua-hang-vn.md#dòng-và-nhiệt) cho dòng bus cực đại 7,332 A. Dùng mức 9,17 A khi khảo sát nhiệt thay cho 9 A tính riêng ở 25 °C.
- **Hiệu quả.** Khi một diode bypass dẫn trong cột SP, mỗi tấm sáng chịu khoảng 6,76 V ở 13 V và 7,41 V ở 14,3 V, giả sử diode sụt 0,52 V. Đo dòng tại hai điểm này khi nóng và đối chiếu toàn bộ đường I–V. [Mức tăng 8,27%](../../info/dieu-kien-gain-3x3-4x4.md) dùng bộ 20 W giả định ở 13 V theo NOCT, chưa trừ chi phí quét.

## Bố trí thử trước khi đi dây

[Tọa độ 78 vị trí](trial-120x100.csv) dùng mm từ góc trên trái, X sang phải, Y xuống dưới, góc xoay theo KiCad. Thứ tự cọc ở bản thử khác bo đã đi dây. Dùng [tọa độ trên PCB](assembly-map.csv) khi kiểm lắp. Cột `P10_value` chỉ ghi giá trị nguồn để truy footprint. F1 và D50 đang giữ chỗ cơ khí. Danh sách này chưa phải BOM mua hàng.

| Khung | Diện tích so với P10 | Kết quả kiểm đường bao |
|---|---:|---|
| 100 × 100 mm | Giảm 55,6% | 7 cặp chồng lấn, liên quan vùng anten, hai lỗ, socket và cụm cọc. Chưa loại trừ cách xếp khác. |
| 120 × 100 mm | Giảm 46,7% | 0 cặp chồng lấn và không có đường bao vượt viền chữ nhật. Chỉ dùng để so với bản đã đi dây. |

Từ gốc dự án chạy `python -B docs/pcb/pa1/placement.py`. [Script](placement.py) đọc tọa độ và thư viện P10, giữ vị trí tương đối trong kênh S11, xếp 5 cọc PV bên trái, 4 bên phải, cụm bảo vệ phía trên và ESP32-S3 phía dưới. Kiểm hình chữ nhật bao vùng lắp F.CrtYd và vùng anten, tính cả hai mặt trên cùng hình chiếu. Chưa kiểm tra góc bo, thân DevKit, module đo, khe USB, đầu dây, đồng, nhiễu, nhiệt hay DRC KiCad.

## Danh sách làm tiếp

1. [ ] Đối chiếu linh kiện thật với bản in 100%, đo vạch 50 mm. Thử lối cắm USB, anten, tab TO-220, đầu dây, chân module, đế cầu chì và vít M3. Tính giá theo mã đã xác minh.
2. [ ] Rà VBUS, NT1, đường hồi qua USB và quan hệ PV− với BAT− theo [các điểm mở P10](../p10/HANDOFF.md#cần-xác-nhận-trước-khi-duyệt). Xác minh chân và nhiệt của module R005. Giữ F1 và D50 ở trạng thái HOLD.
3. [ ] Đo I–V nóng và xác minh Voc lạnh, dung sai, Isc cùng giới hạn bộ sạc. Chạy lại 16 mã theo số đo, bổ sung hở mạch lạnh, quá độ và lỗi. Đo VGS, thời gian chuyển mạch và nhiệt trên mẫu. Đối chiếu Wh ròng và chi phí với PA2 trên cùng lịch che.

### Ánh xạ trên PA1

Giữ GPIO theo tên kênh trong [P10](../phase3/switches.csv), đánh lại bit theo [mô hình 3 × 3](../../../pvreconfig-sim/grid/pv_grid_code2sm.m). SP là 0 và TCT là 15. GPIO8, 9 và 15 dành cho SDA, SCL và ALERT dự kiến.

| Bit | Khóa | Hai nút | GPIO | Socket |
|---:|---|---|---:|---|
| 3 | S11 | N11 ↔ N12 | 4 | J1.4 |
| 2 | S12 | N12 ↔ N13 | 5 | J1.5 |
| 1 | S21 | N21 ↔ N22 | 7 | J1.7 |
| 0 | S22 | N22 ↔ N23 | 10 | J1.16 |
