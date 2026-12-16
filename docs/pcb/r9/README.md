# R9 · PCB PV 4 × 4 ngày 15/12/2026

> **Phiên sau theo [handoff PhucPhan](../../progress/README.md#handoff-pcb-4--4--làm-tiếp-trên-nền-phucphan).** Bắt đầu từ project `kicad/` và khung 125 × 95 mm trên `origin/PhucPhan`. Các file, tọa độ và kết quả kiểm dưới đây thuộc bản thử 264 × 180 mm.

**Bản rà soát 264 × 180 mm, hai lớp đồng 2 oz. Chưa duyệt gia công hoặc ghép dàn.** [Project KiCad 10](../../archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_pro) · [PCB](../../archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_pcb) · [Sơ đồ chính](../../archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_sch) · [Kênh lặp chín lần](../../archives/PV_Reconfig_4x4_R9/Switch_Channel.kicad_sch) · [So sánh và lý do chọn](../4x4-so-sanh-phucphan.md)

[Bản in A4 1:1](layout-R9.pdf) · [Hai lớp đồng](copper-R9.pdf) · [Tọa độ R9](assembly-map.csv) · [DRC và đối chiếu sơ đồ](check.rpt) · [Kiểm hình học](audit.txt)

R9 phát triển từ `2ac185e:kicad/`. Giữ R8 đã đi dây làm đối chứng. Không dùng bảng tọa độ, hình hộp hay báo cáo DRC của R8 để nghiệm thu R9. Không mang sang viền bo thử của PhucPhan.

## Đầu nối và khóa ngang

- Hàng 1 nối PV+, hàng 4 nối PV−. Nhìn trên sơ đồ, cột tăng từ trái sang phải. `Jrc` và `Drc` tương ứng `G(r,c)` trong MATLAB.
- **Cọc tấm KF301 chân 1 âm, 2 dương**, ngược R8. [Diode STPS10L60D](../../archives/PV_Reconfig_4x4_R9/libs/PV_Reconfig_4x4.pretty/TO220AC_STPS10L60D.kicad_mod) chân 1 và tab là K về Jrc.2, chân 2 là A về Jrc.1. Bước chân 5,08 mm, lỗ 1,30 mm. Kiểm kích thước trên mẫu và in dấu +/− ở từng cọc. Không để các tab khác điện thế chạm nhau.
- GPIO kích trực tiếp VOM qua 180 Ω và LED báo qua 1 kΩ ở nhánh song song. Để ngỏ DMN2056U. Trên mỗi MOSFET, lắp 10 Ω nối tiếp gate và 1 nF sau điện trở về source chung của chính khóa đó. Dùng vỏ 1206 theo thư viện PhucPhan. [Kết quả mô phỏng](../r8/gate/README.md) là cơ sở chọn mẫu thử.

| Khóa | Bit | GPIO | Chân J1 | Hai nút |
|---|---:|---:|---:|---|
| S11 | 8 | 4 | 4 | N11 ↔ N12 |
| S12 | 7 | 5 | 5 | N12 ↔ N13 |
| S13 | 6 | 6 | 6 | N13 ↔ N14 |
| S21 | 5 | 7 | 7 | N21 ↔ N22 |
| S22 | 4 | 10 | 16 | N22 ↔ N23 |
| S23 | 3 | 11 | 17 | N23 ↔ N24 |
| S31 | 2 | 12 | 18 | N31 ↔ N32 |
| S32 | 1 | 13 | 19 | N32 ↔ N33 |
| S33 | 0 | 14 | 20 | N33 ↔ N34 |

Bit 1 yêu cầu đóng khóa. [Mã MATLAB](../../../pvreconfig-sim/grid/pv_grid_states.m) và [mặt nạ GPIO](../phase3/states.csv) là hai đại lượng khác nhau. SP 0 → `0x0000`, BL 341 → `0x5450`, HC 170 → `0x28A0`, TCT 511 → `0x7CF0`. Kiểm thêm mã 256 chỉ đóng S11 và mã 1 chỉ đóng S33. Bảng chân Phase 3 chỉ dùng để tra số GPIO từ chân vật lý. R9 đã dùng J1.8 cho ALERT.

## INA228 và đường công suất

**Dàn PV → F1 → J51.1 → VIN+ của module → shunt R005 → VIN− → J51.2 → J50.2 → PV+ của Suoer.** J50.1 là PV−. Suoer ST-S1230 vẫn sạc ắc quy. D50 nằm sau F1, trước shunt, giữa PV_PROT_POS và PV_NEG.

| Chân J3 | Tín hiệu | Điểm tương ứng |
|---|---|---|
| 1 | 3V3 | Nguồn DevKit |
| 2 | GND_LOGIC | Nối PV_NEG ở NT1 |
| 3 | SCL | GPIO9, J1.15, TP7 |
| 4 | SDA | GPIO8, J1.12, TP6 |
| 5 | ALERT | GPIO15, J1.8, tạm chọn để tránh trùng SCL |
| 6 | VBUS | Điểm đo PV_PROT_POS tại J51.1, sau F1 và trước shunt |

**J3.6 mang điện áp dàn PV.** Đối chiếu đúng chân đo VBUS, sơ đồ module và các cầu nối sẵn trước khi đấu cáp. Kiểm pull-up SDA, SCL và ALERT trên module. Không giả định thứ tự chân module trùng J3.

Với R005 5 mΩ, dự kiến `ADCRANGE = 0`, `SHUNT_CAL = 0x1000`, `CURRENT_LSB = 62,5 µA`, `POWER_LSB = 200 µW`. Giữ hệ số R015 cũ sẽ làm dòng và công suất hiển thị còn một phần ba. Hiệu chuẩn theo module thật, kiểm khả năng chịu dòng riêng với dải ADC. Chưa sửa firmware.

## Đọc bản in và kiểm lắp

In A4 ngang ở 100%, tắt co giãn theo trang. Đo đoạn chuẩn 50 mm trước khi đặt mẫu. Hai trang đồng lần lượt là F.Cu và B.Cu, cùng nhìn từ mặt linh kiện. Bảng tọa độ ghi gốc footprint theo mm từ góc trên trái bo, X sang phải và Y xuống dưới. Trong KiCad, góc này ở (16,5 mm, 15 mm). Khi dựng 3D phải tính thêm độ lệch từ gốc tới thân và từng pad.

| Vị trí nhìn từ mặt linh kiện | Bố trí cần đối chiếu |
|---|---|
| Mép trên từ trái sang | J11, J21, J12, J22, J13, J23, J14, J24. Trong mỗi cọc dấu + bên trái, − bên phải. |
| Mép dưới từ trái sang | J41, J31, J42, J32, J43, J33, J44, J34. Trong mỗi cọc dấu − bên trái, + bên phải. |
| Mép phải từ trên xuống | J51.2 VIN− rồi J51.1 VIN+ đều trên nhánh dương. Tiếp theo là J50.2 OUT+ và J50.1 OUT−. |
| ESP32-S3 | Chọn tạm khoảng hàng J1–J2 là 22,86 mm. Chỉ có một vị trí J2. Kiểm đúng DevKit, vỏ USB và vùng cấm đồng 33 × 24 mm ở đầu anten. |
| TO-220 | Khe nhỏ nhất theo hình chữ nhật F.Fab là 3,60 mm giữa hai MOSFET và 4,60 mm giữa hai diode. Kiểm thêm độ nghiêng, chiều cao, tab và cách điện trên mẫu. |

Chọn bước cụm khóa 52 × 38 mm để tách các cột công suất, cụm chuyển lớp và ba hàng điều khiển. Diện tích 475,2 cm² lớn hơn R8 58,4%. Cần đối chiếu kích thước hộp, độ võng với bốn lỗ M3 và khoảng luồn dây trước khi chốt kích thước.

## Đường đồng và hai cảnh báo

[DRC KiCad 10.0.6](check.rpt) sau đổ đồng ghi 0 lỗi, 0 kết nối hở và 0 sai khác sơ đồ. Quy tắc rà bus dưới 6 mm vẫn báo hai nhánh sau. Không loại trừ cảnh báo nào.

| Nhánh | Lớp | Rộng × dài | Điểm cần xác minh |
|---|---|---|---|
| PV_NEG đến NT1.1 | F.Cu | 0,60 × 13,48 mm | Đường tham chiếu. Kiểm dòng ngoài ý muốn qua cáp USB, máy tính và dụng cụ đo. |
| PV_PROT_POS đến J3.6 | B.Cu | 0,30 × 40 mm | Chỉ dùng đo VBUS. Lấy gần F1.2, cùng net J51.1. Kiểm cầu nối module và sai số do sụt áp tới cọc khi có tải. |

Hai bus thu dòng rộng 10 mm. Các đoạn công suất tại cọc và khối bảo vệ rộng 6–8 mm. Các đường N rộng 3–4 mm và thu còn 2,5 mm ở chân drain. Mỗi nút N có sáu via chuyển lớp, PV_NEG có 16 via, đường kính ngoài/lỗ 1,0/0,5 mm. Gate đi trên F.Cu. Cầu source 3,2 mm trên B.Cu nối hai chân S, nhánh hồi về U đi từ giữa cầu qua vùng đồng riêng. [Kiểm tra](audit.py) lấy 152 điểm mỗi vùng và kiểm tâm via ở cả hai mặt. Phép kiểm này chưa xác nhận chia dòng, nhiệt ở lỗ mạ, khả năng hàn tay trên đồng 2 oz hay điện cảm vòng.

R9 dùng một net-tie NT1 bằng đồng, tâm cách J3.2 đúng 4,50 mm. GND_LOGIC và PV− nối thường trực ở đây. Dữ liệu trước đã ghi [USB Suoer thông BAT−](../../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer). Không có phép đo ngoài bo mới cho R9. Với từng cấu hình dưới đây, ghi thiết bị, dây, chế độ nguồn, đường nối và kết quả vào P1-B trước khi kết luận.

| Cấu hình | Đường về BAT− cần loại trừ |
|---|---|
| Chạy bằng pin dự phòng | PV− → NT1 → DevKit → nguồn USB → thiết bị dùng chung hoặc bộ nạp pin dự phòng |
| Nạp chương trình | PV− → NT1 → cáp USB → máy tính, dock hoặc nguồn máy tính → thiết bị khác nối bình |
| Đo và ghi dữ liệu | PV− → NT1 → mass đầu đo, USB máy đo hoặc đất bảo vệ chung → cổng hay thiết bị nối bình |

Nếu còn nghi ngờ đường hồi, giữ trạng thái chưa ghép dàn và rà lại [cách ly nguồn đo và I²C](../4x4-nguon-do.md). F1 và D50 vẫn HOLD. Để trống F1 làm hở đường dương. Chưa có số đo trên mẫu thật cho các mục P1-A–G.

## Kiểm tra và bàn giao

[ERC](erc.rpt) ghi 0 lỗi, 0 cảnh báo theo cấu hình dự án, bốn mục bỏ qua nằm cuối báo cáo. [BOM đối chiếu](bom.csv) có 142 vị trí kể cả 7 điểm đo và 4 lỗ gá. Module INA228, DevKit, dây và phụ kiện lắp ngoài nằm ngoài BOM này. HOLD đánh dấu F1 và D50 cần duyệt bảo vệ, REVIEW là các vị trí cần rà trước khi mua.

[Script kiểm tra](verify.py) xuất netlist tạm, đối chiếu footprint nội bộ, cực tính 16 tấm và diode, chín kênh, đầu nối dòng và tín hiệu, 512 mã theo dữ liệu Phase 3. Chạy từ thư mục gốc với KiCad 10 trên Windows.

```powershell
$bin = 'D:/Programs/KiCad/10.0/bin'
& "$bin/kicad-cli.exe" sch erc --exit-code-violations --severity-all -o docs/pcb/r9/erc.rpt docs/archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_sch
& "$bin/python.exe" -B docs/pcb/r9/verify.py
$base = 'docs/archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4'
& "$bin/kicad-cli.exe" pcb drc --refill-zones --all-track-errors --schematic-parity --severity-all -o docs/pcb/r9/check.rpt "$base.kicad_pcb"
& "$bin/python.exe" -B docs/pcb/r9/audit.py
& "$bin/kicad-cli.exe" pcb export pdf --mode-single --layers F.Silkscreen,F.Mask,Edge.Cuts,Dwgs.User --black-and-white --scale 1 --no-property-popups -o docs/pcb/r9/layout-R9.pdf "$base.kicad_pcb"
& "$bin/kicad-cli.exe" pcb export pdf --mode-multipage --layers F.Cu,B.Cu --common-layers Edge.Cuts,F.Silkscreen --scale 1 --no-property-popups -o docs/pcb/r9/copper-R9.pdf "$base.kicad_pcb"
```

Đổ đồng và lưu trước khi chạy `audit.py` vì script đọc file đã lưu. Để dựng lại bố trí ban đầu, dùng [layout.py](layout.py) trên bản sao thư mục R9 có cùng tên project, giữ thư viện và quy tắc, xuất netlist bằng `sch export netlist --format kicadxml`. Truyền đường dẫn XML và đường dẫn PCB mới cho script. Script từ chối ghi đè. Đổ đồng, lưu và kiểm lại bằng KiCad. Các chỉnh sửa tay sau này cần được giữ riêng khi dựng lại.

Đã chỉnh nét in TO-220-3, LED và DO-201AD cùng biên lắp LED trong thư viện R9, giữ nguyên pad. Quy tắc in 0,15 mm áp dụng cho mực với mực, pad và cửa sổ mask, tránh so chữ với đồng phủ mask, F.Fab và courtyard. Các mục KiCad bỏ qua theo cấu hình dự án nằm cuối từng báo cáo.

### Trước khi thử dàn

- [ ] Xác minh [mass nguồn độc lập](../4x4-nguon-do.md) cả khi dùng USB nạp và thiết bị đo. R9 nối GND_LOGIC với PV_NEG tại NT1. Không cấp ESP32 từ USB Suoer. Nếu có đường ngoài ý muốn về BAT−, dừng phương án chung mass và rà lại cách ly.
- [ ] Kiểm dòng LED, Wi-Fi, boot/reset, VGS, VDS, dòng hai chiều, SOA, nhiệt và thời gian chuyển trên mẫu một kênh rồi chín kênh. Chưa chốt thời gian chờ.
- [ ] Xác minh module R005, dây và đầu nối. Kiểm mã cầu chì 15 A, đế IC20074 sơ bộ và D50 với Voc, xung PWM, khả năng cắt DC và nhiệt. Hoàn tất [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).
- [ ] Kiểm mẫu trên bản in, hai cảnh báo và cổ đồng ở pad, vùng đổ, via, chân và nhiệt theo [Phase 4](../4x4-phase-4.md). Các mốc 13,75 A bus, 6,875 A khóa và 6,775 A bypass là ba ca dự phòng riêng. [Quy tắc R9](../../archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_dru) chưa thay thế thử tải.
