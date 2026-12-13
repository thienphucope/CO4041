# PCB 4 × 4 — kế hoạch 6 phase và bàn giao Phase 2–6

**Ưu tiên:** cao · **Phụ trách:** PCB · Nguồn: [`docs/pcb/4x4-plan.md`](../../pcb/4x4-plan.md) và [`docs/pcb/4x4-project-log.md`](../../pcb/4x4-project-log.md) (chuyển từ `kicad/` của repo `CO4041-pcb`, nhánh `pcb`, 13/12/2026). Việc rà schematic nằm ở [05](05-thiet-ke-pcb.md).

**Project KiCad chính:** `PV_Reconfig_4x4/` trên máy nhóm (`PV_Reconfig_4x4.kicad_pro`, `.kicad_sch`, `.kicad_pcb`, thư viện `libs/PV_Custom.pretty`). Mọi phase trong plan làm trên project này; log ghi lại những gì đã đưa vào đó.

## Bàn giao Phase 6

**14/12/2026.** [Layout và bộ tệp rà soát](../done/15-pcb-4x4-phase-6.md) đã qua DRC và đối chiếu schematic. Còn xác nhận xưởng 2 oz, tản, socket, anten, bảo vệ và [kiểm thử phần cứng](../../pcb/phase6/kiem-thu.md). Chưa duyệt đặt bo.

## Bàn giao Phase 5

**14/12/2026.** [Kết quả](../done/14-pcb-4x4-phase-5.md) và [cách kiểm lại](../../pcb/4x4-phase-5.md). Đã thay schematic, sửa thư viện, đồng bộ PCB và so đủ 512 mã. Giữ F1, D_TVS1 ở HOLD. Cần kiểm mẫu bằng [bản in 1:1](../../pcb/phase5/footprints-1to1.pdf).

## Bàn giao Phase 4

**14/12/2026.** [Kết quả](../done/13-pcb-4x4-phase-4.md) và [tài liệu kỹ thuật](../../pcb/4x4-phase-4.md). Project chính đã có [10 nhóm net](../../../PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) và [22 quy tắc](../../../PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_dru) cho 2 oz. Đã thử 1 oz riêng. KiCad 10.0.6 nhận đúng 108 net và phát hiện 124/124 ca sai cho mỗi phương án.

[Phase 5](05-thiet-ke-pcb.md) đã dùng BOM, bảng kiểm và netlist đích. Đã sửa điều kiện PS_ISO1 và kiểm lại cả hai cấu hình đồng.

## Bàn giao Phase 3

Ngày 13/12/2026, đã thực hiện Phase 3 theo yêu cầu của nhóm. [Kết quả và cách kiểm lại](../done/12-pcb-4x4-phase-3.md) gồm sơ đồ khối, [44 chân](../../pcb/phase3/pinout.csv), [ánh xạ bit và nút](../../pcb/phase3/switches.csv), [108 net](../../pcb/phase3/netlist.csv) và [512 mã](../../pcb/phase3/states.csv). MATLAB đạt 512/512 khi đối chiếu SmAll, kể cả chín mã bật riêng và SP/TCT/BL/HC. Chưa đo trên bo thật hoặc thay schematic.

