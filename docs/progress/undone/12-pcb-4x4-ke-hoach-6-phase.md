# PCB 4 × 4: kế hoạch 6 phase và log Phase 1

**Ưu tiên:** cao · **Phụ trách:** PCB · Nguồn: [`docs/pcb/4x4-plan.md`](../../pcb/4x4-plan.md) và [`docs/pcb/4x4-project-log.md`](../../pcb/4x4-project-log.md) (chuyển từ `kicad/` của repo `CO4041-pcb`, nhánh `pcb`, 13/12/2026). Việc rà schematic nằm ở [05](05-thiet-ke-pcb.md).

**Project KiCad chính:** `PV_Reconfig_4x4/` trên máy nhóm (`PV_Reconfig_4x4.kicad_pro`, `.kicad_sch`, `.kicad_pcb`, thư viện `libs/PV_Custom.pretty`). Mọi phase trong plan làm trên project này; log ghi lại những gì đã đưa vào đó.

## Tiếp tục Phase 1

**Đã hoàn thành [tính toán và mô phỏng Phase 1](../../pcb/4x4-phan-tich-phase-1.md) ngày 13/12/2026.** Còn mục 5 và [điều kiện nghiệm thu](../../pcb/4x4-phan-tich-phase-1.md#tái-lập-và-phần-chưa-nghiệm-thu). Ưu tiên thông số bình, sạc và thử mẫu trên bàn. Chờ nhóm xác nhận trước khi chuyển Phase 2. [Bàn giao](../README.md#handoff-pcb-4--4--13122026).

1. [x] **ISS-1.14 và 1.15** — [So nguồn DC-DC và giá linh kiện](../../pcb/4x4-nguon-do.md#phương-án-tiết-kiệm). Thử Mornsun B0505S-1WR3 + 180 Ω 1 W + MCP1702 3,3 V, giữ UCC12050DVE dự phòng. Mục tiêu tải thử 20 mA sau ổn áp.
2. [x] [So ISO1640, ISO1641 và ISO1642](../../pcb/4x4-nguon-do.md#chọn-ic-cách-ly). Thử ISO1640BDR theo giá JLC, phía 1 ở ESP32, phía 2 ở INA228, 4 × 2,2 kΩ, 100 kHz, đọc CNVRF. Tải tĩnh sau ổn áp 11,11 mA.
3. [x] **ISS-1.15** — [Tính tầng đệm LED, so VOM và TLP3906, lập cách thử Miller và SOA](../../pcb/4x4-kich-gate.md). Thử DMN2056U + 270 Ω nuôi VOM từ 5 V. Dự trù 934 mA toàn USB, trong đó 574 mA qua LDO DevKit. Cần đo trước khi chốt.
4. [x] **ISS-1.16–1.18** — [Sàng lọc TVS, cầu chì, giới hạn sạc, Voc lạnh, nhiệt, đo PWM và chi phí](../../pcb/4x4-phan-tich-phase-1.md). Chưa duyệt TVS hay cầu chì cụ thể. Dòng sạc cho phép của SUPER-30 cần xác nhận với hãng hoặc tem đúng mẫu.
5. [ ] Kiểm chứng phần cứng gồm [nguồn, mức logic và phục hồi khi mất nguồn](../../pcb/4x4-nguon-do.md#kiểm-chứng-trên-bàn), [đo khi PWM hoạt động](03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động), hiệu chuẩn R005 và [thử một kênh hai chiều](../../pcb/4x4-ca-thu.md). Đề xuất S22 mã 297 → 313 và 108 → 124 ở 12,5 V, S21 mã 25 → 57 ở 14,3 V. Đây là điểm xác lập mô phỏng. Khi có dàn, thử sáng đều và che chéo so với TCT theo [task 07](07-thuc-nghiem.md).

**Giới hạn phiên tiếp theo.** Theo [kế hoạch](../../pcb/4x4-plan.md), cập nhật log và xin xác nhận cuối mỗi phase. Ưu tiên linh kiện dễ hàn tay, mua được ở Việt Nam, PCB 2 lớp đồng 2 oz có phương án 1 oz, domino cho 32 dây. Giữ lựa chọn INA228 hàn trực tiếp. Chưa sửa schematic, layout hoặc lấy BOM lịch sử làm BOM đặt hàng.

## Tái lập mô phỏng

Từ thư mục [pvreconfig-sim](../../../pvreconfig-sim/) chạy trong MATLAB. Ba bộ test đã đạt ngày 13/12. Nếu chỉ xem lại kết quả thì đọc CSV sẵn có, không cần quét lại.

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
- **`4x4-project-log.md`** lưu tính toán Phase 1 ban đầu và các mục đến `ISS-1.18`. Dùng cập nhật đầu log khi có khác biệt với bản cũ.

## Trạng thái so với thực tế

| Phase | Log | Thực tế |
|---|---|---|
| 1 Lý thuyết, tính toán | Đã tổng kết, còn nghiệm thu | [Kết quả và tiêu chí thử](../../pcb/4x4-phan-tich-phase-1.md). Chưa xác nhận thông số bình, sạc, xung, nhiệt, hiệu chuẩn và phép đo dưới PWM |
| 2 Kiến trúc, BOM, bảng kiểm footprint | Chưa ghi | BOM tạm lấy từ schematic, khác log (xem bảng dưới) |
| 3 Pinout ESP32, netlist | Chưa ghi | Schematic đã có pinout, chưa đối chiếu với board thật ([05](05-thiet-ke-pcb.md)) |
| 4 Design rules | Chưa ghi | `PV_Reconfig_4x4/` chưa có `.kicad_dru` |
| 5 Schematic | Chưa ghi | Đã vẽ (25–27/11), rà 07/12, còn lỗi ([05](05-thiet-ke-pcb.md)) |
| 6 Layout | Chưa ghi | `PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb` gần như trống (2 KB). Bản layout thử nằm ở nhánh đề xuất `pcb/de-xuat-board-chung` (worktree `4041-pcb-de-xuat`), chưa chốt, chưa merge về project chính |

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
- [ ] **Phase 2–3** — Kiểm footprint INA228, R005 và VOM1271 theo [bản vẽ hãng](../../pcb/4x4-plan.md#các-điểm-cần-sửa-ở-bản-thử). Dùng J1/J3 2 × 22, kiểm vị trí socket 22,86 và 25,40 mm, ánh xạ 9 khóa và I²C.
- [ ] **Phase 4** — Viết `.kicad_dru` và net class cho dòng 4P, đo Kelvin tại shunt, gate trên `F.Cu` chồng lên đường hồi source trên `B.Cu`, đồng 2 oz và phương án 1 oz.
- [ ] **Phase 5** — Loại nhánh 12 V cấp ESP32, tách net GND_ISO, bỏ đường nối mass ESP32 với PV− qua NT1, cách ly nguồn và I²C khối đo, thay header cũ, sửa thư viện, đồng bộ schematic–PCB, chạy ERC và đối chiếu netlist với MATLAB.
- [ ] **Phase 6** — Rà layout thử, đặc biệt gate S31–S33, vùng anten S3 và cặp Kelvin. Kiểm lại 44 cảnh báo chữ in và 99 cảnh báo đối chiếu schematic–PCB trước khi xuất Gerber.
- [ ] Xong thì gộp kết quả vào [05](05-thiet-ke-pcb.md), chuyển task này sang `done/`.
