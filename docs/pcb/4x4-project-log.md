# Project Log — Hệ thống Tái cấu hình Dàn Pin Mặt Trời 4×4 (Dynamic PV Array Reconfiguration) trên KiCad 10

> **Tệp quản lý ngữ cảnh & kỹ thuật trung tâm** — Mọi quyết định thiết kế, giả định, công thức tính toán, kết quả trung gian, danh sách linh kiện và nhật ký sự cố qua 6 giai đoạn đều được lưu trữ đầy đủ tại đây để đảm bảo tính đồng nhất xuyên suốt dự án.

---

## KiCad P10 ngày 17/12/2026

Nhóm giữ [P10 sau khi giãn 18 MOSFET](p10/README.md#giãn-cách-mosfet-ngày-1712) làm nền cho GĐ2. Giữ nguyên hai dãy diode, sơ đồ và BOM, gồm INA228 R005 5 mΩ và F1 có đế. Từ review độc lập, chỉ theo dõi nhiệt diode và MOSFET ở GĐ2. Chưa duyệt đặt bo hoặc ghép dàn.

Đã kiểm lại bản sao bằng KiCad 10.0.6. [Kiểm hình học](p10/audit.txt) xác nhận 578 đoạn, 121 via và chín vùng cấm đồng VOM. [ERC](p10/erc.rpt) sạch, [DRC](p10/check.rpt) còn sáu cảnh báo bề rộng tại NT1 và J3.6, không có lỗi, hở mạch hoặc sai khác sơ đồ. Ánh xạ GPIO đạt 512/512 mã. Chưa có số đo phần cứng.

[Bàn giao ngày 18/12](p10/HANDOFF.md#việc-ngày-18122026) gồm cân nhắc phương án mua linh kiện và rà báo cáo cuối kỳ. GĐ1 dừng ở thiết kế và mô phỏng.

## KiCad P10 ngày 16/12/2026

[Rà soát P10](p10/README.md) xác nhận đúng 16 diode bypass và 18 MOSFET. Đã bổ sung 114 model vào PCB và 11 footprint thư viện, xuất [GLB đủ 130 vị trí](p10/P10-3D.glb) và lập [dự toán linh kiện](p10/du-toan-P10.xlsx). Sơ đồ và đường đồng giữ nguyên. DRC vẫn còn sáu cảnh báo bề rộng.

Chưa duyệt gia công. [Bản đối chiếu](p10/doi-chieu-D-Q.pdf) ghi nhận đồng dưới cả chín VOM1271T chưa đáp ứng ghi chú 4,90 mm trên sơ đồ. Cần chốt yêu cầu này và sửa chữ đè lên ký hiệu MOSFET trong sheet kênh. Theo dõi ở [task 05](../progress/undone/05-thiet-ke-pcb.md).

## KiCad P10 ngày 15/12/2026

[P10 trên nhánh PhucPhan](p10/README.md) dùng sơ đồ điện R9 trong project `kicad/`. [Hai cách xếp trên 125 × 95 mm](p10/trial-125.csv) vướng bốn lỗ gá và các hàng khóa. Đã mở bo lên 150 × 150 mm theo chỉ đạo, đi dây, đổ đồng và kiểm lại 512 mã. [DRC](p10/check.rpt) còn sáu cảnh báo tại NT1 và J3.6, không có lỗi, kết nối hở hay sai khác sơ đồ. Dùng [bản in mới](p10/pdf/layout-P10.pdf) và [tọa độ mới](p10/assembly-map.csv) để kiểm mẫu.

## KiCad R9 ngày 15/12/2026

[So sánh](4x4-so-sanh-phucphan.md) · [Sơ đồ, BOM, ERC và kiểm 512 mã](r9/README.md). Tạo bản riêng từ PhucPhan `2ac185e`. Giữ Suoer sạc ắc quy và nguồn USB độc lập. Đổi sang STPS10L60D TO-220AC, INA228 R005, thêm Rg và Cgs. Đồng bộ hàng, bit và GPIO theo MATLAB và Compact. ALERT tạm ở GPIO15.

Đã đi dây và đổ đồng [R9 264 × 180 mm](r9/layout-R9.pdf). [DRC](r9/check.rpt) có 0 lỗi, 0 kết nối hở, 0 sai khác sơ đồ, còn hai cảnh báo ở NT1 và J3.6. [Kiểm hình học](r9/audit.txt) đạt 16 cặp dấu cực, chín cầu source và 126 via. Cần kiểm mass, kích trực tiếp, R005, nhiệt và bảo vệ trên mẫu. Chưa duyệt gia công hoặc ghép dàn.

## KiCad R8 ngày 14/12/2026

[Project R8 thu gọn](r8/README.md) nằm riêng trong `docs/archives/PV_Reconfig_4x4_compact`. Bố trí thử 180 × 120 mm vướng hàng khóa và diode. Bản 200 × 150 mm đã đi dây, đổ đồng và kiểm, giảm 57,8% diện tích so với R7. Giữ nguyên linh kiện và quy tắc R7. Còn kiểm mẫu và P1-A–G trước khi duyệt sản xuất.

## KiCad R7 ngày 14/12/2026

Đã sửa project chính sau khi cập nhật [sáu phase](4x4-plan.md#lộ-trình-sáu-phase) và [cơ sở thiết kế](4x4-co-so-thiet-ke.md). [Hồ sơ R7](r7/README.md) ghi thay đổi linh kiện, kích thước 312 × 228 mm, cách đấu module rời trong hộp, ERC, DRC và đối chiếu 512 mã. [Nhiệt MOSFET](4x4-phan-tich-phase-1.md#nhiệt-mosfet-khi-pcb-đặt-trong-hộp) là ước tính. Giữ 16 diode trên bo, để ngỏ phương án đặt sau từng tấm. Các mục dưới đây lưu diễn biến trước khi triển khai R7.

## Phản hồi về linh kiện ngày 14/12/2026

Sau khi đối chiếu P6, nhóm nhận phản hồi chọn bỏ 16 tản V5229W, trở lại 18 STP55NF06L, dùng module INA228 và cấp ESP32 bằng USB 5 V độc lập như kế hoạch gốc. [Bảng phản hồi](4x4-doi-chieu-linh-kien.md#lựa-chọn-cho-bản-tiếp-theo) giữ mục 2 và 4 mở. Mẫu module, shunt và hệ số đo còn cần xác định. Kiểm nhiệt diode, thời gian chuyển của cặp ST và dải dòng module. Trước khi bỏ cách ly nguồn và I²C, [kiểm đường mass](4x4-plan.md#nguồn-usb-và-mass-đo) khi chạy, nạp firmware và đo. KiCad, BOM và mô phỏng P6 vẫn giữ nguyên để đối chiếu.

## Đối chiếu linh kiện với kế hoạch gốc ngày 14/12/2026

Đã so [danh sách cuối Phase 1 của kasgau/CO4041](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/project_log.md#L807-L815) với 174 vị trí BOM và 60 vị trí bổ sung trên bo. [Bảng thay đổi và câu hỏi cho nhóm](4x4-doi-chieu-linh-kien.md) ghi riêng diode và tản, tầng đệm, nguồn cách ly, ba giá trị shunt, hiệu chuẩn và bảo vệ. Bản thử 292 × 252 mm giữ linh kiện P6 và xếp tản so le. Bo chính vẫn là 368 × 228 mm. Chưa duyệt thay linh kiện, đặt bo hoặc ghép dàn.

## Phase 6 — Layout và kiểm tra ngày 14/12/2026

**Mục tiêu và trạng thái.** Hoàn thành [PCB chính](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb) theo yêu cầu chuyển Phase 6. Chọn đường bao 368 × 228 mm để bố trí 32 dây, 16 diode có tản rời và chín kênh theo MATLAB. Đã đi hết 373 kết nối. KiCad 10.0.6 báo ERC sạch, DRC sau đổ lại đồng có 0 vi phạm, 0 kết nối bỏ ngỏ và 0 sai khác schematic–PCB. MATLAB đạt 512/512. [Bộ tệp rà soát và cách kiểm lại](4x4-phase-6.md) đi kèm [phiếu thử](phase6/kiem-thu.md). Chưa có mẫu, chưa duyệt sản xuất. Chờ nhóm xác nhận.

**Giả định và tính toán.** Hai lớp 70 µm, FR4 1,44 mm, hai lớp mask 10 µm, tổng 1,60 mm. Xét riêng dải 224 × 10 mm trên B.Cu, R nóng = 0,021 × 224 / (10 × 0,07) = 6,72 mΩ. Với 13,75 A, sụt 92,4 mV và tỏa 1,27 W nếu toàn dòng đi hết đoạn. Các cụm N2/N3 dùng 12 via, PV_ARRAY_PLUS dùng 20 via so với dự trù ceil(13,75 / 1,5) + 1 = 11 via cho toàn dòng. Cần xác nhận mạ lỗ, phân bố dòng và nhiệt. Phương án 1 oz cần đi lại.

### Bảng kiểm footprint bổ sung Phase 6

| Vị trí và nguồn | Đối chiếu với thư viện và bản vẽ | Còn xác minh |
|---|---|---|
| HS11–HS44 · [Assmann ASS 0871 HS rev05](https://www.assmann-wsw.com/uploads/datasheets/ASS_0871_HS.pdf) | [V5229W_HOLD](../archives/PV_Reconfig_4x4/libs/PV_Custom.pretty/V5229W_HOLD.kicad_mod), 32 × 14 mm, cao 25 mm. Hai neo 1/2 không phân cực, không gán net, bước 17,78 ±0,05 mm, lỗ hoàn thiện Ø1,80 ±0,05 mm theo hãng. Chọn pad Ø3 mm, vành 0,60 mm. F.Fab kín và lụa ba cạnh, kiểm hình bao bằng script do lắp chung diode. Bước 35 mm còn 3 mm. | Chốt dung sai xưởng, cách điện tab K, đệm, vít, lắp đủ 16 cụm và thử nhiệt P1-G. |
| D11–D44 · [STPS10L60D, tr. 5–6](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=5) | Lỗ vít tản Ø3,2 mm cao 18,3 mm. Từ đáy thân diode đến trục vít tính L6 − L5 = 12,30–13,10 mm, cần nâng thân khoảng 5,20–6,00 mm khi tản ngồi sát PCB. Tạm đặt hàng neo cách hàng chân diode 5,1 mm gồm 3,1 mm dự kiến đến mặt tiếp xúc và 2 mm đến neo. | Kiểm vị trí tab, chiều dài chân hữu dụng và độ dày cách điện bằng mẫu. Nếu lệch phải sửa vị trí và xuất lại. |
| H1–H8 | Footprint chuẩn KiCad MountingHole_3.2mm_M3, một lỗ NPTH Ø3,2 mm mỗi vị trí, không nối điện. | Kiểm đầu vít, trụ và khoảng hở với hộp. |

| Sự cố | Nguyên nhân và xử lý | Ảnh hưởng |
|---|---|---|
| ISS-6.1 · Hết chỗ tản và dây | Bản 175 × 87 mm và vị trí tạm Phase 5 chưa đủ cho 16 tản. Giữ tám domino mỗi cạnh, giãn hàng khóa 48 mm, thêm lỗ neo và trụ. | Chốt kích thước hộp, giá, panel và lối dây trước khi làm mẫu. |
| ISS-6.2 · Vòng gate | Bản thử dùng B.Cu cho một số gate. Đi S11 trước, lặp chín kênh trên F.Cu, tạo SRC riêng bên dưới. Dời via cạnh VOM để tăng khe cùng net với pad SMD từ 0,125 lên tối thiểu 0,325 mm toàn bo. | DRV phủ đủ 18,325 mm. Còn khoảng 1,55 mm sát lỗ gate ngoài hình chiếu SRC, kiểm Miller P1-D. |
| ISS-6.3 · Biên anten | DevKit nằm trong bo để chừa chỗ cho đầu nối và cáp. Cấm đường, via và đồng đổ dưới anten hai lớp. | Xác nhận khoảng trống theo [Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#positioning-a-module-on-a-base-board) và thử RF trong vỏ. |
| ISS-6.4 · Đối chiếu tự động | KiCad sắp lại thứ tự class và PCB có thêm 24 phần cơ khí. So class theo tên, giữ kiểm giá trị và ưu tiên. Kiểm riêng 210 footprint điện và danh sách neo, trụ. | Hai bo thử quy tắc bắt đủ 124 ca sai mỗi loại đồng. Kiểm riêng cả 84 vùng đồng vì có tên vùng lặp. |
| ISS-6.5 · Kích thước job | Nét Edge.Cuts rộng 0,15 mm làm job ghi 368,15 × 228,15 mm. Đã kiểm tim Gerber khép kín 368 × 228 mm. | Ghi kích thước tim trong README kèm ZIP. Xưởng cần xác nhận trước khi duyệt. |

**Tệp thay đổi.** PCB, footprint neo, [kiểm quy tắc](phase4/pv_rules.py), [kiểm schematic](phase5/check.py), [kiểm layout](phase6/verify.py), [DRC](phase6/drc.json), [PDF](phase6/layout-review.pdf), [iBOM](phase6/ibom-review.html), [ZIP](phase6/PV_4x4_P6-REVIEW-ONLY.zip), tài liệu Phase 4–6, kế hoạch và [tiến độ](../progress/README.md). Giữ mở [P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp), F1 và D_TVS1.

## Phase 5 — Schematic và đồng bộ ngày 14/12/2026

**Mục tiêu và kết quả.** Thay [schematic](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_sch) và đồng bộ [PCB](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb) theo yêu cầu chuyển Phase 5. Đã kiểm [sơ đồ phân cấp](phase5/schematic.pdf), [BOM](phase5/bom.csv), 108 net, 423 đầu nối và 512/512 mã với MATLAB R2026b. 423 + 27 NC + 36 TP + 22 pad J3 bổ sung = 508 pad điện. KiCad 10.0.6 báo ERC sạch, không sai khác schematic–PCB, không vi phạm hình học và còn 373 kết nối chưa đi dây. [Chi tiết và cách kiểm lại](4x4-phase-5.md).

| Sự cố | Nguyên nhân và xử lý | Kiểm lại |
|---|---|---|
| ISS-5.1 · Tên trùng | Chuyển chữ A/B lên trước số làm QB của MOSFET bên phải trùng đệm. Dùng QMA/QMB cho cặp công suất, QB cho đệm. | XML có đủ 210 reference duy nhất, so từng đường dẫn UUID với PCB. |
| ISS-5.2 · Cảnh báo GND2 | U_ISO1 có GND1 về GND_USB và GND2 về PV_MINUS. ERC suy luận theo tên mass. Ghi chân 5 là 0V2, giữ kiểu power input và chú thích GND2 ngay bên dưới. | Đối chiếu U_ISO1.4 và .5 với hai net độc lập, giữ nguyên mức kiểm ERC. |
| ISS-5.3 · Đảo số chân kéo xuống | Hai đầu điện trở RPD trong bản đầu bị ngược so với bảng dù ERC đạt. Sửa cả chín sheet. | [Script](phase5/check.py) kiểm RPD.1 ở BUF, RPD.2 về GND_USB qua XML và PCB. |
| ISS-5.4 · Khe 0,84 mm ở socket | NC của J1/J3 rơi vào Default, bị coi là khác miền USB. Xếp riêng 26 net NC của J1/J3 vào USB_CTRL. Sửa ngoại lệ Mornsun theo reference PS_ISO1. | Khe giữa USB và PV vẫn là 1 mm. Thử lại [quy tắc](phase4/test_rules.py) cho cả hai độ dày. |
| ISS-5.5 · Đế MINI | [Tờ FL1 hiện hành](https://www.littelfuse.com/assetdocs/mini-fl1-datasheet?assetguid=86e3ab08-0473-4acb-98d6-4cf3dbe2f0fa) ghi tương thích bước 7,62 mm. [Hình khoan 178.6764.0001 trang 87](https://docs.rs-online.com/df0f/0900766b8128f8a2.pdf) vẽ tâm 8 mm. | Dùng hình khoan cho bản thử. Bản vẽ cũ ghi 125 V, không suy ra định mức DC. Kiểm phiên bản, lắp thực và P1-F trước khi duyệt. |

### Kích thước đã áp dụng

Đơn vị mm. Bổ sung cho [bảng Phase 2](#bảng-kiểm-footprint-phase-2) về mã vỏ, thứ tự chân và chiều cao. [Thư viện dự án](../archives/PV_Reconfig_4x4/libs/PV_Custom.pretty/) có F.Fab, F.CrtYd và dấu hướng. Kiểm lại mask, dung sai lỗ sau mạ, chiều cao lắp và tản khi có mẫu. [Bản in 1:1](phase5/footprints-1to1.pdf) dùng cho đối chiếu cơ khí.

| Vị trí | Hình học Phase 5 và căn cứ |
|---|---|
| U_S | [Vishay trang 5](https://www.vishay.com/docs/83469/vom1271.pdf#page=5). Bước 2,54, tâm hàng 6,25, pad 1,15 × 0,90. Chân 1 ở góc trên trái. |
| QMA/B, D | [TI KCS0003B](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf#page=13). Bước 2,54, lỗ 1,20, pad 1,80 cho vành (1,8 − 1,2)/2 = 0,30. [ST TO-220AC](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=5) bước 5,08, lỗ 1,30, pad 2,10. Tab Q nối D, tab diode nối K. Đường bao chưa gồm tản. |
| QB | [Diodes trang 7](https://www.diodes.com/datasheet/download/DMN2056U.pdf#page=7). Xoay hình pad, tâm hàng cách 2,00, bước 1–2 là 1,90, pad 0,90 × 0,80. |
| U_MEAS1, U_ISO1 | [TI DGS0010A](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=46) bước 0,50, tâm 4,40, pad 1,45 × 0,30. [TI D0008A](https://www.ti.com/lit/ml/msoi002k/msoi002k.pdf#page=2) bước 1,27, tâm 5,40, pad 1,55 × 0,60. |
| PS_ISO1, U_LDO1 | [Mornsun trang 6](https://www.mornsun.cn/public/uploads/pdf/B_S-1WR3.pdf?t=20260611#page=6) lỗ 1,00, pad 1,70, tâm hàng cách mép trước 0,90. [MCP1702 trang 1](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP1702-Data-Sheet-DS20002008.pdf) theo GND/VIN/VOUT nhìn mặt chữ, dùng TO-92_Inline_Wide bước 2,54, lỗ 0,80, pad 1,50. Kiểm tạo hình chân. |
| R_SHUNT1, J1/J3 | [Bourns CRE R005](https://www.bourns.com/docs/product-datasheets/cre.pdf#page=2) hai pad 2,10 × 4,00, khe 4,10. [Socket](esp32-s3-n16r8.md) bước 2,54, lỗ 1,00, pad 1,70. Hai lựa chọn J3 cùng số pad. |
| F1, D_TVS1 | FL1 giữ hai lỗ 1,50, pad 3,00 cách 8,00, chốt Ø2,70 lệch 0,80 so với trục chân. [Vishay DO-201AD](https://www.vishay.com/docs/88301/15ke.pdf#page=5) bước 15,24, lỗ 1,60, pad 3,20, thân 9,50 × 5,30. Cả hai đang HOLD. |

**Bàn giao.** Đã thêm [thư viện symbol](../archives/PV_Reconfig_4x4/libs/PV_Custom.kicad_sym), sym-lib-table, footprint, S11–S33, điểm đo, vùng INA_FINE, cập nhật project, DRU, mã Phase 4–5, kế hoạch và tiến độ. Giữ các footprint lịch sử không dùng. Chưa lắp thử, chưa nghiệm thu P1-A đến P1-G. Chờ xác nhận trước Phase 6.

## Phase 4 — Quy tắc thiết kế PCB ngày 13–14/12/2026

**Mục tiêu và kết quả.** Phân [108 net Phase 3](phase3/netlist.csv) vào 10 nhóm, cập nhật [project chính](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) và thêm [22 quy tắc](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_dru). Chọn 2 oz làm phương án chính. Với ρ = 0,021 Ω·mm²/m, bus 100 mm rộng 10 mm dày 70 µm có R = 3 mΩ, sụt 41,25 mV và tỏa 0,567 W ở 13,75 A. Đồng 35 µm tăng rộng lên 20 mm để giữ tiết diện. [Phép tính, via và ngoại lệ](4x4-phase-4.md) dùng giả định để kiểm hình học. Chưa nghiệm thu nhiệt thực.

| Sự cố | Nguyên nhân | Xử lý và ảnh hưởng |
|---|---|---|
| ISS-4.1 · Net công suất rơi vào Default | Mẫu PV_PLUS* cũ không nhận PV_ARRAY_PLUS và PV_SHUNT_OUT, thiếu SRC_* | Đổi mẫu tên theo CSV, thử nhãn toàn cục và đường dẫn sheet. Kiểm lại sau khi đồng bộ Phase 5. |
| ISS-4.2 · Net chung mang nhiều mức dòng | PV_MINUS vừa có dòng dàn vừa nối IC. R005 có hai nhánh Kelvin. SRC_* vừa dẫn giữa hai MOSFET vừa hồi về VOM. | Giữ ngưỡng đường công suất, chỉ giảm cho đoạn nằm trọn trong vùng được đặt tên. Kiểm tiết diện vùng đồng và đường hồi bằng mắt sau fill. |
| ISS-4.3 · Khe và vành đồng | Chân DGS có khe 0,20 mm, Mornsun còn 0,84 mm, vành TO-92_Inline chỉ 0,15 mm | Giới hạn ngoại lệ ở INA_FINE và pad PS_ISO. Thử TO-92_Inline_Wide bước 2,54 với chân tạo hình, vành 0,35 mm. Kiểm lại với xưởng. |
| ISS-4.4 · Bo chính chưa có đường mạch | DRC không thể xác nhận áp dụng quy tắc trên bo chỉ có đường bao | Tạo hai bo tạm. KiCad 10.0.6 bắt đủ 124 ca sai mỗi bo, không có lỗi hình học ngoài dự kiến. Chạy lại DRC trên layout thật ở Phase 6. |

**Bàn giao.** Đã thêm [mã kiểm và dữ liệu](phase4/), cập nhật kế hoạch, báo cáo Phase 3–4 và [progress](../progress/done/13-pcb-4x4-phase-4.md). Đã thử xuất cấu hình 1 oz sang thư mục mới. Giữ nguyên schematic, layout và thư viện. Chờ nhóm xác nhận trước Phase 5.

## Phase 3 — Pinout và netlist ngày 13/12/2026

**Kết quả.** Theo yêu cầu chuyển Phase 3, đã lập [sơ đồ khối và bảng chân](4x4-phase-3.md), [netlist mục tiêu](phase3/netlist.csv) và [ánh xạ khóa](phase3/switches.csv). Điều khiển mức cao. GPIO từ S11 đến S33 theo hàng là 4, 5, 6, 7, 10, 11, 12, 13, 14. Dành 8/9 cho SDA/SCL. Mặt nạ TCT bằng tổng 2^GPIO của chín chân, tức 31.984 = 0x7CF0. Hai dãy 22 chân có 21 × 2,54 = 53,34 mm giữa hai đầu. Giữ hai vị trí J3 theo [bản tham chiếu](esp32-s3-n16r8.md).

| Vấn đề | Nguyên nhân và cách xử lý | Bàn giao |
|---|---|---|
| ISS-3.1 · Xung khởi động | Danh sách thử Phase 1 có GPIO18. [Espressif, bảng 2-2](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=18) nêu xung cao điển hình 60 µs. Bỏ chân này, tập trung tín hiệu trên J1. | Đo P1-D trên bo thật, không bảo đảm SP chỉ từ kéo xuống. |
| ISS-3.2 · Đảo chân hoặc đảo hàng | Socket J3 đếm từ trên xuống, pad footprint nguyên bo đếm ngược. MATLAB đọc trạng thái theo hàng dù lưu ma trận theo cột. | Đối chiếu 44 chân, từng cặp nút và [512 mặt nạ](phase3/states.csv). Thử đảo Q11A.2 và Q21A.2 trên bản sao, kiểm thử báo đúng Q11A.2 ở N1_1. |
| ISS-3.3 · Khác biệt giữa thiết kế và PCB hiện tại | Schematic cũ có 30 chân và NT1. J1.21 chưa biết khả năng cấp dòng trên biến thể shop. | Giữ 5V_USB qua J1.21 có điều kiện P1-B. Kiểm cáp, hai mass, 3V3 và I²C khi mất nguồn. Phase 5 xuất netlist KiCad để so lại. |

**Kiểm thử.** [Python](phase3/generate.py) kiểm BOM và sinh bốn CSV tại `docs/pcb/phase3/`. [MATLAB R2026b](../../pvreconfig-sim/grid/test_pinout_4x4.m) đạt 108 net, 423 điểm nối, 16 tấm, 9/9 khóa đơn, SP/TCT/BL/HC và 512/512 SmAll. Đã cập nhật kế hoạch, tài liệu S3, Phase 2–3, [progress](../progress/README.md), hai mục done và task 05/06/12. Tại thời điểm bàn giao Phase 3, chưa đổi KiCad.

## Phase 2 — Kiến trúc, BOM và thư viện ngày 13/12/2026

**Mục tiêu và trạng thái.** Đã lập [kiến trúc](4x4-phase-2.md), [BOM thiết kế](4x4-bom-phase-2.csv) và bảng kiểm dưới đây theo yêu cầu chuyển phase. Giữ [P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) mở. Bản này thay lựa chọn linh kiện cũ và đã được dùng ở [Phase 3](4x4-phase-3.md).

**Căn cứ.** Dàn 4S4P, 9 × 2 = 18 MOSFET, 16 diode, 16 + 1 = 17 domino. Với 13,75 A dự phòng, R005 tỏa 13,75² × 0,005 ≈ 0,945 W. Chọn CRE2512-FZ-R005E-3 vì có bảng giảm công suất, thông số trôi nhiệt và hướng dẫn lấy tín hiệu riêng. Mẫu đầu dùng CSD18533KCS, VOM1271T, DMN2056U-7 và STPS10L60D theo ca mô phỏng Phase 1. Giữ nguồn USB, cách ly DC-DC và I²C. [Phép tính và lựa chọn bảo vệ](4x4-phase-2.md#đo-và-bảo-vệ) chưa đủ để phê duyệt F1 hay TVS.

| Sự cố | Nguyên nhân | Xử lý và ảnh hưởng |
|---|---|---|
| ISS-2.1 · BOM cũ sai phiên bản | Schematic vẫn có 18 IRLB3034, 16 SB540, 9 trở 180 Ω, module INA226, hai socket 15 chân và nguồn 12 V | Dùng BOM Phase 2. Phase 5 thay các nhóm trên, bỏ J_BAT, F2, D_REV, PS1 và tụ nhánh cũ, gỡ NT1 và tách hai miền nguồn. Đổi hai kéo lên 4,7 kΩ thành bốn trở 2,2 kΩ, bổ sung đệm và Rg. |
| ISS-2.2 · Cùng tên vỏ nhưng pad khác | Footprint cục bộ của VOM và footprint mặc định của R005, INA228 khác bản vẽ | Lưu kích thước đích bên dưới. Phase 5 sửa trên bản sao trong project, in 1:1 và đối chiếu chân trước khi nhân kênh. |
| ISS-2.3 · Đế cầu chì sai dòng sản phẩm | Đế cũ ATO/ATC bước 10,16, ứng viên là MINI | Giữ FH, F15, F20 và TVS ngoài danh sách mua. Rà lỗ và rãnh theo bản vẽ FL1 đúng phiên bản, chờ P1-F. |
| ISS-2.4 · Tản và domino chiếm nhiều diện tích | 16 tản nếu lắp riêng có diện tích chiếu bằng 16 × 32 × 14 = 7.168 mm² trước khoảng hở, tùy hướng lắp | Không lấy kích thước layout thử làm ràng buộc. Phase 6 kiểm lối dây và cách điện vít, tab, chân tản. Chờ thử nhiệt cụm. |

### Bảng kiểm footprint Phase 2

Đơn vị mm. Đã đọc schematic, `PV_Custom.pretty` và pad thư viện KiCad 10 cài trên máy. Số pad và lỗ ở cột KiCad là kích thước thư viện hoặc đề xuất được ghi rõ. Ø lỗ là đường kính hoàn thiện cần xác nhận với xưởng. SMD không khoan. Chiều cao ghi theo thân hoặc bản vẽ, cần cộng khoảng cách lắp. Chưa nhập hay tự vẽ footprint mới.

| BOM và nguồn hãng | Bước chân, lỗ, pad và đối chiếu KiCad | Thứ tự chân, đường bao và chiều cao |
|---|---|---|
| U · [Vishay tr. 5](https://www.vishay.com/docs/83469/vom1271.pdf#page=5) | SOP-4 bước 2,54. Tâm hai hàng (7,40 + 5,10)/2 = 6,25, pad 1,15 × 0,90. **Sửa** `PV_Custom:SOP-4_VOM1271` đang 7,50 và 1,90 × 1,20. | 1 A, 2 K, 3 OUT−, 4 OUT+. Symbol nhúng đúng thứ tự. Chừa bao rộng 7,20 theo chân, dài 4,92, cao tới 2,32. Vẽ lại dấu 1 và courtyard theo pad mới. |
| Q · [TI KCS0003B tr. 12–13](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf#page=13) | Bước 2,54. `TO-220-3_Vertical` lỗ 1,10 pad 1,905 × 2. Bản vẽ TI ví dụ lỗ 1,20 pad 1,70. Dùng lỗ 1,20 làm mốc và kiểm vành đồng Phase 4. | 1 G, 2 D và tab, 3 S. Rộng tối đa 10,36, hình bao cao 19,65. In hướng tab, cách ly tab khác nút. |
| QB · [Diodes tr. 7](https://www.diodes.com/datasheet/download/DMN2056U.pdf#page=7) | `SOT-23` bước 0,95, pad 1,475 × 0,60. Hãng ghi C 2,0, X 0,8, X1 1,35, Y 0,9, Y1 2,9. Dựng theo hình hãng và kiểm hướng trục. | 1 G, 2 S, 3 D. Bao tối đa 3,00 × 2,55, cao 1,15. Đánh dấu chân 1. |
| D, HS · [ST tr. 1 và 5–6](https://www.st.com/resource/en/datasheet/stps10l60.pdf), [Assmann](https://www.assmann-wsw.com/uploads/datasheets/ASS_0871_HS.pdf) | `TO-220-2_Vertical` bước 5,08 trong dải 4,95–5,15, lỗ 1,10 pad 2 × 2. Tiết diện cực đại 0,88 × 0,70 có đường chéo 1,12. Rà lỗ ≥ 1,20 và dung sai. | K/tab về cực dương, A về âm. Xác minh số chân nhìn từ mặt chữ trước khi gán. Thân rộng tới 10,4, dày 4,6. Dự trù bao tản 32 × 14, cao 25. Chờ chốt lỗ chân tản, vít, chiều cao lắp và khoảng cách điện. |
| SH · [Bourns tr. 1–2](https://www.bourns.com/docs/product-datasheets/cre.pdf) | Nhóm R005–R009, A/B/L = 4,0/2,1/4,1. Hai pad 2,1 × 4,0, khe 4,1. **Thay** `R_2512_6332Metric` có pad 1,225 × 3,35, khe 4,70. | Quy ước 1 phía dàn, 2 phía F1. Lấy Kelvin riêng tại hai đầu. Thân tới 6,60 × 3,40, cao 1,10. Giữ chỗ đồng tản và cặp sense. |
| INA · [TI tr. 3 và 46](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=46) | `Sensor_Energy:INA228` gợi ý `TSSOP-10_3x3mm_P0.5mm`. Bước 0,50, pad 1,45 × 0,30 đúng, tâm hàng 4,30 so với DGS0010A 4,40. Tạo bản DGS theo TI. | 1–10 lần lượt A1, A0, ALERT, SDA, SCL, VS, GND, VBUS, IN−, IN+. Thân 3 × 3 danh nghĩa, cao 1,10 tối đa. Chừa chỗ hàn và dấu 1 phía A1. |
| ISO · [TI ISO1640B](https://www.ti.com/lit/ds/symlink/iso1640.pdf), [D0008A](https://www.ti.com/lit/ml/msoi002k/msoi002k.pdf#page=2) | Bước 1,27. `SOIC-8_3.9x4.9mm_P1.27mm` pad 1,95 × 0,60 tâm hàng 4,95. Ưu tiên mẫu TI 1,55 × 0,60 tâm 5,40 để giữ khoảng cách bên trong. | 1–4 VCC1/SDA1/SCL1/GND1, 5–8 GND2/SCL2/SDA2/VCC2. Thân 3,91 × 4,90, cao tới 1,75. Đánh dấu miền USB, không đổ đồng nối qua ranh giới. |
| PS · [Mornsun](https://www.mornsun.cn/public/uploads/pdf/B_S-1WR3.pdf?t=20260611), [bản vẽ tr. 4](https://hubtronics.in/docs/B0505S-1WR3.pdf#page=4) | SIP-4 bước 2,54 lỗ 1,00, đề xuất pad 1,70. Kiểm hình top view, bỏ footprint VRB. | 1 GND_USB, 2 Vin, 3 PV_MINUS, 4 V_RAW. 11,60 × 6,00 × 10,16 danh nghĩa. Đánh dấu 1, kiểm biên cách ly giữa 2 và 3. |
| LDO · [Microchip tr. 11 và 25](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP1702-Data-Sheet-DS20002008.pdf#page=25) | `TO-92_Inline` bước 1,27 lỗ 0,75 pad 1,05 × 1,50. Kiểm dung sai chân và vành đồng trước duyệt. | 1 GND, 2 VIN, 3 VOUT. Ký hiệu mặt phẳng, bao thân tới 5,21 × 4,19, chiều dài thân tới 5,34. |
| J · [Phoenix 1711725](https://www.phoenixcontact.com/en-us/products/printed-circuit-board-terminal-mkds-3-2-508-1711725) | `TerminalBlock_Phoenix_MKDS-3-2-5.08_1x02_P5.08mm_Horizontal` bước 5,08 lỗ 1,30 đúng hãng, pad 2,60. Chân vuông 0,90. Kiểm lỗ sau mạ. | 1 +, 2 − theo dự án. 10,16 × 11,2, cao lắp 18. In cực tính nhìn từ cạnh đấu, chừa tua vít và lối dây. |
| MCU, HDR · [Espressif](esp32-s3-n16r8.md), [Sullins 10492](https://www.sullinscorp.com/drawings/78_P%28N%29PxCxxxLFBN-RC%2C_10492-H.pdf) | `PinSocket_1x22_P2.54mm_Vertical` lỗ 1,00 so với 1,02 ±0,05, pad 1,70. Bước 2,54, hai vị trí J3 cách J1 22,86 hoặc 25,40. | Dùng bảng J1/J3 của nhóm, chỉ lắp 2 thanh. Thanh dài 56,38, cao 8,50. Chừa USB-C, anten và nút ở cả hai vị trí. Chờ xác nhận chiều cao cả cụm. |
| FH, F1 · [Littelfuse FL1](https://www.littelfuse.com/assetdocs/mini-fl1-datasheet?assetguid=86e3ab08-0473-4acb-98d6-4cf3dbe2f0fa) | **Loại** `Fuseholder_Blade_Auto_15A` bước 10,16 lỗ 1,80 pad 3,60. MINI FL1 hỗ trợ bước 7,62. Chờ bản vẽ đế để chốt rãnh, lỗ phụ và pad. | Hai đầu nối tiếp, chừa vùng rút cầu chì. Chưa duyệt chiều cao có cầu chì và courtyard. |
| TVS · [Vishay tr. 5](https://www.vishay.com/docs/88301/15ke.pdf#page=5) | `D_DO-201AD_P15.24mm_Horizontal` bước 15,24 lỗ 1,60 pad 3,20. Chân Ø tới 1,07. Kiểm khoảng uốn. | K về dương, vạch K trên lụa. Thân dài tới 9,5, Ø 5,3 lớn hơn mốc 5,2 thư viện. Chờ duyệt mã và độ nâng khỏi bo. |
| R, C, LED · [mã hàng trong CSV](4x4-bom-phase-2.csv) | Pad KiCad R0805 1,025 × 1,4, R1206 1,125 × 1,75, RL 2512 1,225 × 3,35. C0805 1 × 1,45, C1206 1,15 × 1,8. LED0805 0,975 × 1,4. | Điện trở và MLCC không cực, LED đánh dấu K. Đối chiếu chiều cao từng mã, khe hàn, lụa và courtyard sau khi chốt nguồn hàng. Không dùng pad RL cho SH. |

**Thư viện cần bổ sung ở Phase 5.** Dùng `Sensor_Energy:INA228`, `Transistor_FET:DMN2056U`, các symbol Device và đầu nối chuẩn khi khớp chân. Tạo thư viện symbol cục bộ cho VOM, CSD18533KCS, STPS10L60D, ISO1640BDR, MCP1702 và Mornsun nếu không có bản đúng chân. Có thể lấy mẫu từ [SnapEDA](https://www.snapeda.com/) hoặc [Ultra Librarian](https://www.ultralibrarian.com/) qua impart GUI, đối chiếu lại với bản vẽ hãng. Lưu bản sửa trong `PV_Custom.pretty`. Không dùng bản Q5A cho KCS. Rà pin 1, hướng nhìn, pad, lỗ, mask, lụa, F.CrtYd, chiều cao và hình in 1:1 trước khi gán hàng loạt.

**Tệp liên quan.** Thêm `4x4-phase-2.md`, `4x4-bom-phase-2.csv`. Cập nhật nhật ký, kế hoạch, kết luận Phase 1, mục bàn giao và task 05, 12. Không sửa schematic, PCB hoặc thư viện.

## Cập nhật 13/12/2026 — rà lại Phase 1

**Đã chốt** dàn 4 × 4, ESP32-S3 N16R8 44 chân cấp trực tiếp từ USB 5 V của Suoer ST-S1230 và INA228 hàn trực tiếp với shunt ngoài R005 5 mΩ 3 W. Dùng TCT cố định làm mốc so sánh. Xem [kế hoạch hiện hành](4x4-plan.md). Giữ hai miền mass riêng. Còn chọn linh kiện cách ly khối đo, MOSFET, bảo vệ và thời gian quét.

| Vấn đề | Nguyên nhân | Quyết định và bước kiểm tra |
|---|---|---|
| Nhầm thứ tự hàng và tên BL/HC | Log cũ đếm từ PV−, dùng tập khóa khác MATLAB | Dùng [quy ước MATLAB](4x4-plan.md#quy-ước-matlab). P11 ở phía PV+, P41 ở phía PV−. Mã từ S11 đến S33 theo hàng, bit 8 đến 0. Kiểm tra đủ 512 mã ở Phase 3. |
| `ISS-1.2` — Nguy cơ nối tắt đường PWM | [Nhóm đo](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) GND_USB ↔ BAT− và PV+ ↔ BAT+ đều 0 Ω ở thang 200 Ω. PV− không thông với BAT− hoặc GND_USB. | [Tách mass ESP32 khỏi PV−](4x4-plan.md#nguồn-usb-và-mass-đo), bỏ đường nối qua NT1 khi đổi nguồn ở Phase 5. Cách ly nguồn và I²C của INA228. Còn đo khi PWM hoạt động. Giá trị −20,7 V trong log cũ là ước tính. |
| `ISS-1.10` — R015 sát trần | 10,8 A × 15 mΩ = 162 mV, sát 163,84 mV | Chọn [R005, 3 W](4x4-plan.md#shunt-và-hiệu-chuẩn-ina228). Tại 10,8 A sụt 54 mV, tỏa 0,583 W. Dùng `ADCRANGE = 0`, `SHUNT_CAL = 4096`. Hệ số dòng đổi từ 20,8333 sang **62,5 µA/LSB** dù cùng giá trị thanh ghi hiệu chuẩn. Kiểm tra bằng dòng chuẩn. |
| Header không khớp | Cả hai schematic dùng DevKit 30 chân | Nhóm nhắm [ESP32-S3 N16R8 Type-C trên Shopee](esp32-s3-n16r8.md). Đã kiểm 44 pad Espressif. Bước chân 2,54 mm, tâm hai hàng 22,86 mm trên bản chuẩn. Dự trù vị trí hàng phải 25,40 mm cho bo rộng, bỏ yêu cầu đo tay. |
| Thư viện và layout thử | PS1 sai chân, VOM1271 khác bản vẽ pad, gate S31–S33 đi một phần ở B.Cu | Loại PS1 của nhánh 12 V, [đối chiếu VOM1271 với hãng](4x4-plan.md#các-điểm-đã-rà-ở-bản-thử-trước-phase-5) và đi lại vòng gate. Chưa sửa file KiCad. |

### Tổng kết tính toán Phase 1 ngày 13/12/2026

**Đã hoàn tất tính toán và kiểm thử phần mềm. Chưa nghiệm thu phần cứng.** Xem [báo cáo kết quả](4x4-phan-tich-phase-1.md) và [task 12](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#tiếp-tục-phase-1). Giữ BOM và KiCad ở trạng thái chờ nhóm xác nhận.

| Vấn đề | Nguyên nhân, xử lý và tác động |
|---|---|
| ISS-1.16 — Sạc, TVS và cầu chì | [Catalogue](4x4-phan-tich-phase-1.md#điều-kiện-ghép-suoer-và-bình) ghi bình 100–150 Ah, nhóm có 20 Ah, chưa biết giới hạn dòng nạp. Voc lạnh giả định tới 38,85 V kể cả 5% sai khác. 1.5KE36A chỉ có VRWM 30,8 V, loại khỏi phương án. Chưa có TVS chứng minh kẹp dưới 50 V. Ngắn mạch PV khoảng 11 A không bảo đảm F1 15 A ngắt. Kiểm riêng sự cố từ bình và dòng ngược. |
| ISS-1.17 — Nhiệt cộng dồn | [Quét đủ 512 mã](../../pvreconfig-sim/results/candidate_4x4_heat.csv) cho tới 8 diode cùng tỏa tổng 9,62 W, cả khóa và R005 là 10,16 W. Khác ca D22 2,824 W. Thử tản riêng và theo cụm. Rà diện tích bo, tab và chi phí trước khi chốt. |
| ISS-1.18 — Sai số PWM | [Tín hiệu giả lập](../../pvreconfig-sim/grid/test_window_4x4.m) cho 52 W khi tích phân V × I đồng thời, 94,4 W khi nhân trung bình và 60,48 W khi trễ dòng 50 µs. Đã thêm hàm tính theo cửa sổ. Đo lại ở duty thực, hiệu chuẩn và xác minh pha trước khi xếp hạng. |

**Đã kiểm** — Chạy lại 353.280 điểm bằng MATLAB R2026b. Ba CSV khóa, diode và gain giữ nguyên từng byte. Thêm bảng nhiệt 72 dòng. Các bộ test stress, linh kiện và cửa sổ công suất đều đạt. [Dự toán](4x4-phan-tich-phase-1.md#dự-toán-một-bo-thử) lần đầu khoảng 3,80–5,15 triệu đồng, có khoản tạm tính.

**Tệp cập nhật** — Báo cáo và plan PCB, nhật ký này, README tiến độ và các task 03, 05, 06, 07, 12. Trong [mô phỏng](../../pvreconfig-sim/README.md) cập nhật README, `grid/run_candidate_4x4.m`, `grid/test_candidate_4x4.m`, thêm `grid/pv_window_4x4.m`, `grid/test_window_4x4.m` và `results/candidate_4x4_heat.csv`.

### ISS-1.15 — Chi phí cách ly và dòng LED khi TCT

**13/12/2026, Phase 1.** Nhóm chưa chốt UCC, ISO hay VOM. Đã đối chiếu sơ đồ cục bộ `docs/archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_sch` có 9 VOM1271, chưa có UCC12050 hay ISO164x. Đề xuất dưới đây cập nhật thứ tự thử ở ISS-1.14.

- **Nguồn đo** — [B0505S-1WR3 + MCP1702-3302E/TO + ISO1640BDR](4x4-nguon-do.md#phương-án-tiết-kiệm) khoảng 147.240 đ cho ba linh kiện theo giá tham khảo, chưa tính trở, tụ và phí mua. Tải sau ổn áp khoảng 11,11 mA theo phép cộng tĩnh, dưới mức tối thiểu 20 mA của Mornsun. Đặt trở 180 Ω 1 W song song đầu ra thô để thử. Kiểm 4,2–6,5 V trước ổn áp và 3,0–3,6 V sau ổn áp khi xác lập. Giữ UCC12050 dự phòng và xác minh lại báo giá.
- **Kích gate** — [Ưu tiên thử DMN2056U phía USB](4x4-kich-gate.md) vì dòng LED khi kích trực tiếp có thể dưới 10 mA nếu GPIO sụt áp. Thử 270 Ω từ 5 V với VOM1271T. Dự trù tải qua LDO DevKit giảm 699 → 574 mA, tổng USB tăng 899 → 934 mA. Đo lúc reset, TCT và Wi-Fi phát. Chưa duyệt TLP3906 thay trực tiếp vì dải dòng LED khác.
- **Chưa kiểm chứng** — Ghi dạng sóng hai chiều, dòng thực, ảnh hưởng đầu đo, SOA, kích giả và thời gian ổn định theo [phiếu thử](4x4-kich-gate.md#điều-kiện-chuyển-sang-thử-cả-dàn). Đã cập nhật tài liệu nguồn, kích gate, [linh kiện](4x4-linh-kien-thu.md), [kế hoạch](4x4-plan.md), [tiến độ](../progress/README.md), task 03 và [task 12](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md). Chưa sửa KiCad hoặc đặt hàng.

### ISS-1.14 — Nguồn USB và cách ly INA228

**13/12/2026, đang ở Phase 1.** Sau kết quả thông mạch của ISS-1.2, đã [tính dòng và so phương án cách ly](4x4-nguon-do.md). Cập nhật [plan](4x4-plan.md#phương-án-thử-nguồn-và-i²c), [task 03](../progress/undone/03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động), [task 12](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#tiếp-tục-phase-1) và [bàn giao](../progress/README.md). Chưa đặt hàng hoặc sửa KiCad.

| Phát hiện | Đề xuất và điều kiện kiểm tra |
|---|---|
| Tải đo nhỏ, dòng đầu vào DC-DC vẫn đáng kể | Thử [UCC12050DVE](https://www.ti.com/lit/ds/symlink/ucc12050.pdf#page=7) 3,3 V trước vì giá thấp hơn [R05CT05S-R](https://recom-power.com/pdf/Econoline/RxxCTxx.pdf#page=3). Không tải ở 5 V vào lần lượt khoảng 0,45 và 0,40 W. Kiểm VINP, gợn, nhiệt và khởi động với 0–20 mA. Dự trù cả USB 899 mA khi Wi-Fi và TCT, cần đo đỉnh và kiểm LDO. |
| [ISO164x](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=14) có hai mức thấp khác nhau | Phía 1 tới 0,71 V, đặt ở ESP32. Phía 2 tới 0,40 V, sát ngưỡng [INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=6). Thử ISO1641 vì SCL chỉ cần đi từ ESP32 đến INA228. Dòng tính tĩnh phía PV 9,61 mA so với 11,11 mA với ISO1640. Đo sườn, mức thấp ở 100 kHz và phục hồi sau mất nguồn. |
| ALERT có thể báo giả khi mất nguồn PV | Ưu tiên đọc CNVRF, loại mẫu khi mất ACK. Nếu cần ngắt, tính lại với ISO1642 và kéo lên 10 kΩ phía PV, tổng tĩnh 15,27 mA. |

### ISS-1.13 — Chọn ca thử cho một kênh

[Quét 353.280 điểm xác lập](4x4-ca-thu.md) với CSD18533KCS và STPS10L60D cho dòng S22 tới 5,50 A và áp mở S21 tới 16,12 V khi PWM dẫn. Hai cực trị ở hai ca khác nhau. Dòng diode tới 5,42 A khi xét mọi mã và 2,71 A trong tập mã tốt nhất đã chọn. Cần đo chuyển mạch với VOM1271T và rà nhiệt diode khi lưu mã lâu. Chưa chốt BOM.

### ISS-1.12 — Đính chính thông số VOM1271 và cách kiểm SOA

Nhóm chưa mua linh kiện công suất. [So sánh linh kiện thử](4x4-linh-kien-thu.md) ưu tiên CSD18533KCS với VOM1271T, đánh giá STPS10L60D và phương án thoát nhiệt trước khi chốt BOM. Ở IF = 10 mA và 25 °C, Vishay ghi VOC tối thiểu 7,8 V và ISC tối thiểu 6 µA. Các suy luận cũ về thời gian bật tối đa từ Qg/ISC, thời gian tắt theo tỉ lệ điện dung và SOA từ năng lượng avalanche chưa đủ căn cứ. Cần đo một kênh và kiểm lại trạng thái tắt khi có xung PWM.

### ISS-1.11 — Dòng qua khóa biên và diode bypass vượt giả định ban đầu

- **Phát hiện** — [Quét MATLAB ngày 13/12](4x4-stress.md) cho S11 đạt 4,05 A, S22 đạt 5,50 A, D22 đạt 5,42 A, áp khóa mở đạt 17,10 V trong tập thử. Đã đối chiếu các ca S11, S22 và D22 bằng bộ giải gốc.
- **Nguyên nhân** — Dòng nhánh gồm cả dòng qua bypass và dòng ngược. Phép tính cũ ở mục B giới hạn mỗi nhánh bằng Isc một tấm nên đánh giá thấp ứng suất. Nhiệt độ còn làm thay đổi Isc trong mô hình NOCT.
- **Xử lý** — Bỏ giả định 2,7 A là trần dòng khóa biên và 5,4 A là trần khóa giữa. Dùng 5,5 A/khóa và 11 A/bus làm điểm tính lại trước khi cộng dự phòng. Với STP55NF06L, ở 5,5 A và Ta 40 °C, [ước tính nhiệt sơ bộ](4x4-stress.md#ước-tính-nhiệt-sơ-bộ-cho-stp55nf06l) cho Tj 93,3 °C, cả cặp 1,71 W. Chưa kết luận về tản nhiệt. Đánh giá nhiệt diode ở ca 5,42 A và kiểm tra xung riêng. Các giá trị mô phỏng chưa phải định mức linh kiện.
- **Ảnh hưởng** — Rà lại MOSFET, diode bypass, đường đồng và cọc đấu. Chưa chốt SB540. Khi so gain, tính lại cả công suất TCT với cùng Ron. Script, kết quả CSV, giới hạn mô hình và cách tái lập có trong [báo cáo](4x4-stress.md).

**Phạm vi lưu trữ** — Các tính toán, sơ đồ, BOM và phương án nguồn ban đầu bên dưới được giữ để truy vết. Đặc biệt, các hình minh họa ứng suất cũ ở mục B đánh số từ PV−. Dùng bảng và sơ đồ MATLAB đã cập nhật trong mục B khi làm PCB và firmware.

## Phương án thiết kế ban đầu

| Hạng mục | Quyết định đã chốt | Tác động chính |
| :--- | :--- | :--- |
| **Kiến trúc chuyển mạch** | **9 khóa nối ngang (cross-tie)** trên ma trận 4S4P cố định (4 chuỗi 4S đấu cố định trên PCB; 9 cặp MOSFET back-to-back = **18 MOSFET**). | Tạo đủ 4 cấu hình SP, BL, HC, TCT; tối ưu diện tích PCB, tổn hao dẫn và số chân GPIO. |
| **Bảo vệ dàn pin trên PCB** | **16 diode bypass Schottky** (1 diode song song mỗi tấm, cho phép DNP nếu tấm đã có sẵn) + **1 cầu chì tổng** + **1 diode TVS chống xung đầu ra** (không dùng diode chặn chuỗi). | Chống hot-spot khi che bóng cục bộ, bảo vệ xung quá áp cho MOSFET 60V và INA228 85V, tránh sụt áp 0.4–0.5V ở mỗi chuỗi. |
| **Tương thích sạc PWM Suoer 30A (12V)** | Giữ nguyên phần cứng ma trận 4S4P nối thẳng đầu ra sang bộ sạc như đề bài; phân tích đầy đủ rủi ro áp/hiệu suất PWM và khuyến nghị nâng cấp MPPT hoặc hệ 24V khi chạy thực tế. | Không phát sinh mạch buck công suất lớn hay khóa cắt phụ ngoài phạm vi đồ án. |
| **Mạch cách ly & kích Gate** | **9× Opto quang điện `VOM1271T`** (SOP-4 pitch 2.54 mm, tích hợp xả nhanh JFET nội), **kích trực tiếp từ 9 chân GPIO ESP32-S3** qua điện trở hạn dòng ($I_F \approx 10\text{ mA}$). | Không cần 9 nguồn DC-DC cách ly `B0512S-1W`; tổng dòng tải thấp, dùng trực tiếp nguồn USB; **bắt buộc dùng MOSFET Logic-Level $Q_g$ thấp**. |
| **Đo lường INA228 & Tham chiếu Mass** | Giao tiếp I2C trực tiếp với ESP32-S3; đo **High-side trên `PV+`**; nối đơn điểm **`GND_ESP32` ↔ `PV-`**. | Cần cấp nguồn USB cách ly cho ESP32-S3 (sạc rời/pin dự phòng/laptop chạy pin), **tuyệt đối không nối chung `BAT-`** do sạc PWM Suoer là loại dương chung. |
| **Module cắm sẵn** | **`ESP32-S3 DevKit N16R8`** (44 chân, 16MB Flash + 8MB Octal PSRAM) + **Module INA228 R015** bán sẵn (chuẩn Adafruit / breakout shunt $0.015\,\Omega$, 2512 2W, 10A). | Bắt buộc tránh chân Octal PSRAM (`GPIO35, GPIO36, GPIO37`); **bắt buộc dùng `ADCRANGE = 0` ($\pm 163.84\text{ mV} \Rightarrow \pm 10.92\text{ A}$)**; phải đo thước kẹp kích thước module thực tế trước khi xuất Gerber. |
| **Tiện ích hiển thị** | Chỉ bổ sung **9 LED báo trạng thái khóa** (mắc song song đường điều khiển qua trở $1\text{ k}\Omega$). | Trực quan hóa cấu hình SP/BL/HC/TCT đang chạy; chỉ tăng ~1.2 mA/chân GPIO. |
| **Chu kỳ quét & chuyển cấu hình** | **ESP32-S3 quét tuần tự và đổi cấu hình mỗi 10–15 phút** ($T_{\text{scan}} = 600\text{--}900\text{ s}$). | Tần số đóng cắt cực thấp ($f_{sw} \le 0.0033\text{ Hz}$ $\Rightarrow P_{sw,\text{avg}} \le 1.4\text{ mW} \approx 0$); dư thời gian chờ ổn định (`50–100 ms`) và lấy trung bình phần cứng trên INA228 để lọc nhiễu băm xung PWM Suoer. |
| **Gia công PCB & Kết nối** | **JLCPCB / PCBWay** — PCB **2 lớp, đồng 2oz** (có tính dự phòng **1oz**), tối ưu thu gọn kích thước bằng **linh kiện dán SMD kết hợp THT** (Tier 1 ~125×95 mm hoặc Tier 2 $\le 100\times 100\text{ mm}$), dùng **Domino THT 5.08 mm / 3.81 mm** cho 32 dây vào + 2 dây ra. | Cắt giảm 37–49% diện tích PCB, giảm mạnh chi phí gia công JLCPCB và giảm điện cảm vòng Gate chống nhiễu Miller. |
| **Công cụ & Đầu ra** | **KiCad 10** — Hướng dẫn chi tiết tự vẽ GUI + tạo sẵn tệp hỗ trợ thực tế (`project_log.md`, `.kicad_dru`, Python scripts kiểm tra Netlist/Pinout/DRC và xuất BOM). | Đồng bộ cú pháp KiCad 10 (`.kicad_dru`, `kicad-cli`, Python API). |

---

# PHASE 1: Phân tích Lý thuyết, Tính toán Điện – Nhiệt – Động học Gate & Tài liệu Tham khảo

## 1.1. Mục tiêu & Trạng thái Phase
- **Mục tiêu:** Xây dựng nền tảng lý thuyết cho ma trận PV 4×4 (SP, TCT, BL, HC); tính toán toàn bộ thông số điện áp/dòng điện/công suất (tại $V_{oc\_max} = 8.55\text{ V}$/tấm và giả định $I_{sc} = 2.7\text{ A}$/tấm); tính toán chi tiết cảm biến **INA228 shunt R015 ($0.015\,\Omega$)**; đánh giá tương thích **bộ sạc PWM Suoer 30A (hệ 12V)**; kiểm tra sâu **nhiệt độ MOSFET theo $R_{DS(on)}(T_j)$**, **động học kích Gate với `VOM1271T`** và **rủi ro ghép tụ Miller**; tổng hợp tài liệu học thuật có thật.
- **Trạng thái lịch sử** — Các giả định ban đầu dưới đây đã được cập nhật ở đầu nhật ký.

---

## 1.2. Thông số, Giả định & Công thức Tính toán Chi tiết

### A. Thông số dàn pin 4×4 & Giả định bảo thủ
| Thông số | Ký hiệu | Giá trị | Nguồn / Ghi chú giả định |
| :--- | :---: | :---: | :--- |
| Số tấm pin & Cấu trúc | $m \times n$ | $4 \times 4 = 16$ tấm | 4 hàng nối tiếp (4S) × 4 cột song song (4P), tổng 32 dây vào PCB |
| Công suất định mức 1 tấm | $P_{mpp,1}$ | $15.0\text{ W}$ | Theo yêu cầu hệ thống (tấm 6V–15W) |
| Điện áp làm việc cực đại 1 tấm | $V_{mp,1}$ | $6.0\text{ V}$ | Giá trị danh định cho tấm 6V (dùng ước tính $I_{mp}$) |
| Dòng điện làm việc cực đại 1 tấm | $I_{mp,1}$ | $2.50\text{ A}$ | $I_{mp,1} = P_{mpp,1} / V_{mp,1} = 15.0 / 6.0 = 2.50\text{ A}$ |
| Điện áp hở mạch cực đại 1 tấm *(Đo thực tế)* | $V_{oc,\max,1}$ | **$8.55\text{ V}$** | **Đo thực tế khi tấm pin mát & nắng mạnh** (hệ số nhiệt âm của $V_{oc}$); trong bảng quét tải khi tấm ấm/nóng đạt $7.90\text{--}8.22\text{ V}$ |
| Dòng ngắn mạch 1 tấm *(Giả định)* | $I_{sc,1}$ | **$2.70\text{ A}$** | **Giả định bảo thủ** ($1.08 \times I_{mp,1}$); cần cập nhật lại nếu đo thực tế hoặc có datasheet chính xác của tấm pin |
| Nhiệt độ môi trường thiết kế | $T_a$ | **$40^\circ\text{C}$** | Bảo thủ cho môi trường thí nghiệm ngoài trời/trong hộp tại Việt Nam |

**Tính toán toàn dàn 4S4P (Theo biên độ thiết kế bảo thủ vs. Số liệu đo thực tế 1 tấm):**
- Điện áp hở mạch cực đại chuỗi 4S:
  $$V_{oc,4S,\max} = 4 \times 8.55\text{ V} = \mathbf{34.20\text{ V}} \qquad (\text{Đo thực tế tấm mát/nắng mạnh; khi tấm nóng đo bảng tải: } 4 \times 8.22 = \mathbf{32.88\text{ V}})$$
- Điện áp điểm công suất cực đại chuỗi 4S:
  $$V_{mp,4S,\text{nom}} = 4 \times 6.0\text{ V} = \mathbf{24.00\text{ V}} \qquad (\text{Đo thực tế tại MPP: } 4 \times 4.68 = \mathbf{18.72\text{ V}})$$
- Dòng ngắn mạch cực đại 4P:
  $$I_{sc,4P,\text{design}} = 4 \times 2.70\text{ A} = \mathbf{10.80\text{ A}} \qquad (\text{Đo thực tế max: } 4 \times 2.28 = \mathbf{9.12\text{ A}})$$
- Công suất cực đại toàn dàn 16 tấm:
  $$P_{\max,\text{nom}} = 16 \times 15.0\text{ W} = \mathbf{240.0\text{ W}} \qquad (\text{Đo thực tế: } 16 \times 7.63\text{ W} \approx \mathbf{122.1\text{ W}})$$

#### Đối chiếu Số liệu Đo Thực tế 1 Tấm PV (11 điểm tải điện trở $R$)

| STT | $R$ ($\Omega$) | $V_{oc}$ (V) | $I_{sc}$ (A) | $V_{\text{mạch}}$ (V) | $I_{\text{mạch}}$ (A) | $V/I$ ($\Omega$) | $P = V \cdot I$ (W) | $FF$ | Ghi chú kiểm định |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | 15.00 | 8.10 | 2.05 | 7.45 | ~~6.48~~ *(~0.48)* | ~~1.15~~ | ~~48.28~~ *(~3.58)* | — | **Cảnh báo lỗi nhập liệu:** $I > I_{sc}$ vô lý; $V/R = 0.50\text{ A}$ $\Rightarrow$ gõ nhầm `0.48` thành `6.48` |
| 2 | 10.00 | 8.05 | 2.00 | 7.05 | 0.69 | 10.22 | 4.86 | 0.302 | Hợp lệ (dư $+0.22\,\Omega$ điện trở dây/tiếp xúc) |
| 3 | 6.80 | 8.02 | 2.09 | 6.60 | 0.95 | 6.95 | 6.27 | 0.374 | Hợp lệ |
| 4 | 5.00 | 7.99 | 2.08 | 6.07 | 1.17 | 5.19 | 7.10 | 0.427 | Hợp lệ |
| 5 | 4.70 | 8.08 | 2.23 | 5.98 | 1.26 | 4.75 | 7.53 | 0.418 | Hợp lệ (bức xạ lúc đo cao hơn nhẹ, $I_{sc}=2.23\text{ A}$) |
| 6 | 3.75 | 7.95 | 2.09 | 5.41 | 1.39 | 3.89 | 7.52 | 0.453 | Hợp lệ |
| 7 | 3.20 | 7.90 | 2.06 | 4.92 | 1.52 | 3.24 | 7.48 | 0.460 | Hợp lệ |
| **8** | **2.78** | **8.18** | **2.04** | **4.68** | **1.63** | **2.87** | **7.63** | **0.457** | **Đỉnh công suất thực tế (MPP):** $V_{mp}=4.68\text{ V}$, $I_{mp}=1.63\text{ A}$ |
| 9 | 2.42 | 8.22 | 2.07 | 4.30 | 1.73 | 2.49 | 7.44 | 0.437 | Hợp lệ |
| 10 | 2.17 | 8.02 | 2.04 | ~~6.07~~ *(~3.85)* | 1.70 | ~~3.57~~ | ~~10.32~~ *(~6.55)* | — | **Cảnh báo lỗi nhập liệu:** $I \cdot R = 3.69\text{ V}$ (cộng dây $\approx 3.85\text{ V}$), `6.07` bị copy nhầm từ STT 4 |
| 11 | 1.79 | 8.22 | 2.28 | 3.67 | 1.93 | 1.90 | 7.08 | 0.378 | Hợp lệ ($I_{sc}$ đo cực đại = **$2.28\text{ A}$**, $V_{oc}$ max = **$8.22\text{ V}$**) |

**Nhận xét kỹ thuật từ bộ số liệu đo thực tế:**
1. **Khung thông số đo thực tế:**
   - **$V_{oc,\max}$ thực tế:** Đạt tới **$8.55\text{ V}$/tấm ($34.20\text{ V}$ cho chuỗi 4S)** khi tấm pin ở nhiệt độ mát dưới nắng mạnh (phù hợp vật lý hệ số nhiệt âm của tế bào quang điện Si $\beta_{Voc} \approx -0.3\text{ đến }-0.4\%/^\circ\text{C}$: chênh nhiệt bề mặt $10\text{--}15^\circ\text{C}$ làm $V_{oc}$ tăng thêm $\approx +0.33\text{ V}$ so với $8.22\text{ V}$ lúc tấm nóng).
   - **Trong bảng quét 11 điểm tải (tấm ấm/nóng hơn):** $V_{oc} = 7.90\text{--}8.22\text{ V}$ (TB $8.07\text{ V}$), $I_{sc} = 2.00\text{--}2.28\text{ A}$ (TB $2.09\text{ A}$), $P_{mp} = 7.63\text{ W}$ tại $V_{mp} = 4.68\text{ V}, I_{mp} = 1.63\text{ A}$. Hệ số lấp đầy $FF \approx 0.457$ và điện trở nối tiếp nội $R_s \approx \frac{7.05 - 6.07}{1.17 - 0.69} \approx 2.04\,\Omega$.
2. **Chiến lược thiết kế kép (Giữ chặt biên độ an toàn phần cứng):**
   - **Điện áp:** Khóa chặt $V_{oc,4S,\max} = \mathbf{34.20\text{ V}}$ (giá trị đỉnh thực tế khi mát + nắng mạnh) làm chuẩn bắt buộc cho chọn MOSFET ($V_{DSS} \ge 60\text{ V}$), TVS **`1.5KE43A`** ($V_{RWM} = 36.80\text{ V} > 34.20\text{ V}$, còn dư $2.60\text{ V}$ không rò dòng) và biên độ `VBUS` của `INA228` ($85\text{ V}$, dư $2.49\times$).
   - **Dòng điện:** Dù $I_{sc}$ đo trong bảng đạt cực đại $2.28\text{ A}$ ($9.12\text{ A}$ cho 4P), ta vẫn giữ khung thiết kế bảo thủ **$2.70\text{ A}$/tấm ($10.80\text{ A}$ cho 4P)** để định cỡ cầu chì `15A` và đường đồng PCB (phòng trường hợp bức xạ cực đại ngoài trời cao hơn lúc đo bảng), đồng thời đối chiếu điểm vận hành thực tế:
   - **MOSFET `STP55NF06L` (không tản nhiệt):** Tại dòng khóa biên thực tế $2.28\text{ A}$ $\Rightarrow T_j = \mathbf{47.3^\circ\text{C}}$ ($P_{\text{pair}} = 0.233\text{ W}$); tại khóa giữa xấu nhất thực tế $2 \times 2.28 = 4.56\text{ A}$ $\Rightarrow P_1 = 0.525\text{ W}$, $P_{\text{pair}} = 1.051\text{ W}$, $\Delta T = 32.8^\circ\text{C} \Rightarrow \mathbf{T_j = 72.8^\circ\text{C}}$ (cực kỳ mát, dư $> 102^\circ\text{C}$ dưới $175^\circ\text{C}$!).
   - **INA228 R015 (`ADCRANGE = 0`, `SHUNT_CAL = 4096`):** Tại MPP thực tế ($6.52\text{ A}$) $\Rightarrow V_{\text{shunt}} = 97.80\text{ mV}$ ($59.7\%$ thang $\pm 163.84\text{ mV}$), $P_{\text{shunt}} = \mathbf{0.638\text{ W}}$; tại ngắn mạch đo cực đại ($9.12\text{ A}$) $\Rightarrow V_{\text{shunt}} = 136.80\text{ mV}$ ($83.5\%$ FS, dư $1.80\text{ A}$), $P_{\text{shunt}} = \mathbf{1.248\text{ W}}$ ($62.4\%$ định mức 2W) — **phù hợp thực tế rất tốt**, tuy nhiên lưu ý biên độ tại ngưỡng bảo thủ $10.80\text{ A}$ rất sát trần ADC ($10.92\text{ A}$, $1.75\text{ W}$).
   - **Sạc PWM Suoer 30A (hệ 12V):** Vì $V_{mp,4S,\text{đo}} = 4 \times 4.68 = \mathbf{18.72\text{ V}}$ (thay vì $24.0\text{ V}$ lý tưởng), khi sạc PWM ghim áp xuống $13.5\text{ V}$ ($3.38\text{ V}$/tấm, công suất $\approx 6.7\text{ W}$/tấm $\Rightarrow 107\text{ W}$ toàn dàn so với $122.1\text{ W}$), **tổn hao ghim áp PWM thực tế giảm mạnh chỉ còn $\approx 12\text{--}15\%$** (so với $41.5\%$ ở mô hình lý tưởng 24V)! Tuy nhiên, **$V_{oc,4S,\max} = 34.20\text{ V}$** (khi tấm mát, nắng mạnh và ắc quy đầy hở mạch) vẫn vượt mức khuyến cáo $23\text{--}25\text{ V}$ ở chế độ 12V và cảnh báo Dương chung (`PV+ = BAT+`) vẫn giữ nguyên.

---

### B. Lý thuyết Ma trận 4×4 (SP, TCT, BL, HC) & Số lượng Khóa chuyển mạch

Theo [MATLAB](4x4-plan.md#quy-ước-matlab), hàng 1 nối PV+, hàng 4 nối PV−. Trong mỗi cột c, ba nút giữa là
- `N1_c = P1c− = P2c+`
- `N2_c = P2c− = P3c+`
- `N3_c = P3c− = P4c+`
- Số lượng khóa chuyển mạch nối ngang hai chiều cần thiết:
  $$N_{sw} = (m - 1)(n - 1) = (4 - 1)(4 - 1) = \mathbf{9\text{ khóa}}$$
  Ký hiệu $S_{k,j}$ nối giữa nút $N_{k,j}$ và nút $N_{k,j+1}$ với $k \in \{1,2,3\}$ (tầng hàng) và $j \in \{1,2,3\}$ (khe cột giữa cột $j$ và $j+1$).
- Mỗi khóa $S_{k,j}$ gồm **2 MOSFET kênh N đấu ngược lưng kiểu Common-Source** ($S_1 \equiv S_2$, $G_1 \equiv G_2$, $D_1 = N_{k,j}$, $D_2 = N_{k,j+1}$) $\Rightarrow$ Tổng số MOSFET: **$9 \times 2 = 18$ MOSFET**.

#### Mô tả Trực quan Bài toán "Điện áp nổi" (*Floating Node*) $\rightarrow$ Kết luận Dùng Back-to-Back MOSFET

> Ví dụ lịch sử dưới đây đếm từ PV−. Khi đối chiếu PCB, đổi hàng tấm r thành 5−r và tầng khóa l thành 4−l, giữ nguyên cột.

```text
=== HÌNH 1: HIỆN TƯỢNG "ĐIỆN ÁP NỔI" (FLOATING NODE) & ĐẢO CHIỀU ĐIỆN ÁP TRÊN KHÓA ===

   (a) NẮNG ĐỀU — Mọi nút chuyển đều "nổi" > 0V        (b) CHE BÓNG BẤT ĐỐI XỨNG — ΔV ĐẢO DẤU 2 CHIỀU!

       PV+ (+24V .. +34.2V)                               Trường hợp A:                   Trường hợp B:
       ┌─────────────┐                                 Cột 1 bị che nửa dưới           Cột 2 bị che nửa dưới
     [P41]         [P42]                               (D11, D21 bypass dẫn)           (D12, D22 bypass dẫn)
       │ +18V        │ +18V
   N31 ●───[ S31 ]───● N32  ◄── Nút nổi (+18V)           N21 (~0V)      N22 (+12V)       N21 (+12V)     N22 (~0V)
     [P31]         [P32]                                    ●────[ S21 ]────●               ●────[ S21 ]────●
       │ +12V        │ +12V                                 ◄───────────────┘               └───────────────►
   N21 ●───[ S21 ]───● N22  ◄── Nút nổi (+12V)         Dòng muốn tràn: Phải ► Trái     Dòng muốn tràn: Trái ► Phải
     [P21]         [P22]                               ΔV = V(N21)-V(N22) = -12V       ΔV = V(N21)-V(N22) = +12V
       │  +6V        │  +6V                                (tới -25.65V)                   (tới +25.65V)
   N11 ●───[ S11 ]───● N12  ◄── Nút nổi (+6V)
     [P11]         [P12]                               ► HAI ĐẶC TÍNH CHÍ MẠNG CỦA NÚT CHUYỂN:
       └─────────────┴──► PV- (0V, Mass chung)         1. Điện thế nút luôn "nổi" (0V .. +25.65V so với PV-)
     Cột 1         Cột 2                               2. Chênh lệch áp ΔV qua khóa đổi dấu liên tục (+) và (-)


=== HÌNH 2: VÌ SAO DÙNG 1 MOSFET ĐƠN THẤT BẠI? (2 LỖI CHÍ MẠNG) ===

   THẤT BẠI 2A — Kích trực tiếp từ đất (Không cách ly)        THẤT BẠI 2B — Dùng 1 MOSFET đơn (Dù đã cách ly quang!)

                      V_G = +3.3V (ESP32)                                  V_GS = 0V (Lệnh đang NGẮT / OFF!)
                           │                                                          │
                           ▼ G                                                        ▼ G
                      ┌─────────┐                                                ┌─────────┐
     N31 (+18V) ──D───┤  1 FET  ├───S── N32 (+18V)              N21 (~0V) ──D────┤  1 FET  ├────S── N22 (+12V)
                      └─────────┘                                                │  ◄──|◄─ │  ◄── Body Diode nội!
                                                                                 └─────────┘
     ► V_GS = V_G - V_S = 3.3V - 18V = -14.7V!                                         ▲
       • Không bao giờ mở được (cần V_GS > +5V)!                                       │
       • Khi V_S lên +25.6V => V_GS = -22.3V < -16V             ► S (+12V) > D (0V) => Body Diode PHÂN CỰC THUẬN!
         ==> ĐÁNH THỦNG LỚP OXIT GATE (CHÁY MOSFET)!              Dòng rò chảy ồ ạt Phải ► Trái dù lệnh đang OFF
                                                                  ==> MẤT QUYỀN NGẮT KHÓA (Phá hỏng SP/BL/HC)!


=== HÌNH 3: TỪ BÀI TOÁN NÚT NỔI ĐẾN KẾT LUẬN — BACK-TO-BACK COMMON-SOURCE + VOM1271T ===

   (a) COMMON-DRAIN (D1 ≡ D2) — KHÔNG TỐI ƯU                 (b) COMMON-SOURCE (S1 ≡ S2) + VOM1271T — TỐI ƯU TRIỆT ĐỂ!

          G1 (?!)                 G2 (?!)                                    GATE_kj (F.Cu): V_G = V_S + 8.4V
           │                       │                                 ┌──────────────────────┴──────────────────────┐
       ┌───┴───┐               ┌───┴───┐                             │                     4(+)                    │
       │  Q1   │               │  Q2   │                             │               ┌──────────────┐              │
  N21──┤──►|── ├──D1═══════D2──┤ ──|◄──├──N22                        │  [ESP32-S3]──►│   VOM1271T   │              │
 (+12V)│       │               │       │ (0V)                        │  (Cách ly     │  (Quang điện │              │
       └───┬───┘               └───┬───┘                             │   3750Vrms)   └──────┬───────┘              │
          S1                      S2                                 ▼ G1                  3(-)                    ▼ G2
      (+12V nổi)               (0V nổi)                        ┌───────────┐          SRC_kj│(B.Cu)          ┌───────────┐
                                                N_k,j ───D1────┤    Q1     ├───S1───────────●───────────S2───┤    Q2     ├───D2─── N_k,j+1
   ► 2 chân Source ở 2 điện thế nổi KHÁC NHAU!  (+18V)         │  ◄──|◄──  │         (Nút Source chung       │  ──►|──►  │         (0V)
     Không thể dùng chung 1 mạch kích Gate                     └───────────┘          nổi theo V_S = 0..25V) └───────────┘
     ==> Phải tốn 2 IC cách ly / khóa (18× VOM1271T)
                                                            ► KẾT LUẬN — GIẢI QUYẾT ĐỒNG THỜI CẢ 3 BÀI TOÁN:
                                                              1. Điện áp nổi: Chân 3(-) bám chặt S1≡S2 => luôn giữ đúng
                                                                 V_GS = +8.4V ở mọi điện thế nổi (V_G = +26.4V khi V_S = +18V)!
                                                              2. Chặn 2 chiều (OFF): 2 body diode đối lưng (|◄── ──►|)
                                                                 => Trái > Phải (Q1 chặn) hay Phải > Trái (Q2 chặn) đều NGẮT!
                                                              3. Gọn & Ít suy hao (ON): Chỉ cần 1× VOM1271T/khóa (9 con),
                                                                 kênh dẫn đối xứng 2 chiều tổn hao thấp (R_sw = 2×R_DS(on)).
```

#### Phân tích Chi tiết Nguyên lý & Lý do Dùng Cặp MOSFET Đấu Ngược Lưng (*Back-to-Back Common-Source*)

1. **Tại sao KHÔNG thể dùng 1 MOSFET đơn lẻ? (Bài toán Body Diode nội & Chặn dòng 2 chiều)**
   - Về cấu trúc bán dẫn, mọi MOSFET công suất kênh N (như `STP55NF06L`) luôn tồn tại sẵn một **diode ký sinh nội (*intrinsic body diode*)** nối từ cực **Source (Anode) $\rightarrow$ Drain (Cathode)**.
   - Trong ma trận PV 4×4, hai đầu của khóa $S_{k,j}$ là hai nút trung gian $N_{k,j}$ và $N_{k,j+1}$ thuộc hai cột kế cận. Dưới điều kiện che bóng cục bộ, dấu của chênh lệch điện áp $\Delta V = V(N_{k,j}) - V(N_{k,j+1})$ **đảo chiều bất kỳ** tùy thuộc cột bên trái hay cột bên phải bị che bóng (có thể từ $-25.65\text{ V}$ đến $+25.65\text{ V}$).
   - Nếu chỉ lắp **1 MOSFET đơn** (giả sử $D$ nối $N_{k,j}$, $S$ nối $N_{k,j+1}$): khi hệ thống muốn **NGẮT khóa** ($V_{GS} = 0\text{ V}$, ví dụ chạy cấu hình SP/BL/HC) mà $V(N_{k,j+1}) > V(N_{k,j}) + 0.7\text{ V}$, **body diode nội sẽ tự động phân cực thuận và dẫn dòng không kiểm soát** từ $N_{k,j+1} \rightarrow N_{k,j}$, phá vỡ hoàn toàn khả năng cách ly giữa các chuỗi!

2. **Cơ chế hoạt động của cặp Back-to-Back MOSFET ở 2 trạng thái OFF và ON:**

```text
   Mạch tương đương kênh dẫn & Body Diode nội (Đấu ngược lưng Common-Source):

                          ┌─────── G1 ≡ G2 (GATE_kj từ chân 4 VOM1271T) ───────┐
                          │                                                    │
                    ┌─────┴─────┐                                        ┌─────┴─────┐
                    │   [Q1]    │                                        │   [Q2]    │
        N_k,j ──D1──┤ ◄──|◄───  ├──S1──────────────●──────────────S2──┤  ───►|──► ├──D2── N_k,j+1
                    │ Body D_Q1 │                  │                  │ Body D_Q2 │
                    └───────────┘            Nút Source chung         └───────────┘
                                         (SRC_kj về chân 3 VOM1271T)
```

   - **Khi NGẮT (OFF — $V_{GS} = 0\text{ V}$):** Cả hai kênh dẫn N đều khóa, hai body diode mắc **đối nghịch nối tiếp** (`|◄── ──►|`):
     - Trường hợp $V(N_{k,j}) > V(N_{k,j+1})$: Body diode của `Q2` phân cực thuận, nhưng body diode của `Q1` **phân cực ngược** $\Rightarrow$ **`Q1` gánh và chặn toàn bộ điện áp** (lên đến $+60\text{ V}$), dòng rò chỉ cỡ $\mu\text{A}$.
     - Trường hợp $V(N_{k,j+1}) > V(N_{k,j})$: Body diode của `Q1` phân cực thuận, nhưng body diode của `Q2` **phân cực ngược** $\Rightarrow$ **`Q2` gánh và chặn toàn bộ điện áp** (lên đến $-60\text{ V}$).
     - $\Rightarrow$ Khóa **ngắt cách ly hoàn toàn theo cả hai chiều điện áp**.
   - **Khi DẪN (ON — $V_{GS} = +8.4\text{ V}$ từ `VOM1271T`):**
     - Kênh dẫn N của cả `Q1` và `Q2` đều mở bão hòa; bản chất kênh MOSFET là **điện trở thuần đối xứng** dẫn được dòng theo cả chiều $D \rightarrow S$ lẫn chiều ngược $S \rightarrow D$ (*3rd-quadrant synchronous conduction*).
     - Tổng điện trở khóa lúc dẫn là:
       $$R_{\text{sw,ON}} = R_{DS(on),Q1} + R_{DS(on),Q2} = 2 \cdot R_{DS(on)}$$
     - Với `STP55NF06L` ($R_{\text{hot}} \approx 27.1\,\text{m}\Omega$ ở $5.4\text{ A}$), sụt áp trên mỗi MOSFET chỉ $5.4 \times 0.0271 \approx \mathbf{0.146\text{ V}} \ll 0.7\text{ V}$ (ngưỡng mở body diode), do đó **100% dòng điện đi qua kênh dẫn MOSFET** (không bị sụt áp $0.7\text{ V}$ của diode, tổn hao thấp hơn gần 5 lần so với dẫn qua diode!).

3. **So sánh 2 kiểu đấu ngược lưng: Chung Source (*Common-Source*) vs. Chung Drain (*Common-Drain*)**

| Tiêu chí | **Common-Source** (`S1 ≡ S2`, `G1 ≡ G2`) — **CHỌN** | Common-Drain (`D1 ≡ D2`) — *Không chọn* |
| :--- | :--- | :--- |
| **Số bộ kích Gate cách ly cho 1 khóa** | **1 bộ (`VOM1271T`)** — vì cả `Q1` và `Q2` dùng chung điểm tham chiếu `Source`, chỉ cần 1 điện áp $V_{GS}$ nổi chung. | **2 bộ độc lập** — vì `S1` nối $N_{k,j}$ còn `S2` nối $N_{k,j+1}$ (chênh áp tới $25.65\text{ V}$ khi OFF), không thể kích chung 1 nguồn $V_{GS}$. |
| **Tổng số IC kích cho 9 khóa** | **9× `VOM1271T`** (gọn mạch, tiết kiệm 50% chi phí & diện tích). | 18× `VOM1271T` (nhân đôi linh kiện và dây dẫn). |
| **Lưu ý cơ khí vỏ TO-220** | Lưng kim loại (`Tab = Drain`) của `Q1` và `Q2` **khác điện thế** $\Rightarrow$ cấm bắt chung 1 thanh tản nhiệt trần. | Lưng kim loại cùng điện thế `D1 ≡ D2` (gắn chung tản nhiệt được), nhưng không bù lại được chi phí nhân đôi mạch kích. |

4. **Giải quyết triệt để bài toán Nút nổi (*Floating Nodes*):**
   - Các nút $N_{1,c}, N_{2,c}, N_{3,c}$ không nối đất (`PV-`) mà có điện thế thay đổi liên tục ($0\text{ V} \rightarrow 25.65\text{ V}$) theo mức độ che bóng và trạng thái diode bypass. Nếu kích Gate tham chiếu đất (`GND_LOGIC`), nguồn 3.3V/12V không thể đẩy $V_G > V_S + 5\text{ V}$ cho các tầng trên, thậm chí dễ đánh thủng oxit Gate ($|V_{GS}|_{\max} = 16\text{ V}$).
   - Khi ghép **Common-Source Back-to-Back** với **opto quang điện cách ly `VOM1271T`** ($V_{ISO} = 3750\text{ V}_{\text{RMS}}$): chân `3 (-)` bám chặt vào nút Source chung `S1 ≡ S2`, còn chân `4 (+)` tạo ra áp quang điện nổi luôn giữ chính xác $V_G = V_S + 8.4\text{ V}$ ở **mọi mức điện thế nút nổi** mà không cần bất kỳ nguồn DC-DC phụ nào.

5. **Tại sao chọn Back-to-Back MOSFET rời thay vì Relay cơ hoặc PhotoMOS công suất tích hợp?**

| Phương án khóa | Ưu điểm | Nhược điểm quyết định |
| :--- | :--- | :--- |
| **Back-to-Back MOSFET rời (`2× STP55NF06L` + `1× VOM1271T`)** *(CHỌN)* | Chịu dòng rất lớn ($55\text{ A}$), $R_{DS(on)}$ thấp ($20\,\text{m}\Omega$), **không hồ quang DC**, tuổi thọ chuyển mạch gần như vô hạn, tổng dòng điều khiển 9 khóa chỉ $\sim 100\text{ mA}$ (chạy tốt qua USB), giá thành hợp lý tại VN. | Tổn hao dẫn nhân đôi ($2 R_{DS(on)}$), tổng $Q_g$ nhân đôi ($2 Q_g$), cần bố trí chống Miller & layout `F.Cu`/`B.Cu` chuẩn. |
| **Relay cơ điện (5V/12V, 10A)** | Điện trở tiếp điểm thấp, cách ly vật lý. | **Hồ quang DC 34V** làm cháy/dính tiếp điểm khi đóng cắt có tải; tuổi thọ cơ khí thấp ($10^4\text{--}10^5$ lần); ồn; cuộn dây ngốn $9 \times 70\text{--}90\text{ mA} \approx 700\text{ mA}$ (không chạy được từ USB thường). |
| **PhotoMOS / SSR DC tích hợp (60V, 6–10A)** | Bản chất bên trong cũng là Back-to-Back MOSFET + opto quang điện, rất gọn. | Loại chịu dòng $\ge 6\text{ A}$ rất hiếm tại VN và giá cực cao ($\sim 150\text{k--}300\text{k}$ VNĐ/kênh $\times 9 \approx 1.5\text{--}2.5$ triệu đồng). |

6. **4 hệ quả kỹ thuật bắt buộc tuân thủ khi dùng Back-to-Back MOSFET (đã đưa vào thiết kế):**
   - **Nhiệt & Suy hao dẫn nhân đôi:** $P_{\text{pair}} = 2 \cdot I_{sw}^2 \cdot R_{DS(on)}(T_j)$ $\Rightarrow$ buộc chọn `STP55NF06L` ($20\,\text{m}\Omega$) thay vì `FQP30N06L`/`IRL540N`.
   - **Điện tích cổng nhân đôi:** $Q_{g,\text{pair}} = 2 \cdot Q_g = 89\text{ nC}$ $\Rightarrow$ cần thêm điện trở Gate tách riêng $R_{g1} = R_{g2} = 100\,\Omega$ chống dao động tự kích giữa 2 cực Gate song song và tụ chống Miller $C_{gs} = 4.7\text{ nF}$.
   - **Cách điện lưng TO-220:** Hai lưng kim loại là `D1` và `D2` khác điện thế $\Rightarrow$ tuyệt đối dùng tản nhiệt riêng từng con (hoặc lót mica cách điện).
   - **Giảm diện tích vòng kích Gate:** Đường `GATE_kj` (`F.Cu`) bắt buộc đi chồng khít ngay trên đường hồi `SRC_kj` (`B.Cu`) để triệt tiêu điện cảm ký sinh $L_{\text{loop}}$.

#### Mô hình Tổng thể Ma trận 4×4 (16 tấm pin, 16 Diode Bypass, 9 Khóa hai chiều & Khối Đo/Bảo vệ)

> Hình gốc dưới đây lưu phương án nguồn và cách đánh hàng cũ. Sơ đồ dùng cho PCB ở ngay sau hình này.

```text
                          PV+_ARRAY (Thanh dương tổng: V_oc = 34.20V, I_sc = 10.80A)
      ┌─────────────────────┬─────────────────────┬─────────────────────┐──► [F1: 15A] ──┬──► [INA228 R015] ──► PV+_OUT
      │                     │                     │                     │                │      (High-side)    (tới Suoer)
      ├────┐                ├────┐                ├────┐                ├────┐           │
    ┌─┴─┐  ┴ D41          ┌─┴─┐  ┴ D42          ┌─┴─┐  ┴ D43          ┌─┴─┐  ┴ D44       ┴  TVS 1.5KE43A
    │P41│  ▲              │P42│  ▲              │P43│  ▲              │P44│  ▲           ▲  (V_RWM=36.8V,
    └─┬─┘  │              └─┬─┘  │              └─┬─┘  │              └─┬─┘  │           │   V_C=59.3V)
      ├────┘                ├────┘                ├────┘                ├────┘           │
      │ N31                 │ N32                 │ N33                 │ N34            │
      ●──────[ S31 ]────────●──────[ S32 ]────────●──────[ S33 ]────────●                │  ◄── Tầng 3 (~18.0–25.65V)
      ├────┐                ├────┐                ├────┐                ├────┐           │
    ┌─┴─┐  ┴ D31          ┌─┴─┐  ┴ D32          ┌─┴─┐  ┴ D33          ┌─┴─┐  ┴ D34       │
    │P31│  ▲              │P32│  ▲              │P33│  ▲              │P34│  ▲           │
    └─┬─┘  │              └─┬─┘  │              └─┬─┘  │              └─┬─┘  │           │
      ├────┘                ├────┘                ├────┘                ├────┘           │
      │ N21                 │ N22                 │ N23                 │ N24            │
      ●──────[ S21 ]────────●──────[ S22 ]────────●──────[ S23 ]────────●                │  ◄── Tầng 2 (~12.0–17.10V)
      ├────┐                ├────┐                ├────┐                ├────┐           │
    ┌─┴─┐  ┴ D21          ┌─┴─┐  ┴ D22          ┌─┴─┐  ┴ D23          ┌─┴─┐  ┴ D24       │
    │P21│  ▲              │P22│  ▲              │P23│  ▲              │P24│  ▲           │
    └─┬─┘  │              └─┬─┘  │              └─┬─┘  │              └─┬─┘  │           │
      ├────┘                ├────┘                ├────┘                ├────┘           │
      │ N11                 │ N12                 │ N13                 │ N14            │
      ●──────[ S11 ]────────●──────[ S12 ]────────●──────[ S13 ]────────●                │  ◄── Tầng 1 (~6.0–8.55V)
      ├────┐                ├────┐                ├────┐                ├────┐           │
    ┌─┴─┐  ┴ D11          ┌─┴─┐  ┴ D12          ┌─┴─┐  ┴ D13          ┌─┴─┐  ┴ D14       │
    │P11│  ▲              │P12│  ▲              │P13│  ▲              │P14│  ▲           │
    └─┬─┘  │              └─┬─┘  │              └─┬─┘  │              └─┬─┘  │           │
      ├────┘                ├────┘                ├────┘                ├────┘           │
      │                     │                     │                     │                │
      └─────────────────────┴─────────────────────┴─────────────────────┴────────────────┴────────────────────► PV-_OUT
    Cột 1                 Cột 2                 Cột 3                 Cột 4              │  (Nối đơn điểm tới GND_ESP32)
                                                                                         ▼  GND_LOGIC (Star Ground)
```

#### Ma trận áp dụng cho PCB và firmware theo MATLAB

Mỗi hàng nút có ba khóa nối hai cột kề nhau. Từng tấm có diode bypass riêng, lược bỏ trong sơ đồ dưới.

```text
PV+  ──┬────────────┬────────────┬────────────┬──
      P11          P12          P13          P14
     N1_1───S11───N1_2───S12───N1_3───S13───N1_4
      P21          P22          P23          P24
     N2_1───S21───N2_2───S22───N2_3───S23───N2_4
      P31          P32          P33          P34
     N3_1───S31───N3_2───S32───N3_3───S33───N3_4
      P41          P42          P43          P44
PV−  ──┴────────────┴────────────┴────────────┴──
```

#### Cấu trúc Chi tiết 1 Khóa hai chiều $S_{k,j}$ (Back-to-Back MOSFET + `VOM1271T`)

```text
   Phía ESP32-S3 (3.3V)            Cách ly quang 3750Vrms                Phía nút nổi PV (6V – 25.65V)
  ────────────────────────      ────────────────────────────      ───────────────────────────────────────────────
                                                                          GATE_kj (đi lớp F.Cu)
  GPIO_kj ─┬─[R_LED 180Ω]──────────► 1 (+) ┌──────────────┐ 4 (+) ────┬──────────────┬────────────────────────┐
           │                               │   VOM1271T   │  (F.Cu)   │              │                        │
           └─[R_stat 1kΩ]─►|─┐             │ LED ──►  PV  │           │         [R_g1 100Ω]              [R_g2 100Ω]
               (LED báo)     │             │        & JFET│        [C_gs]            │                        │
                             │       2 (-) │       FastOff│ 3 (-)   4.7nF            ▼ G1                  G2 ▼
                             │         │   └──────────────┘  (B.Cu)   │          ┌───────┐                ┌───────┐
                             └────┬────┘                       │      │          │  Q1   │                │  Q2   │
                                  ▼                            │      │          │STP55NF│ (Body diodes   │STP55NF│
                              GND_LOGIC                        │      │          │  06L  │  đối lưng nhau)│  06L  │
                                                               │      │          └─┬───┬─┘                └─┬───┬─┘
                                                               │      │         D1 │   │ S1              S2 │   │ D2
                                                               │      │            │   └─────────●──────────┘   │
                                                               │      │            │             │ (Source      │
                                                               └──────┴────────────┼─────────────┘  chung)      │
                                                                SRC_kj (lớp B.Cu)  ▼                            ▼
                                                              (chồng khít F.Cu)  N_k,j                       N_k,j+1
```

**Bảng chân trị theo MATLAB** — S11 ở bit 8, S33 ở bit 0. Mỗi nhóm ba bit đọc từ cột 1 đến 3.

| Cấu hình | S11–S13 | S21–S23 | S31–S33 | Mã s | Số khóa đóng |
|---|---|---|---|---:|---:|
| SP | `000` | `000` | `000` | 0 | 0 |
| TCT | `111` | `111` | `111` | 511 | 9 |
| BL | `101` | `010` | `101` | 341 | 5 |
| HC | `010` | `101` | `010` | 170 | 4 |

> Các ví dụ ứng suất dưới đây còn theo cách đánh số cũ từ PV−. Rà lại các giả định điện và chuyển tọa độ trước khi dùng số liệu cho thiết kế.

**Phân tích ứng suất điện áp & dòng điện cực đại qua mỗi khóa $S_{k,j}$:**
1. **Điện áp chặn cực đại trên 1 khóa khi OFF:**
   - Khi 1 cột có 3 tấm bị che hoàn toàn (diode bypass dẫn, sụt áp $\approx -0.55\text{ V}$/tấm) trong khi cột kế cận hở mạch ($8.55\text{ V}$/tấm), chênh lệch điện áp cực đại giữa 2 nút cùng tầng tối đa đạt:
     $$V_{sw,\max,\text{shading}} \approx 3 \times V_{oc,\max,1} = 3 \times 8.55\text{ V} = \mathbf{25.65\text{ V}}$$
   - Kể cả trường hợp cực đoan nhất (ngắn mạch cục bộ chuỗi đến `PV-` hoặc `PV+`), điện áp tĩnh cực đại không vượt quá $V_{oc,4S} = \mathbf{34.20\text{ V}}$.
   - Với yêu cầu chọn MOSFET có $V_{DSS} \ge 60\text{ V}$: hệ số an toàn điện áp đạt $60 / 34.20 = \mathbf{1.75\times}$ (và $60 / 25.65 = \mathbf{2.34\times}$ so với áp che bóng thực tế).

```text
   HÌNH A: ỨNG SUẤT ĐIỆN ÁP CHẶN CỰC ĐẠI KHI KHÓA OFF (V_sw_max = 25.65V CHE BÓNG / 34.20V CỰC HẠN)

   Kịch bản xấu nhất trên khóa S31 đang OFF: Cột 1 bị che 3 tấm dưới (bypass dẫn), Cột 2 nắng mạnh hở mạch!
   Ký hiệu:  [ P41 ] = Tấm nắng mạnh (+8.55V)    [█P31█] = Tấm bị che hoàn toàn (Diode bypass dẫn ~0V)

          PV+ (+34.20V max)
          ┌───────────────────────────────┐
          │                               │
       [ P41 ] (+8.55V)                [ P42 ] (+8.55V)
          │                               │
    N31   ● ·······[ S31: OFF ]·········  ●  N32
   (~0V)  │ ◄── ΔV_max = 25.65V rơi  ──►  │ (+25.65V = 3 × 8.55V)
          │     trên V_DS (giới hạn 60V)  │
       [█P31█] (Bị che ► D31 dẫn ~0V)  [ P32 ] (+8.55V)
          │                               │ (+17.10V)
       [█P21█] (Bị che ► D21 dẫn ~0V)  [ P22 ] (+8.55V)
          │                               │ (+8.55V)
       [█P11█] (Bị che ► D11 dẫn ~0V)  [ P12 ] (+8.55V)
          │                               │
          └───────────────────────────────┴──► PV- (0V)
        Cột 1 (3 tấm dưới che)          Cột 2 (nắng mạnh)

   ► Nhận xét: • Chênh áp tĩnh tối đa khi che bóng = 3 × 8.55V = 25.65V (cực hạn toàn chuỗi ≤ 34.20V).
               • MOSFET STP55NF06L có V_DSS = 60V ==> Hệ số an toàn 2.34× (che bóng) và 1.75× (cực hạn 34.2V).
```

2. **Ước tính cũ về dòng qua khóa khi ON, đã bị bác bỏ ở ISS-1.11.** Xem [các ca phản ví dụ](4x4-stress.md) trước khi tính nhiệt.
   - Xét bất kỳ lát cắt dọc chia 4 cột thành $k$ cột bên trái và $(4-k)$ cột bên phải:
     - **Khóa biên ($S_{k,1}$ và $S_{k,3}$, $k=1$ hoặc $3$):** Dòng chuyển hướng tối đa qua 1 nút biên bị chặn bởi dòng của 1 cột ngoài cùng $\Rightarrow I_{sw,\text{outer},\max} = 1 \times I_{sc,1} = \mathbf{2.70\text{ A}}$ *(thực đo: $2.28\text{ A}$)*.
     - **Khóa giữa ($S_{k,2}$, $k=2$, giữa cột 2 và cột 3):** Trong kịch bản che bóng bàn cờ cực đoan nhất (cột 1–2 bị che nửa trên, sáng nửa dưới; cột 3–4 sáng nửa trên, bị che nửa dưới), toàn bộ dòng 2 cột trái dồn qua khóa giữa sang 2 cột phải:
       $$I_{sw,\text{mid},\max} = \min(2, 4-2) \times I_{sc,1} = 2 \times 2.70\text{ A} = \mathbf{5.40\text{ A}} \qquad (\text{Thực đo: } 2 \times 2.28 = \mathbf{4.56\text{ A}})$$
     - **Kịch bản bảo thủ cực hạn / sự cố bất đối xứng (dùng kiểm tra biên độ nhiệt):** $3 \times I_{sc,1} = \mathbf{8.10\text{ A}}$ và ngắn mạch toàn dàn $4 \times I_{sc,1} = \mathbf{10.80\text{ A}}$.

```text
   HÌNH B: ỨNG SUẤT DÒNG ĐIỆN CỰC ĐẠI KHI KHÓA ON — CHE BÓNG BÀN CỜ (LÁT CẮT DỌC 2 | 2)

   Ký hiệu:  [ P11 ] = Tấm sáng đầy (I_sc = 2.70A)    [█████] = Tấm bị che 100% (0A)    ══► = Dòng chuyển hướng

                                                Lát cắt 2 | 2
        PV+ ───────┬───────────────┬──────────────┆──────────────┬───────────────┐───► I_out = 5.40A (vào tải)
                   │               │              ┆              ▲ 2.70A         ▲ 2.70A
                [█████]         [█████]           ┆           [ P43 ]         [ P44 ]
                 (P41)           (P42)            ┆              ▲               ▲
                   │               │              ┆              │               │
                [█████]         [█████]           ┆           [ P33 ]         [ P34 ]
                 (P31)           (P32)            ┆              ▲ 2.70A         ▲ 2.70A
                   │ N21           │ N22          ┆              │ N23           │ N24
                   ●──[S21:2.7A]──►●═══════════[S22: 5.40A]═════►●──[S23:2.7A]──►●   ◄── Tầng 2 (Khóa giữa gánh 2×I_sc!)
                   ▲ 2.70A         ▲ 2.70A        ┆              │               │
                [ P21 ]         [ P22 ]           ┆           [█████]         [█████]
                   ▲               ▲              ┆            (P23)           (P24)
                   │               │              ┆              │               │
                [ P11 ]         [ P12 ]           ┆           [█████]         [█████]
                   ▲ 2.70A         ▲ 2.70A        ┆            (P13)           (P14)
        PV- ───────┴───────────────┴──────────────┆──────────────┴───────────────┘
                 Cột 1           Cột 2            ┆            Cột 3           Cột 4
               (2 cột trái đẩy 2×2.7A = 5.4A)     ┆     (2 cột phải nhận 2×2.7A = 5.4A)

   ► Tóm tắt biên độ dòng qua từng vị trí khóa trên PCB:
     • 6 khóa biên (S_k,1 và S_k,3 — lát cắt 1|3): I_max = 1 × I_sc = 2.70A  (thực đo: 2.28A ==> T_j = 47.3°C)
     • 3 khóa giữa (S_k,2 — lát cắt 2|2, nặng nhất): I_max = 2 × I_sc = 5.40A  (thực đo: 4.56A ==> T_j = 72.8°C)
```
3. **Bảo vệ dàn pin (16 Diode Bypass, Cầu chì tổng, TVS):**
   - **16× Diode Bypass Schottky (`1N5822` — 40V, 3A, DO-201AD, gắn dựng đứng tiết kiệm diện tích):** Khi 1 tấm bị che hoàn toàn ở chế độ SP, diode bypass dẫn toàn bộ dòng chuỗi:
     - *Tại dòng đo thực tế ($I_{sc,\max,\text{đo}} = 2.28\text{ A}$, $V_F \approx 0.48\text{ V}$):*
       $$P_{\text{diode,đo}} = 0.48 \times 2.28 = \mathbf{1.09\text{ W}} \quad \Longrightarrow \quad \Delta T \approx 1.09 \times 30 = \mathbf{32.8^\circ\text{C}}, \quad T_j \approx \mathbf{72.8^\circ\text{C}} \ll 125^\circ\text{C}$$
     - *Tại dòng bảo thủ ($I_{sc,1} = 2.70\text{ A}$, $V_F \approx 0.50\text{ V}$):*
       $$P_{\text{diode,max}} = 0.50 \times 2.70 = \mathbf{1.35\text{ W}} \quad \Longrightarrow \quad \Delta T \approx 1.35 \times 30 = \mathbf{40.5^\circ\text{C}}, \quad T_j \approx \mathbf{80.5^\circ\text{C}} \ll 125^\circ\text{C}$$
     - Điện áp ngược cực đại mỗi diode bypass phải chịu chỉ bằng $V_{oc,\max,1} = 8.55\text{ V}$ $\Rightarrow$ `1N5822` ($V_{RRM} = 40\text{ V}$) đạt **hệ số an toàn điện áp $4.68\times$**, giá rẻ (~1.500 VNĐ/con) và sụt áp $V_F$ thấp hơn `SB560`. *(Phương án SMD tương đương nếu ép bo siêu gọn: `SS34`/`SK34` vỏ SMB/SMC 40V 3A).*
   - **Cầu chì tổng trên nhánh `PV+`:** Chọn cầu chì ống thủy tinh $5\times 20\text{ mm}$ hoặc cầu chì lưỡi ô tô định mức **$15\text{ A}$** ($\ge 1.25 \times I_{sc,4P} = 13.5\text{ A}$, hệ số $1.39\times$, tránh đứt giả ở dòng liên tục $10.8\text{ A}$ nhưng ngắt nhanh khi ngắn mạch ắc quy ngược hoặc chập tải).
   - **Diode TVS chống xung quá áp/ESD trên thanh `PV+`–`PV-`:** Chọn **`1.5KE43A`** (đơn hướng, 1500W, DO-201AD THT):
     - Điện áp làm việc không dẫn (Stand-off): $V_{RWM} = \mathbf{36.80\text{ V}} > V_{oc,4S} = 34.20\text{ V}$ (có dư $2.6\text{ V}$ cho trường hợp trời lạnh làm $V_{oc}$ tăng nhẹ, đảm bảo **không rò dòng** khi hở mạch).
     - Điện áp đánh thủng nhỏ nhất: $V_{BR,\min} = \mathbf{40.90\text{ V}}$.
     - Điện áp ghim cực đại: $V_C = \mathbf{59.30\text{ V}}$ (tại $I_{PP} = 25.3\text{ A}$, xung $10/1000\,\mu\text{s}$) — **nhỏ hơn cả giới hạn $60\text{ V}$ của MOSFET `STP55NF06L` lẫn giới hạn $85\text{ V}$ của `INA228`!** *(Cảnh báo: không dùng `1.5KE39A` vì $V_{RWM} = 33.3\text{ V} < 34.2\text{ V}$ sẽ gây rò dòng khi dàn pin hở mạch).*

---

### C. Tính toán Chi tiết Module Cảm biến Dòng/Áp INA228 (85V, 20-bit, Shunt R015 – $0.015\,\Omega$)

> *Cập nhật phần cứng:* Chuyển từ module shunt R002 ($0.002\,\Omega$) sang **module INA228 shunt R015 ($0.015\,\Omega$, vỏ SMD 2512 công suất 2W, định mức liên tục 10A — chuẩn Adafruit INA228 Breakout / tương đương)**. Việc tăng $R_{\text{shunt}}$ lên $7.5\times$ làm **đảo ngược hoàn toàn lựa chọn bit `ADCRANGE`** và đòi hỏi kiểm tra kỹ nhiệt độ tỏa ra trên shunt!

Theo datasheet chính thức **Texas Instruments INA228 (SBOSA00)**:

#### 1. So sánh & Chốt cấu hình bit `ADCRANGE` (thanh ghi `CONFIG`, bit 4)

| Tiêu chí | **`ADCRANGE = 0` (BẮT BUỘC CHỌN)** | `ADCRANGE = 1` *(LOẠI — Bão hòa!)* |
| :--- | :---: | :---: |
| Dải điện áp vi sai toàn thang (`VSHUNT` FS) | **$\pm 163.84\text{ mV}$** | $\pm 40.96\text{ mV}$ |
| Độ phân giải ADC điện áp shunt (`VSHUNT_LSB`, 20-bit có dấu = 19-bit biên độ) | **$\frac{163.84\text{ mV}}{2^{19}} = 312.5\text{ nV/LSB}$** | $\frac{40.96\text{ mV}}{2^{19}} = 78.125\text{ nV/LSB}$ |
| Dòng điện toàn thang với shunt $R_{\text{shunt}} = 0.015\,\Omega$ | **$\pm \frac{0.16384}{0.015} = \pm 10.9227\text{ A}$** | $\pm \frac{0.04096}{0.015} = \pm 2.7307\text{ A}$ **(Chập thang ngay ở 1 chuỗi!)** |
| Tỷ lệ sử dụng dải ADC tại dòng đo thực tế ($I_{mp,4P} = 6.52\text{ A}$ / $I_{sc,4P} = 9.12\text{ A}$) | **$59.69\%$** ($97.8\text{ mV}$) / **$83.50\%$** ($136.8\text{ mV}$) | **Bão hòa ($>334\%$)** |
| Tỷ lệ sử dụng dải ADC tại biên độ bảo thủ ($I_{sc,4P,\text{design}} = 10.80\text{ A}$) | **$98.88\%$** ($162.0\text{ mV}$, chỉ dư $0.12\text{ A}$) | **Bão hòa ($>395\%$)** |
| Độ phân giải dòng toàn thang ($I_{LSB,FS} = I_{FS} / 2^{19}$) | **$20.8333\,\mu\text{A/LSB}$** *(mịn hơn $1.875\times$ so với R002!)* | $5.2083\,\mu\text{A/LSB}$ *(không dùng được)* |

**Kết luận:** **Bắt buộc chốt `ADCRANGE = 0`** ($\pm 163.84\text{ mV} \Rightarrow \pm 10.9227\text{ A}$). Không thể dùng `ADCRANGE = 1` vì sẽ bão hòa ADC ngay tại $2.73\text{ A}$. Điểm cộng lớn của shunt **R015** kết hợp `ADCRANGE = 0` là độ phân giải dòng lên tới **$20.8333\,\mu\text{A/LSB}$** (tận dụng $60\text{--}84\%$ dải ADC ở điều kiện thực đo, còn mịn hơn $1.875\times$ so với phương án R002 + `ADCRANGE = 1`!).

#### 2. Tính toán `CURRENT_LSB`, `SHUNT_CAL`, `POWER_LSB` và `VBUS`
Theo mục 7.3.2 datasheet TI INA228:
$$\text{CURRENT\_LSB} = \frac{I_{\max,\text{expected}}}{2^{19}}, \qquad \text{SHUNT\_CAL} = 13107.2 \times 10^6 \times \text{CURRENT\_LSB} \times R_{\text{shunt}} \times k_{\text{range}}$$
trong đó vì ta dùng **`ADCRANGE = 0`** nên **$k_{\text{range}} = 1$** *(KHÔNG nhân 4 như chế độ `ADCRANGE = 1`!)*.

- **Phương án chuẩn tối ưu (khớp đúng toàn thang phần cứng $I_{\max} = I_{FS} = 10.9227\text{ A}$, không sai số làm tròn):**
  - $\text{CURRENT\_LSB} = \dfrac{10.922667\text{ A}}{524\,288} = \mathbf{20.8333\,\mu\text{A/LSB}}$
  - $\text{SHUNT\_CAL} = 13107.2 \times 10^6 \times (20.833333 \times 10^{-6}) \times 0.015 \times 1 = \mathbf{4096.00}$ (`0x1000`) *(số nguyên chính xác tuyệt đối, 0% sai số lượng tử hóa thanh ghi!)*
  - $\text{POWER\_LSB} = 3.2 \times \text{CURRENT\_LSB} = 3.2 \times 20.8333\,\mu\text{A} = \mathbf{66.6667\,\mu\text{W/LSB}}$ *(tức $0.0667\text{ mW/LSB}$)*
- *(Phương án phụ nếu dùng số $I_{\max} = 11.00\text{ A}$ tròn):*
  - $\text{CURRENT\_LSB} = \frac{11.0}{2^{19}} = 20.9808\,\mu\text{A/LSB} \Rightarrow \text{SHUNT\_CAL} = \mathbf{4125}$ (`0x101D`, chính xác tuyệt đối), $\text{POWER\_LSB} = 67.1387\,\mu\text{W/LSB}$.
  - Khuyến nghị dùng **`SHUNT_CAL = 4096 (0x1000)`** cùng **`ADCRANGE = 0`** để khớp chính xác 1:1 với toàn thang phần cứng $\pm 10.9227\text{ A}$.
- **Điện áp Bus (`VBUS`):**
  - Độ phân giải cố định: $\text{VBUS\_LSB} = \mathbf{195.3125\,\mu\text{V/LSB}}$ (20-bit không dấu).
  - Giá trị thô tại $34.20\text{ V}$: $34.20 / (195.3125 \times 10^{-6}) \approx 175\,104$ counts.
  - Biên độ an toàn điện áp chung (*Common-Mode / VBUS*): $85\text{ V}$ so với $V_{oc,4S,\max} = 34.20\text{ V}$ $\Rightarrow$ **dư $50.80\text{ V}$ (hệ số an toàn $2.49\times$)**.

#### 3. Sụt áp, Công suất tỏa nhiệt & Cảnh báo Nhiệt trên Shunt R015 ($0.015\,\Omega$, 2512 – 2W)
Khác với shunt R002 (chỉ tỏa $0.23\text{ W}$), shunt **R015 ($0.015\,\Omega$)** tỏa nhiệt lớn hơn **7.5 lần** và cần theo dõi kỹ tại các mức dòng:

| Kịch bản dòng 4P | Dòng $I$ (A) | Sụt áp $V_{\text{shunt}} = I \cdot R$ (mV) | Tỷ lệ thang $\pm 163.84\text{ mV}$ | Công suất $P_{\text{shunt}} = I^2 \cdot R$ (W) | Tỷ lệ công suất shunt 2W | Đánh giá |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **MPP đo thực tế** ($4 \times 1.63\text{ A}$) | $6.52\text{ A}$ | **$97.80\text{ mV}$** | $59.69\%$ | **$0.638\text{ W}$** | $31.9\%$ | Rất an toàn, ấm nhẹ |
| **Ngắn mạch đo max** ($4 \times 2.28\text{ A}$) | $9.12\text{ A}$ | **$136.80\text{ mV}$** | $83.50\%$ | **$1.248\text{ W}$** | $62.4\%$ | An toàn (ấm ~70–85°C nếu kéo dài, dư $1.80\text{ A}$) |
| **Giới hạn định mức module R015** | $10.00\text{ A}$ | $150.00\text{ mV}$ | $91.55\%$ | $1.500\text{ W}$ | $75.0\%$ | Giới hạn liên tục khuyến cáo của Adafruit |
| **Biên độ bảo thủ** ($4 \times 2.70\text{ A}$) | $10.80\text{ A}$ | **$162.00\text{ mV}$** | **$98.88\%$** | **$1.750\text{ W}$** | **$87.5\%$** | **Cảnh báo:** Rất sát trần ADC ($10.92\text{ A}$) và nóng mạnh nếu chạy liên tục! |

- **Lưu ý triển khai phần cứng cho shunt R015:**
  1. Kiểm tra kỹ trên module thực tế phải là điện trở shunt **SMD 2512 công suất 2W/3W** (tuyệt đối không dùng bản hàn trở nhỏ 1206 0.5W sẽ cháy khi dòng đạt 6–9 A).
  2. Đặt module INA228 R015 ở khu vực **thoáng khí trên PCB**, đổ vùng đồng **2oz rộng** nối tới 2 chân cọc dòng `VIN+` / `VIN-` để phụ dẫn nhiệt cho điện trở shunt.
  3. Tại điểm làm việc thực tế của 16 tấm pin bạn đã đo ($6.52\text{ A}$ MPP, tối đa $9.12\text{ A}$ ngắn mạch), shunt R015 hoàn toàn đáp ứng tốt và cho độ phân giải cực mịn; nếu về sau nâng cấp lên tấm pin dòng cao hơn ($>10\text{ A}$), mới cần đổi sang shunt `R005` hoặc `R002`.

#### 4. Hướng dẫn kết nối nguồn 3.3V, Kelvin Sensing & I2C
- **Nguồn `VS` (`VCC`):** Cấp từ chân `3V3` của `ESP32-S3 DevKit N16R8` kèm tụ lọc gốm `100nF` đặt sát chân header module. (INA228 chỉ tiêu thụ $\sim 0.64\text{ mA}$ nên không gây tải đáng kể lên rail 3.3V).
- **Đo High-side & Kelvin Sensing:** Mắc nối tiếp shunt R015 trên dây **`PV+`** (giữa đầu ra cầu chì tổng và cực `PV+` ra bộ sạc Suoer). Đường `IN+` và `IN-` trên bản thân module INA228 R015 đã được định tuyến Kelvin từ 2 đầu điện trở shunt; trên PCB chính, cần đổ vùng đồng rộng nối thẳng từ cầu chì đến cọc Domino `VIN+` và từ `VIN-` ra cọc `PV+_OUT`, đảm bảo **chân `VBUS`** nối vào `PV+` (sau cầu chì — lưu ý trên bản Adafruit INA228 có sẵn jumper/đường nối `VBUS` với `VIN+`, cần kiểm tra thực tế ở Phase 2) và **chân `GND`** của module nối về thanh **`PV-`** qua 1 đường hồi riêng (tránh ghép sụt áp dòng công suất $10.8\text{ A}$ trên thanh `PV-` vào tham chiếu đo áp `VBUS` và logic I2C).
- **Địa chỉ I2C & Điện trở kéo lên (Pull-up):**
  - Chân `A0 = GND`, `A1 = GND` $\Rightarrow$ Địa chỉ I2C 7-bit mặc định **`0x40`** (16 địa chỉ khả dụng từ `0x40` đến `0x4F`).
  - Điện trở pull-up I2C (`SDA`, `SCL` lên `3V3`): Đa số module INA228 bán sẵn (như Adafruit) đã hàn sẵn trở pull-up `10kΩ`. Nên bố trí thêm 2 vị trí trở pull-up `4.7kΩ` (DNP nếu module đã có sẵn, hoặc hàn `4.7kΩ` cho tốc độ 400 kHz Fast-Mode ổn định khi dây PCB dài 5–10 cm; song song `10kΩ || 4.7kΩ ≈ 3.2kΩ`, dòng sink $\approx 1.0\text{ mA}$, hoàn toàn chuẩn I2C).

---

### D. Phân tích Chi tiết Nguyên lý Hoạt động của Bộ sạc PWM Suoer 30A & Tác động lên Mạch (Ắc quy 12V 20Ah)

#### 1. Cấu trúc bên trong & Nguyên lý hoạt động 3 giai đoạn của bộ sạc PWM Suoer 30A (`ST-S1230` / `ST-W1230`)

Khác với bộ sạc **MPPT** (có bộ biến đổi Buck DC-DC gồm cuộn cảm + tụ lọc giúp tách độc lập điện áp dàn PV và điện áp ắc quy), bộ sạc **PWM Suoer 30A** thực chất là một **công tắc bán dẫn công suất (`Q_PWM`) đóng cắt trực tiếp** dàn pin mặt trời vào cực ắc quy, kết hợp một MOSFET chặn xả ngược ban đêm (`Q_BLK`) đặt trên **đường âm** theo kiến trúc **Dương chung (*Common-Positive*)**:

```text
   CẤU TRÚC BÊN TRONG BỘ SẠC PWM SUOER 30A (KIẾN TRÚC DƯƠNG CHUNG — COMMON-POSITIVE):

     Từ mạch tái cấu hình 4×4                    Bên trong bộ sạc Suoer 30A                   Ra ắc quy 12V 20Ah
   ────────────────────────────     ┌────────────────────────────────────────────────┐     ─────────────────────────
                                    │                                                │
    PV+_OUT (sau INA228) ───────────┼───────────────────────●────────────────────────┼────────────► BAT+ (+13.5V)
                                    │     (Thanh DƯƠNG CHUNG: PV+ ≡ BAT+ ≡ LOAD+)    │                   │
                                    │                                                │             ┌─────┴─────┐
                                    │              [MCU điều khiển PWM]              │             │  ẮC QUY   │
                                    │                │              │                │             │ 12V 20Ah  │
                                    │         (Băm xung D)    (Chống xả ngược đêm)   │             └─────┬─────┘
                                    │                ▼              ▼                │                   │
    PV-_OUT ─────────●──────────────┼───────[ Q_PWM (MOSFET) ]──[ Q_BLK ]────────────┼────────────► BAT- (0V chuẩn ắc quy)
                     │              │                                                │
                     ▼              └────────────────────────────────────────────────┘
              GND_ESP32 / INA228
         (Bắt buộc cấp nguồn USB CÁCH LY!)

   ► ĐIỆN THẾ NHẢY TRÊN DÂY PV- (SO VỚI BAT- = 0V):
     • Lúc Q_PWM ĐÓNG (ON):  V(PV+) = +13.5V,  V(PV-) ≈ 0V      ==> Dàn pin bị ghim V_PV = 13.5V (nạp dòng I_charge).
     • Lúc Q_PWM NGẮT (OFF): V(PV+) = +13.5V,  V(PV-) ≈ -20.7V  ==> Dàn pin hở mạch V_PV = 34.2V (dòng nạp I = 0A)!
```

**3 giai đoạn điều khiển chu kỳ xung (Duty Cycle $D$) của bộ sạc PWM Suoer cho ắc quy chì-axit 12V 20Ah:**

| Giai đoạn sạc | Điện áp ắc quy $V_{\text{bat}}$ | Trạng thái khóa `Q_PWM` | Điện áp dàn PV ($V_{\text{PV}}$) & Dòng nạp ($I_{\text{PV}}$) |
| :--- | :---: | :---: | :--- |
| **1. Bulk (Sạc mạnh)** | $< 14.4\text{ V}$ *(ví dụ $12.2\text{--}13.8\text{ V}$)* | **Đóng liên tục ($D = 100\%$)** | Dàn PV nối thẳng vào ắc quy: $V_{\text{PV}} \approx V_{\text{bat}} \approx 12.5\text{--}14.4\text{ V}$; dòng nạp đạt tối đa của dàn pin tại điện áp đó ($I_{\text{PV}}$ ổn định, **không băm xung**). |
| **2. Absorption / Boost (Sạc hấp thụ)** | Giữ cố định $\approx 14.4\text{ V}$ | **Băm xung PWM** ($0\% < D < 100\%$, tần số $\sim 100\text{ Hz}\text{--}1\text{ kHz}$) | Khi `Q_PWM` ON: $V_{\text{PV}} \approx 14.4\text{ V}$, dòng nhảy lên $I_{\text{load}}$.<br>Khi `Q_PWM` OFF: $V_{\text{PV}}$ vọt lên $V_{oc,4S} \approx 32.9\text{--}34.2\text{ V}$, dòng tụt về **$0\text{ A}$**. |
| **3. Float (Sạc thả nổi)** | Giữ cố định $\approx 13.7\text{--}13.8\text{ V}$ | **Băm xung $D$ rất nhỏ** ($5\text{--}20\%$) hoặc ngắt hẳn ($D = 0\%$) | Hầu hết thời gian `Q_PWM` ở trạng thái **OFF**, dàn pin nằm ở áp hở mạch $V_{oc,4S} \approx 32.9\text{--}34.2\text{ V}$, dòng trung bình rất nhỏ chỉ bù tự xả ắc quy. |

---

#### 2. Năm tác động trực tiếp của Bộ sạc PWM Suoer 30A lên mạch tái cấu hình 4×4

1. **Tác động 1 — Ghim điện áp dàn pin & Tổn hao công suất ở giai đoạn Bulk:**
   - Do `Q_PWM` nối thẳng dàn pin 4S vào ắc quy 12V ($\sim 13.5\text{ V}$), dàn pin không thể chạy ở điện áp $V_{mp,4S}$ tự do của nó:
     - **Theo thông số danh định lý tưởng** ($V_{mp,4S} = 24.0\text{ V}$, $P_{mpp} = 240.0\text{ W}$): bị kéo tụt về $13.5\text{ V}$ ($\approx 10.4\text{ A}$) chỉ thu được:
       $$P_{\text{PWM,nom}} \approx 13.5\text{ V} \times 10.4\text{ A} = \mathbf{140.4\text{ W}} \quad \Longrightarrow \quad \text{Tổn hao ghim áp} = \frac{240.0 - 140.4}{240.0} \times 100\% \approx \mathbf{41.5\%}$$
     - **Theo thông số đo thực tế tấm pin của bạn** ($V_{mp,4S,\text{đo}} = 4 \times 4.68 = \mathbf{18.72\text{ V}}$, $P_{mpp,\text{đo}} = 122.1\text{ W}$): khi ghim ở $13.5\text{ V}$ ($3.38\text{ V}$/tấm, dựa theo đường cong I-V đo thực tế cho dòng $\approx 7.9\text{ A}$ $\Rightarrow P \approx 107\text{ W}$), **tổn hao ghim áp thực tế giảm mạnh chỉ còn $\approx 12\text{--}15\%$** (bất ngờ tương thích khá ổn ở chế độ Bulk!).

2. **Tác động 2 — Băm xung dòng/áp ở giai đoạn Absorption & Float làm NHIỄU ĐO LƯỜNG `INA228` & "MÙ" THUẬT TOÁN QUÉT `ESP32-S3`:**
   - **Lỗi lấy mẫu đơn điểm trên `INA228`:** Khi `Q_PWM` băm xung (ví dụ $D = 40\%$), trong $40\%$ chu kỳ $P \approx 115\text{ W}$ nhưng $60\%$ chu kỳ còn lại $I = 0\text{ A} \Rightarrow P = \mathbf{0\text{ W}}$. Nếu ESP32 đọc 1 mẫu tức thời, công suất sẽ nhảy loạn xạ giữa `115 W` và `0 W` làm hỏng hoàn toàn bước so sánh SP/BL/HC/TCT. $\Rightarrow$ **Giải pháp bắt buộc:** Bật bộ lọc trung bình phần cứng trên `INA228` (**`AVG = 64` hoặc `128`**, cửa sổ đo $\sim 135\text{--}270\text{ ms}$, bao trùm hàng chục chu kỳ PWM).
   - **Hiệu ứng "Bão hòa nhu cầu ắc quy" ở giai đoạn Float:** Khi ắc quy 12V đã gần đầy, MCU của sạc Suoer tự **bóp nhỏ Duty Cycle $D$** để giữ $V_{\text{bat}} = 13.8\text{ V}$ cố định. Lúc này công suất đầu ra bị khống chế bởi **mức tải mà ắc quy chịu nhận**, chứ không còn phản ánh công suất cực đại của dàn pin $\Rightarrow$ cả 4 cấu hình SP, BL, HC, TCT có thể cho công suất đọc gần bằng nhau!
   - **Khuyến nghị vận hành thực nghiệm đồ án:** Khi chạy thí nghiệm so sánh 4 cấu hình SP/BL/HC/TCT, luôn đảm bảo **ắc quy chưa đầy (đang ở giai đoạn Bulk, $V_{\text{bat}} < 13.5\text{ V}$, $D = 100\%$)**, hoặc **bật thêm tải DC trên cọc `LOAD` của sạc Suoer** (như bóng đèn/tải trở 12V công suất $\sim 100\text{ W}$) để hút hết công suất, ép `Q_PWM` luôn đóng $100\%$.

3. **Tác động 3 — Tạo nguồn xung $dV/dt$ tấn công tụ Miller của MOSFET & gai quá áp $L \cdot di/dt$:**
   - Ở giai đoạn Absorption/Float, mỗi lần `Q_PWM` đóng/cắt (sườn xung $\sim 0.5\text{--}2\,\mu\text{s}$), điện áp toàn dàn PV giật vuông liên tục giữa $\sim 14.4\text{ V}$ và $\sim 34.2\text{ V}$ ($\Delta V \approx 20\text{ V}$, $dV/dt \approx 20\text{ V}/\mu\text{s}$) hàng trăm lần mỗi giây.
   - Đồng thời, việc ngắt đột ngột dòng $6\text{--}10\text{ A}$ chạy qua 32 sợi dây dẫn dài từ 16 tấm pin (có điện cảm ký sinh $L_{\text{wire}}$) tạo ra gai quá áp $V_{\text{spike}} = L_{\text{wire}} \cdot \frac{di}{dt}$ cộng chồng lên $34.2\text{ V}$.
   - $\Rightarrow$ Đây chính là **nguyên nhân trực tiếp bắt buộc PCB phải có**: (1) **tụ chống Miller $C_{gs} = 4.7\text{ nF}$ + $R_g = 100\,\Omega$ + layout chồng lớp `F.Cu`/`B.Cu`** cho cả 9 khóa MOSFET, và (2) **diode TVS `1.5KE43A`** ($V_{RWM} = 36.8\text{ V}$, $V_C = 59.3\text{ V} < 60\text{ V}$) ngay trên thanh `PV+`–`PV-` để cắt sạch gai quá áp bảo vệ cả MOSFET 60V lẫn `INA228` 85V!

4. **Tác động 4 — Cảnh báo giới hạn áp hở mạch $V_{oc,4S,\max} = 34.20\text{ V}$ ở chế độ tự nhận 12V:**
   - Dù phần cứng dòng `ST-S1230` công bố chịu tối đa **$50\text{ V}$** (dành cho hệ 24V), nhưng khi tự nhận **ắc quy 12V**, nhiều biến thể sạc PWM Suoer khuyến cáo $V_{oc} \le 23\text{--}25\text{ V}$ hoặc kích hoạt bảo vệ quá áp PV (PV-OVP) ngay khi `Q_PWM` mở ra làm áp vọt lên $32.9\text{--}34.2\text{ V}$ (tấm mát + nắng mạnh).
   - **Thứ tự đấu nối sống còn của sạc PWM:** Luôn **nối ắc quy 12V vào sạc Suoer TRƯỚC** (để MCU nhận đúng hệ 12V) rồi mới nối dàn PV; khi tháo thì **ngắt PV TRƯỚC rồi mới tháo ắc quy**. Nếu nối dàn PV $34.2\text{ V}$ khi chưa có ắc quy có thể làm sạc nhận nhầm hệ 24V hoặc hỏng mạch nguồn nội bộ.

5. **Tác động 5 — Rủi ro chập Mass Dương chung (`PV- ≠ BAT-`) & Biên độ nhảy áp Common-Mode $-20.7\text{ V}$ trên `GND_ESP32`:**
   - Vì `PV+` dính cứng vào `BAT+` ($+13.5\text{ V}$ so với `BAT-`), còn `Q_PWM` đóng cắt ở `PV-`, nên mỗi khi `Q_PWM` ngắt (OFF), điện thế dây `PV-` (cũng chính là **`GND_ESP32` và `GND_INA228`**) bị kéo tụt xuống:
     $$V(\text{PV-}) \big|_{\text{OFF}} = V(\text{BAT+}) - V_{oc,4S,\max} = 13.5\text{ V} - 34.2\text{ V} = \mathbf{-20.7\text{ V}} \quad (\text{so với } \text{BAT-})$$
   - Như vậy toàn khối `ESP32-S3 + INA228` bị **nhảy thế chung $\pm 20.7\text{ V}$ so với `BAT-`** theo từng nhịp PWM:
     - Nếu cấp nguồn ESP32 từ **nguồn USB cách ly hoàn toàn** (pin dự phòng, củ sạc điện thoại 2 chấu không nối đất, hoặc laptop chạy pin): cả khối nổi trôi theo `PV-` $\Rightarrow$ **hoàn toàn an toàn**.
     - Nếu vô tình nối `GND_ESP32` với `BAT-` (ví dụ lấy nguồn 12V từ ắc quy hạ xuống 5V cho ESP32, hoặc cắm PC bàn nối đất chung với hệ ắc quy): sẽ **nối tắt hoàn toàn `Q_PWM`**, làm mất khả năng điều khiển sạc (gây phồng/hỏng ắc quy) và **đốt cháy ngay mạch Mass PCB / cổng USB ESP32-S3**!

**Khuyến nghị nâng cấp thực tế sau đồ án:** Giữ nguyên cấu hình 4S4P nối sạc PWM Suoer 30A theo đúng đề bài đồ án (kèm các lưu ý thử nghiệm ở chế độ Bulk và cấp nguồn USB cách ly); khi vận hành thương mại/lâu dài, nên đổi sang **bộ sạc MPPT 30A (dải PV $60\text{--}100\text{ V}$, kiến trúc âm chung)** hoặc nâng hệ ắc quy lên **24V** để loại bỏ hoàn toàn cả 5 hạn chế trên.

---

### E. Phân tích Sâu Nhiệt độ, Suy hao & $R_{DS(on)}(T_j)$ của MOSFET

Vì đã chốt dùng **`VOM1271T`** kích trực tiếp ở $I_F = 10\text{ mA}$ ($V_{OC} = 8.4\text{--}8.5\text{ V}$ typ, **$V_{OC,\min} = 6.5\text{ V}$**), MOSFET bắt buộc thỏa mãn đồng thời 4 điều kiện:
1. $V_{DSS} \ge 60\text{ V}$ *(loại bỏ `IRF3205`, `IRLZ44N` vì chỉ $55\text{ V}$ < $60\text{ V}$)*.
2. **Logic-Level** ($V_{GS(th)} \le 2.0\text{ V}$, có đặc tuyến $R_{DS(on)}$ đảm bảo tại $V_{GS} = 4.5\text{--}5\text{ V}$) để bão hòa hoàn toàn ngay cả tại $V_{OC,\min} = 6.5\text{ V}$ *(ưu việt hơn `IRF540N`, `STP75NF75`, `FQP50N06` có $V_{GS(th)}$ tới $4.0\text{ V}$)*.
3. **$R_{DS(on)}$ thấp** để tránh hiện tượng mất ổn định nhiệt (*thermal runaway*) khi không có tản nhiệt lớn.
4. **Tổng điện tích cổng $Q_g$ vừa phải** để không đóng quá chậm với dòng $I_{SC} = 15\,\mu\text{A}$ *(loại `IRLB4030` dù $4.3\,\text{m}\Omega$ nhưng $Q_g \approx 170\text{ nC}$ quá lớn)*.

#### So sánh 3 ứng viên MOSFET Logic-Level THT (TO-220) phổ biến tại Việt Nam
Dùng công thức tính nhiệt độ mối nối tự nhất quán (*self-consistent thermal equilibrium*) có xét hệ số tăng $R_{DS(on)}$ theo nhiệt độ $k_T(T_j) = 1 + \alpha(T_j - 25^\circ\text{C})$ (với $\alpha \approx 0.0055\text{--}0.0060^\circ\text{C}^{-1}$, ứng với đường cong *Normalized $R_{DS(on)}$ vs. $T_j$* trong datasheet: $k_T \approx 1.41\text{--}1.50$ tại $T_j = 100^\circ\text{C}$):
$$R_{DS(on)}(T_j) = R_{DS(on),25} \cdot \left[1 + \alpha (T_j - 25)\right], \qquad P_{1\text{ FET}} = I_{sw}^2 \cdot R_{DS(on)}(T_j), \qquad P_{\text{pair}} = 2 \cdot P_{1\text{ FET}}$$
$$T_j = T_a + P_{1\text{ FET}} \cdot R_{\theta JA} \quad \Longleftrightarrow \quad \text{Điều kiện ổn định nhiệt: } \alpha \cdot I_{sw}^2 \cdot R_{DS(on),25} \cdot R_{\theta JA} < 1$$

*(Tính bảo thủ với $R_{DS(on),25,\max}$ tại $V_{GS}=5\text{ V}$, nhiệt độ môi trường $T_a = 40^\circ\text{C}$, vỏ TO-220 trần $R_{\theta JA} = 62.5^\circ\text{C/W}$):*

| MOSFET (TO-220) | $V_{DSS}$ | $R_{DS(on),\max}$ @ $5\text{V}$ ($25^\circ\text{C}$) | $Q_g$ (1 FET) | Tại $I = 2.7\text{ A}$ (Khóa biên) | Tại $I = 5.4\text{ A}$ (Khóa giữa xấu nhất) | Tại $I = 8.1\text{ A}$ (Dự phòng 3×$I_{sc}$) | Đánh giá |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`STP55NF06L`** *(CHỌN)* | **60 V** | **$20\,\text{m}\Omega$** *(typ $16\,\text{m}\Omega$)* | $27\text{ nC}$ @4.5V / $44.5\text{ nC}$ @10V | $P_1 = 0.166\text{ W}$<br>$P_{\text{pair}} = 0.332\text{ W}$<br>$\Delta T = 10.4^\circ\text{C}$<br>**$T_j = 50.4^\circ\text{C}$** | $k_T = 1.354$<br>$R_{\text{hot}} = 27.1\,\text{m}\Omega$<br>$P_1 = 0.790\text{ W}$, $P_{\text{pair}} = 1.579\text{ W}$<br>$\Delta T = 49.4^\circ\text{C}$ $\Rightarrow$ **$T_j = 89.4^\circ\text{C}$** | Không tản nhiệt: $201.7^\circ\text{C}$ (quá nhiệt).<br>**Có tản nhiệt nhôm mini ($R_{\theta JA}=25^\circ\text{C/W}$):** $P_1=1.73\text{ W}$, $\Delta T=43.3^\circ\text{C}$, **$T_j = 83.3^\circ\text{C}$** | **Tối ưu nhất:** Đủ mát ngay cả khi không tản nhiệt ở $5.4\text{ A}$, $V_{GS(th)} = 1.0\text{--}1.7\text{ V}$, $Q_g$ nhỏ |
| `FQP30N06L` | 60 V | $45\,\text{m}\Omega$ | $15\text{ nC}$ typ ($23\text{ nC}$ max) | $T_j \approx 65^\circ\text{C}$ (OK) | $P_1 = 2.59\text{ W}$, $\Delta T = 161.7^\circ\text{C}$ $\Rightarrow$ **$T_j = 201.7^\circ\text{C}$ (Hỏng!)** | **Thermal runaway!** | $R_{DS(on)}$ cao, bắt buộc gắn tản nhiệt cho mọi khóa giữa |
| `IRL540N` | 100 V | $53\,\text{m}\Omega$ ($60\,\text{m}\Omega$@4.5V) | $35\text{ nC}$ typ ($64\text{ nC}$ max) | $T_j \approx 70^\circ\text{C}$ (OK) | $P_1 = 3.96\text{ W}$, $\Delta T = 245.7^\circ\text{C}$ $\Rightarrow$ **$T_j = 285.7^\circ\text{C}$ (Cháy!)** | **Thermal runaway!** | $R_{DS(on)}$ và $Q_g$ đều cao nhất |

**Kiểm tra thêm với hệ số nhiệt cố định $k_T = 1.5$ cho `STP55NF06L` ($R_{hot} = 20 \times 1.5 = 30.0\,\text{m}\Omega$):**
- Tại $I_{sw} = 5.4\text{ A}$: $P_{1\text{ FET}} = 5.4^2 \times 0.030 = \mathbf{0.875\text{ W}}$; tổng cặp back-to-back $P_{\text{pair}} = \mathbf{1.750\text{ W}}$; $\Delta T = 0.875 \times 62.5 = \mathbf{54.7^\circ\text{C}}$ ($T_j = 94.7^\circ\text{C} \ll 175^\circ\text{C}$).
- **Quyết định tản nhiệt cho `STP55NF06L`:**
  - Ở điều kiện làm việc thực tế 4×4 (tối đa $2.7\text{ A}$ cho 6 khóa biên và $5.4\text{ A}$ cho 3 khóa giữa), **`STP55NF06L` KHÔNG bắt buộc dùng tản nhiệt rời** ($T_j \le 89.4^\circ\text{C}$ ở $T_a = 40^\circ\text{C}$, dư $> 85^\circ\text{C}$ so với $T_{j,\max} = 175^\circ\text{C}$).
  - Tuy nhiên, trên PCB sẽ **chừa khoảng trống (courtyard) đủ rộng quanh mỗi TO-220** (đặc biệt 3 cặp khóa giữa $S_{1,2}, S_{2,2}, S_{3,2}$) để có thể lắp **tản nhiệt nhôm mini kẹp đơn từng con** ($R_{\theta JA} \approx 25^\circ\text{C/W}$, kéo $T_j$ tại $5.4\text{ A}$ xuống chỉ **$57.2^\circ\text{C}$** và chịu được cả kịch bản sự cố $8.1\text{ A}$ ở $83.3^\circ\text{C}$ hoặc $10.8\text{ A}$ ở $132.9^\circ\text{C}$).
  - **Cảnh báo cách điện sống còn:** Lưng kim loại (Tab) của vỏ TO-220 nối trực tiếp với chân **Drain (Pin 2)**. Trong cặp back-to-back, Drain của `Q1` và `Q2` nằm ở 2 nút khác điện thế ($N_{k,j}$ và $N_{k,j+1}$), do đó **tuyệt đối KHÔNG gắn chung 1 thanh tản nhiệt trần cho cả 2 MOSFET** (sẽ làm đoản mạch khóa vĩnh viễn).

---

### F. Động học Kích Gate (`VOM1271T` + `STP55NF06L`) & Chống nhiễu Miller Coupling

#### 1. Thông số đầu vào phía ESP32-S3 (`VOM1271T` + 9 LED báo trạng thái)
- Điện áp xuất mức cao của GPIO ESP32-S3 (khi cấp tải ~11 mA): $V_{OH} \approx 3.20\text{ V}$.
- LED nội của `VOM1271T`: $V_F = 1.40\text{ V}$ typ ($1.3\text{--}1.5\text{ V}$) tại $I_F = 10\text{ mA}$.
- Chọn điện trở hạn dòng $R_{LED} = \mathbf{180\,\Omega}$ (cắm lỗ 1/4W, 1% hoặc 5%):
  $$I_F = \frac{V_{OH} - V_F}{R_{LED}} = \frac{3.20 - 1.40}{180} = \mathbf{10.0\text{ mA}}$$
- **9 LED báo trạng thái khóa** (LED 3mm đỏ/xanh lá, $V_{F,\text{LED}} \approx 2.0\text{ V}$):
  - **Bắt buộc mắc SONG SONG** với nhánh LED của VOM1271T (không được mắc nối tiếp vì $1.4\text{ V} + 2.0\text{ V} = 3.4\text{ V} > 3.3\text{ V}$ sẽ khiến VOM1271T không đủ áp hoạt động!).
  - Dùng điện trở $R_{\text{stat}} = \mathbf{1.0\text{ k}\Omega}$ $\Rightarrow I_{\text{stat}} = \frac{3.20 - 2.0}{1000} = \mathbf{1.2\text{ mA}}$ (đủ sáng rõ với LED siêu sáng hiện đại).
- Tổng dòng trên mỗi chân GPIO ESP32-S3: $I_{\text{pin}} = 10.0 + 1.2 = \mathbf{11.2\text{ mA}}$ ($\le 12\text{ mA}$ khuyến nghị).
- Tổng dòng tiêu thụ tối đa trên rail `3V3` ở chế độ **TCT** (9 khóa ON đồng thời):
  $$I_{\text{total,TCT}} = 9 \times 11.2\text{ mA} = \mathbf{100.8\text{ mA}}$$
  *(Hoàn toàn nằm trong khả năng của IC ổn áp 3.3V trên `ESP32-S3 DevKit N16R8`, thường là AMS1117-3.3 / SGM2212 dòng định mức 800mA–1A).*

#### 2. Tổng điện tích cổng $Q_g$, Thời gian đóng/ngắt ($t_{on}, t_{off}$) & Tổn hao chuyển mạch
- Tại $I_F = 10\text{ mA}$, theo datasheet Vishay `VOM1271`:
  - $V_{OC} = 8.5\text{ V}$ typ ($6.5\text{ V}$ min); $I_{SC} = 15\,\mu\text{A}$ typ ($8\,\mu\text{A}$ min).
  - Điện áp cách ly: $V_{ISO} = 3750\text{ V}_{\text{RMS}}$.
- Với 2 MOSFET `STP55NF06L` mắc song song cực Gate:
  - Tổng điện tích cổng (tính bảo thủ theo giá trị $Q_g = 44.5\text{ nC}$ @ $10\text{ V}$ của 1 FET):
    $$Q_{g,\text{pair}} = 2 \times Q_g = 2 \times 44.5\text{ nC} = \mathbf{89.0\text{ nC}}$$
  - Thời gian nạp đầy cổng lên $V_{OC}$ (không có tụ ngoài $C_{gs,\text{ext}}$):
    $$t_{on,\text{typ}} \approx \frac{Q_{g,\text{pair}}}{I_{SC,\text{typ}}} = \frac{89.0\text{ nC}}{15\,\mu\text{A}} = \mathbf{5.93\text{ ms}}, \qquad t_{on,\text{worst}} \approx \frac{89.0\text{ nC}}{8\,\mu\text{A}} = \mathbf{11.13\text{ ms}}$$
  - **Thời gian chuyển tiếp tuyến tính thực tế** (vùng Miller $Q_{gs2} + Q_{gd}$, lưu ý trong cặp back-to-back chỉ có 1 MOSFET chịu điện áp chặn $V_{sw}$, MOSFET kia đã được body diode ghim $V_{DS} \approx 0$): $Q_{sw,\text{pair}} \approx 35\text{ nC} \Rightarrow t_{sw,\text{typ}} = \frac{35\text{ nC}}{15\,\mu\text{A}} \approx \mathbf{2.33\text{ ms}}$.
  - **Thời gian ngắt ($t_{off}$):** Nhờ mạch xả nhanh JFET tích hợp sẵn bên trong `VOM1271T` ($t_{off} = 24\text{--}65\,\mu\text{s}$ tại $C_L = 200\text{ pF}$), khi mở rộng cho $2 C_{iss} = 3400\text{ pF}$, thời gian ngắt thực tế vào khoảng **$t_{off} \approx 0.3\text{--}0.8\text{ ms}$** (nhanh hơn thời gian đóng khoảng 8–10 lần).
  - **Năng lượng & Công suất tổn hao chuyển mạch:**
    - Ở tình huống đóng tải nặng nhất ($V_{sw} = 25.65\text{ V}$, $I_{sw} = 5.4\text{ A}$):
      $$E_{on,\text{active}} \approx \frac{1}{2} V_{sw} I_{sw} t_{sw,\text{typ}} = 0.5 \times 25.65 \times 5.4 \times 2.33\text{ ms} \approx \mathbf{161\text{ mJ}}$$
      *(Tính cực bảo thủ theo toàn bộ $t_{on} = 5.93\text{ ms}$: $410.9\text{ mJ}$; ở che bóng thông thường $12\text{ V}, 2.7\text{ A}$ chỉ $\approx 37.7\text{ mJ}$).*
    - Công suất đỉnh trong xung chuyển mạch $P_{pk} \approx 69\text{ W}$ kéo dài $2.33\text{ ms}$ $\Rightarrow$ độ tăng nhiệt xung tức thời $\Delta T_{\text{pulse}} = P_{pk} \cdot Z_{\theta JC}(2.3\text{ ms}) \approx 69 \times 0.3 \approx \mathbf{20.7^\circ\text{C}}$, hoàn toàn nằm trong vùng làm việc an toàn (SOA) của `STP55NF06L` ($P_{tot}=95\text{ W}$, $E_{AS} = 300\text{ mJ}$).
    - Do ESP32-S3 chỉ **quét tuần tự và thay đổi cấu hình mỗi 10–15 phút** ($T_{\text{scan}} = 600\text{--}900\text{ s}$, mỗi khóa đảo trạng thái tối đa 1–2 lần/chu kỳ quét), tần số chuyển mạch thực tế cực thấp ($f_{sw} \le \frac{2}{600\text{ s}} = \mathbf{0.0033\text{ Hz}}$):
      $$P_{sw,\text{avg}} = E_{sw} \cdot f_{sw} \le 0.411\text{ J} \times 0.0033\text{ Hz} = \mathbf{0.0014\text{ W}} = \mathbf{1.4\text{ mW}} \quad (\text{bằng 0 về mặt nhiệt!})$$
    - **Tối ưu lịch quét Firmware (10–15 phút/lần):** Với chu kỳ dài như vậy, khi quét qua 4 cấu hình (`SP → BL → HC → TCT → chốt tối ưu`), ESP32-S3 hoàn toàn dư dả để chờ **độ trễ ổn định `50–100 ms`** (gấp >5× thời gian $t_{on,\text{worst}}$) rồi cho INA228 lấy **trung bình phần cứng `AVG = 64` hoặc `128`** ($\sim 135\text{--}270\text{ ms}$) nhằm lọc triệt để gợn sóng băm xung của bộ sạc PWM Suoer. Tổng thời gian quét 4 cấu hình chỉ $\approx \mathbf{1.5\text{ giây}}$ trên mỗi 600–900 giây ($\approx 99.8\%$ thời gian vận hành tĩnh).

#### 3. Đánh giá Rủi ro Ghép tụ Miller ($dV/dt$), Tác động Thực tế & Giải pháp Linh kiện Hỗ trợ

- **Cơ chế vật lý, đường đi dòng nhiễu & tính toán định lượng:**
  - Bên trong mọi MOSFET tồn tại tụ ký sinh giữa cực Drain và cực Gate gọi là **tụ Miller ($C_{gd} = C_{rss}$)**. Với `STP55NF06L`: $C_{iss} = 1700\text{ pF}$, $C_{rss} = C_{gd} = 105\text{ pF}$, $C_{gs} = C_{iss} - C_{gd} = 1595\text{ pF}$, ngưỡng mở tối thiểu $V_{GS(th),\min} = \mathbf{1.0\text{ V}}$ tại $25^\circ\text{C}$ (và giảm xuống khoảng **$\sim 0.8\text{ V}$** khi mối nối nóng lên $80\text{--}90^\circ\text{C}$ do hệ số nhiệt âm của $V_{GS(th)}$).
  - Khi một khóa đang **OFF** (ESP32 xuất `0`), mạch JFET xả nội của `VOM1271T` chỉ kéo Gate về Source qua một trở kháng cỡ vài $\text{k}\Omega$ (không kẹp cứng $0\,\Omega$). Khi bộ sạc **PWM Suoer 30A** ngắt xung nạp với sườn xung nhanh (ví dụ $\frac{dV_{DS}}{dt} \approx \frac{20\text{ V}}{1\,\mu\text{s}} = 20\text{ V}/\mu\text{s}$), tụ Miller $C_{gd}$ lập tức bơm dòng xung thẳng vào cực Gate:
    $$i_{\text{Miller}} = C_{gd} \cdot \frac{dV_{DS}}{dt} = 105\text{ pF} \times 20\text{ V}/\mu\text{s} = \mathbf{2.1\text{ mA}}$$

```text
   ĐƯỜNG ĐI CỦA DÒNG NHIỄU MILLER KHI KHÓA ĐANG OFF:

                       D (N_k,j) ◄── Điện áp nhảy vọt ΔV_DS (+20V..+34.2V trong ~1µs do sạc PWM Suoer!)
                           │
                           ├───┐
                           │   │  C_gd = 105pF (Tụ Miller ký sinh nối thẳng Drain → Gate!)
                           │  ═╪═
                           │   │  ▼ i_Miller = C_gd × (dV_DS / dt) ≈ 2.1 mA (xung dòng bơm vào Gate!)
    [VOM1271T đang OFF]    │   │
   (JFET xả nội ~vài kΩ) ──┼───┴──► G  (Cực Gate bị đẩy áp V_GS vọt lên 1.06V – 2.11V!)
                           │   │
                           │  ═╪═ C_gs = 1595pF (tụ nội Gate–Source)
                           │   │
                           └───┘
                           │
                       S (Nút Source chung)
```

  - Tại bước nhảy điện áp cực đại $\Delta V_{DS} = 34.2\text{ V}$, bộ chia áp điện dung ký sinh tạo xung áp trên Gate:
    - Trường hợp 1 FET độc lập (cực đoan): $V_{GS,\text{Miller}} = 34.2 \times \frac{105}{1700} = \mathbf{2.11\text{ V}} > V_{GS(th),\min} = 1.0\text{ V}$ (**nguy cơ kích mở giả!**).
    - Trường hợp 2 Gate đấu song song ($C_{iss,\text{pair}} = 3400\text{ pF}$, 1 FET chịu bước áp): $V_{GS,\text{Miller}} = 34.2 \times \frac{105}{3400} = \mathbf{1.06\text{ V}} > 1.0\text{ V}$ (**vượt ngưỡng kích mở giả, đặc biệt khi MOSFET nóng!**).

- **4 tác động thực tế của nhiễu Miller lên từng khối trên bo mạch:**

| Khối chịu ảnh hưởng | Hiện tượng vật lý khi bị nhiễu Miller | Hậu quả thực tế khi vận hành |
| :--- | :--- | :--- |
| **1. Cặp MOSFET `STP55NF06L`** | Xung Miller đẩy $V_{GS}$ lên $1.1\text{--}2.0\text{ V}$ $\Rightarrow$ MOSFET **tự hé mở ở vùng tuyến tính** (không bão hòa, $R_{DS} \approx 2\text{--}10\,\Omega$), vừa chịu áp $10\text{--}20\text{ V}$ vừa cho xung dòng $1\text{--}2\text{ A}$ phóng qua ($P_{\text{xung}} \approx 15\text{--}30\text{ W}$). | Lặp lại hàng trăm lần/giây theo nhịp PWM Suoer $\Rightarrow$ **khóa đang OFF bỗng ấm/nóng bất thường**, giảm tuổi thọ linh kiện. |
| **2. Thuật toán quét 4 cấu hình (SP, BL, HC, TCT)** | Ở chế độ **SP, BL, HC**, các khóa đang phải ngắt bị **dẫn rò chớp nhoáng** giữa cột sáng và cột bị che bóng. | Đặc tính công suất SP/BL/HC bị **lẫn lộn về phía TCT**, số đo công suất nhảy không ổn định $\Rightarrow$ ESP32-S3 dễ **chọn nhầm cấu hình tối ưu**. |
| **3. Vòng kích Gate–Source (`L_loop`)** | Nếu 2 Gate nối thẳng nhau không có $R_g$ và dây `GATE`/`SRC` đi vòng rộng ($L_{\text{loop}} \approx 50\text{ nH}$), mạch tạo cộng hưởng $LC$ tần số $f_{\text{ring}} = \frac{1}{2\pi\sqrt{50\text{nH} \times 1.7\text{nF}}} \approx \mathbf{17.3\text{ MHz}}$. | Xung dao động tắt dần (*ringing*) có đỉnh vọt lớn dễ gây lão hóa/đánh thủng oxit Gate ($\lvert V_{GS}\rvert_{\max} = \pm 16\text{ V}$) và biến vòng dây thành **ăng-ten phát nhiễu EMI 15–30 MHz**. |
| **4. Cảm biến `INA228` (I2C) & `ESP32-S3`** | Sóng EMI cao tần từ vòng Gate và xung dòng rò trên thanh `PV-` (nối đơn điểm với `GND_ESP32`) cảm ứng sang bus I2C (`SDA`/`SCL`) và ngõ đo vi sai siêu nhạy ($312.5\text{ nV/LSB}$) của `INA228`. | **Số đo dòng/áp bị gai nhiễu (*spikes*)**, lỗi gói tin **I2C NACK / treo bus**, hoặc **`ESP32-S3` tự reset ngẫu nhiên** khi chạy tải lớn. |

- **Đánh giá kỹ thuật — Có thể bỏ qua nhiễu Miller trong mạch này không?**
  - *Mức độ nguy hiểm so với mạch cầu H / nghịch lưu:* Không giống mạch Half-Bridge 400V (nơi kích mở giả gây ngắn mạch nguồn *shoot-through* làm nổ MOSFET ngay lập tức), trong ma trận PV 4×4 việc đóng nhầm một khóa ngang chỉ tạm thời nối 2 nút trung gian và dòng điện được giới hạn tự nhiên bởi dòng ngắn mạch tấm pin ($I_{sc} \le 5.4\text{ A}$). Đồng thời, do `VOM1271T` đóng rất chậm (~6 ms), bản thân các khóa ít tự tạo $dV/dt$ nhanh gây nhiễu lẫn nhau.
  - *Lý do **KHÔNG NÊN bỏ qua** trong hệ thống thực tế này:* Mạch hội tụ đồng thời **3 yếu tố nhạy cảm với Miller**: (1) **bộ sạc PWM Suoer 30A** là nguồn tạo $dV/dt$ ngoại sinh rất nhanh (băm xung cỡ $\mu\text{s}$ giữa $\sim 13.5\text{ V}$ và $\sim 34.2\text{ V}$ hàng trăm lần/giây); (2) **`VOM1271T`** có trở kháng kéo xuống (JFET nội) cao hơn nhiều so với driver chủ động dòng Ampe; và (3) **`STP55NF06L`** là MOSFET Logic-Level có ngưỡng mở $V_{GS(th)}$ rất thấp ($0.8\text{--}1.0\text{ V}$).
  - *Chi phí xử lý gần như bằng 0:* Tổng chi phí cho 9 tụ gốm $4.7\text{ nF}$ và 18 điện trở $100\,\Omega$ chỉ khoảng $\sim 4\,000$ VNĐ (kèm luật đi dây 2 lớp miễn phí), đổi lại loại bỏ triệt để rủi ro kích mở giả và nhiễu đo lường. Vì vậy **bắt buộc giữ nguyên giải pháp chống Miller**.

- **Giải pháp triệt tiêu đồng bộ (tương thích hoàn hảo với `VOM1271T` dòng $\mu\text{A}$):**
  1. **KHÔNG dùng điện trở kéo xuống $R_{gs}$ giá trị thấp** (như $10\text{ k}\Omega$ hay $100\text{ k}\Omega$), vì với dòng $I_{SC} = 15\,\mu\text{A}$, $10\text{ k}\Omega$ chỉ tạo ra $0.15\text{ V}$ làm MOSFET không thể mở! Ta tận dụng mạch xả JFET nội của `VOM1271T`; chỉ bố trí tùy chọn $R_{gs} = \mathbf{10\text{ M}\Omega}$ (rò chỉ $0.85\,\mu\text{A}$, có thể DNP hoặc hàn để tăng an toàn tĩnh điện ESD).
  2. **Đặt điện trở Gate riêng biệt $R_{g1} = R_{g2} = \mathbf{100\,\Omega}$** sát chân Gate mỗi MOSFET: dập tắt hoàn toàn dao động cộng hưởng $LC$ giữa 2 cực Gate đấu song song (điện trở tắt dần tới hạn $R_{\text{crit}} = 2\sqrt{L_{\text{loop}}/C_{iss}} = 2\sqrt{50\text{nH}/1.7\text{nF}} \approx \mathbf{10.9\,\Omega}$; chọn $100\,\Omega \gg 10.9\,\Omega$ cho hệ số tắt dần $\zeta = R_g / R_{\text{crit}} \approx \mathbf{9.2} \gg 1$ — quá tắt dần *overdamped*, triệt tiêu 100% ringing!), đồng thời gần như không gây sụt áp DC ($15\,\mu\text{A} \times 100\,\Omega = 1.5\text{ mV}$) và không làm chậm $t_{on}$ đáng kể.
  3. **Bố trí tụ gốm chống Miller $C_{gs,\text{ext}} = \mathbf{2.2\text{ nF}}$ (hoặc $\mathbf{4.7\text{ nF}}$, 50V, C0G/NP0 hoặc X7R)** song song giữa nút chung Gate (phía trước $R_{g1}, R_{g2}$) và nút chung Source:
     - **Không tiêu thụ bất kỳ dòng DC nào** của `VOM1271T` ở trạng thái tĩnh!
     - Với $C_{gs,\text{ext}} = 2.2\text{ nF}$: kéo xung cảm ứng Miller xuống còn **$0.64\text{ V}$** (dưới ngưỡng $1.0\text{ V}$), chỉ cộng thêm $+1.24\text{ ms}$ vào $t_{on}$ ($t_{on,\text{typ}} = 7.17\text{ ms}$).
     - Với $C_{gs,\text{ext}} = 4.7\text{ nF}$ (khuyến nghị hàn mặc định): kéo xung cảm ứng Miller xuống còn **$0.44\text{ V}$** (dư an toàn gần $2\times$ ngay cả khi $V_{GS(th)}$ tụt về $0.8\text{ V}$ ở $90^\circ\text{C}$!), $t_{on,\text{typ}} = 8.57\text{ ms}$ ($t_{on,\text{min}} = 16.06\text{ ms}$), hoàn toàn **không gây bất kỳ đánh đổi nào** vì hệ thống chỉ quét mỗi 10–15 phút ($f_{sw} \le 0.0033\text{ Hz}$), trong khi các khóa OFF phải đứng tĩnh suốt 10–15 phút chịu xung băm PWM liên tục từ bộ sạc Suoer.
  4. **Quy tắc Layout bắt buộc (Phase 4 & 6):** Đi dây cặp **Gate trên lớp `F.Cu`** chồng khít ngay phía trên đường **Source return ở lớp `B.Cu`** để triệt tiêu điện cảm vòng lặp $L_{\text{loop}}$ và nhiễu cảm ứng $L \cdot di/dt$.

```text
   SO SÁNH TRỰC QUAN DẠNG SÓNG GATE (V_GS) — TRƯỚC VÀ SAU KHI CHỐNG MILLER:

   Điện áp V_DS trên khóa OFF (nhảy do xung sạc PWM Suoer):
   34.2V ──────────────────────┌───────────────────────────
                               │ (dV/dt nhanh ~20 V/µs)
    0V   ──────────────────────┘

   [A] KHÔNG CHỐNG MILLER (không C_gs, không R_g, dây Gate/Source đi tách rời):
    V_GS                       ▲ 2.11V  (Dao động ringing ~17.3 MHz!)
    1.0V ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─/─\─/─\─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─  ◄── Ngưỡng V_GS(th) = 1.0V (0.8V khi nóng)
    0.0V ────────────────────┘   v   \────────────────────
                               ▲▲▲▲▲
                         KHÓA TỰ HÉ MỞ! (Dòng rò I_D, nóng vùng tuyến tính, nhiễu I2C/INA228)

   [B] CÓ CHỐNG MILLER (C_gs = 4.7nF + R_g1=R_g2=100Ω + Gate F.Cu chồng khít Source B.Cu):
    1.0V ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─  ◄── Ngưỡng V_GS(th) (an toàn gấp >2×!)
    V_GS                       ╭─╮ 0.44V (Phẳng, quá tắt dần ζ ≈ 9.2 - không ringing!)
    0.0V ──────────────────────╯  ╰────────────────────────
                         KHÓA NGẮT TUYỆT ĐỐI (I_D = 0A, mạch đo INA228 & ESP32 sạch hoàn toàn!)
```

#### 4. Bảng Giải thích Ký hiệu Công thức trong Mục F

| Nhóm | Ký hiệu | Đơn vị | Ý nghĩa vật lý / kỹ thuật |
| :--- | :---: | :---: | :--- |
| **Ngõ vào ESP32-S3 & LED** | $V_{OH}$ | V | Điện áp ngõ ra mức cao (*Output High Voltage*) của chân GPIO ESP32-S3 khi đang cấp tải ($\approx 3.20\text{ V}$). |
| | $V_F$, $I_F$ | V, mA | Điện áp thuận (*Forward Voltage*, $1.40\text{ V}$) và dòng điện thuận ($10.0\text{ mA}$) qua LED hồng ngoại nội của `VOM1271T`. |
| | $R_{LED}$ | $\Omega$ | Điện trở hạn dòng mắc nối tiếp giữa chân GPIO và chân Anode (pin 1) của `VOM1271T` ($180\,\Omega$). |
| | $V_{F,\text{LED}}$, $R_{\text{stat}}$, $I_{\text{stat}}$ | V, $\Omega$, mA | Áp thuận LED báo 3mm ($\approx 2.0\text{ V}$), điện trở hạn dòng ($1.0\text{ k}\Omega$) và dòng nhánh LED báo mắc song song ($1.2\text{ mA}$). |
| | $I_{\text{pin}}$, $I_{\text{total,TCT}}$ | mA | Tổng dòng 1 chân GPIO phải cấp ($11.2\text{ mA}$) và tổng dòng tiêu thụ rail `3V3` khi cả 9 khóa ON đồng thời ($100.8\text{ mA}$). |
| **Đầu ra `VOM1271T` & Đóng/ngắt** | $V_{OC}$ | V | Điện áp hở mạch (*Open-Circuit Voltage*) do đầu ra quang điện `VOM1271T` tạo ra để kích $V_{GS}$ ($8.5\text{ V}$ typ / $6.5\text{ V}$ min). |
| | $I_{SC}$ *(typ / min)* | $\mu\text{A}$ | Dòng ngắn mạch (*Short-Circuit Current*) do đầu ra quang điện `VOM1271T` cấp để nạp Gate ($15\,\mu\text{A}$ typ / $8\,\mu\text{A}$ min; **khác với** $I_{sc}$ của tấm pin PV tính bằng A). |
| | $V_{ISO}$ | $\text{V}_{\text{RMS}}$ | Điện áp cách ly quang điện chịu đựng giữa phía điều khiển ESP32 và phía nút nổi PV ($3750\text{ V}_{\text{RMS}}$). |
| | $Q_g$, $Q_{g,\text{pair}}$ | nC | Tổng điện tích cổng (*Total Gate Charge*) cần nạp lên mức bão hòa của 1 MOSFET ($44.5\text{ nC}$) và cặp 2 MOSFET song song Gate ($89.0\text{ nC}$). |
| | $Q_{gs2}$, $Q_{gd}$, $Q_{sw,\text{pair}}$ | nC | Điện tích chuyển tiếp Gate–Source ($Q_{gs2}$), điện tích Miller Gate–Drain ($Q_{gd}$) và tổng điện tích vùng tuyến tính của cặp khóa ($\approx 35\text{ nC}$). |
| | $t_{on,\text{typ}}$, $t_{on,\text{worst}}$ | ms | Thời gian nạp đầy cực Gate lên $V_{OC}$ tại dòng điển hình ($15\,\mu\text{A}$) và dòng xấu nhất ($8\,\mu\text{A}$). |
| | $t_{sw,\text{typ}}$ | ms | Thời gian chuyển tiếp thực tế trong vùng tuyến tính (lúc cả $V_{DS}$ và $I_D$ cùng khác 0, sinh nhiệt chuyển mạch). |
| | $t_{off}$, $C_L$ | $\mu\text{s}$ / ms, pF | Thời gian xả ngắt cực Gate qua mạch JFET nội của `VOM1271T` và tụ tải chuẩn $200\text{ pF}$ dùng đo kiểm trong datasheet. |
| **Tổn hao & Chu kỳ quét** | $V_{sw}$, $I_{sw}$ | V, A | Điện áp chặn trên khóa ngay trước lúc đóng ($25.65\text{ V}$ max) và dòng tải chạy qua khóa ngay sau lúc đóng ($5.4\text{ A}$ max). |
| | $E_{on,\text{active}}$, $E_{sw}$ | mJ / J | Năng lượng tổn hao nhiệt sinh ra trong một lần đóng/chuyển mạch của MOSFET. |
| | $P_{pk}$ | W | Công suất tổn hao đỉnh tức thời trong khoảnh khắc chuyển tiếp tuyến tính ($P_{pk} \approx \frac{1}{2} V_{sw} I_{sw}$). |
| | $Z_{\theta JC}(t)$ | °C/W | Tổng trở nhiệt quá độ mối nối–vỏ (*Transient Thermal Impedance*) ứng với độ rộng xung $t$ (nhỏ hơn nhiều $R_{\theta JC}$ tĩnh). |
| | $\Delta T_{\text{pulse}}$ | °C | Độ tăng nhiệt độ mối nối tức thời do một xung chuyển mạch đơn gây ra. |
| | $P_{tot}$, $E_{AS}$, SOA | W, mJ, — | Công suất tiêu tán cực đại ($95\text{ W}$), năng lượng tuyết lở xung đơn (*Single-Pulse Avalanche Energy*, $300\text{ mJ}$) và vùng làm việc an toàn (*Safe Operating Area*). |
| | $T_{\text{scan}}$, $f_{sw}$, $P_{sw,\text{avg}}$ | s, Hz, W | Chu kỳ quét cấu hình ($600\text{--}900\text{ s}$), tần số chuyển mạch hiệu dụng ($\le 0.0033\text{ Hz}$) và công suất chuyển mạch trung bình ($\le 1.4\text{ mW}$). |
| **Tụ ký sinh & Chống Miller** | $C_{iss}$, $C_{iss,\text{pair}}$ | pF | Điện dung ngõ vào của MOSFET ($C_{iss} = C_{gs} + C_{gd} = 1700\text{ pF}$/FET; $3400\text{ pF}$ cho cặp 2 Gate song song). |
| | $C_{rss} \equiv C_{gd}$ | pF | Điện dung truyền ngược (*Reverse Transfer Capacitance*), chính là **tụ Miller** giữa Drain và Gate ($105\text{ pF}$). |
| | $C_{gs}$, $C_{gs,\text{ext}}$ | pF / nF | Điện dung nội Gate–Source và tụ gốm lắp thêm song song G–S để chia áp triệt xung Miller (chọn $4.7\text{ nF}$). |
| | $V_{GS(th),\min}$ | V | Điện áp ngưỡng mở tối thiểu của MOSFET ($1.0\text{ V}$ ở $25^\circ\text{C}$, giảm còn $\sim 0.8\text{ V}$ ở $90^\circ\text{C}$). |
| | $dV_{DS}/dt$, $\Delta V_{DS}$ | $\text{V}/\mu\text{s}$, V | Tốc độ biến thiên và biên độ bước nhảy điện áp trên 2 cực Drain–Source khi khóa đang OFF. |
| | $i_{\text{Miller}}$, $V_{GS,\text{Miller}}$ | mA, V | Dòng xung bơm ngược qua $C_{gd}$ vào Gate và điện áp nhiễu cảm ứng lên cực Gate khi gặp bước nhảy $dV_{DS}/dt$. |
| | $R_{g1}$, $R_{g2}$ | $\Omega$ | Hai điện trở Gate nối tiếp riêng biệt sát chân Gate `Q1, Q2` ($100\,\Omega$) giúp dập dao động cao tần giữa 2 Gate song song. |
| | $R_{gs}$ | $\Omega$ | Điện trở kéo xuống giữa Gate và Source (cấm dùng trị số nhỏ với opto dòng $\mu\text{A}$; chỉ bố trí tùy chọn $10\text{ M}\Omega$). |
| | $L_{\text{loop}}$, $L \cdot di/dt$ | nH, V | Điện cảm ký sinh vòng dây kích Gate–Source trên PCB và xung áp nhiễu cảm ứng khi dòng biến thiên nhanh. |
| | $f_{\text{ring}}$, $R_{\text{crit}}$, $\zeta$ | MHz, $\Omega$, — | Tần số cộng hưởng ký sinh $LC$ vòng Gate ($\approx 17.3\text{ MHz}$), điện trở tắt dần tới hạn ($10.9\,\Omega$) và hệ số tắt dần ($\zeta \approx 9.2 > 1$: quá tắt dần, không dao động). |

---

### G. Tổng hợp Tài liệu & Nghiên cứu Học thuật Liên quan (Đã xác thực)

Toàn bộ các công trình trích dẫn dưới đây đều là tài liệu bình duyệt quốc tế có thật (đã kiểm chứng tên tác giả, tạp chí và mã DOI):

1. **Velasco-Quesada, G., Guinjoan-Gispert, F., Piqué-López, R., Román-Lumbreras, M., & Conesa-Roca, A. (2009).** *"Electrical PV Array Reconfiguration Strategy for Energy Extraction Improvement in Grid-Connected PV Systems."* **IEEE Transactions on Industrial Electronics**, 56(11), 4319–4331. DOI: `10.1109/TIE.2009.2024664` — Công trình nền tảng về chiến lược tái cấu hình điện tử cho dàn pin mặt trời sử dụng ma trận khóa bán dẫn.
2. **Wang, Y.-J., & Hsu, P.-C. (2011).** *"An investigation on partial shading of PV modules with different connection configurations of PV cells."* **Energy** (Elsevier), 36(5), 3069–3078. DOI: `10.1016/j.energy.2011.02.052` — Phân tích mô hình hóa kinh điển so sánh 4 cấu hình **SP, TCT, BL, HC** dưới các kịch bản che bóng cục bộ.
3. **Shams El-Dein, M. Z., Kazerani, M., & Salama, M. M. A. (2013).** *"Optimal Photovoltaic Array Reconfiguration to Reduce Partial Shading Losses."* **IEEE Transactions on Sustainable Energy**, 4(1), 145–153. DOI: `10.1109/TSTE.2012.2208128` — Mô hình tối ưu hóa toán học phân bổ bức xạ đồng đều theo hàng cho cấu trúc TCT.
4. **La Manna, D., Li Vigni, V., Riva Sanseverino, E., Di Dio, V., & Romano, P. (2014).** *"Reconfigurable electrical interconnection strategies for photovoltaic arrays: A review."* **Renewable and Sustainable Energy Reviews** (Elsevier), 33, 412–426. DOI: `10.1016/j.rser.2014.01.070` — Bài tổng quan hệ thống về các kiến trúc ma trận chuyển mạch và thuật toán điều khiển tái cấu hình PV.
5. **Pendem, S. R., & Mikkili, S. (2018).** *"Modeling, simulation and performance analysis of solar PV array configurations (Series, Series-Parallel and Honey-Comb) to extract maximum power under Partial Shading Conditions."* **Energy Reports** (Elsevier), 4, 274–287. DOI: `10.1016/j.egyr.2018.03.003` — So sánh chi tiết đặc tính P-V, I-V, tổn hao mismatch và số đỉnh cục bộ giữa các cấu hình SP, BL, HC, TCT.
6. **Belhachat, F., & Larbes, C. (2021).** *"PV array reconfiguration techniques for maximum power optimization under partial shading conditions: A review."* **Solar Energy** (Elsevier), 230, 558–582. DOI: `10.1016/j.solener.2021.09.089` — Tổng quan cập nhật về phân loại kỹ thuật tái cấu hình tĩnh và động (DEAR), kiến trúc khóa MOSFET/relay và đánh giá ưu nhược điểm triển khai thực tế.
7. **Tài liệu kỹ thuật chính hãng (Datasheets & Application Notes):**
   - Texas Instruments, *INA228 85-V, 20-Bit, Ultra-Precise I2C Output Current/Voltage/Power/Energy/Charge Monitor* (SBOSA00).
   - Texas Instruments Application Reports: `SLVA948` (*Achieve Bidirectional Control and Protection Through Back-to-Back Connected eFuse Devices*), `SLUAA58` (*Implementing High-Side Switches Using Half-Bridge Gate Drivers for 48-V Battery Systems*), `SLVAE57` (*Basics of Ideal Diodes*).
   - Infineon Technologies Application Note: *Ensuring the safe operation of MOSFETs in bidirectional protection power switch (BDPS) applications* (và tài liệu dòng EiceDRIVER `2ED4820-EM` / `2ED2410-EM`).
   - Vishay Semiconductors, *VOM1271 Photovoltaic MOSFET Driver with Integrated Fast Turn-Off* (Document Number `83469`, Rev. 1.9) & Application Note `EV06` (*Photovoltaic MOSFET Driver Design Considerations*).
   - STMicroelectronics, *STP55NF06L N-Channel 60V, 0.014Ω typ., 55A STripFET II Power MOSFET*.
   - Vishay / onsemi, *1N5820 / 1N5821 / 1N5822 3.0A Schottky Barrier Rectifiers* (40V, DO-201AD).
   - Espressif Systems, *ESP32-S3-DevKitC-1 User Guide & ESP32-S3 Series Datasheet* (lưu ý bản N16R8 dùng Octal PSRAM chiếm GPIO35–37).

---

### H. Kế hoạch Tính toán Giảm thiểu Kích thước PCB bằng Linh kiện Dán (SMD) cho Phase 2–6

Để tối ưu chi phí gia công PCB trên **JLCPCB / PCBWay** (đặc biệt hướng gần hoặc lọt khung khuyến mãi $\le 100\times 100\text{ mm}$) đồng thời giảm điện cảm ký sinh $L_{\text{loop}}$ cho vòng kích Gate chống nhiễu Miller, ta thiết lập **bài toán ngân sách diện tích thực tế (*Area Budget*)** cho 3 cấp độ đóng gói linh kiện:

#### 1. Bảng So sánh Ngân sách Diện tích PCB (mm²) giữa 3 Cấp độ (Tier 0 / Tier 1 / Tier 2)

*(Hệ số không gian đi dây công suất 10.8A & khe hở an toàn 2 lớp: $\times 1.35\text{--}1.45$ so với tổng diện tích footprint thô)*

| Hạng mục linh kiện | **Tier 0: Full THT** *(Mốc cũ)* | **Tier 1: Hybrid SMD thụ động** *(Dễ hàn tay nhất)* | **Tier 2: SMD Công suất tối đa** *(Ép $\le 100\times 100\text{ mm}$)* |
| :--- | :---: | :---: | :---: |
| **34 chân Domino** (32 vào + 2 ra) | 5.08 mm KF301: $1\,814\text{ mm}^2$ | 5.08 mm chia 2 cạnh (16 trái + 16 phải): $1\,814\text{ mm}^2$ | 3.81 mm cho 32 dây vào (61 mm/cạnh) + 5.08 mm ra: $1\,166\text{ mm}^2$ |
| **18 MOSFET khóa** | TO-220 đứng + khe tản nhiệt: $2\,160\text{ mm}^2$ | `STP55NF06L` TO-220 đứng gọn: $1\,584\text{ mm}^2$ | **DPAK / TO-252 SMD** (`STD55NF06LT4` + đồng 2oz): $1\,607\text{ mm}^2$ |
| **16 Diode Bypass** | `1N5822` nằm ngang (17×6.5 mm): $1\,768\text{ mm}^2$ | **`1N5822` dựng đứng** (pitch 5.08 mm): **$900\text{ mm}^2$** | **SMD `SS34`/`SK34`** (SMB/SMC) hoặc `1N5822` đứng: **$468\text{ mm}^2$** |
| **9 Opto `VOM1271T`** | SOP-4: $432\text{ mm}^2$ | SOP-4 (bố trí tối ưu): $347\text{ mm}^2$ | SOP-4 (bố trí tối ưu): $347\text{ mm}^2$ |
| **66 Linh kiện thụ động & 9 LED** | Cắm lỗ 1/4W, tụ gốm THT, LED 3mm: $2\,904\text{ mm}^2$ | **SMD `0805`/`1206`** ($660\text{ mm}^2$, nhét 50% dưới gầm ESP32 / mặt `B.Cu`): **$330\text{ mm}^2$** | **SMD `0805`** (nhét 60% mặt `B.Cu` / gầm ESP32): **$203\text{ mm}^2$** |
| **Module `ESP32-S3` + `INA228` + Cầu chì + TVS** | $2\,898\text{ mm}^2$ (TVS DO-201AD) | $2\,898\text{ mm}^2$ *(cắm ESP32 lên header cao 8.5 mm để dùng gầm dưới)* | $2\,810\text{ mm}^2$ *(TVS đổi sang SMD `SMBJ40A`)* |
| **Tổng diện tích footprint thô** | $11\,974\text{ mm}^2$ | **$7\,870\text{ mm}^2$** | **$6\,598\text{ mm}^2$** |
| **Kích thước PCB ước tính thực tế** | **~165 × 110 mm** ($18\,150\text{ mm}^2$) | **~125 × 95 mm** ($11\,875\text{ mm}^2$) — **Giảm ~37%!** | **~100 × 95 mm** ($\le 100\times 100\text{ mm}$) — **Giảm ~49%!** |
| **Độ khó hàn tay tại nhà** | Dễ | **Rất dễ** (`0805`/`1206` hàn bằng mỏ hàn thường dễ) | Trung bình–Khó (DPAK pad nhiệt lớn cần mỏ hàn ≥60W hoặc PCBA) |

#### 2. Lộ trình Triển khai Thu gọn Kích thước PCB Xuyên suốt Phase 2 → Phase 6
- **Phase 2 (Kiến trúc & BOM):**
  - Chuyển toàn bộ **66 linh kiện tín hiệu/thụ động/LED** (`18× R_g 100Ω`, `9× C_gs 4.7nF`, `9× R_gs 10MΩ DNP`, `9× R_LED 180Ω`, `9× R_stat 1kΩ`, `9× LED`, `2× R_pullup 4.7kΩ`, `1× C_decouple 100nF`) sang chuẩn **SMD `0805`** (hoặc `1206` nếu muốn dễ gắp nhíp hơn) — vừa giảm ~80% diện tích thụ động, vừa đặt sát chân MOSFET giảm mạnh $L_{\text{loop}}$.
  - Chốt **16× `1N5822`** dùng footprint **Vertical THT (`D_DO-201AD_P5.08mm_Vertical`)** (cắt giảm 50% diện tích so với nằm ngang mà không cần đổi mã linh kiện); đồng thời cung cấp phương án thay thế SMD (`STD55NF06LT4` DPAK + `SS34` SMB + `SMBJ40A` + Domino `3.81 mm`) nếu người dùng muốn chốt hẳn **Tier 2 ($\le 100\times 100\text{ mm}$)**.
- **Phase 4 (Design Rules & Nhiệt):**
  - Bổ sung quy tắc cho linh kiện SMD: kích thước pad/clearance tối thiểu cho `0805`, `SOP-4` và (nếu chọn Tier 2) thiết kế **mảng Thermal Via (`0.3/0.6 mm`)** dưới pad Drain của `DPAK` để dẫn nhiệt xuyên sang đồng mặt `B.Cu` (đạt $R_{\theta JA} \approx 40\text{--}50^\circ\text{C/W}$, mát hơn cả TO-220 trần $62.5^\circ\text{C/W}$!).
  - Kiểm tra kỹ khoảng cách cách điện (*clearance*) trên bo nhỏ cho điện áp $34.2\text{ V}$ và đường công suất $10.8\text{ A}$ trên cả đồng 2oz lẫn phương án dự phòng 1oz.
- **Phase 5 (Schematic):**
  - Gán chuẩn footprint SMD `0805` và `1N5822` dựng đứng ngay trong Hierarchical Sheet của cụm khóa để đồng bộ tự động cả 9 kênh sang PCB.
- **Phase 6 (Layout & Floorplanning 2 mặt):**
  - **Chiến lược "Tận dụng gầm `ESP32-S3`":** Cắm `ESP32-S3 N16R8` qua 2 thanh **Female Header cao 8.5 mm** $\Rightarrow$ giải phóng vùng $69 \times 24\text{ mm}$ ngay bên dưới thân board để xếp gọn nhóm trở `R_LED`, trở `R_stat` và đường bus điều khiển 9 kênh (lưu ý giữ trống vùng ăng-ten PCB ở đầu board ESP32-S3, không đi đồng công suất ngay dưới ăng-ten!).
  - **Chiến lược 2 cạnh Domino đối xứng:** Chia 32 chân Domino vào thành **2 dãy 16 chân đặt 2 bên trái–phải** (Cột 1–2 bên trái, Cột 3–4 bên phải), đặt 16 diode `1N5822` dựng đứng sát mép trong Domino, đặt 9 cụm khóa `STP55NF06L` + `VOM1271T` thành ma trận 3×3 ngay vùng trung tâm, và đặt khối `ESP32-S3 + INA228 + Cầu chì + TVS` dọc cạnh dưới/trên để thu gọn tối đa chiều dài dây công suất!
  - **Hỗ trợ lắp 2 mặt có chọn lọc:** Đặt `R_g1, R_g2, C_gs` (`0805`) ở mặt `F.Cu` sát chân Gate (hoặc ngay dưới chân MOSFET ở mặt `B.Cu`) giúp triệt tiêu gần như tuyệt đối diện tích vòng lặp Gate–Source.

---

## 1.3. Quyết định Thiết kế & Lý do Chọn (Phase 1)

| Quyết định | Phương án đã chọn | Lý do chọn thay vì phương án khác |
| :--- | :--- | :--- |
| **Số lượng khóa chuyển mạch** | **9 khóa nối ngang** (18 MOSFET back-to-back) | Đủ tạo chính xác 4 cấu hình SP (0), HC (3/5), BL (4), TCT (9) trên ma trận 4S4P; tránh lãng phí 20–37+ khóa nếu cắt cả từng tấm hay nối tiếp. |
| **MOSFET công suất chuẩn hóa** | **`STP55NF06L`** (60V, 55A, Logic-Level, $20\,\text{m}\Omega$ max @5V, TO-220) | Cân bằng hoàn hảo giữa $V_{DSS} \ge 60\text{ V}$, $V_{GS(th)} = 1.0\text{--}1.7\text{ V}$ tương thích `VOM1271T` $V_{OC,\min}=6.5\text{ V}$, $R_{DS(on)}$ đủ thấp để **không bị thermal runaway** ở $5.4\text{ A}$ ngay cả khi không tản nhiệt (vượt trội `FQP30N06L` và `IRL540N`), và $Q_g$ nhỏ hơn 3–4 lần so với `IRLB4030`/`STP75NF75`. |
| **Chế độ ADC của INA228 (Shunt R015)** | **`ADCRANGE = 0`** ($\pm 163.84\text{ mV} \Rightarrow \pm 10.9227\text{ A}$), **`SHUNT_CAL = 4096 (0x1000)`**, $k_{\text{range}} = 1$ | Bắt buộc dùng `ADCRANGE = 0` vì `ADCRANGE = 1` bão hòa ngay tại $2.73\text{ A}$; đạt độ phân giải cực mịn ($20.8333\,\mu\text{A/LSB}$, $66.67\,\mu\text{W/LSB}$), tận dụng $60\text{--}84\%$ dải ADC ở dòng thực đo ($6.52\text{--}9.12\text{ A}$) và không có sai số làm tròn thanh ghi. |
| **Bảo vệ quá áp TVS** | **`1.5KE43A`** (DO-201AD THT, $V_{RWM}=36.8\text{ V}$, $V_C=59.3\text{ V}$) | Vượt trên $V_{oc,4S}=34.2\text{ V}$ nên không rò dòng (tránh lỗi của `1.5KE39A` có $V_{RWM}=33.3\text{ V}$), đồng thời ghim áp $< 60\text{ V}$ bảo vệ đồng thời cả MOSFET 60V và INA228 85V. |
| **Chống nhiễu Miller cho Gate** | **$R_{g1} = R_{g2} = 100\,\Omega$ + $C_{gs,\text{ext}} = 4.7\text{ nF}$** + tùy chọn $R_{gs} = 10\text{ M}\Omega$ (KHÔNG dùng $R_{gs}$ thấp) | Hạ biên độ xung Miller từ $1.06\text{--}2.11\text{ V}$ xuống $0.44\text{ V} \ll V_{GS(th),\min}=1.0\text{ V}$ mà không hút dòng DC $\mu\text{A}$ của `VOM1271T`. |
| **Diode Bypass dàn pin** | **`1N5822`** (40V, 3A, DO-201AD dựng đứng, cho phép DNP) | Dư $4.68\times$ áp so với 1 tấm ($8.55\text{ V}$), chịu tốt $2.28\text{--}2.70\text{ A}$ ($T_j \approx 73\text{--}81^\circ\text{C} \ll 125^\circ\text{C}$), giá rẻ gấp đôi `SB560`, gắn dựng đứng giảm 50% diện tích PCB. |
| **Tối ưu kích thước PCB bằng SMD** | **Chuyển toàn bộ 66 linh kiện thụ động & LED sang SMD `0805`/`1206`** + tận dụng gầm dưới `ESP32-S3` + dựng đứng `1N5822` (Tier 1: ~125×95 mm; hoặc Tier 2 Full-SMD DPAK + Domino 3.81 mm: $\le 100\times 100\text{ mm}$) | Cắt giảm **37–49% diện tích PCB** so với Full-THT (~165×110 mm), giảm mạnh chi phí đặt mạch JLCPCB đồng thời rút ngắn tối đa vòng Gate–Source chống nhiễu Miller. |

---

## 1.4. Thông số Sơ bộ & Tệp đã Cập nhật (Phase 1)
- **Linh kiện chủ chốt đã định hình làm đầu vào cho Phase 2:**
  - `18× STP55NF06L` (TO-220AB — hoặc dự phòng `IRLZ44N` 55V; tùy chọn Tier 2 SMD: `STD55NF06LT4` DPAK) — MOSFET khóa công suất hai chiều.
  - `9× VOM1271T` (SOP-4, pitch 2.54 mm) — Opto quang điện cách ly kích Gate.
  - `18× R_g = 100 Ω`, `9× C_gs = 4.7 nF / 50V`, `9× R_gs = 10 MΩ` (DNP), `9× R_LED = 180 Ω`, `9× R_stat = 1 kΩ`, `9× LED báo`, `2× R_pullup = 4.7 kΩ`, `1× C_decouple = 100 nF` — **chuyển sang SMD `0805`/`1206`** để thu gọn kích thước PCB và giảm $L_{\text{loop}}$.
  - `16× 1N5822` (DO-201AD, 40V 3A — gắn dựng đứng pitch 5.08 mm; cho phép DNP; phương án SMD Tier 2: `SS34`/`SK34`) — Diode bypass Schottky.
  - `1× Cầu chì tổng 12A–15A` + đế giữ cầu chì THT; `1× 1.5KE43A` (DO-201AD; phương án SMD Tier 2: `SMBJ40A`) — TVS bảo vệ đầu ra.
  - `1× ESP32-S3 DevKit N16R8` (cắm 2×22 Female Header 2.54 mm cao 8.5 mm); `1× Module INA228 R015` (shunt $0.015\,\Omega$, 2512 2W, 10A).
  - `17× Domino 2P` (hoặc tổ hợp 4P/8P) bước `5.08 mm` (Tier 1) hoặc `3.81 mm` cho 32 chân vào + `5.08 mm` cho 2 chân ra (Tier 2) = 34 chân.
- **Tệp đã tạo/cập nhật:**
  - `docs/pcb/4x4-project-log.md` (Khởi tạo và ghi đầy đủ Phase 1; trước đây ở `kicad/project_log.md` của repo `CO4041-pcb`). Project KiCad chính: `docs/archives/PV_Reconfig_4x4/`.

---

## 1.5. Nhật ký Vấn đề Gặp phải & Cách Giải quyết (Issues & Solutions Log — Phase 1)

### `ISS-1.1` — Xung đột điện áp, suy hao ghim áp & nhiễu băm xung khi nối dàn 4S ($34.2\text{ V}$) vào bộ sạc PWM Suoer 30A (hệ 12V)
- **(a) Mô tả vấn đề:** (1) Chuỗi 4S có $V_{oc,4S,\max} = 34.20\text{ V}$ (vượt mức khuyến cáo $23\text{--}25\text{ V}$ ở chế độ 12V của nhiều bản PWM) và bị ghim áp xuống $\sim 13.5\text{ V}$ khi sạc Bulk (mất $41.5\%$ theo lý thuyết 24V, hoặc $\sim 12\text{--}15\%$ theo tấm pin thực đo $V_{mp,4S} = 18.72\text{ V}$). (2) Ở giai đoạn Absorption/Float, sạc Suoer băm xung `Q_PWM` ($0\% < D < 100\%$) gây dao động công suất từ $P_{\max} \leftrightarrow 0\text{ W}$ và làm mất khả năng phân biệt 4 cấu hình khi ắc quy gần đầy.
- **(b) Nguyên nhân gốc rễ:** Sạc PWM không có tầng hạ áp Buck DC-DC như MPPT mà đóng cắt trực tiếp dàn PV vào ắc quy 12V qua MOSFET `Q_PWM`; khi ắc quy gần đầy, MCU chủ động bóp Duty Cycle $D$ để giữ áp ắc quy cố định ($13.8\text{--}14.4\text{ V}$).
- **(c) Giải pháp đã chọn & lý do:** Giữ nguyên đầu ra 4S4P theo đề bài; cấu hình `INA228` lấy trung bình phần cứng `AVG = 64/128` (~135–270 ms) để lọc gợn sóng PWM; khuyến nghị khi thí nghiệm đánh giá SP/BL/HC/TCT luôn giữ ắc quy ở giai đoạn Bulk ($V_{\text{bat}} < 13.5\text{ V}$) hoặc bật tải DC trên cọc `LOAD` để ép $D = 100\%$; luôn đấu ắc quy trước rồi mới đấu PV.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 & 6 trang bị đầy đủ TVS `1.5KE43A` (chống gai cảm ứng khi `Q_PWM` cắt dòng đột ngột) và mạch chống Miller $C_{gs}=4.7\text{ nF}$ + $R_g=100\,\Omega$; bo mạch sẵn sàng tương thích thẳng nếu nâng cấp lên sạc MPPT hoặc hệ ắc quy 24V.

### `ISS-1.2` — Kiến trúc Dương chung (*Common-Positive*) & điện thế nhảy $-20.7\text{ V}$ trên `PV-` của bộ sạc PWM Suoer
- **(a) Mô tả vấn đề:** Module INA228 cần nối chân `GND` về `PV-` để đo điện áp `VBUS` và truyền I2C trực tiếp về ESP32-S3, khiến `GND_ESP32` mang điện thế `PV-` — vốn không trùng `BAT-` và nhảy xuống tới **$-20.7\text{ V}$** so với `BAT-` mỗi khi `Q_PWM` ngắt (OFF).
- **(b) Nguyên nhân gốc rễ:** Sạc PWM Suoer nối chung `PV+ ≡ BAT+ ≡ LOAD+` ($+13.5\text{ V}$ so với `BAT-`) và đặt MOSFET băm xung `Q_PWM` ở cực âm. Khi `Q_PWM` OFF, áp hở mạch $34.2\text{ V}$ kéo $V(\text{PV-}) = 13.5 - 34.2 = -20.7\text{ V}$. Nếu `GND_ESP32` chạm `BAT-` (lấy nguồn từ ắc quy 12V hoặc PC bàn nối đất chung hệ ắc quy), dòng ngắn mạch sẽ đi tắt qua dây Mass bỏ qua `Q_PWM`, làm hỏng bộ sạc/ắc quy và cháy cổng USB/ESP32.
- **(c) Giải pháp đã chọn & lý do:** Giữ I2C trực tiếp (tối giản linh kiện THT), tách vùng Mass logic nối đơn điểm (*Star Ground*) tại `PV-`, bắt buộc vận hành ESP32-S3 bằng nguồn USB cách ly (sạc điện thoại 2 chấu / pin dự phòng / laptop rút sạc) và in cảnh báo trực tiếp lên Silkscreen PCB.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 4 & 6 định nghĩa tách bạch Net `PV_NEG` nối đơn điểm (Net-Tie / Star Ground) với `GND_LOGIC`, tuyệt đối không cho dòng công suất $10.8\text{ A}$ chạy ngang qua vùng Mass của ESP32 và INA228.

### `ISS-1.3` — Mất ổn định nhiệt (*Thermal Runaway*) ở MOSFET $R_{DS(on)}$ trung bình & nguy cơ chập Drain khi gắn chung tản nhiệt TO-220
- **(a) Mô tả vấn đề:** Khi kiểm tra mô hình nhiệt tự nhất quán ở $I_{sw} = 5.4\text{ A}$ (khóa giữa chịu che bóng bàn cờ, $T_a = 40^\circ\text{C}$, không tản nhiệt), hai MOSFET Logic-Level phổ thông là `FQP30N06L` ($45\,\text{m}\Omega$) và `IRL540N` ($53\,\text{m}\Omega$) đều vượt quá $200^\circ\text{C}$ (cháy linh kiện).
- **(b) Nguyên nhân gốc rễ:** Hệ số nhiệt dương của $R_{DS(on)}$ ($\alpha \approx 0.0055\text{--}0.006^\circ\text{C}^{-1}$) tạo vòng hồi tiếp dương $T_j \uparrow \Rightarrow R_{DS(on)} \uparrow \Rightarrow P = I^2 R \uparrow \Rightarrow T_j \uparrow$. Khi $\alpha I^2 R_{25} R_{\theta JA}$ tiến gần hoặc vượt $1$, nhiệt độ không thể hội tụ. Ngoài ra, lưng kim loại vỏ TO-220 nối với chân Drain, nên 2 MOSFET trong cặp back-to-back có 2 lưng ở điện thế khác nhau.
- **(c) Giải pháp đã chọn & lý do:** Chọn **`STP55NF06L`** ($R_{DS(on),\max} = 20\,\text{m}\Omega$ @ $5\text{ V}$), giữ $T_j = 89.4^\circ\text{C}$ ở $5.4\text{ A}$ ngay cả khi không dùng tản nhiệt; đồng thời chừa khoảng trống bố trí tản nhiệt nhôm mini **riêng lẻ cho từng MOSFET** (hoặc có miếng lót cách điện mica/silpad nếu dùng chung).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 chốt `STP55NF06L` vào BOM; Phase 6 bố trí footprint TO-220 dựng đứng có khoảng hở cơ khí tối thiểu 5–6 mm quanh thân để gắn được tản nhiệt kẹp đơn mà không chạm nhau.

### `ISS-1.4` — Nguy cơ thiếu áp kích Gate & đóng chậm khi dùng `VOM1271T` trực tiếp từ GPIO 3.3V ($I_F = 10\text{ mA}$)
- **(a) Mô tả vấn đề:** Tại $I_F = 10\text{ mA}$, `VOM1271T` có điện áp hở mạch tối thiểu $V_{OC,\min} = 6.5\text{ V}$ ($8.5\text{ V}$ typ) và dòng ngắn mạch nhỏ $I_{SC} = 15\,\mu\text{A}$ typ ($8\,\mu\text{A}$ min).
- **(b) Nguyên nhân gốc rễ:** Nếu dùng MOSFET tiêu chuẩn ($V_{GS(th)}$ tới $4.0\text{ V}$ như `IRF540N`/`STP75NF75`), điện áp $6.5\text{ V}$ không đủ mở bão hòa sâu khiến $R_{DS(on)}$ tăng vọt. Nếu dùng MOSFET dòng lớn $Q_g > 130\text{ nC}$ (như `IRLB4030`), thời gian đóng $t_{on}$ lên tới $22\text{--}42\text{ ms}$ gây ứng suất nhiệt chuyển mạch lớn.
- **(c) Giải pháp đã chọn & lý do:** Chọn `STP55NF06L` vừa là Logic-Level ($V_{GS(th)} = 1.0\text{--}1.7\text{ V}$, đảm bảo $R_{DS(on)} \le 20\,\text{m}\Omega$ ngay tại $5\text{ V} < 6.5\text{ V}$), vừa có $Q_g$ thấp ($27\text{ nC}$ @4.5V / $44.5\text{ nC}$ @10V) giúp thời gian chuyển tiếp tích cực chỉ $\approx 2.33\text{ ms}$; kết hợp chu kỳ quét thực tế **10–15 phút/lần** ($f_{sw} \le 0.0033\text{ Hz}$ $\Rightarrow P_{sw,\text{avg}} \le 1.4\text{ mW}$), tổn hao chuyển mạch gần như bằng 0 và nằm gọn trong vùng SOA.
- **(d) Tác động/lưu ý tới các Phase sau:** Firmware ESP32-S3 nên đặt độ trễ ổn định (*settling delay*) **`50–100 ms`** sau mỗi bước chuyển cấu hình rồi kích hoạt chế độ lấy trung bình phần cứng trên INA228 (`AVG = 64` hoặc `128`, ~135–270 ms) để lọc gợn sóng PWM của bộ sạc Suoer trước khi so sánh công suất 4 cấu hình.

### `ISS-1.5` — Nguy cơ kích mở giả do ghép tụ Miller ($dV/dt$) & lỗi thiết kế điện trở kéo xuống $R_{gs}$
- **(a) Mô tả vấn đề:** Với `STP55NF06L` ($V_{GS(th),\min} = 1.0\text{ V}$, $C_{rss}/C_{iss} = 0.0618$), một bước nhảy $dV/dt$ nhanh $34.2\text{ V}$ có thể cảm ứng xung $1.06\text{--}2.11\text{ V}$ trên Gate khi khóa đang OFF. Mặt khác, nếu đặt $R_{gs} = 10\text{ k}\Omega$ theo thói quen thiết kế mạch MOSFET thông thường sẽ triệt tiêu hoàn toàn áp kích của `VOM1271T`.
- **(b) Nguyên nhân gốc rễ:** Dòng đầu ra của opto quang điện chỉ tính bằng $\mu\text{A}$ ($15\,\mu\text{A} \times 10\text{ k}\Omega = 0.15\text{ V}$), trong khi trở kháng xả động của mạch JFET nội trong `VOM1271T` cao hơn nhiều so với driver chủ động dòng Ampe.
- **(c) Giải pháp đã chọn & lý do:** Bỏ hoàn toàn $R_{gs}$ giá trị thấp (chỉ giữ tùy chọn $10\text{ M}\Omega$); lắp điện trở Gate riêng $R_{g1}=R_{g2}=100\,\Omega$ chống dao động ký sinh và lắp **tụ chống Miller $C_{gs,\text{ext}} = 4.7\text{ nF}$** song song G–S để ép tỷ lệ chia áp tụ xuống $0.013$ (xung cảm ứng tối đa chỉ $0.44\text{ V} < 1.0\text{ V}$) mà không hút dòng DC.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 đưa $18\times 100\,\Omega$ và $9\times 4.7\text{ nF}$ vào BOM; Phase 4 & 6 bắt buộc thực thi luật đi dây Gate (`F.Cu`) chồng khít trên Source return (`B.Cu`) với diện tích vòng lặp nhỏ nhất.

### `ISS-1.6` — Bẫy cấu hình `ADCRANGE` / `SHUNT_CAL` của `INA228` & bẫy chọn điện áp $V_{RWM}$ của diode TVS
- **(a) Mô tả vấn đề:** (1) Khi đổi sang module `INA228` shunt **R015 ($0.015\,\Omega$)**, nếu giữ thói quen cũ đặt `ADCRANGE = 1` (hoặc nhân hệ số `×4` vào `SHUNT_CAL` trong khi đang dùng `ADCRANGE = 0`) sẽ làm bão hòa ADC ở $2.73\text{ A}$ hoặc sai lệch giá trị dòng/công suất đúng 4 lần. (2) Nếu chọn diode TVS `1.5KE39A` theo điện áp đánh thủng danh định 39V sẽ bị rò dòng vì $V_{RWM} = 33.3\text{ V} < V_{oc,4S} = 34.2\text{ V}$.
- **(b) Nguyên nhân gốc rễ:** (1) Với `R015`, $40.96\text{ mV} / 0.015\,\Omega = 2.73\text{ A} \ll 9.12\text{ A}$, buộc phải dùng `ADCRANGE = 0` ($\pm 163.84\text{ mV} \Rightarrow \pm 10.9227\text{ A}$, lúc này hệ số $k_{\text{range}} = 1$, KHÔNG nhân 4). (2) Diode TVS bắt đầu có dòng rò tăng mạnh khi điện áp DC vượt $V_{RWM}$ chứ không chờ đến $V_{BR}$.
- **(c) Giải pháp đã chọn & lý do:** Khóa cứng cấu hình **`ADCRANGE = 0`**, **`SHUNT_CAL = 4096 (0x1000)`**, `CURRENT_LSB = 20.8333 µA/LSB`, `POWER_LSB = 66.6667 µW/LSB`; chọn TVS **`1.5KE43A`** ($V_{RWM} = 36.8\text{ V} > 34.2\text{ V}$, $V_C = 59.3\text{ V} < 60\text{ V}$).
- **(d) Tác động/lưu ý tới các Phase sau:** Đưa đúng mã `1.5KE43A` và footprint module `INA228 R015` vào BOM Phase 2; ghi rõ hằng số cấu hình `ADCRANGE = 0` vào Phase 3.

### `ISS-1.7` — Rủi ro sụt áp 3.3V khi mắc nối tiếp LED báo trạng thái với LED nội `VOM1271T`
- **(a) Mô tả vấn đề:** Người dùng yêu cầu thêm 9 LED báo trạng thái khóa kích trực tiếp từ GPIO 3.3V của ESP32-S3.
- **(b) Nguyên nhân gốc rễ:** $V_F(\text{VOM1271T}) \approx 1.4\text{ V}$ cộng với $V_F(\text{LED báo}) \approx 1.9\text{--}2.2\text{ V}$ cho tổng sụt áp $3.3\text{--}3.6\text{ V} \ge V_{OH}(3.2\text{ V})$, dẫn đến dòng qua VOM1271T bị sụt nghiêm trọng hoặc không dẫn nếu mắc nối tiếp.
- **(c) Giải pháp đã chọn & lý do:** Mắc **song song** 2 nhánh độc lập từ chân GPIO (nhánh 1: $R_{LED} = 180\,\Omega$ vào LED VOM1271T lấy $10.0\text{ mA}$; nhánh 2: $R_{\text{stat}} = 1\text{ k}\Omega$ vào LED báo lấy $1.2\text{ mA}$), tổng dòng chân chỉ $11.2\text{ mA}$ (an toàn cho GPIO ESP32-S3).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 bổ sung $9\times 1\text{ k}\Omega$ và $9\times \text{LED 3mm}$; Phase 5 vẽ mạch song song đúng cực tính trong Hierarchical Sheet cho mỗi kênh khóa.

### `ISS-1.8` — Chân Octal PSRAM bị chiếm dụng trên `ESP32-S3 DevKit N16R8` & Theo dõi giả định $I_{sc} = 2.7\text{ A}$
- **(a) Mô tả vấn đề:** (1) Phiên bản `N16R8` (8MB Octal PSRAM) khóa cứng các chân `GPIO35, GPIO36, GPIO37` cho giao tiếp bộ nhớ nội, dễ gây crash/boot-loop nếu vô tình gán làm chân điều khiển khóa hoặc I2C. (2) Giá trị $I_{sc} = 2.7\text{ A}$/tấm ban đầu là giả định bảo thủ (thực đo bảng tải đạt $I_{sc,\max} = 2.28\text{ A}$), trong khi $V_{oc,\max,1} = 8.55\text{ V}$ ($V_{oc,4S,\max} = 34.20\text{ V}$) đã được xác nhận đo thực tế khi tấm pin mát và nắng mạnh.
- **(b) Nguyên nhân gốc rễ:** Trên module ESP32-S3-WROOM-1-N16R8, giao diện Octal SPI PSRAM sử dụng trực tiếp chân GPIO35–37; đồng thời các chân strapping (`GPIO0, 3, 45, 46`) và USB/UART (`GPIO19, 20, 43, 44`) cũng cần tránh cho ngõ ra công suất.
- **(c) Giải pháp đã chọn & lý do:** Lập danh sách cấm sử dụng `GPIO35, 36, 37` và nhóm strapping/USB ngay từ Phase 1 để khóa chặt phân bổ chân ở Phase 3; vẫn giữ biên độ thiết kế bảo thủ $2.70\text{ A}$ ($10.80\text{ A}$ cho 4P) làm hệ số an toàn cho phần cứng PCB dù thực đo đạt $2.28\text{ A}$ ($9.12\text{ A}$ cho 4P).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 3 sẽ chỉ chọn 9 chân GPIO "sạch" (ví dụ nhóm `GPIO4–7, 15–18, 21` và I2C trên `GPIO8, 9`) cho `ESP32-S3 N16R8`; nhiệt độ thực tế trên `STP55NF06L` còn dư biên độ mát hơn nhiều ($72.8^\circ\text{C}$ ở $4.56\text{ A}$).

### `ISS-1.9` — Phát hiện 2 điểm lỗi nhập liệu trong bảng đo thực nghiệm 1 tấm PV (`STT 1` và `STT 10`) & sai khác điểm $V_{mp}$ thực tế
- **(a) Mô tả vấn đề:** Trong bảng đo thực tế 11 điểm tải của 1 tấm PV do người dùng cung cấp: (1) Tại `STT 1` ($R = 15\,\Omega$, $V = 7.45\text{ V}$, $I_{sc} = 2.05\text{ A}$), cột $I_{\text{mạch}}$ ghi `6.48 A`; (2) Tại `STT 10` ($R = 2.17\,\Omega$, $I = 1.70\text{ A}$), cột $V_{\text{mạch}}$ ghi `6.07 V`. Ngoài ra, $V_{mp}$ thực tế chỉ đạt $4.68\text{ V}$ ($FF \approx 0.457$) thay vì $6.0\text{ V}$ danh định.
- **(b) Nguyên nhân gốc rễ:** Kiểm tra định luật Ohm $V/I \approx R + R_{\text{dây}}$ trên toàn bộ 9 điểm còn lại cho thấy điện trở dây đo ổn định ở mức $+0.04\text{--}0.22\,\Omega$. Tại `STT 1`, $I = 6.48\text{ A} > I_{sc} = 2.05\text{ A}$ là bất khả thi vật lý ($7.45 / 15 = 0.50\text{ A}$ $\Rightarrow$ lỗi gõ nhầm `0.48` thành `6.48`). Tại `STT 10`, $I \cdot R = 3.69\text{ V}$ ($\approx 3.85\text{ V}$ gồm dây đo) $\Rightarrow$ giá trị `6.07` bị copy nhầm từ `STT 4`. Về $FF$ thấp ($0.457$), do điện trở nội nối tiếp $R_s \approx 2.04\,\Omega$ của tấm pin thương mại và bức xạ thực tế thấp hơn chuẩn STC.
- **(c) Giải pháp đã chọn & lý do:** Ghi chú và loại trừ 2 điểm lỗi trước khi xác định MPP thực tế ($V_{mp} = 4.68\text{ V}$, $I_{mp} = 1.63\text{ A}$, $P_{mp} = 7.63\text{ W}$ tại `STT 8`); giữ nguyên biên độ thiết kế bảo thủ ($34.20\text{ V} / 10.80\text{ A}$) cho linh kiện công suất và cập nhật lại đánh giá suy hao PWM Suoer (giảm từ 41.5% xuống còn ~12–15% trên tấm pin thực tế do $V_{mp,4S} \approx 18.72\text{ V}$).
- **(d) Tác động/lưu ý tới các Phase sau:** Cấu hình `INA228 R015` (`ADCRANGE = 0`, `SHUNT_CAL = 4096`), MOSFET (`STP55NF06L`), cầu chì (`12A`–`15A`) và TVS (`1.5KE43A`) đều khớp tốt với điểm làm việc thực tế. Khi viết báo cáo đồ án, người dùng cần sửa lại 2 ô lỗi `STT 1` và `STT 10` trong bảng Excel gốc trước khi vẽ đồ thị đặc tuyến I-V / P-V.

### `ISS-1.10` — Đổi sang module `INA228` shunt `R015` ($0.015\,\Omega$): Biên độ dòng sát trần ($10.92\text{ A}$) & Tỏa nhiệt shunt ($1.25\text{--}1.75\text{ W}$)
- **(a) Mô tả vấn đề:** Khi chuyển từ shunt `R002` ($0.002\,\Omega$) sang `R015` ($0.015\,\Omega$, chuẩn Adafruit 10A 2W): (1) Chế độ `ADCRANGE = 1` ($\pm 40.96\text{ mV}$) chỉ đo được tối đa $2.73\text{ A}$ nên không còn dùng được; (2) Chế độ `ADCRANGE = 0` ($\pm 163.84\text{ mV}$) có trần dòng vật lý $\pm 10.9227\text{ A}$ (chỉ dư $0.12\text{ A}$ so với biên độ bảo thủ $10.80\text{ A}$); (3) Công suất tỏa nhiệt trên shunt tăng $7.5\times$, đạt $1.248\text{ W}$ tại $9.12\text{ A}$ thực đo và $1.750\text{ W}$ tại $10.80\text{ A}$ bảo thủ (so với định mức $2\text{ W}$ của trở 2512).
- **(b) Nguyên nhân gốc rễ:** $R_{\text{shunt}} = 0.015\,\Omega$ được thiết kế tối ưu cho dải $\le 10\text{ A}$ liên tục ($P = 1.5\text{ W}$, $V_{\text{shunt}} = 150\text{ mV}$). May mắn là theo số liệu đo thực tế 1 tấm PV của người dùng, dòng MPP 4P chỉ là $6.52\text{ A}$ ($P_{\text{shunt}} = 0.638\text{ W}$) và dòng ngắn mạch max 4P là $9.12\text{ A}$ ($P_{\text{shunt}} = 1.248\text{ W}$, dư $1.80\text{ A}$ dưới trần ADC).
- **(c) Giải pháp đã chọn & lý do:** Chuyển sang **`ADCRANGE = 0`** (`SHUNT_CAL = 4096 = 0x1000`, $I_{LSB} = 20.8333\,\mu\text{A/LSB}$); chấp nhận shunt R015 vì vừa khớp hoàn hảo dải đo thực tế $6.52\text{--}9.12\text{ A}$ vừa cho độ phân giải mịn hơn $1.875\times$ so với R002; bắt buộc kiểm tra module thực tế hàn đúng trở shunt **2512 công suất $\ge 2\text{ W}$** và cân nhắc cầu chì tổng **`12A`** (thay vì `15A`) ở Phase 2 để bảo vệ luôn điện trở shunt R015 khỏi quá nhiệt kéo dài.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 kiểm tra chân cắm và kích thước cơ khí chuẩn của **module INA228 R015** (ví dụ Adafruit 5832 hoặc bản tương thích); Phase 4 & 6 bố trí module ở vùng thoáng khí trên PCB và đổ đồng 2oz rộng nối tới 2 chân `VIN+`/`VIN-` để tản nhiệt phụ cho shunt.
