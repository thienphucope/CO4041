# P10 · PV 4 × 4 trên nền PhucPhan

**15/12/2026 · Bản rà soát 150 × 150 mm, hai lớp đồng 70 µm. Chưa duyệt gia công hoặc ghép dàn.** Mở [project KiCad 10](../../../kicad/PV_Reconfig_4x4.kicad_pro), [PCB](../../../kicad/PV_Reconfig_4x4.kicad_pcb), [sơ đồ chính](../../../kicad/PV_Reconfig_4x4.kicad_sch) và [kênh khóa](../../../kicad/Switch_Channel.kicad_sch).

[Mặt trước 1:1](../../../output/pdf/layout-P10.pdf) · [Mặt sau nhìn từ dưới](../../../output/pdf/back-P10.pdf) · [Hai lớp đồng nhìn từ trên](../../../output/pdf/copper-P10.pdf) · [BOM](bom.csv) · [Tọa độ](assembly-map.csv)

## Vì sao mở khung

Đã thử đủ 142 vị trí trên viền PhucPhan tại `2ac185e`. Bốn tâm M3 cách mép 5 mm. Theo đường bao lắp, dải giữa hai lỗ trên cùng một cạnh còn 95 − 2 × (5 + 3,35) = 78,30 mm. Tám KF301 xếp sát cần 8 × 10,66 = 85,28 mm, thiếu 6,98 mm nếu giữ thẳng hàng với lỗ. Dãy tám TO-220AC song song cạnh cần 93,60 mm, vượt 2,60 mm so với phân vùng dài 91 mm.

| Bài thử 125 × 95 mm | Cặp vùng lắp chồng nhau | Vị trí điển hình |
|---|---:|---|
| Diode song song cạnh | 57 | D11/D21, H1/J22, U11/Q211 |
| Xoay diode 90° | 43 | H1/J22, H2/J13, H3/J32, H4/J43, U11/Q211 |

[Danh sách từ DRC](trial-125.csv) chỉ đếm `courtyards_overlap` trên hai bản thử chưa đi dây. Kết quả áp dụng cho hai cách xếp này. Nhóm cho phép mở lên 150 × 150 mm. Giữ góc R3, bố cục các vùng và bốn lỗ M3. Khoảng cách tâm cọc liên tiếp tăng từ 10,8 lên 14 mm và bước hàng khóa từ 14 lên 30 mm. Diện tích 22.500 mm², giảm 25% so với Compact R8. Các thay đổi điện theo [bảng so sánh với PhucPhan](../4x4-so-sanh-phucphan.md).

## Đọc bản in

In A4 ngang ở 100%, tắt co vừa giấy. Đo vạch 50 mm ở đầu trang mặt trước. Tọa độ CSV theo góc trên trái khi nhìn từ mặt linh kiện, kể cả TP4–TP7 ở mặt sau. X tăng sang phải, Y tăng xuống dưới. Tọa độ gốc trong KiCad là (50, 40) mm.

| Cạnh, nhìn từ mặt trước | Cọc theo thứ tự từ trên xuống | Hai chân trong từng cọc |
|---|---|---|
| Trái | J22, J12, J21, J11, J41, J31, J42, J32 | Trên −, dưới + |
| Phải | J13, J23, J14, J24, J34, J44, J33, J43 | Trên +, dưới − |

