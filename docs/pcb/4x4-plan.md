# Kế hoạch thiết kế PCB tái cấu hình PV 4 × 4 trên KiCad 10

**Bản đang rà soát là [P10 150 × 150 mm](p10/README.md) trong [project PhucPhan](../../kicad/PV_Reconfig_4x4.kicad_pro).** Đã thử khung gốc, cập nhật sơ đồ theo R9 và kiểm PCB mới. Còn đối chiếu mẫu, rà hai nhánh có cảnh báo và hoàn tất P1-A–G.

**15/12/2026 · [Sơ đồ R9](r9/README.md).** Giữ Suoer ST-S1230 sạc ắc quy và cấp USB 5 V độc lập cho ESP32. [Lựa chọn R9](4x4-so-sanh-phucphan.md) gồm 18 STP55NF06L, 9 VOM1271T, 16 STPS10L60D TO-220AC không tản rời và INA228 R005. Các kết quả cũ chỉ áp dụng cho phiên bản đã kiểm.

**Chốt ngày 13/12/2026** — Dùng dàn **4 × 4** và quy ước **MATLAB** cho cả KiCad, firmware và phiếu đo. Dàn 3 × 3 là mốc so sánh. Khả năng dùng chung bo cho 3 × 3 nằm ngoài tiêu chí nghiệm thu.