Phase 4 đã dùng [netlist mục tiêu](../../pcb/4x4-phase-3.md#netlist-và-kiểm-thử) để phân nhóm bus, nhánh, khóa, gate/source, Kelvin, nguồn USB và PV. Khi sửa KiCad ở Phase 5, đối chiếu lại netlist xuất từ schematic.

## Bàn giao Phase 2

Ngày 13/12/2026, nhóm yêu cầu làm Phase 2 và ghi lại phần còn thiếu của Phase 1. Đã lập [kiến trúc và lựa chọn linh kiện](../../pcb/4x4-phase-2.md), [BOM mẫu và cả bo](../../pcb/4x4-bom-phase-2.csv) và [bảng kiểm footprint](../../pcb/4x4-project-log.md#bảng-kiểm-footprint-phase-2). Các lựa chọn chỉ dùng để thiết kế và thử mẫu. Xem [bàn giao Phase 2](../done/11-pcb-4x4-phase-2.md) để phân biệt linh kiện chính, tùy lắp, thay thế và chờ duyệt.

## Việc Phase 1 chuyển tiếp

Đánh dấu từng mục khi có số đo, điều kiện thử và kết luận kèm đường dẫn. Các mục này vẫn mở sau Phase 2–6.

| Xong | Việc còn thiếu | Bằng chứng cần lưu và quyết định liên quan |
|---|---|---|
| [ ] P1-A | [Tấm, sạc và bình](03-xac-nhan-thong-so.md) | Tem đúng mẫu, giới hạn PV ở hệ 12 V, dòng và áp nạp cho XUPAI, Voc lạnh, Isc và độ lệch giữa các tấm. Chưa duyệt ghép dàn. |
| [ ] P1-B | [USB, PWM và hai mass](03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động) | Lưu dạng sóng chênh áp GND_USB ↔ PV− lúc PWM dẫn/ngắt, điện áp và dòng đỉnh USB khi Wi-Fi và 9 kênh cùng chạy, sụt áp qua DevKit, nhiệt LDO và reset. Đã đo thông mạch khi mất nguồn. |
| [ ] P1-C | [Nguồn đo và I²C](../../pcb/4x4-nguon-do.md#kiểm-chứng-trên-bàn) | Ghi V_RAW, gợn, khởi động và phục hồi khi mất từng nguồn, tải 0–20 mA, mức thấp và thời gian lên cả hai phía. Quyết định giữ Mornsun và ISO1640. |
| [ ] P1-D | [Một khóa hai chiều](../../pcb/4x4-kich-gate.md) | Ghi IF, VGS, VDS, ID, xung lúc boot/reset, Miller, SOA, nhiệt, thời gian đóng/ngắt và ổn định. Chốt Rg, Cgs và thời gian chờ trước khi nhân chín. |
| [ ] P1-E | [Đo công suất PWM](../../pcb/4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm) | Hiệu chuẩn R005 ở điểm không và nhiều mức dòng, kiểm trôi nhiệt. Đối chiếu trung bình V(t)I(t) với chuẩn đồng bộ ở nhiều duty, ghi riêng dòng bình. |
| [ ] P1-F | [Bảo vệ và xung](../../pcb/4x4-phan-tich-phase-1.md#tvs-và-xung-chuyển-mạch) | Ghi đỉnh áp tại sạc và từng khóa, năng lượng xung, dòng sự cố và chiều dòng ngược. Đối chiếu đặc tuyến cắt, dây, đế, ngắt DC, bảo vệ bình và TVS trước khi duyệt. |
| [ ] P1-G | [Nhiệt đồng thời](../../pcb/4x4-phan-tich-phase-1.md#nhiệt-đồng-thời) | Ghi nhiệt cục bộ, Tc và ước lượng Tj ở ca D22, 8 diode, TCT, quét và kẹt mã. Xác nhận tản, cách điện tab và khả năng lắp đủ cụm. |

Khi đủ điều kiện chạy cả dàn, chuyển [task 07](07-thuc-nghiem.md) để so sáng đều và che chéo với TCT, kể cả năng lượng quét.

## Tiếp tục Phase 1

**Đã hoàn thành [tính toán và mô phỏng Phase 1](../../pcb/4x4-phan-tich-phase-1.md) ngày 13/12/2026.** Mục 5 và [điều kiện nghiệm thu](../../pcb/4x4-phan-tich-phase-1.md#tái-lập-và-phần-chưa-nghiệm-thu) được theo dõi ở bảng P1-A đến P1-G phía trên.

1. [x] **ISS-1.14 và 1.15** — [So nguồn DC-DC và giá linh kiện](../../pcb/4x4-nguon-do.md#phương-án-tiết-kiệm). Thử Mornsun B0505S-1WR3 + 180 Ω 1 W + MCP1702 3,3 V, giữ UCC12050DVE dự phòng. Mục tiêu tải thử 20 mA sau ổn áp.
2. [x] [So ISO1640, ISO1641 và ISO1642](../../pcb/4x4-nguon-do.md#chọn-ic-cách-ly). Thử ISO1640BDR theo giá JLC, phía 1 ở ESP32, phía 2 ở INA228, 4 × 2,2 kΩ, 100 kHz, đọc CNVRF. Tải tĩnh sau ổn áp 11,11 mA.
3. [x] **ISS-1.15** — [Tính tầng đệm LED, so VOM và TLP3906, lập cách thử Miller và SOA](../../pcb/4x4-kich-gate.md). Thử DMN2056U + 270 Ω nuôi VOM từ 5 V. Dự trù 934 mA toàn USB, trong đó 574 mA qua LDO DevKit. Cần đo trước khi chốt.
4. [x] **ISS-1.16–1.18** — [Sàng lọc TVS, cầu chì, giới hạn sạc, Voc lạnh, nhiệt, đo PWM và chi phí](../../pcb/4x4-phan-tich-phase-1.md). Chưa duyệt TVS hay cầu chì cụ thể. Dòng sạc cho phép của SUPER-30 cần xác nhận với hãng hoặc tem đúng mẫu.
5. [ ] Kiểm chứng phần cứng gồm [nguồn, mức logic và phục hồi khi mất nguồn](../../pcb/4x4-nguon-do.md#kiểm-chứng-trên-bàn), [đo khi PWM hoạt động](03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động), hiệu chuẩn R005 và [thử một kênh hai chiều](../../pcb/4x4-ca-thu.md). Đề xuất S22 mã 297 → 313 và 108 → 124 ở 12,5 V, S21 mã 25 → 57 ở 14,3 V. Đây là điểm xác lập mô phỏng. Khi có dàn, thử sáng đều và che chéo so với TCT theo [task 07](07-thuc-nghiem.md).

**Giới hạn phiên tiếp theo.** Theo [kế hoạch](../../pcb/4x4-plan.md), cập nhật log và xin xác nhận cuối mỗi phase. Ưu tiên linh kiện dễ hàn tay, mua được ở Việt Nam, PCB 2 lớp đồng 2 oz có phương án 1 oz, domino cho 32 dây. Giữ lựa chọn INA228 hàn trực tiếp. Đã sửa schematic. Chưa duyệt layout hoặc đặt hàng.

## Tái lập mô phỏng

Từ thư mục [pvreconfig-sim](../../../pvreconfig-sim/) chạy trong MATLAB. Ba bộ test đã đạt ngày 13/12, chạy lại đạt 14/12 (cùng `test_pinout_4x4`). Nếu chỉ xem lại kết quả thì đọc CSV sẵn có, không cần quét lại. Từ 14/12 `setup_path()` đã thêm `grid/`; bộ số tấm mặc định đổi sang số đo và diode mặc định sang STPS10L60D, nhưng `stress_inputs_4x4` và `test_stress_4x4` ghim bộ nhãn Voc 8,55 V với diode cũ (`bypass = 'cu'`), nên các số Phase 1 dưới đây tái lập y như cũ.

```matlab
addpath('grid');
test_stress_4x4();
test_candidate_4x4();
test_window_4x4();
```

Khi thay đầu vào, chạy `run_stress_4x4(); run_candidate_4x4();` trước khi kiểm thử lại CSV. Hai lệnh ghi lại các bảng trong [results](../../../pvreconfig-sim/results/). Dùng [stress_inputs_4x4.m](../../../pvreconfig-sim/grid/stress_inputs_4x4.m) cho ba kịch bản, [pv_stress_4x4.m](../../../pvreconfig-sim/grid/pv_stress_4x4.m) giải mạng và [stps10l60_iv.m](../../../pvreconfig-sim/grid/stps10l60_iv.m) cho đặc tuyến diode mới.

- [Lượt tham chiếu](../../pcb/4x4-stress.md) gồm 638.464 điểm, xuất `stress_4x4.csv` và `gain_4x4_ron.csv`. Có kiểm tra hở mạch và ngắn mạch cho khóa lý tưởng.
- [Lượt linh kiện thử](../../pcb/4x4-ca-thu.md) gồm 353.280 điểm tại 12,5 / 13 / 14,3 V. Hai bộ thông số ghép R cặp 18/24 mΩ với đường VF tối đa 25/125 °C. Hai kịch bản một diode dùng 53 ca mỗi kịch bản, đường nóng dùng 9 ca. Xem [khóa](../../../pvreconfig-sim/results/candidate_4x4_switch.csv), [diode](../../../pvreconfig-sim/results/candidate_4x4_diode.csv) và [gain](../../../pvreconfig-sim/results/candidate_4x4_gain.csv). Đã thêm [nhiệt đồng thời](../../../pvreconfig-sim/results/candidate_4x4_heat.csv) và đối chiếu ba CSV cũ giống từng byte. Chưa mô phỏng đóng cắt theo thời gian.

## Quyết định ngày 13/12/2026

**Dàn 4 × 4, ESP32-S3 N16R8 44 chân lấy 5 V từ USB Suoer ST-S1230, IC INA228 hàn trực tiếp và shunt ngoài R005 5 mΩ 3 W.** Quy ước tọa độ, thứ tự bit và tên cấu hình theo [MATLAB](../../pcb/4x4-plan.md#quy-ước-matlab). Ước tính theo đường I–V lúc nóng cho thấy 3 × 3 ít lợi so với TCT cố định, xem [11](11-phan-hoa-cau-hinh.md). Cần đo gain trên dàn 4 × 4.

**Cập nhật nguồn USB** — Theo [phép đo trên Suoer](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer), GND_USB thông với BAT− và không thông với PV−. Mass ESP32 theo BAT−, khác phương án nguồn cũ trong bảng lịch sử. [Tách khối đo INA228](../../pcb/4x4-plan.md#nguồn-usb-và-mass-đo) bằng nguồn và I²C cách ly.

## Tài liệu

- **`4x4-plan.md`** quy định đầu vào, cách đo, quy ước MATLAB và đầu ra của sáu phase. Cập nhật log và chờ xác nhận sau từng phase.
- **`4x4-project-log.md`** lưu tính toán Phase 1, đối chiếu footprint Phase 2, pinout Phase 3 và quy tắc PCB Phase 4 cùng kết quả đồng bộ Phase 5 và layout Phase 6. Dùng cập nhật đầu log khi có khác biệt với bản cũ.

## Trạng thái so với thực tế

| Phase | Log | Thực tế |
|---|---|---|
| 1 Lý thuyết, tính toán | Đã tổng kết, còn nghiệm thu | [Kết quả và tiêu chí thử](../../pcb/4x4-phan-tich-phase-1.md). Chưa xác nhận thông số bình, sạc, xung, nhiệt, hiệu chuẩn và phép đo dưới PWM |
| 2 Kiến trúc, BOM, bảng kiểm footprint | Đã ghi | [BOM thiết kế](../../pcb/4x4-bom-phase-2.csv) thay bảng lịch sử cho bước tiếp theo. Còn xác nhận mẫu, bảo vệ và cơ khí trước khi đặt. |
| 3 Pinout ESP32, netlist | Đã ghi | [Pinout 44 chân và netlist thiết kế](../../pcb/4x4-phase-3.md) đạt kiểm thử phần mềm. [Đã đối chiếu với schematic mới](05-thiet-ke-pcb.md). |
| 4 Design rules | Đã ghi | [Đã áp dụng 2 oz và kiểm 1 oz](../done/13-pcb-4x4-phase-4.md). Chờ xưởng xác nhận stackup thực. |
| 5 Schematic | Đã ghi | [Sơ đồ phân cấp](../../pcb/4x4-phase-5.md), ERC sạch, đối chiếu 508 pad điện, MATLAB đạt 512/512 |
| 6 Layout | Đã ghi | [Bo 368 × 228 mm](../../pcb/4x4-phase-6.md), 0 vi phạm và 0 kết nối bỏ ngỏ sau fill. Chưa duyệt sản xuất. |

## So sánh lịch sử giữa log ban đầu và schematic 27/11

Hai bên giống nhau ở cấu trúc (9 công tắc, 16 diode bypass, VOM1271 cách ly, đo phía +, GND ESP32 tách khỏi BAT−). Khác ở linh kiện:

| Hạng mục | `4x4-project-log.md` (Phase 1) | Schematic 27/11 (theo 05) |
|---|---|---|
| MOSFET | STP55NF06L, 60 V, 20 mΩ max | IRLB3034, 40 V, khoảng 1,4–2 mΩ |
| Diode bypass | 1N5822 (3 A) | SB540 (5 A) |
| TVS | 1.5KE43A | 1.5KE36A (05 đề nghị loại khoảng 40 V) |
| Đo dòng/áp | Module INA228 R015, `ADCRANGE = 0`, `SHUNT_CAL = 4096` | Module INA226 + shunt 5 mΩ (05 đề nghị INA228) |
| ESP32 | S3 N16R8, nguồn USB rời, tránh GPIO35–37 | DevKit 30 chân, nuôi từ pin 12 V qua DC-DC cách ly VRB1205 |
| Chống Miller | R_g 100 Ω + C_gs 4,7 nF mỗi gate | Không có, chỉ trở 180 Ω cho LED của VOM1271 |
| LED báo 9 kênh | Có (1 kΩ) | Không có |
| Cầu chì | 12–15 A | 15 A |

## Việc cần làm

- [x] Chốt dàn 4 × 4, quy ước MATLAB và cách lắp INA228.
- [x] Nhóm nhắm [ESP32-S3-WROOM-1 N16R8 44 chân Type-C trên Shopee](https://shopee.vn/product/997003090/26580877075). Đã lưu [link gốc, ảnh tham chiếu, kích thước và thứ tự chân](../../pcb/esp32-s3-n16r8.md). Bỏ bước đo thước kẹp.
- [x] Chốt nguồn USB Suoer cho ESP32 và [shunt R005 3 W](../../pcb/4x4-plan.md#shunt-và-hiệu-chuẩn-ina228). Đã tính giá trị hiệu chuẩn ban đầu.
- [x] **ISS-1.2** — Đã nhận [bốn cặp đo thông mạch và ghi chú về LOAD](03-xac-nhan-thong-so.md#bước-1--đo-thông-mạch-khi-mất-nguồn). Giữ GND_USB tách khỏi PV− trên PCB.
- [x] [Mô phỏng ứng suất tĩnh và ảnh hưởng Ron](../../pcb/4x4-stress.md) trên 512 trạng thái, 53 ca che cho mô hình một diode và 9 ca với đường đo nóng. Đối chiếu với `pv_grid_iv`.
- [x] **ISS-1.11, 1.16, 1.17** — [Tính dự phòng, nhiệt đồng thời, sụt áp đồng và độ nhạy xung](../../pcb/4x4-phan-tich-phase-1.md). Còn kiểm dạng sóng và nhiệt với phần cứng.
- [ ] **Phase 1** — [Kiểm chênh áp giữa hai mass khi PWM dẫn/ngắt và USB khi tải cao](03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động). [Hiệu chuẩn R005 và đối chiếu công suất theo cửa sổ đồng bộ](../../pcb/4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm).
- [ ] **Đối chiếu log ↔ schematic** — Sau khi duyệt linh kiện, thay MOSFET 40 V và loại TVS 1.5KE36A, kiểm Rg và Cgs theo thử nghiệm. Không chọn TVS chỉ theo VDS của MOSFET.
- [x] Nhóm chưa mua linh kiện công suất. Đã [so sánh ba MOSFET và rà VOM1271T, diode bypass](../../pcb/4x4-linh-kien-thu.md) theo mức 5,5 A/khóa.
- [x] **ISS-1.13** — [Quét lại 512 mã với R cặp 18 và 24 mΩ cùng đặc tuyến STPS10L60D](../../pcb/4x4-ca-thu.md). Đã chọn ca thử S22 hai chiều, S21 áp cao, diode và gain khi che chéo.
- [ ] [Đo một kênh CSD18533KCS + VOM1271T + DMN2056U](../../pcb/4x4-kich-gate.md), kiểm reset, SOA, Miller và thời gian ổn định. Kiểm tra nhiệt, cơ khí và nguồn hàng STPS10L60D trước khi chốt.
- [ ] **Số đo** — Dùng [lượt nóng 09/12](../../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) và [lượt tạm 13/12](../../../panel-characteristics/tam-1/2026-12-13/tom-tat.md). 4S suy ra 34,2 V hở mạch, 4P tạm tính 10,8 A ngắn mạch. Đo thêm để kiểm các giả định về nhiệt độ và sai khác giữa các tấm.
- [x] **Phase 2** — Đối chiếu kích thước INA228, R005, VOM1271 và các nhóm linh kiện. Ghi các chỗ phải sửa hoặc xác minh ở Phase 5.
- [x] **Phase 3** — Đã lập pinout J1/J3 2 × 22, ánh xạ 9 khóa, I²C và netlist. Đã đối chiếu 512 mã với MATLAB.
- [ ] **Đối chiếu phần cứng** — Xác nhận biến thể J3 22,86 hoặc 25,40 mm, chân nguồn, đường 5 V và trạng thái boot/reset. Kiểm từng khóa và bốn cấu hình mẫu trên bo.
- [x] **Phase 4** — Đã tạo net class và .kicad_dru, tính sụt áp, tổn hao và via, kiểm hai phương án trên bo tạm.
- [ ] **Xưởng và cơ khí** — Xác nhận stackup thành phẩm, vùng cổ đồng, mạ lỗ, anten, đầu cáp và bộ gá tản trước khi duyệt mẫu.
- [x] **Phase 5** — Loại nhánh 12 V cấp ESP32, tách net GND_ISO, bỏ đường nối mass ESP32 với PV− qua NT1, cách ly nguồn và I²C khối đo, thay header cũ, sửa thư viện, đồng bộ schematic–PCB, chạy ERC và đối chiếu netlist với MATLAB.
- [x] **Phase 6** — Đã rà bản thử, bố trí lại bo, đi 373 kết nối, kiểm gate, đường hồi, Kelvin, via và DRC. Đã xuất [bộ tệp rà soát](../../pcb/4x4-phase-6.md) và lập quy trình kiểm thử.
- [ ] Xong thì gộp kết quả vào [05](05-thiet-ke-pcb.md), chuyển task này sang `done/`.
