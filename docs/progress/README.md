# Tiến độ dự án — HK261-DAGD1-133

**20/12/2026 · [Báo cáo cuối kỳ 65 trang](../../report/final/report.pdf)**. GĐ1 gồm đo một tấm TEKI, mô phỏng MATLAB và Simulink, thiết kế và kiểm tra hai PCB trên KiCad. Dàn 3 × 3 dùng tấm TEKI 6 V là đối chứng. PA1 dùng mô hình tấm 9 V chưa đo. Nhóm chưa chọn phần cứng cho GĐ2.

| Thiết kế | PCB và số vị trí | Khóa và mã được kiểm | Cảnh báo bề rộng |
|---|---|---|---|
| [PA1 · 3 × 3](../pcb/pa1/README.md) | 120 × 120 mm, 78 vị trí | 4 khóa, 16/16 mã | [12 đoạn](../pcb/pa1/check.rpt) gồm 6 nhánh cọc–diode, 1 đoạn đến NT1 và 5 đoạn đo áp |
| [PA2 · 4 × 4, P10](../pcb/p10/README.md) | 150 × 150 mm, 142 vị trí | 9 khóa, 512/512 mã | [6 đoạn](../pcb/p10/check.rpt) tại NT1 và J3.6 |

Cả hai thiết kế có 0 lỗi ERC và DRC. **Chưa duyệt gia công hoặc ghép dàn.** F1 và D50 vẫn HOLD. Việc đo bổ sung, viết firmware, thử bo và thử dàn thuộc GĐ2. Báo cáo GĐ1 không ghi lịch đặt bo.

[Mục lục tài liệu, Q&A và ảnh thiết bị](../info/info.md) · [Cài MATLAB](../info/guides/cai-dat-matlab.md) · [Dữ liệu đo tấm PV](../../panel-characteristics/README.md)

## Ưu tiên ngày 20/12/2026

