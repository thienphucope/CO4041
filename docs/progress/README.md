# Tiến độ dự án — HK261-DAGD1-133

GĐ1 (môn CO4041) gồm **PCB tái cấu hình dàn PV 4 × 4 và mô phỏng MATLAB**. Nhóm chốt 4 × 4 ngày 13/12/2026 theo [kế hoạch PCB](../pcb/4x4-plan.md). Dàn 3 × 3 trong [phạm vi ban đầu](../info/qa2.md) dùng để đối chiếu.

[Mục lục tài liệu, Q&A và ảnh thiết bị](../info/info.md) · [Cài MATLAB](../info/guides/cai-dat-matlab.md) · [Dữ liệu đo tấm PV](../../panel-characteristics/README.md)

## PCB 4 × 4 — KiCad R8 ngày 14/12/2026

**Phiên tiếp theo** [dựng 3D sản phẩm R8 sau lắp ráp](../pcb/r8/handoff-3d.md) với DevKit, bộ DC-DC, INA228 rời, dây, vít và hộp mở nắp. Đã có [bảng tọa độ](../pcb/r8/assembly-map.csv) và lệnh xuất GLB từ KiCad.

**[R8 thu gọn còn 200 × 150 mm](../pcb/r8/README.md), giảm 57,8% diện tích so với R7.** [Project riêng](../../PV_Reconfig_4x4_compact/PV_Reconfig_4x4.kicad_pro) giữ nguyên sơ đồ, BOM và quy tắc R7. Bản 180 × 120 mm vướng linh kiện. R8 đã qua ERC, DRC, đối chiếu sơ đồ và 512 mã GPIO. Tiếp theo kiểm mẫu theo [bản in A4 1:1](../../output/pdf/layout-R8.pdf), nhiệt và bảo vệ. Chưa duyệt gia công.