- **KF301 chân 1 âm, chân 2 dương**, ngược R8. Hàng 1 ở PV+. Drc.1 là K/tab, Drc.2 là A. Chín khóa S11…S33 nằm giữa bo, mỗi khóa có hai STP55NF06L, hai Rg 10 Ω, hai Cgs 1 nF, một VOM1271T và LED báo. GPIO qua 180 Ω, chưa có đệm. S11 là bit 8, S33 bit 0, BL 341, HC 170.
- J51 và J50 mở về cạnh trên. **Cả hai chân J51 đều trên nhánh dương** qua shunt ngoài. J50 đi tới đầu PV của Suoer ST-S1230. J3.1–6 lần lượt là 3V3, GND, SCL, SDA, ALERT và VBUS. J3.6 mang điện áp PV. Đối chiếu module INA228 R005 thật trước khi đấu. SDA/SCL dùng GPIO8/9, ALERT tạm dùng GPIO15. Xem [hệ số đo và pinout](../r9/README.md#ina228-và-đường-công-suất).
- ESP32-S3 cấp USB 5 V riêng, USB hướng trái. J1 ở trên, J2 ở dưới, hai hàng cách 22,86 mm. Chừa vùng anten ở bên phải trên cả hai lớp. TP1–TP3 ở mặt trước theo thứ tự RAW, PROT, PV−. TP4–TP7 ở mặt sau theo thứ tự GND, 3V3, SDA, SCL để DevKit không che điểm đo.

## Kết quả kiểm tra

| Kiểm tra | Kết quả |
|---|---|
| [ERC](erc.rpt) | 0 lỗi, 0 cảnh báo |
| [Đối chiếu netlist](verify.py) | 142 vị trí, 16 cặp cọc–diode, 9 khóa, INA228, 512/512 mặt nạ GPIO khớp Phase 3 |
| [DRC và đối chiếu sơ đồ](check.rpt) | 0 lỗi, 0 kết nối hở, 0 sai khác sơ đồ, 6 cảnh báo bề rộng |
| [Kiểm hình học và đồng đã đổ](audit.txt) | 349 pad điện, 525 đoạn, 121 via. 9 cầu source rộng 3,2 mm. Gate ở F.Cu, không via. Đã kiểm 1.368 điểm trên 9 vùng source B.Cu |

Đường chính dùng 6 mm. Mỗi nút N11…N34 của ba hàng trung gian dùng 6 via đường kính 1 mm, lỗ 0,5 mm. Các nhánh rộng từ 2,5 mm ở đoạn thu vào drain. Sáu cảnh báo theo luật 6 mm thuộc hai đường sau.

- Một đoạn PV_NEG rộng 0,6 mm, dài 1,45 mm từ via tới NT1. Tâm NT1 cách J3.2 3,90 mm.
- Năm đoạn PV_PROT_POS rộng 0,3 mm, tổng chiều dài 23,76 mm từ phía sau F1 tới J3.6 để đo VBUS.

Giữ nguyên cảnh báo để rà đường hồi và nhánh đo. Các mục KiCad bỏ qua theo cấu hình được liệt kê cuối báo cáo. Kiểm 512 mã chỉ đối chiếu netlist với bảng GPIO. Chưa thử firmware hoặc đóng cắt trên phần cứng.

## Trước khi duyệt

1. Đặt linh kiện thật lên bản in. Kiểm tab, vít, đế cầu chì, socket, khe USB, lối dây và anten trong hộp. Khe F.Fab nhỏ nhất giữa hai MOSFET và giữa hai diode cùng là 3,60 mm. Số này chưa tính nghiêng chân, sai số lắp hay tản nhiệt.
2. Xác minh [đường về BAT−](../4x4-nguon-do.md) khi chạy, nạp và đo. NT1 nối hai mass. Xác nhận pinout R005, đường VBUS và shunt. **F1 và D50 vẫn HOLD.** Phải rà khả năng cắt DC, xung PWM, cổ đồng và nhiệt trước khi ghép dàn.
3. Hoàn tất [P1-A–G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp), gồm thử một khóa rồi chín kênh với boot, reset, Wi-Fi, đo dòng GPIO, VGS, thời gian chuyển và nhiệt. Chưa xuất bộ đặt hàng.

## Kiểm lại từ thư mục gốc

Chạy bằng KiCad 10.0.6. Lưu PCB đã đổ đồng trước khi chạy `audit.py`. Các script cũ ở `kicad/scripts/` dành cho khung ban đầu.

```powershell
$bin = 'D:/Programs/KiCad/10.0/bin'
$base = 'kicad/PV_Reconfig_4x4'
& "$bin/kicad-cli.exe" sch erc --severity-all --exit-code-violations -o docs/pcb/p10/erc.rpt "$base.kicad_sch"
& "$bin/python.exe" -B docs/pcb/p10/verify.py
& "$bin/kicad-cli.exe" pcb drc --refill-zones --all-track-errors --schematic-parity --severity-all -o docs/pcb/p10/check.rpt "$base.kicad_pcb"
& "$bin/python.exe" -B docs/pcb/p10/audit.py
```

Để tái lập bố trí, xuất netlist XML từ sơ đồ P10 bằng `sch export netlist --format kicadxml`. Lấy PCB trống từ `2ac185e:kicad/PV_Reconfig_4x4.kicad_pcb` ra tệp riêng. Chạy [layout.py](layout.py) bằng Python KiCad với ba đối số theo thứ tự XML, PCB trống và đường dẫn PCB mới trong bản sao project P10. Thêm `--trial` hoặc `--trial --turn` để lặp hai bài thử kích thước. Bỏ cả hai cờ để tạo bản 150 mm. Script từ chối ghi đè. Đổ đồng, lưu và chạy lại DRC với đúng tên project để nạp luật. Giữ riêng mọi chỉnh sửa tay.