[Thiết kế sáu phase](#lộ-trình-sáu-phase) và [cơ sở thiết kế cho báo cáo](4x4-co-so-thiet-ke.md) đã cập nhật ngày 14/12. [KiCad R7](r7/README.md) đã đi dây và kiểm trên bo 312 × 228 mm. [Nhật ký](4x4-project-log.md) lưu kết quả P6 trên bo 368 × 228 mm.

## Vì sao chọn 4 × 4

Đo trên tấm TEKI khi nóng cho thấy Vmp và Imp thấp hơn các giá trị 6 V và 2,5 A dùng ban đầu. Ở PWM 13 V, dàn 3S không che chia đều khoảng 4,33 V/tấm. Nếu một tấm trong cột SP bị bypass với sụt áp giả định 0,52 V, hai tấm sáng còn lại phải gánh khoảng 6,76 V/tấm, nơi dòng đã giảm mạnh. Với 4S, ba tấm sáng gánh khoảng 4,51 V/tấm. Dạng đường I–V quanh các điểm đó quyết định mức lợi khi đổi cấu hình.

[Ước nhanh ngày 09/12](../progress/undone/11-phan-hoa-cau-hinh.md#ước-nhanh-theo-đường-đo-tấm-thật-09122026) ở 13 V cho mức tăng trung bình so với TCT cố định khoảng **0,3–0,8 %** ở 3 × 3 (SP và TCT, 2/16 trạng thái) và **6–8 %** ở 4 × 4 (92/512 trạng thái). Đây là ước tính Python từ một tấm nóng và các giả định che bóng. Hai nghiệm A/B sau đó đã bị loại, xem [task 03](../progress/undone/03-xac-nhan-thong-so.md). Cần kiểm chứng lại bằng mô phỏng và đo trên dàn.

**Cập nhật MATLAB 13/12** — Với đường đo nóng tấm 1 ở bus 13 V, [quét đủ 512 mã với CSD18533KCS và STPS10L60D](4x4-ca-thu.md) cho gain trung bình 3,53–3,83% so với TCT trên 9 ca chuẩn. Che chéo cho 12,79–13,17%. Tập ca khác lần ước nhanh ngày 09/12. Chưa trừ năng lượng quét.

**Tiêu chí so sánh** — Đo công suất phía PV tại cùng điểm đo, mức che, nhiệt độ và điện áp ắc quy trong dải 12,5–14,3 V. So cấu hình được chọn với TCT cố định trên cùng dàn. Tính `gain (%) = 100 × (P_chọn − P_TCT) / P_TCT` khi P_TCT đủ lớn so với sai số đo. Ghi thêm chênh lệch W, thời gian quét và năng lượng mất khi quét. Tách công suất phía PV khỏi công suất vào ắc quy và Pmax của đường I–V.

## Quy ước MATLAB

- Theo [pv_grid_iv.m](../../pvreconfig-sim/grid/pv_grid_iv.m), `Prc` ứng với `G(r,c)`. Hàng 1 ở PV+, hàng 4 ở PV−, cột 1–4 từ trái sang phải khi nhìn sơ đồ. Cọc `J_Prc` và diode `Drc` thuộc cùng một tấm.
- `Nl_c` nằm giữa hàng `l` và `l+1` của cột `c`. Khóa `Slc` nối `Nl_c` với `Nl_(c+1)`. Ví dụ S12 nối N1_2 với N1_3. Có 12 nút giữa và 9 khóa độc lập.
- Theo [run_exhaustive_4x4.m](../../pvreconfig-sim/grid/run_exhaustive_4x4.m), đọc từ bit 8 tới bit 0 theo thứ tự **S11 S12 S13 | S21 S22 S23 | S31 S32 S33**. Bit 1 đóng, bit 0 mở. Mã `s` từ 0 đến 511 ứng với `SmAll(:,:,s+1)`. Ví dụ `256` chỉ đóng S11, `1` chỉ đóng S33.

| Tên trong [MATLAB](../../pvreconfig-sim/grid/exhaustive_4x4_summary.m) | Mã 9 bit | s | Khóa đóng |
|---|---|---:|---|
| SP | `000000000` | 0 | Không có |
| TCT | `111111111` | 511 | Cả 9 |
| BL | `101010101` | 341 | S11, S13, S22, S31, S33 |
| HC | `010101010` | 170 | S12, S21, S23, S32 |

Firmware lưu cả mã 9 bit và tên nếu có. Phần cứng cho phép 512 trạng thái. Chọn tập trạng thái cần quét ngoài trời sau khi đo thời gian chuyển và độ ổn định của công suất.

## Dữ liệu đầu vào và các lựa chọn còn mở

| Hạng mục | Căn cứ và việc cần kiểm tra |
|---|---|
| Tấm TEKI 6 V, 15 W | [09/12](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md), mặt sau 50–58 °C, đỉnh công suất khá phẳng từ 4,7 đến 5,4 V. Điểm đo cao nhất 4,68 V × 1,63 A ≈ 7,63 W. Chưa dùng một điểm làm Vmp và Imp cố định cho cả dàn. |
| Điện áp và dòng | [13/12](../../panel-characteristics/tam-1/2026-12-13/tom-tat.md), số nhập tạm 8,55 V hở mạch và 2,60 A ngắn mạch trên một tấm. Suy ra riêng rẽ 34,2 V cho 4S và 10,4 A cho 4P. Tạm tính với Isc 2,7 A/tấm, tức 10,8 A cho 4P. Kiểm tra thêm Voc khi lạnh, sai khác giữa các tấm và dự phòng dòng. |
| Ma trận | 16 cọc hai cực, 16 diode bypass, 9 cặp MOSFET chung source, 9 driver quang điện. Ưu tiên MOSFET logic-level ≥ 60 V. Tính VDS thực trên khóa mở và xung tại bus riêng cho từng trường hợp. |
| Sạc và nguồn | Suoer ST-S1230 PWM sạc XUPAI 12 V 20 Ah. ESP32 lấy USB 5 V độc lập. Xác minh đường mass, dạng sóng PWM, giới hạn áp đầu PV và dòng sạc cho phép. |
| ESP32 | **ESP32-S3 N16R8, 44 chân (2 × 22)**. [Mẫu Shopee, kích thước và bảng chân](esp32-s3-n16r8.md). Bước 2,54 mm, khoảng cách hàng chuẩn Espressif 22,86 mm. Dự trù thêm vị trí 25,40 mm cho biến thể rộng. Thay header cũ, tránh GPIO35–37, chừa chỗ USB và anten. |
| Đo phía PV+ | R9 dùng module INA228 R005 sau F1. Đo VBUS sau F1, trước shunt. Kiểm chân module, đường dòng và hiệu chuẩn. |

## Nguồn USB và mass đo

**Bản sau P6 dùng USB 5 V độc lập theo kế hoạch gốc.** ESP32-S3 nhận nguồn qua cổng USB, ưu tiên pin dự phòng chạy riêng, không vừa dùng vừa sạc. Suoer vẫn phụ trách sạc ắc quy từ dàn PV. Không dùng USB Suoer để nuôi ESP32 trên bản dùng chung mass với PV−.

- Mục tiêu là ESP32 và module INA228 cùng tham chiếu PV− tại một điểm, I²C trực tiếp ở mức 3,3 V. Chỉ bỏ khối cách ly nguồn và I²C khi xác nhận không có đường nối về BAT− qua nguồn, cáp nạp, máy tính, thiết bị đo hoặc ngoại vi. Nếu chưa bảo đảm, giữ cách ly. VOM1271T vẫn đảm nhiệm cách ly gate.
- Kiểm điện áp dưới tải khi Wi-Fi phát và chín kênh hoạt động, khả năng pin dự phòng tự tắt khi tải thấp và hành vi lúc mất nguồn. Khi dùng cáp nạp hoặc máy đo, phải xét lại đường mass của toàn bộ hệ thống.

---

<details>
<summary>Đối chiếu P6 dùng USB Suoer và I²C cách ly</summary>

### Đối chiếu với nguồn USB Suoer trên P6

P6 dự kiến lấy điện từ USB Suoer và cách ly khối đo. Phép đo thông mạch khi tắt nguồn cho biết quan hệ giữa các chân mass. Muốn xác định USB có nuôi được DevKit dưới tải phải đo điện áp và dòng khi hoạt động.

[Catalogue Suoer, dòng ST-S](https://www.chinasuoer.com/upload/soft/2021A%20Suoer%20Solar%20Catalogue%20For%20Spring.pdf#page=20) có thông số ngõ ra USB 5 V. Trên [bộ sạc của nhóm](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer), PV+, BAT+ và LOAD+ thông nhau. GND_USB ↔ BAT− hiển thị 0 Ω ở thang 200 Ω. PV− không thông với BAT− hoặc GND_USB. Kết quả phù hợp với kiến trúc chung dương và có thể đóng ngắt phía âm. Chưa đo dạng sóng PWM.

**P6 giữ hai miền mass riêng trên PCB.** Nếu Suoer đóng ngắt phía âm, nối GND_USB của Suoer với PV− sẽ tạo đường dẫn song song với khóa PWM qua cáp USB và PCB.

| Miền | Mass | Nguồn và tín hiệu |
|---|---|---|
| Điều khiển | `GND_USB`, thông với BAT− qua Suoer | USB Suoer cấp trực tiếp cho ESP32-S3. Đặt LED đầu vào VOM1271T và phía ESP32 của bộ cách ly I²C ở miền này. |
| Đo dàn | `PV_MINUS` (PV−) | Cấp nguồn cách ly từ phía USB cho INA228 và phía PV của bộ cách ly I²C. Dùng shunt R005 ở đường dương và tham chiếu GND của INA228 về PV−. |

- [INA228 đo VBUS so với GND của IC](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=12). Nếu đặt GND ở BAT−, khi PV− lệch khỏi BAT− thì VBUS không phản ánh đúng điện áp hai cực dàn. Đo dòng vi sai trên shunt không khắc phục sai lệch này.
- VOM1271T chỉ cách ly mạch kích gate. Giữ từng đầu ra driver thả nổi theo source của cặp MOSFET tương ứng.
- **Khi sửa KiCad** — Schematic cũ dùng `GND_ISO` cho cả ESP32 và INA228 rồi nối với `PV_MINUS` qua NT1. Tách lại các net theo bảng, bỏ đường nối giữa mass ESP32 và PV− qua NT1. Rà cả mặt đồng, đầu nạp, cáp USB và dây đo. Không chỉ đổi tên `GND_ISO`.
- **Còn đo** — [Bước 2 của task 03](../progress/undone/03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động) để xác định chênh áp khi PWM dẫn/ngắt và kiểm tra nguồn USB khi tải cao. Một thời điểm hai mass gần bằng áp nhau không đủ để nối chung.

### Phương án thử nguồn và I²C

[Bảng tính, giá và phép thử](4x4-nguon-do.md) dùng 3,3 V riêng từng phía. Thử 100 kHz với bốn điện trở 2,2 kΩ ±1%, hai trở mỗi miền. Đặt ESP32 ở phía 1 và INA228 ở phía 2. Đọc CNVRF qua I²C trước khi xét thêm ALERT.

| Hạng mục | Ưu tiên thử | Phương án khác |
|---|---|---|
| Nguồn từ USB | [Mornsun B0505S-1WR3, tải 180 Ω 1 W và MCP1702-3302E/TO](4x4-nguon-do.md#phương-án-tiết-kiệm) cho 3,3 V. Kiểm đầu vào 4,5–5,5 V và điện áp trước ổn áp. | [TI UCC12050DVE](https://www.ti.com/lit/ds/symlink/ucc12050.pdf#page=7) nếu cần gọn hoặc nguồn thử không đạt. |
| [TI ISO164x](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=15) | ISO1640BDR theo giá JLC, SDA và SCL hai chiều. Tải tĩnh 3V3_PV khoảng 11,11 mA, chưa tính trở trên đầu ra Mornsun. | ISO1641BDR dùng SCL một chiều, 9,61 mA. ISO1642 nếu cần cách ly ALERT, 15,27 mA kể cả trở kéo lên. |

**Trước khi chốt** — [Thử tải](4x4-nguon-do.md#kiểm-chứng-trên-bàn) khi bật nguồn, sụt áp, mất từng nguồn và Wi-Fi phát lúc TCT. Dự trù USB khoảng 0,94 A với [tầng đệm LED 5 V](4x4-kich-gate.md). Kiểm dòng và nhiệt LDO trên DevKit, gợn nguồn đo và mức thấp tại chân INA228 vì VOL2 tối đa bằng VIL tối đa 0,4 V. Chưa đo dòng đỉnh.

</details>

## Shunt và hiệu chuẩn INA228

**R9 dùng module R005.** Với 5 mΩ chọn thử `ADCRANGE = 0`, `SHUNT_CAL = 0x1000`, `CURRENT_LSB = 62,5 µA` và `POWER_LSB = 200 µW`. [So sánh tại 13,75 A](4x4-phan-tich-phase-1.md#dải-đo-của-module-và-tiêu-chí-đánh-giá) cho thấy R015 vượt dải ADC. Kiểm module thật và hiệu chuẩn dưới PWM.

---

<details>
<summary>Đối chiếu P6 dùng shunt rời R005 và ví dụ hiệu chuẩn</summary>

**P6 chọn R005, 5 mΩ, 3 W**. Dùng shunt ngoài trên PV+, lấy hai đường Kelvin riêng từ hai đầu shunt tới IN+ và IN−. Phase 2 chọn [Bourns CRE2512-FZ-R005E-3](4x4-phase-2.md#đo-và-bảo-vệ) cho mẫu. Kiểm nhiệt và diện tích đồng khi thiết kế đường công suất. Giữ cùng điểm lấy VBUS khi so các cấu hình.

| Shunt | Sụt áp ở 10,8 A | Tỏa nhiệt | ADCRANGE | Giới hạn đo theo ADC |
|---|---:|---:|---:|---:|
| 2 mΩ | 21,6 mV | 0,233 W | 1 | ±20,48 A |
| **5 mΩ** | **54 mV** | **0,583 W** | **0** | **±32,768 A** |
| 15 mΩ | 162 mV | 1,750 W | 0 | ±10,923 A |

R005 giữ giá trị đã dùng trong schematic, có tín hiệu vi sai lớn hơn R002 ở cùng dòng và còn dư dải đo so với R015. Tổn hao ở 10,8 A bằng khoảng 19,4 % công suất danh định 3 W. R002 ít nóng hơn và vẫn đủ dải. Dải ADC chỉ mô tả khả năng đo, dòng cho phép của bo còn phụ thuộc shunt, đường đồng, đầu nối và bảo vệ.

Theo [TI INA228, mục 8.1.2 và công thức 2–5](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=31), dùng `ADCRANGE = 0` (±163,84 mV), `CURRENT_LSB = 62,5 µA` và `SHUNT_CAL = 13107,2 × 10⁶ × 0,0000625 × 0,005 = 4096` (`0x1000`). Mỗi bước của thanh ghi POWER bằng 200 µW. Kiểm tra điểm không, hệ số khuếch đại, nhiệt và độ ổn định dưới PWM trước khi so gain. Cập nhật hiệu chuẩn nếu thay giá trị shunt.

</details>

## Các kiểm tra kỹ thuật bắt buộc

Nhóm chưa mua MOSFET, driver hoặc diode bypass. Xem [so sánh ba MOSFET, VOM1271T và phương án thay SB540](4x4-linh-kien-thu.md) trước khi chốt BOM.

**Mẫu R9.** GPIO kích VOM1271T trực tiếp qua 180 Ω, đèn báo song song qua 1 kΩ. Mỗi STP55NF06L có [Rg 10 Ω và Cgs 1 nF để thử](r8/gate/README.md). Kiểm IF, reset, Wi-Fi, SOA và hai chiều chuyển mạch trước khi chốt thời gian chờ và nhu cầu đệm DMN2056U.

1. **Nhiệt độ, suy hao và $R_{DS(on)}$ của MOSFET:**
   - Tính tổn hao dẫn ($P_{cond} = I^2 \cdot R_{DS(on)}$) cho cả 2 MOSFET mắc nối tiếp trong mỗi khóa hai chiều, **có xét đến hệ số tăng $R_{DS(on)}$ theo nhiệt độ mối nối ($T_j$)**.
   - Tính độ tăng nhiệt từng MOSFET từ công suất trên chính nó và điện trở nhiệt tương ứng. Đánh giá thêm ảnh hưởng của linh kiện lân cận và diện tích đồng khi không dùng tản rời.
2. **Động học kích Gate & Chống nhiễu chuyển mạch (Gate Drive Dynamics):**
   - Phân tích tổng điện tích cổng ($Q_g$ nhân đôi do cặp MOSFET đấu song song cực Gate), dòng kích của Gate Driver, và giá trị điện trở cổng ($R_g$) để tính thời gian đóng/ngắt ($t_{on}, t_{off}$).
   - Đánh giá tổn hao chuyển mạch (*switching loss*), hiện tượng ghép tụ Miller (*Miller coupling*), và nguy cơ kích mở giả (*unwanted gate movement*) do $dV/dt$ khi chuyển cấu hình. Đề xuất trị số $R_g$, điện trở kéo xuống ($R_{gs}$ — lưu ý không dùng $R_{gs}$ giá trị thấp nếu dùng opto quang điện dòng µA như VOM1271/TLP191B), hoặc tụ/diode hỗ trợ nếu cần.
3. **Quy tắc đi dây vòng kích Gate (Gate-Drive Loop Layout):**
   - Bắt buộc thiết kế đường mạch **Gate** (từ Gate Driver đến chân Gate MOSFET) đi ở **lớp trên (`F.Cu` / Top Layer)**.
   - Đường hồi **Source** (từ điểm Source chung của cặp MOSFET quay về Gate Driver) đi ngay phía dưới ở **lớp dưới (`B.Cu` / Bottom Layer)** để chồng khít lên đường Gate, nhằm triệt tiêu tối đa diện tích vòng lặp (*loop area*), giảm điện cảm ký sinh và chống nhiễu Miller.

## Ràng buộc phần cứng và thư viện
- **Linh kiện:** Ưu tiên linh kiện phổ biến, dễ mua tại Việt Nam. Ưu tiên **linh kiện cắm lỗ (THT)** và **module cắm sẵn** để dễ hàn tay.
- **Gia công PCB:** Mạch **2 lớp**, độ dày đồng **2oz** (có tính toán phương án dự phòng cho 1oz), dùng **Domino (Terminal Block)** để đấu nối 32 dây từ 16 tấm pin.
- **Thư viện & Plugin KiCad đã cài sẵn:**
  - *Thư viện:* Thư viện mặc định KiCad, `Espressif Library`, `SparkFun KiCad Libraries`, `Simple Libraries`.
  - *Plugin:* `impart GUI for KiCad` (nạp thư viện từ SnapEDA/Ultra Librarian/EasyEDA), `Place Footprints`, `Replicate Layout`, `KiBuzzard`, `Interactive Html Bom`, `Fabrication Toolkit`, `Board2Pdf`.
- **Thư viện ngoài & Kiểm tra kích thước (Bắt buộc):**
  - Nếu thiếu symbol/footprint, hãy đề xuất thư viện ngoài uy tín từ **GitHub**, **SnapEDA**, **Ultra Librarian**, **EasyEDA** (nạp qua `impart GUI for KiCad` hoặc `easyeda2kicad`).
  - **Bắt buộc đối chiếu datasheet:** Mọi footprint tải từ bên ngoài (hoặc tự vẽ) phải được kiểm tra lại toàn bộ thông số cơ khí dựa trên **datasheet gốc** (với ESP32-S3 dùng [bản vẽ và tọa độ pad tham chiếu](esp32-s3-n16r8.md), không yêu cầu đo tay): khoảng cách chân (*pin pitch*), đường kính lỗ khoan (*drill hole*), kích thước pad đồng, thứ tự chân (*pin numbering*), đường bao cơ khí (*courtyard/silkscreen*) và độ cao linh kiện. Ghi bảng kiểm tra này vào [nhật ký](4x4-project-log.md).

## Các điểm đã rà ở bản thử trước Phase 5

- **Nguồn cũ** — Loại J_BAT1, F2, D_REV1, PS1 (VRB1205YMD-6WR3) và linh kiện phụ chỉ phục vụ nhánh 12 V cũ khi sửa schematic. Giữ cầu chì F1 trên đường PV. Bỏ cầu nối mass ESP32 với PV− qua NT1, tách nguồn INA228 và I²C theo [phương án mass đo](#nguồn-usb-và-mass-đo).
- **VOM1271**. Đối chiếu [Vishay, trang 5](https://www.vishay.com/docs/83469/vom1271.pdf#page=5). Tâm hai hàng pad cách 6,25 mm theo bản vẽ, pad 1,15 × 0,90 mm. Thư viện hiện dùng 7,50 mm và 1,90 × 1,20 mm. Kiểm tra một kênh trước khi nhân chín.
- **Bảo vệ đầu ra** — [Loại 1.5KE36A, rà cả F1 và bảo vệ bình](4x4-phan-tich-phase-1.md#tvs-và-xung-chuyển-mạch). Chưa có mã bảo đảm kẹp dưới 50 V qua dải đã xét. Thử nghiệm giới hạn dòng trước khi ghép dàn.
- **Layout**. Bản thử 175 × 87 mm có đoạn gate S31, S32, S33 ở B.Cu. Kiểm tra lại cả chín vòng gate và đường hồi source. Rà 44 cảnh báo in lụa và 99 cảnh báo đối chiếu schematic–PCB sau khi đồng bộ lại.

## Lộ trình sáu phase

| Phase | Nội dung thiết kế sau P6 |
|---|---|
| [1. Tính toán](4x4-phan-tich-phase-1.md) | Điện áp và dòng của dàn, tự nung của cặp ST, giới hạn nhiệt của diode và dải đo của module. |
| [2. Kiến trúc và BOM](4x4-phase-2.md) | Sơ đồ khối, số lượng linh kiện, hai cách kích VOM và điều kiện dùng chung mass. |
| [3. Chân và kết nối](4x4-phase-3.md) | Chín bit, GPIO, nút của từng khóa, bốn cấu hình chuẩn và giao diện module. |
| [4. Quy tắc PCB](4x4-phase-4.md) | Phân nhóm đường dòng, tổn hao đồng, vòng gate, vùng tỏa nhiệt và ranh giới mass. |
| [5. Sơ đồ nguyên lý](4x4-phase-5.md) | Cách nối 16 tấm, một kênh mẫu, đường đo, bảo vệ và điểm đo theo chức năng. |
| [6. Bố trí và thử mẫu](4x4-phase-6.md) | Phân vùng bo không có tản rời, điều kiện thu nhỏ và tiêu chí kiểm tra mẫu. |

**Kết quả cũ của P6** — Đã lập [kiến trúc và BOM](4x4-phase-2.md) và [bảng kiểm footprint](4x4-project-log.md#bảng-kiểm-footprint-phase-2). Theo yêu cầu của nhóm, các phép đo và điều kiện nghiệm thu Phase 1 được giữ mở tại [P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp). [Bảng 44 chân và 108 net](4x4-phase-3.md) đã qua kiểm thử phần mềm. [Quy tắc đi dây](4x4-phase-4.md) đã qua kiểm thử trên hai bo tạm. [Schematic và PCB](4x4-phase-5.md) khớp 508 pad điện. [Phase 6](4x4-phase-6.md) đã đi hết 373 kết nối, DRC sạch sau đổ đồng. Cần xác nhận cơ khí, stackup và bảo vệ trước khi làm mẫu. [Quy trình thử](phase6/kiem-thu.md) chưa chạy trên phần cứng.