- [x] Rà [báo cáo và slide](undone/10-bao-cao-ket-qua.md). [Chương 4](../../report/final/report.pdf#page=23) tách kiểm tra mô hình, đặc tuyến khi sạc và mức tăng so với TCT của từng dàn. [Mục 5.2.1](../../report/final/report.pdf#page=30) dùng một bảng chung cho dòng thiết kế và shunt ở trang 31.
- [x] Đối chiếu đủ 68 đợt lưu tạm với bốn tệp MAT rồi dọn bộ nhớ đệm và nhật ký chạy dở. Xem [dữ liệu và cách tái lập](../../pvreconfig-sim/HANDOFF.md).
- [x] Đưa [sơ đồ và PCB PA1](../../report/final/report.pdf#page=36) cùng [PA2](../../report/final/report.pdf#page=40) vào báo cáo. [Phụ lục C và D](../../report/final/report.pdf#page=63) đối chiếu GPIO, mã và số lượng linh kiện. [Bảng D.2](../../report/final/report.pdf#page=65) so hai dự toán gồm module.
- [x] Bổ sung [linh kiện và dự toán PA1](../pcb/pa1/mua-hang-vn.md) và [98.304 điểm khảo sát tĩnh](../../pvreconfig-sim/results/stress_3x3_9v.csv). [Slide mới](../../report/final/slides.pdf) gồm 17 trang.
- [x] So sánh tĩnh [72 trường hợp MATLAB](../../pvreconfig-sim/results/compare_pwm_arrays.csv) trên ba dàn, bốn hình bóng, hai chế độ nhiệt và ba mức áp. Kết quả này được lưu riêng trong CSV.
- [x] Viết [kế hoạch giám sát Suoer và ắc quy](../../report/final/report.pdf#page=55) cho cả hai bo. Chưa xác minh W1, chưa thử khối đo bình hoặc đường truyền.

## Việc tiếp theo sau khi rà báo cáo ngày 20/12/2026

[Khảo sát ngày 19/12](../pcb/khao-sat-tam-pv-3x3.md) dùng mô hình 9 V 20 W. Ở 13 V theo NOCT, công suất trung bình là 65,48 W khi chọn mã theo bóng và 60,73 W khi giữ TCT. [Tập tám mã](../pcb/khao-sat-tam-pv-3x3.md#tập-mã-cho-lượt-quét-ngắn) đạt ít nhất 99,5% mức tối ưu trên 512 kiểu che trong mười điều kiện đã thử. Cần chạy lại với số đo tấm thực.

**Cập nhật 20/12.** Ngoài việc [rà soát báo cáo](../../report/final/HANDOFF.md), hai việc kỹ thuật sau có thể làm song song.

1. [ ] **So sánh PA1 và PA2.** Xác minh [tấm 9 V](../pcb/khao-sat-tam-pv-3x3.md), đo I–V khi nóng, cập nhật mô hình từ số đo rồi tính chi phí toàn hệ thống. Đã kiểm [78 trường hợp với tấm 9 V giả định](../../pvreconfig-sim/results/sl_pa1_9v.csv). Kiểm cơ khí, dòng, nhiệt, bảo vệ và đường hồi theo [bàn giao PCB](../pcb/p10/HANDOFF.md). Dùng [cùng lịch che](undone/07-thuc-nghiem.md) để so Wh ròng sau quét.
2. [ ] **Thử đường truyền IoT.** Dùng [bản tin giả lập](undone/13-du-lieu-suoer-va-acquy.md#dữ-liệu-iot) để thử gửi, mất mạng và gửi bù. Khi có bo, kiểm kênh PV và nhật ký mã trước. Sau đó mới đối chiếu Wh nạp và xả bằng [khối đo bình cách ly](undone/13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất).

## Kết quả mô phỏng ngày 19/12/2026

**Đã quét xong cả NOCT và 25 °C.** [Bảng kết quả và dữ liệu gốc](../info/ket-qua-mo-phong-4x4.md) tổng hợp 65 506 kiểu che, mỗi kiểu xét 512 mã. Ở 13 V, công suất tăng trung bình **8,38 % theo NOCT** và **10,06 % ở 25 °C** so với TCT. Theo Pmax, hai mức tăng tương ứng là 3,95 % và 5,12 %. Đây là kết quả tĩnh, chưa trừ chi phí quét.

<details>
<summary>Ghi chú phiên 18/12/2026</summary>

## Phiên ngày 18/12/2026

Đọc [bàn giao P10](../pcb/p10/HANDOFF.md#việc-ngày-18122026) trước. Giữ bản giãn MOSFET ngày 17/12 làm nền cho GĐ2. Chưa duyệt gia công.

1. Cân nhắc hai phương án trong [khảo sát mua hàng](../pcb/p10/mua-hang-vn.md), đối chiếu mã và chi phí với BOM. Chưa đặt hàng.
2. Rà [báo cáo](../../report/final/HANDOFF.md) và đối chiếu hình, số liệu PCB với cùng mốc thiết kế.
3. [Khảo sát bo Suoer và dữ liệu ắc quy](undone/13-du-lieu-suoer-va-acquy.md) chưa xác định được cổng xuất dữ liệu từ ảnh hai mặt. Ưu tiên đo ngoài và so Wh nạp, Wh ròng với TCT. Cần bàn [khối đo bình cách ly](undone/13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất) vì BAT− có thể âm so với PV− vào ban đêm. Đã ghi [phương án IoT](undone/13-du-lieu-suoer-va-acquy.md#dữ-liệu-iot) để cân nhắc ở GĐ2.

</details>

## Handoff viết báo cáo cuối kỳ

[Mục 4.5.2 trang 26](../../report/final/report.pdf#page=26) có hình 4.3 và bảng 4.6 về phân phối mức tăng ở 13 V. [Kết luận trang 52](../../report/final/report.pdf#page=52) tách số liệu hai dàn. [Mục 7.3 trang 55–57](../../report/final/report.pdf#page=55) có sơ đồ IoT, cách kiểm chứng và ví dụ Wh giả định. Xem [bàn giao báo cáo](../../report/final/HANDOFF.md) và [task 10](undone/10-bao-cao-ket-qua.md).

<details>
<summary>Mốc báo cáo ngày 16/12</summary>

**16/12/2026 · [Báo cáo](../../report/final/report.pdf) 50 trang, còn 7 chỗ `\dien` ở chương 03, 04, 06 và 07.** [Bàn giao phiên viết tiếp](../../report/final/HANDOFF.md) có bảng đối chiếu KiCad P10 với chương 05–08 và phụ lục C–D. Việc làm được ngay là đưa kết quả [Simulink 4 × 4 theo bộ số đo](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv) vào chương 04, cập nhật chương 08 và tóm tắt. Bìa và một số ngày truy cập còn chờ xác nhận. Các sửa đổi chưa commit. Theo dõi ở [task 10](undone/10-bao-cao-ket-qua.md).

</details>

## Handoff PCB 4 × 4 — làm tiếp trên nền PhucPhan

**PA2 · Mốc thiết kế 17/12/2026.** [P10 sau khi dời 18 MOSFET](../pcb/p10/README.md#giãn-cách-mosfet-ngày-1712) có 578 đoạn, 121 via, khe thân Q–Q 4,75 mm, D–D 3,60 mm, Q–D 11,50 mm. Đã kiểm lại trên bản sao bằng KiCad 10.0.6. Sơ đồ và BOM giữ nguyên. Số liệu dự toán dưới đây thuộc mốc 16/12.

**Cập nhật 16/12/2026 · [P10 trong kicad/](../../kicad/PV_Reconfig_4x4.kicad_pro) trên nhánh `main` sau merge `42fe31d`, còn sửa đổi local.** Bo 150 × 150 mm, hai lớp đồng 2 oz. [Bố trí, sơ đồ và cách kiểm](../pcb/p10/README.md) · [Mặt trước 1:1](../pcb/p10/pdf/layout-P10.pdf) · [Mặt sau](../pcb/p10/pdf/back-P10.pdf) · [Hai lớp đồng](../pcb/p10/pdf/copper-P10.pdf).

Đã đi dây, đổ đồng và kiểm 512/512 mã. ERC không có lỗi hoặc cảnh báo. [DRC P10](../pcb/p10/check.rpt) ghi 0 lỗi, 0 hở, 0 sai khác sơ đồ. Sáu cảnh báo bề rộng thuộc nhánh NT1 và J3.6. Dùng [tọa độ P10](../pcb/p10/assembly-map.csv) cho mọi kiểm tra lắp ráp mới. TP4–TP7 nằm ở mặt sau.

Đã kiểm đúng 16 diode và 18 MOSFET, giữ đủ 9 LED đỏ. [Mô hình 3D](../pcb/p10/P10-3D.glb) có đủ 130 vị trí linh kiện. [Dự toán](../pcb/p10/du-toan-P10.xlsx) khoảng 1,69 triệu đồng cho linh kiện trên bo, 2,01 triệu đồng nếu mua thêm cả hai module. Chưa gồm PCB, công hàn, thuế và vận chuyển.

**Chưa duyệt đặt bo hoặc ghép dàn.** Đã kiểm [chín vùng cấm đồng 4,90 mm](../pcb/p10/README.md) sau khi đổ đồng. Chờ xác nhận yêu cầu, linh kiện bảo vệ và mẫu thật. Tiếp tục theo [task 05](undone/05-thiet-ke-pcb.md) và [P1-A–G](undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp). Giữ nguyên các thay đổi local và bản đối chiếu R8, R9.

<details>
<summary>Handoff trước khi làm P10, các bước chuyển nhánh và thử khung đã hoàn tất</summary>

**Chỉ đạo ngày 15/12/2026. Phiên sau làm trên nền `origin/PhucPhan` (`2ac185e`). Mở `kicad/PV_Reconfig_4x4.kicad_pro` và bắt đầu từ khung bo 125 × 95 mm có sẵn trong `kicad/PV_Reconfig_4x4.kicad_pcb`.** Bản 264 × 180 mm là phương án thử của phiên trước. Giữ riêng để đối chiếu, không tiếp tục đi dây trên bản đó.

### Bắt đầu phiên sau

1. Khi bàn giao, máy đang ở `main` (`ebed6ec`). Handoff, các thay đổi tài liệu và thư mục R9 còn ở máy, chưa commit hoặc push. Kiểm `git status --short --branch` và `git branch -avv`. Giữ các thay đổi này và [Compact R8](../pcb/r8/README.md). Ở mốc đã kiểm, `2ac185e` kế tiếp `ebed6ec` và chỉ thêm thư mục `kicad/`.
2. Nếu chưa có nhánh local `PhucPhan`, dùng `git switch --track origin/PhucPhan`. Nếu đã có, dùng `git switch PhucPhan`. Kiểm lại nhánh, commit và trạng thái file trước khi sửa. Nếu Git báo xung đột, giữ nguyên thư mục hiện tại và mở worktree riêng từ `origin/PhucPhan`. Khi đó đọc cả tài liệu R9 ở thư mục ban đầu.
3. Đọc `kicad/plan.md`, `kicad/project_log.md`, xem `Edge.Cuts` và `Cmts.User` trên PCB gốc. Bo đã có viền và phân vùng, chưa đặt footprint hay đi dây. Dùng [bảng so sánh](../pcb/4x4-so-sanh-phucphan.md) và [sơ đồ R9](../pcb/r9/README.md) để đưa các thay đổi điện đã thống nhất bên dưới vào project `kicad/`. Giữ viền bo và phân vùng gốc khi đồng bộ footprint. Không chạy `docs/pcb/r9/layout.py` để dựng bo mới vì script tạo lại bố trí 264 × 180 mm.

### Bài thử bố trí đầu tiên

- Thử **125 × 95 mm, hai lớp đồng 2 oz** theo PhucPhan. Đặt cọc PV cột 1–2 bên trái, 3–4 bên phải, chín khóa ở giữa, bảo vệ và đo phía trên, ESP32 phía dưới với USB hướng trái. Kiểm bốn lỗ M3, lối dây, tab TO-220 và khoảng trống anten.
- Khung gốc dự kiến diode 1N5822 dựng đứng. Cần thử lại với 16 TO-220AC và đủ Rg/Cgs. Nếu vướng, ghi tên linh kiện, vị trí, khoảng thiếu và ảnh hoặc kết quả DRC. Thử đổi hướng và cách xếp trước khi đề xuất kích thước lớn hơn. **200 × 150 mm** là kích thước [R8 đã đi dây](../pcb/r8/README.md) để so sánh. Chưa chốt kích thước cuối cho bản mới.
- Sau khi bố trí, đi dây, đổ đồng và kiểm lại ERC, DRC, đối chiếu sơ đồ, 16 cặp cọc–diode và 512 mã GPIO. Điều chỉnh đường dẫn của bộ kiểm để đọc đúng project `kicad/`. Bộ kiểm R9 hiện trỏ tới `docs/archives/PV_Reconfig_4x4_R9/`. Xuất bản in 1:1, tọa độ và báo cáo riêng cho PCB mới.

</details>

### Bản thử R9 chỉ dùng đối chiếu

**Đã làm** · [PCB R9](../archives/PV_Reconfig_4x4_R9/PV_Reconfig_4x4.kicad_pcb) 264 × 180 mm, hai lớp đồng 2 oz, [BOM 142 vị trí](../pcb/r9/bom.csv). [ERC](../pcb/r9/erc.rpt) ghi 0 lỗi, 0 cảnh báo. [Kiểm netlist](../pcb/r9/verify.py) đạt 16 cặp cọc–diode, 9 khóa và 512/512 mã GPIO. [DRC](../pcb/r9/check.rpt) có 0 lỗi, 0 kết nối hở, 0 sai khác sơ đồ và hai cảnh báo bề rộng tại NT1 và J3.6. Chưa sửa firmware, chưa duyệt gia công hay ghép dàn.

[Bản in A4 1:1](../pcb/r9/layout-R9.pdf) · [Hai lớp đồng](../pcb/r9/copper-R9.pdf) · [Kết quả kiểm và cách đọc cọc](../pcb/r9/README.md#đọc-bản-in-và-kiểm-lắp) · [Tọa độ R9](../pcb/r9/assembly-map.csv)

### Các quyết định cần giữ khi làm tiếp

- **Suoer ST-S1230 vẫn sạc ắc quy.** ESP32 dùng USB 5 V độc lập. R9 nối GND_LOGIC với PV− tại NT1 và dùng I²C trực tiếp. Cần xác minh đường mass khi chạy, nạp và đo.
- Dùng 16 STPS10L60D TO-220AC và module INA228 R005. **Cọc PV KF301 chân 1 âm, chân 2 dương, ngược R8.** GPIO kích VOM qua 180 Ω, tạm bỏ DMN2056U. Đã thống nhất có Rg và Cgs, [trị số thử](../pcb/r8/gate/README.md) là 10 Ω và 1 nF mỗi MOSFET.
- Giữ hàng 1 ở PV+, S11 bit 8, S33 bit 0, BL 341 và HC 170 theo MATLAB. SDA/SCL dùng GPIO8/9, ALERT tạm dùng GPIO15. Xem [bảng chân và hệ số đo R005](../pcb/r9/README.md#ina228-và-đường-công-suất) và [các thay đổi so với PhucPhan](../pcb/4x4-so-sanh-phucphan.md).

### Kiểm chứng phần cứng còn mở

1. Rà đường về BAT− qua USB, máy tính và dụng cụ đo. Nếu chưa loại trừ đường nối ngoài ý muốn, xem lại phương án cách ly trước khi ghép dàn. Đối chiếu module thật với J51 và J3, đặc biệt J3.6 mang điện áp PV.
2. Thử một khóa rồi cả chín kênh khi reset và Wi-Fi phát. Đo dòng GPIO, VGS, thời gian chuyển và nhiệt để quyết định có cần đệm. F1 và D50 vẫn HOLD, cần kiểm khả năng cắt DC và xung PWM.
3. Đặt linh kiện thật lên bản in 100% của PCB mới, kiểm khoảng hàng socket, tab, vít, dây, anten và USB. Mốc 22,86 mm và [hai cảnh báo R9](../pcb/r9/README.md#đường-đồng-và-hai-cảnh-báo) chỉ là dữ liệu đối chiếu. Rà lại cổ đồng và nhiệt. Khi dựng 3D dùng tọa độ xuất từ đúng PCB đang xét.

Ghi kết quả vào [task 05](undone/05-thiet-ke-pcb.md) và [P1-A đến P1-G của task 12](undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

<details>
<summary>Lịch sử PCB và mô phỏng ngày 14/12, gồm cấu hình nguồn P6 đã thay đổi</summary>

## PCB 4 × 4 — KiCad R8 ngày 14/12/2026

[Bàn giao dựng 3D R8](../pcb/r8/handoff-3d.md) và bảng tọa độ 214 footprint dành riêng cho bản R8.

**[R8 thu gọn còn 200 × 150 mm](../pcb/r8/README.md), giảm 57,8% diện tích so với R7.** [Project riêng](../archives/PV_Reconfig_4x4_compact/PV_Reconfig_4x4.kicad_pro) giữ nguyên sơ đồ, BOM và quy tắc R7. Bản 180 × 120 mm vướng linh kiện. R8 đã qua ERC, DRC, đối chiếu sơ đồ và 512 mã GPIO. Tiếp theo kiểm mẫu theo [bản in A4 1:1](../pcb/r8/layout-R8.pdf), nhiệt và bảo vệ. Chưa duyệt gia công.

[Thiết kế sáu phase](../pcb/4x4-plan.md#lộ-trình-sáu-phase) · [Cơ sở thiết kế cho báo cáo](../pcb/4x4-co-so-thiet-ke.md) · [Đối chiếu linh kiện](../pcb/4x4-doi-chieu-linh-kien.md) · [Nhật ký](../pcb/4x4-project-log.md)

R8 giữ mạch đệm và cách ly. Các lựa chọn cho R9 được ghi riêng trong [bảng đối chiếu](../pcb/4x4-so-sanh-phucphan.md).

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

</details>

## Lịch sử cập nhật

**Cập nhật:** 15/12/2026 ([R9 giữ sạc Suoer, ESP32 dùng USB độc lập](../pcb/4x4-so-sanh-phucphan.md), sơ đồ, BOM và kiểm 512 mã) · 14/12/2026 ([Simulink 4 × 4 và demo](undone/01-hoan-thien-simulink.md#cập-nhật-14122026-simulink-4--4-và-demo), bộ số tấm mặc định theo số đo 09/12, diode bypass STPS10L60D, dọn `pvreconfig-sim/`; [Phase 6](done/15-pcb-4x4-phase-6.md), layout và hồ sơ rà soát, [Phase 5](done/14-pcb-4x4-phase-5.md), schematic và đồng bộ PCB, [bàn giao Phase 4](done/13-pcb-4x4-phase-4.md), DRC và dự phòng đồng 1 oz) · 13/12/2026 ([Phase 2](done/11-pcb-4x4-phase-2.md) và [Phase 3 PCB 4 × 4](done/12-pcb-4x4-phase-3.md), còn kiểm chứng phần cứng Phase 1 ở task 12) · 12/12/2026 (**chốt danh sách đo buổi tới trên tấm 1**: quét Voc–Isc, bóng đặc, che từng cell; L9 tuỳ chọn; bỏ điểm 1,52 Ω vì không ghép được trở; quy ước ghi bóng bằng tỉ lệ r = Isc bóng / Isc nắng; sửa số tấm 1 lượt 09/12; dựng khung báo cáo `report/final/`, xem 03, 10, 11) · 10/12/2026 (che bằng vật đục: tấm không rò, loại cả hai nghiệm A/B; **danh sách đo tiếp trên tấm 1** cho buổi tới: quét Voc–Isc, L9, bóng đặc, bóng cây, xem 03) · 09/12/2026 tối (số đo tấm 1 nóng vuông góc: Vmp khoảng 5,2 V, Imp 1,45 A, khớp thử 1 diode ra hai nghiệm A/B, danh sách đo tiếp cho 4 × 4 và quy ước góc, xem 03; ước nhanh theo đường đo: **3 × 3 nóng gần như không lợi, 4 × 4 lợi khoảng 8 %**, xem 11) · 09/12/2026 (buổi đo tấm 09/12, mới có 2 tấm; phiếu đo, bộ tải theo hướng và bàn giao cho lượt sau ở 03) · 07/12/2026 (đo tấm thật: Vmp lúc nóng 5,0–5,5 V, FF khoảng 0,5, kết quả +7 % ngày 01/12 không còn đứng, xem 03; rà schematic 4 × 4 `docs/archives/PV_Reconfig_4x4/`, xem 05; đính chính kết luận 4 × 4, xem 11) · **Cài MATLAB:** [`docs/info/guides/cai-dat-matlab.md`](../info/guides/cai-dat-matlab.md)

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
| 01 | [Hoàn thiện Simulink](undone/01-hoan-thien-simulink.md) | Trung bình | Đã kiểm 82 ca đối chứng, 78 ca PA1 và 92 ca PA2. Còn mô hình DES tham chiếu | Mô phỏng |
| 02 | [Chạy đầy đủ mức 2 (ARR-05) và phân tích](undone/02-chay-muc-2-day-du.md) | Cao | — (MATLAB đã có) | Mô phỏng |
| 03 | [Xác nhận thông số ST-S1230 (PWM/MPPT) và tấm PV; đo theo kế hoạch `panel-characteristics/`](undone/03-xac-nhan-thong-so.md) | Cao | Đã đo thông mạch. Còn PWM, đường hồi USB, giới hạn sạc và đo tấm 9 V | Đo lường |
| 04 | [Chốt mẫu BL/HC; quyết định có làm DES trong GĐ1](undone/04-chot-bl-hc-va-des.md) | Trung bình | Hỏi giảng viên | Cả nhóm |
| 05 | [Kiểm tra PCB PA1 và PA2 (M4)](undone/05-thiet-ke-pcb.md) | Cao | Còn xác nhận cơ khí, nhiệt, bảo vệ và thử mẫu | PCB |
| 06 | [Firmware ESP32 (M5)](undone/06-firmware-esp32.md) | Trung bình | Thử bản tin giả trước, đo thời gian thật khi có bo | Firmware |
| 07 | [Thực nghiệm và đối chiếu mô phỏng (M6)](undone/07-thuc-nghiem.md) | Trung bình | PCB + firmware | Cả nhóm |
| 08 | [Phần mô phỏng còn thiếu / mở rộng](undone/08-mo-phong-mo-rong.md) | Thấp – TB | Thông số, linh kiện | Mô phỏng |
| 09 | [Dọn dẹp tài liệu và repo](undone/09-don-dep-tai-lieu-repo.md) | Trung bình | — | Biên tập |
| 10 | [Đưa kết quả vào báo cáo](undone/10-bao-cao-ket-qua.md) | Trung bình | Đã kiểm PDF 65 trang có cả hai PCB và kế hoạch IoT | Biên tập + mô phỏng |
| 11 | [Phân hoá cấu hình theo tập ca che](undone/11-phan-hoa-cau-hinh.md) | Cao | Đã có bảng 4 × 4 cho cả hai chế độ nhiệt, còn báo lại thầy | Mô phỏng |
| 12 | [Kiểm mẫu PA2](undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) | Cao | P10 150 × 150 mm đã kiểm, còn cơ khí, nhiệt và P1-A–G | PCB |
| 13 | [Đo ngoài Suoer và ắc quy](undone/13-du-lieu-suoer-va-acquy.md#những-gì-lấy-được) · [6 tính năng demo IoT](undone/13-du-lieu-suoer-va-acquy.md#sáu-tính-năng-demo) | Thấp (GĐ2) | Thử MQTT, kiểm cách ly và đo hai chiều tại bình | Chưa phân công |

## Đường găng

- [Thông số thực](undone/03-xac-nhan-thong-so.md) → [kiểm tra PCB và bảo vệ](undone/05-thiet-ke-pcb.md) → [firmware trên bo](undone/06-firmware-esp32.md).
- [Thử dữ liệu giả và hiệu chuẩn đo bình](undone/13-du-lieu-suoer-va-acquy.md) cùng với firmware → [thực nghiệm TCT và thuật toán](undone/07-thuc-nghiem.md) → báo cáo Wh ròng.

[Ứng suất 9 khóa](../pcb/4x4-stress.md) và [BOM P6](../pcb/phase5/bom.csv) phục vụ đối chiếu. Xem [tính toán sơ bộ cho cặp ST](../pcb/4x4-phan-tich-phase-1.md). [done/05](done/05-ung-suat-cong-tac.md) lưu kết quả 3 × 3.
