# P10 · PV 4 × 4 trên nền PhucPhan

[Bàn giao hai phương án](HANDOFF.md) · [PA2 trong báo cáo](../../../report/final/report.pdf#page=40) · [PA1 dùng dàn 3 × 3](../pa1/README.md)

P10 là PA2, dùng mã 0–511 và TCT = 511. [Kế hoạch IoT](../../progress/undone/13-du-lieu-suoer-va-acquy.md) dùng kênh PV qua J3 và J51. Khối đo bình cách ly và các đầu đo nhiệt là đề xuất GĐ2, chưa tính trong dự toán P10.

**17/12/2026 · Bản rà soát 150 × 150 mm, hai lớp đồng 70 µm. Chưa duyệt gia công hoặc ghép dàn.** Mở [project KiCad 10](../../../kicad/PV_Reconfig_4x4.kicad_pro), [PCB](../../../kicad/PV_Reconfig_4x4.kicad_pcb), [sơ đồ chính](../../../kicad/PV_Reconfig_4x4.kicad_sch) và [kênh khóa](../../../kicad/Switch_Channel.kicad_sch).

[Sơ đồ 10 trang](pdf/schematic-P10.pdf) · [Mặt trước 1:1](pdf/layout-P10.pdf) · [Mặt sau nhìn từ dưới](pdf/back-P10.pdf) · [Hai lớp đồng nhìn từ trên](pdf/copper-P10.pdf) · [BOM](bom.csv) · [Tọa độ](assembly-map.csv)

## Giãn cách MOSFET ngày 17/12

Giữ nguyên sơ đồ, BOM và kích thước bo. Giữ hai dãy diode thẳng như bản 16/12. Bước tâm hai MOSFET trong mỗi khóa tăng từ 14 mm lên 15,15 mm ở cột giữa và 15,40 mm ở hai cột ngoài. Chỉ 18 MOSFET đổi tọa độ. Giữ nguyên chiều lắp, 121 via và bề rộng các đường công suất.

| Khe thân gần nhất theo F.Fab | 16/12 | 17/12 |
|---|---:|---:|
| Diode – diode | 3,60 mm | 3,60 mm |
| MOSFET – MOSFET | 3,60 mm | 4,75 mm |
| MOSFET – diode | 12,20 mm | 11,50 mm |

> [!WARNING]
> **Nhiệt diode và MOSFET khi giữ mã lâu.** Giữ hai ca mô phỏng để thử riêng. [Mã 233](../../../pvreconfig-sim/results/candidate_4x4_diode.csv) cho D22 đạt 5,416 A và 2,824 W khi che `split-22`. [Mã 194](../../../pvreconfig-sim/results/candidate_4x4_heat.csv) cho tám diode cùng tỏa tổng cộng 9,62 W khi che `split-21`. Chưa có số đo nhiệt trên bo. Khi thử mẫu, đo nhiệt độ vỏ diode, MOSFET và không khí trong hộp lúc quét và khi giữ mã liên tục.

Xem [ảnh 3D mới](P10-3D-top.png), [tọa độ](assembly-map.csv) và [kiểm hình học](audit.txt). Các bản đồ có chú thích dưới đây lưu vị trí cũ.

## Kết quả rà soát ngày 16/12

- [Đối chiếu diode và MOSFET trước khi sửa](doi-chieu-D-Q.pdf) · [Bản đồ linh kiện](P10-vi-tri-linh-kien.png) · [SVG](P10-vi-tri-linh-kien.svg). Giữ nguyên vị trí và chiều của 16 diode, 18 MOSFET và 9 LED. Ảnh đồng và nhận xét thiếu model trong bản đối chiếu cũ chỉ dùng để so sánh lịch sử.
- [Sơ đồ mới](pdf/schematic-P10.pdf) đã tách tên và giá trị Q111, R111, R112 khỏi ký hiệu trên sheet dùng chung. Đã kiểm cả chín trang, chỉnh nhãn TP1 trên trang chính và thu gọn khung tên.
- [Ảnh 3D](P10-3D.png), [góc trên](P10-3D-top.png), [GLB](P10-3D.glb) và [hai lớp đồng](pdf/copper-P10.pdf) đã xuất lại. BOM, tọa độ và hình lắp 1:1 vẫn áp dụng vì không đổi linh kiện, lỗ bắt vít hay vị trí lắp.

### Vùng cấm đồng tại VOM1271T

Giữ yêu cầu ≥ 4,90 mm đã ghi trên sơ đồ để ngăn đồng đi qua khe giữa hai hàng pad. Đây là lựa chọn bố trí cục bộ cần nhóm xác nhận. NT1 nối GND_LOGIC với PV_NEG nên không suy ra cách ly toàn hệ thống từ [thông số của VOM1271T](https://www.vishay.com/docs/83469/vom1271.pdf).

Mỗi vùng VOM_U11…VOM_U33 trong PCB rộng 5,00 mm theo X và cao 4,90 mm theo Y, tâm trùng tâm footprint. Luật cấm pad, via, đường mạch và đồng đổ trên F.Cu lẫn B.Cu. Luật khoảng cách logic–PV 1,50 mm và ngoại lệ tại NT1, J3.6 vẫn giữ nguyên. Kích thước này chỉ áp dụng trong chín hình chữ nhật.

- Via source chuyển sang bên phải pad 3, lệch tâm U theo X và Y lần lượt +2,45 và −3,20 mm. Mép vùng source và GND lùi khỏi tâm theo Y ít nhất 2,50 mm trong dải rộng 14 mm. Cầu source 3,2 mm và đường gate không đổi.
- N33 giữ rộng 4 mm, đoạn ngang B.Cu chuyển từ Y = 109,4 tới 112,8 mm theo góc trên trái của bo. Đã dời đường 3V3, SW_CTRL_33 và via GND lân cận. Cần đo lại nhiễu và nhiệt khi thử tải.
- [Bộ kiểm](audit.py) đối chiếu bốn đỉnh, hai lớp, các cờ cấm và giao đa giác với từng vùng đồng đã đổ. Các điểm mẫu source theo Y so với chân source là 3…9 và 9,25 mm. Mốc cũ 10 mm đã nằm trong dải phải để trống. DRC kiểm tra pad, via và đường mạch.
- Đã chạy lại [layout.py](layout.py) trên bản sao từ khung trống. Sau khi bỏ qua UUID, 530 đoạn mạch và 121 via khớp bản lưu. Bản dựng lại cũng đạt kiểm hình học và còn cùng sáu cảnh báo.

## Dự toán một bo

[Bảng tính ngày 16/12](du-toan-P10.xlsx) dùng tỷ giá dự toán 26.000 đ/USD. Khi mua mới toàn bộ, linh kiện trên bo khoảng **1.688.640 đ**. Cộng ESP32-S3 và INA228 dự trù 320.000 đ, tổng khoảng **2.008.640 đ**. Lắp 9 VOM1271T, dự tính mua 10 vì tổng giá thấp hơn mua 9. Chưa gồm PCB, công hàn, thuế và vận chuyển. Cần báo giá xưởng cho bo 150 × 150 mm, hai lớp đồng 2 oz và xác nhận mã F1, D50, module R005.

## Xem 3D trong KiCad 10

[Góc nghiêng](P10-3D.png) · [Mặt trên](P10-3D-top.png) · [Mô hình GLB để xoay xem](P10-3D.glb)

Mở PCB rồi nhấn **Alt+3**. Bản ngày 16/12/2026 có 130 vị trí gắn model, gồm 16 diode hai chân ở hai bên và 18 MOSFET ba chân ở giữa. Mỗi kênh có một LED đỏ. J1, J2 và J3 hiển thị socket, chưa lắp module ESP32-S3 và INA228. Mười hai vị trí còn lại là bốn lỗ bắt vít, bảy điểm đo và cầu đồng NT1.

- Thư viện 3D chuẩn KiCad 10 dùng `KICAD10_3DMODEL_DIR`. Chân 1 của model TO-220-3 và DO-201AD lệch lần lượt −2,54 mm và −7,62 mm theo trục X cục bộ so với gốc footprint P10.
- [Thư viện riêng](../../../kicad/libs/PV_Reconfig_4x4.3dshapes/) chứa LED đỏ 1206, hai loại cọc KF và cụm F1. Giữ thư mục này trong project khi chia sẻ. Các model dựng theo footprint để minh họa vị trí. Chiều cao, hình dạng vỏ, khe dây và kích thước đế cầu chì cần đối chiếu với mẫu thật. F1 và D50 vẫn HOLD.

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
| [Kiểm hình học và đồng đã đổ](audit.txt) | 349 pad điện, 578 đoạn, 121 via. 9 cầu source rộng 3,2 mm. Gate ở F.Cu, không via. Đã kiểm 1.368 điểm trên 9 vùng source B.Cu |

Đường chính dùng 6 mm. Mỗi nút N11…N34 của ba hàng trung gian dùng 6 via đường kính 1 mm, lỗ 0,5 mm. Các nhánh rộng từ 2,5 mm ở đoạn thu vào drain. Sáu cảnh báo theo luật 6 mm thuộc hai đường sau.

- Một đoạn PV_NEG rộng 0,6 mm, dài 1,45 mm từ via tới NT1. Tâm NT1 cách J3.2 3,90 mm.
- Năm đoạn PV_PROT_POS rộng 0,3 mm, tổng chiều dài 23,76 mm từ phía sau F1 tới J3.6 để đo VBUS.

Đã kiểm từng đầu đoạn trên F.Cu trong audit.py. Sáu đoạn nằm trên hai nhánh rẽ. Giữ nguyên cảnh báo đến khi xác minh đường hồi ngoài bo và VBUS trên module thật. Xem [điều kiện còn thiếu](HANDOFF.md). Các mục KiCad bỏ qua theo cấu hình được liệt kê cuối báo cáo. Kiểm 512 mã chỉ đối chiếu netlist với bảng GPIO. Chưa thử firmware hoặc đóng cắt trên phần cứng.

## Trước khi duyệt

1. Đặt linh kiện thật lên bản in. Kiểm tab, vít, đế cầu chì, socket, khe USB, lối dây và anten trong hộp. Khe F.Fab nhỏ nhất là 4,75 mm giữa hai MOSFET và 3,60 mm giữa hai diode. Số này chưa tính nghiêng chân, sai số lắp hay tản nhiệt.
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