[Thiết kế sáu phase](../pcb/4x4-plan.md#lộ-trình-sáu-phase) · [Cơ sở thiết kế cho báo cáo](../pcb/4x4-co-so-thiet-ke.md) · [Đối chiếu linh kiện](../pcb/4x4-doi-chieu-linh-kien.md) · [Nhật ký](../pcb/4x4-project-log.md)

**Đã chọn** 9 cặp STP55NF06L, 9 VOM1271T, 16 diode bypass không tản rời, module INA228 và USB 5 V độc lập. Còn chọn diode, kích trực tiếp hay qua DMN2056U, mẫu module và shunt. Chỉ bỏ cách ly nguồn đo và I²C sau khi kiểm đường mass. F1 và TVS vẫn chờ duyệt.

**[R7 đã đi dây và kiểm](../pcb/r7/README.md)** · 312 × 228 mm, diện tích giảm 15,2% so với P6 chính. ERC và DRC sạch, khớp 512 mã. R7 tạm giữ diode trên PCB, đệm và cách ly. INA228 dùng dây nối tới module trong hộp. Firmware và mô phỏng chưa đổi. [Các phép kiểm P1-A đến P1-G](undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) còn mở. Chưa duyệt sản xuất hay ghép dàn.

## Mô phỏng và demo — 14/12/2026

**[Simulink đã có dàn 4 × 4](undone/01-hoan-thien-simulink.md#cập-nhật-14122026-simulink-4--4-và-demo)** (`pv4x4`, `pv4x4_tr`, 9 khóa S11..S33 như PCB), khớp mô hình tham chiếu trên 9 ca che × 25 °C và NOCT (4 × 4 lệch 0,00 %, 3 × 3 ≤ 0,45 %). **Demo** khoảng 25 s: `setup_path(); sl_demo_4x4('cheo')`, xem [hướng dẫn](../../pvreconfig-sim/README.md#demo-4--4-khoảng-1-phút). Bộ số tấm mặc định đổi sang số đo 09/12, diode bypass STPS10L60D, khóa 20 mΩ; hàm dùng chung chuyển vào `pvreconfig-sim/common/`. Chưa chạy lại `run_all`: mô hình tấm bị che còn chờ [số đo nắng yếu](undone/03-xac-nhan-thong-so.md). **License MATLAB trial hết hạn 16/12/2026**, gia hạn trước buổi demo. [Dàn ý báo cáo cuối kỳ](undone/10-bao-cao-ket-qua.md) đã cập nhật theo 4 × 4.

---

<details>
<summary>Hồ sơ PCB ngày 13–14/12 trước khi đổi linh kiện</summary>

## Handoff PCB 4 × 4 — 14/12/2026

**[Phase 5 đã hoàn thành](done/14-pcb-4x4-phase-5.md).** [Sơ đồ 10 trang](../pcb/phase5/schematic.pdf), [BOM](../pcb/phase5/bom.csv) và [bản in footprint 1:1](../pcb/phase5/footprints-1to1.pdf). ERC không có lỗi hay cảnh báo. KiCad khớp 108 net, 423 đầu nối, 508 pad điện. MATLAB đạt 512/512 mã từ netlist KiCad.

**[Phase 6 đã hoàn tất layout](done/15-pcb-4x4-phase-6.md).** [Bản A3 1:1](../pcb/phase6/layout-review.pdf) · [BOM tương tác](../pcb/phase6/ibom-review.html) · [Quy trình thử](../pcb/phase6/kiem-thu.md). Bo 368 × 228 mm, 2 oz, DRC sạch, 0 kết nối bỏ ngỏ và 0 sai khác schematic–PCB. Chờ xác nhận cơ khí, bảo vệ và xưởng.

[Bảy mục Phase 1 còn mở](undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) gồm xác minh tấm, sạc, bình và thử phần cứng. Chưa duyệt đặt bo hoặc ghép dàn với XUPAI 20 Ah.

### Handoff PCB 4 × 4 — 13/12/2026

**Đã hoàn thành [Phase 2, kiến trúc và BOM](done/11-pcb-4x4-phase-2.md) và [Phase 3, pinout và netlist](done/12-pcb-4x4-phase-3.md) ở mức thiết kế.** MATLAB xác nhận 512/512 mã. Xem [44 chân](../pcb/phase3/pinout.csv), [9 khóa](../pcb/phase3/switches.csv), [netlist mục tiêu](../pcb/phase3/netlist.csv) và [mặt nạ GPIO](../pcb/phase3/states.csv).

### Những gì đã chốt cho P6 ngày 13/12

- **Dàn và mục tiêu.** 16 tấm TEKI 6 V 15 W, 4 cột nối tiếp 4 tấm mỗi cột, 9 khóa ngang hai chiều và 16 diode bypass. Khi nóng Vmp, Imp thấp hơn kỳ vọng nên mức lợi 3 × 3 ở PWM 13 V rất nhỏ. Dùng TCT cố định trên cùng dàn làm mốc, so công suất phía PV trong dải 12,5–14,3 V và tính năng lượng mất khi quét.
- **Theo [MATLAB](../pcb/4x4-plan.md#quy-ước-matlab).** P11 ở trên trái phía PV+, P41 phía PV−. Mã 9 bit từ bit 8 đến 0 là `S11 S12 S13 S21 S22 S23 S31 S32 S33`, 1 đóng. SP = 0, TCT = 511, BL = 341, HC = 170. Đã kiểm đủ 512 mã bằng phần mềm. Tập quét ngoài trời còn phụ thuộc thời gian chuyển và đo thực.
- **ESP32-S3 N16R8 44 chân Type-C** cấp trực tiếp bằng USB 5 V của Suoer ST-S1230 PWM, ắc quy XUPAI 12 V 20 Ah. [Mẫu Shopee, bảng 44 chân và cơ khí](../pcb/esp32-s3-n16r8.md) đã lưu. Header 2 × 22, bước 2,54 mm, khoảng cách hàng chuẩn 22,86 mm, dự trù 25,40 mm cho bản rộng. Không yêu cầu nhóm đo thước kẹp. Tránh GPIO35–37. Dùng [pinout Phase 3](../pcb/4x4-phase-3.md) với GPIO4–7 và 10–14 cho khóa, GPIO8/9 cho I²C. Chờ đối chiếu bo thật.
- **[Số đo Suoer](undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) đã nhận đủ bốn cặp.** PV+ ↔ BAT+ và GND_USB ↔ BAT− đều hiển thị 0 Ω thang 200 Ω. PV− không thông với BAT− hay GND_USB. PV+, BAT+, LOAD+ thông nhau. Chưa có kết quả riêng BAT− ↔ LOAD−. Phù hợp với chung dương, chưa đo dạng sóng PWM. **Giữ GND_USB của ESP32 tách khỏi PV− trên PCB** để tránh đường dẫn vòng qua khóa PWM. Không yêu cầu đo lại bước 1.
- **[INA228 hàn trực tiếp](../pcb/4x4-plan.md#shunt-và-hiệu-chuẩn-ina228)** tham chiếu PV−, shunt ngoài R005 5 mΩ 3 W trên PV+, đo Kelvin. Cách ly nguồn và I²C, kéo lên riêng hai phía, cách ly ALERT nếu dùng. VOM1271T chỉ cách ly gate. Hiệu chuẩn dự kiến `ADCRANGE = 0`, `SHUNT_CAL = 0x1000`, CURRENT 62,5 µA/LSB, POWER 200 µW/LSB. Còn kiểm với dòng chuẩn.

### Kết quả đã có và giới hạn

| Mở khi cần | Kết quả dùng tiếp |
|---|---|
| [Bảo vệ, nhiệt, đo PWM và chi phí](../pcb/4x4-phan-tich-phase-1.md) | Loại TVS 1.5KE36A. F1 không bảo đảm cắt dòng ngắn mạch riêng của PV. Cực đại 8 diode cùng tỏa 9,62 W trong mô hình. Dự trù Phase 1 là 3,80–5,15 triệu đồng. [BOM Phase 2](../pcb/4x4-bom-phase-2.csv) mới tính được phần có giá khoảng 3,13 triệu đồng, chưa đủ chi phí đặt bo. |
| [Nguồn và I²C cách ly](../pcb/4x4-nguon-do.md) | Ưu tiên thử Mornsun B0505S-1WR3 có tải 180 Ω và ổn áp MCP1702 3,3 V. ISO1640BDR ở 100 kHz, tổng tĩnh sau ổn áp 11,11 mA. UCC12050 và ISO1641 là phương án khác. |
| [Kích gate, ISS-1.15](../pcb/4x4-kich-gate.md) | Thử DMN2056U đóng LED VOM1271T từ 5 V qua 270 Ω. Dự trù USB 0,94 A khi TCT và Wi-Fi. Cần đo reset, nhiệt LDO, Miller, SOA và thời gian chuyển. |
| [Tấm 1 nóng 09/12](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) và [lượt tạm 13/12](../../panel-characteristics/tam-1/2026-12-13/tom-tat.md) | Đỉnh công suất khá phẳng, điểm đo cao nhất 4,68 V × 1,63 A. Đã loại hai nghiệm A/B. Lượt sau có Voc 8,55 V và Isc 2,60 A, suy ra riêng rẽ 34,2 V cho 4S và 10,4 A cho 4P. Tạm tính 2,7 A/tấm, còn dự phòng lạnh và sai khác tấm. |
| [Ứng suất](../pcb/4x4-stress.md) và [ca thử](../pcb/4x4-ca-thu.md) | Mốc trước dự phòng 5,5 A/khóa, 11 A/bus, 5,42 A/diode, 17,10 V trên khóa mở khi hở mạch. Mô hình linh kiện thử cho 16,12 V khi PWM dẫn. Các cực trị khác ca, chưa có xung hoặc SOA thực. |
| [Gain 4 × 4](../../pvreconfig-sim/results/candidate_4x4_gain.csv) | Đường nóng một tấm, 13 V, trung bình đều 9 ca, chọn tốt nhất trong 512 mã so với TCT được 3,53–3,83%, che chéo 12,79–13,17%. Chưa trừ quét. Ước nhanh 6–8% trong task 11 dùng tập ca khác. Chưa đo gain trên dàn. |
| [Linh kiện thử](../pcb/4x4-linh-kien-thu.md) | Chưa mua. Dự kiến một kênh 2 × CSD18533KCS đấu ngược chiều chung source + VOM1271T, thử STPS10L60D cho bypass. Còn kiểm chứng nhiệt, xung, SOA và khả năng mua đúng mã. |
| [KiCad chính](../pcb/4x4-phase-6.md) và [task 05](undone/05-thiet-ke-pcb.md) | Đã thay bản 27/11. Layout P6 ở project chính. |

**Kết quả Phase 1.** Đã quét lại 353.280 điểm, đối chiếu ba CSV cũ và kiểm tra thêm [bảng nhiệt](../../pvreconfig-sim/results/candidate_4x4_heat.csv). Cả ba bộ kiểm thử MATLAB đạt. [Task 12](undone/12-pcb-4x4-ke-hoach-6-phase.md#tái-lập-mô-phỏng) ghi cách chạy lại. Dùng [tổng kết Phase 1](../pcb/4x4-phan-tich-phase-1.md) cho mô phỏng và [Phase 2](../pcb/4x4-phase-2.md) cho linh kiện mẫu.

</details>

## Lịch sử cập nhật

**Cập nhật:** 14/12/2026 ([Simulink 4 × 4 và demo](undone/01-hoan-thien-simulink.md#cập-nhật-14122026-simulink-4--4-và-demo), bộ số tấm mặc định theo số đo 09/12, diode bypass STPS10L60D, dọn `pvreconfig-sim/`; [Phase 6](done/15-pcb-4x4-phase-6.md), layout và hồ sơ rà soát, [Phase 5](done/14-pcb-4x4-phase-5.md), schematic và đồng bộ PCB, [bàn giao Phase 4](done/13-pcb-4x4-phase-4.md), DRC và dự phòng đồng 1 oz) · 13/12/2026 ([Phase 2](done/11-pcb-4x4-phase-2.md) và [Phase 3 PCB 4 × 4](done/12-pcb-4x4-phase-3.md), còn kiểm chứng phần cứng Phase 1 ở task 12) · 12/12/2026 (**chốt danh sách đo buổi tới trên tấm 1**: quét Voc–Isc, bóng đặc, che từng cell; L9 tuỳ chọn; bỏ điểm 1,52 Ω vì không ghép được trở; quy ước ghi bóng bằng tỉ lệ r = Isc bóng / Isc nắng; sửa số tấm 1 lượt 09/12; dựng khung báo cáo `report/final/`, xem 03, 10, 11) · 10/12/2026 (che bằng vật đục: tấm không rò, loại cả hai nghiệm A/B; **danh sách đo tiếp trên tấm 1** cho buổi tới: quét Voc–Isc, L9, bóng đặc, bóng cây, xem 03) · 09/12/2026 tối (số đo tấm 1 nóng vuông góc: Vmp khoảng 5,2 V, Imp 1,45 A, khớp thử 1 diode ra hai nghiệm A/B, danh sách đo tiếp cho 4 × 4 và quy ước góc, xem 03; ước nhanh theo đường đo: **3 × 3 nóng gần như không lợi, 4 × 4 lợi khoảng 8 %**, xem 11) · 09/12/2026 (buổi đo tấm 09/12, mới có 2 tấm; phiếu đo, bộ tải theo hướng và bàn giao cho lượt sau ở 03) · 07/12/2026 (đo tấm thật: Vmp lúc nóng 5,0–5,5 V, FF khoảng 0,5, kết quả +7 % ngày 01/12 không còn đứng, xem 03; rà schematic 4 × 4 `PV_Reconfig_4x4/`, xem 05; đính chính kết luận 4 × 4, xem 11) · **Cài MATLAB:** [`docs/info/guides/cai-dat-matlab.md`](../info/guides/cai-dat-matlab.md)

**Quy ước:**
- Mỗi task là một file Markdown. `done/` chứa việc đã xong, `undone/` chứa việc còn lại.
- Xong một task thì chuyển file từ `undone/` sang `done/`, ghi kết quả và ngày làm, rồi cập nhật bảng dưới.

## Đã làm — [`done/`](done/)

| # | Task | Trạng thái |
|---|---|---|
| 01 | [Tài liệu đề tài, Q&A giảng viên, lý thuyết](done/01-tai-lieu-va-ly-thuyet.md) | Xong |
| 02 | [Báo cáo proposal (bản BMS 18/09, bản PV reconfig 05/10)](done/02-bao-cao-proposal.md) | Xong |
| 03 | [Chốt phạm vi GĐ1 và tập cấu hình 3 × 3, phương án 4 công tắc](done/03-chot-pham-vi-va-cau-hinh.md) | Xong |
| 04 | [Mô hình tham chiếu + mô phỏng tĩnh mức 1 (PV-01..04, ARR-01..04)](done/04-mo-hinh-tham-chieu-muc-1.md) | Xong, đã kiểm chứng |
| 05 | [Ứng suất công tắc nối chéo: dòng max 3,55 A, áp max 7,77 V](done/05-ung-suat-cong-tac.md) | Xong |
| 06 | [DES dạng tĩnh (mức 4): 3025 cách chia hàng, chọn theo EI / tham lam](done/06-des-tinh-muc-4.md) | Xong, đã kiểm chứng |
| 07 | [Tài liệu bàn giao Simulink + danh sách gói cần cài](done/07-tai-lieu-ban-giao-simulink.md) | Xong |
| 08 | [Code dựng và chạy model Simulink (mức 1, 3, 4)](done/08-code-simulink.md) | Xong, đã chạy 13/10 (xem 10) |
| 09 | [Code mức 2: bóng di chuyển + thuật toán (ARR-05)](done/09-code-muc-2-arr05.md) | Code xong; chạy đủ 30/10 ở 13 V, xem [undone/02](undone/02-chay-muc-2-day-du.md) |
| 10 | [Chạy Simulink lần đầu trên R2026b: PV-01..04, mức 1, 1b, 3 đạt; DES 9/10](done/10-chay-simulink.md) | Xong 13/10, còn việc phụ ở undone/01 |
| 11 | [PCB 4 × 4 Phase 2, kiến trúc và BOM](done/11-pcb-4x4-phase-2.md) | 13/12 · 34 dòng BOM, bảng kiểm footprint và phương án thử |
| 12 | [PCB 4 × 4 Phase 3, pinout và netlist](done/12-pcb-4x4-phase-3.md) | 13/12 · 44 chân, 108 net, 512/512 mã đạt trên MATLAB |
| 13 | [PCB 4 × 4 Phase 4, quy tắc thiết kế](done/13-pcb-4x4-phase-4.md) | 14/12 · 10 nhóm net, 22 quy tắc, đã kiểm 2 oz và 1 oz |
| 14 | [PCB 4 × 4 Phase 5, schematic và đồng bộ](done/14-pcb-4x4-phase-5.md) | 14/12 · KiCad khớp 108 net, MATLAB 512/512 |
| 15 | [PCB 4 × 4 Phase 6, layout và hồ sơ rà soát](done/15-pcb-4x4-phase-6.md) | 14/12 · DRC sạch sau đổ đồng, chưa thử phần cứng |

## Chưa làm — [`undone/`](undone/)

| # | Task | Ưu tiên | Chờ | Phụ trách |
|---|---|---|---|---|
| 01 | [Hoàn thiện Simulink: ca DES lệch, chạy lại tham chiếu, ảnh model; model 4 × 4 và demo xong 14/12](undone/01-hoan-thien-simulink.md) | Trung bình | Gia hạn license MATLAB (hết hạn 16/12) | Mô phỏng |
| 02 | [Chạy đầy đủ mức 2 (ARR-05) và phân tích](undone/02-chay-muc-2-day-du.md) | Cao | — (MATLAB đã có) | Mô phỏng |
| 03 | [Xác nhận thông số ST-S1230 (PWM/MPPT) và tấm PV; đo theo kế hoạch `panel-characteristics/`](undone/03-xac-nhan-thong-so.md) | Cao | Đã đo thông mạch. Còn dạng sóng PWM, tải USB và buổi đo tấm 1 | Đo lường |
| 04 | [Chốt mẫu BL/HC; quyết định có làm DES trong GĐ1](undone/04-chot-bl-hc-va-des.md) | Trung bình | Hỏi giảng viên | Cả nhóm |
| 05 | [Thiết kế PCB (M4), layout và kiểm thử 4 × 4](undone/05-thiet-ke-pcb.md) | Cao | Chọn diode, tầng kích, module, kiểm nhiệt và bảo vệ | PCB |
| 06 | [Firmware ESP32 (M5)](undone/06-firmware-esp32.md) | Trung bình | PCB | Firmware |
| 07 | [Thực nghiệm và đối chiếu mô phỏng (M6)](undone/07-thuc-nghiem.md) | Trung bình | PCB + firmware | Cả nhóm |
| 08 | [Phần mô phỏng còn thiếu / mở rộng](undone/08-mo-phong-mo-rong.md) | Thấp – TB | Thông số, linh kiện | Mô phỏng |
| 09 | [Dọn dẹp tài liệu và repo](undone/09-don-dep-tai-lieu-repo.md) | Trung bình | — | Biên tập |
| 10 | [Đưa kết quả vào báo cáo](undone/10-bao-cao-ket-qua.md) | Trung bình | Kết quả MATLAB | Biên tập + mô phỏng |
| 11 | [Phân hoá cấu hình 3 × 3 và 4 × 4 theo từng tập ca che](undone/11-phan-hoa-cau-hinh.md) | Cao | Số đo bóng và che từng cell, độ nhạy theo mức che, báo lại thầy | Mô phỏng |
| 12 | [R8 thu gọn và kiểm mẫu](undone/12-pcb-4x4-ke-hoach-6-phase.md#kicad-r8) | Cao | Layout 200 × 150 mm đã kiểm, còn cơ khí, nhiệt và P1-A–G | PCB |

## Đường găng

```
MATLAB ✓ ──> Simulink ✓ (done/10) ──> undone/02 mức 2 ──────┐
                                                             ├──> undone/10 báo cáo
undone/03 thông số ──> chạy lại mọi mức ─────────────────────┘
done/11–15 PCB → undone/12 + 05 PCB ──> undone/06 firmware ──> undone/07 thực nghiệm ──> undone/10
```

[Ứng suất 9 khóa](../pcb/4x4-stress.md) và [BOM P6](../pcb/phase5/bom.csv) phục vụ đối chiếu. Xem [tính toán sơ bộ cho cặp ST](../pcb/4x4-phan-tich-phase-1.md). [done/05](done/05-ung-suat-cong-tac.md) lưu kết quả 3 × 3.
