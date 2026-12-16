# Project Log — Hệ thống Tái cấu hình Dàn Pin Mặt Trời 4×4 (Dynamic PV Array Reconfiguration) trên KiCad 10

## 15/12/2026 · Phase 6 · P10 trên nền PhucPhan

**Đã bố trí và đi dây bản rà soát.** [Hồ sơ hiện hành](../docs/pcb/p10/README.md) cập nhật các quyết định bên dưới về kích thước, diode, mạch gate, shunt và GPIO. Mốc gốc là `2ac185e`. Giữ R8, R9 để đối chiếu.

- **Cơ khí.** Khung 125 × 95 mm còn 78,30 mm giữa hai vùng M3 trong khi tám KF301 cần ít nhất 85,28 mm. [Hai lần thử](../docs/pcb/p10/trial-125.csv) ghi 57 và 43 cặp chồng vùng lắp. Xoay diode vẫn vướng bốn góc và các hàng khóa. Đã mở lên 150 × 150 mm theo chỉ đạo, giữ bo góc R3, bốn M3, hai lớp đồng 70 µm. Xem [bảng tọa độ](../docs/pcb/p10/assembly-map.csv).
- **Điện.** [Sơ đồ](PV_Reconfig_4x4.kicad_sch) và [kênh lặp](Switch_Channel.kicad_sch) dùng STPS10L60D, INA228 R005, Rg 10 Ω và Cgs 1 nF, kích VOM qua 180 Ω. Hàng 1 ở PV+, S11 bit 8, S33 bit 0. SDA/SCL trên GPIO8/9, ALERT tạm trên GPIO15. USB riêng cho ESP32. NT1 nối mass logic với PV−. TP4–TP7 chuyển xuống mặt dưới để tránh DevKit che pad.
- **Kiểm.** [BOM](../docs/pcb/p10/bom.csv) có 142 vị trí. [ERC](../docs/pcb/p10/erc.rpt) 0 lỗi, 0 cảnh báo. [DRC](../docs/pcb/p10/check.rpt) 0 lỗi, 0 hở, 0 sai khác sơ đồ. [Bộ kiểm P10](../docs/pcb/p10/verify.py) khớp 512 mã. Script trong `scripts/` là bản cũ cho Tier 1.
- **Còn mở.** Luật đường chính 6 mm cũng áp dụng cho nhánh đo cao trở và nối NT1. Giữ sáu cảnh báo trên hai nhánh này để rà mass và VBUS. Chưa kiểm chứng mẫu thật, nhiệt, xung hay khả năng cắt DC. F1, D50 vẫn HOLD. Chưa duyệt gia công.

## Nhật ký nền trước P10

> **Tệp quản lý ngữ cảnh & kỹ thuật trung tâm** — Mọi quyết định thiết kế, giả định, công thức tính toán, kết quả trung gian, danh sách linh kiện và nhật ký sự cố qua 6 giai đoạn đều được lưu trữ đầy đủ tại đây để đảm bảo tính đồng nhất xuyên suốt dự án.

---

## Tổng quan Quyết định Thiết kế Nền tảng (Đã chốt qua bước `/grill-me`)

| Hạng mục | Quyết định đã chốt | Tác động chính |
| :--- | :--- | :--- |
| **Kiến trúc chuyển mạch** | **9 khóa nối ngang (cross-tie)** trên ma trận 4S4P cố định (4 chuỗi 4S đấu cố định trên PCB; 9 cặp MOSFET back-to-back = **18 MOSFET**). | Tạo đủ 4 cấu hình SP, BL, HC, TCT; tối ưu diện tích PCB, tổn hao dẫn và số chân GPIO. |
| **Bảo vệ dàn pin trên PCB** | **Bắt buộc lắp đủ 16 diode bypass Schottky `1N5822`** (1 diode song song mỗi tấm) + **1 cầu chì tổng** + **1 diode TVS chống xung đầu ra** (không dùng diode chặn chuỗi). | Chống hot-spot triệt để khi che bóng cục bộ, bảo vệ xung quá áp cho MOSFET 60V và INA228 85V, tránh sụt áp 0.4–0.5V ở mỗi chuỗi. |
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
- **Mục tiêu:** Xây dựng nền tảng lý thuyết cho ma trận PV 4×4 (SP, TCT, BL, HC); tính toán toàn bộ thông số điện áp/dòng điện/công suất (theo đỉnh đo thực tế $V_{oc,\max} = 8.55\text{ V}$, $I_{sc,\max} = 2.60\text{ A}$/tấm và biên độ thiết kế bảo thủ $I_{sc} = 2.70\text{ A}$/tấm); tính toán chi tiết cảm biến **INA228 shunt R015 ($0.015\,\Omega$)**; đánh giá tương thích **bộ sạc PWM Suoer 30A (hệ 12V)**; kiểm tra sâu **nhiệt độ MOSFET theo $R_{DS(on)}(T_j)$**, **động học kích Gate với `VOM1271T`** và **rủi ro ghép tụ Miller**; tổng hợp tài liệu học thuật có thật.
- **Trạng thái:** **Đã chốt (Tier 1 ~125×95 mm, PCB 2 lớp đồng 2oz, 30 linh kiện phụ SMD 1206)** (Đã hoàn tất toàn bộ tính toán, mô phỏng LTspice 3 khối & ghi log Phase 1; đã chuyển sang Phase 2).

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
| Dòng ngắn mạch cực đại 1 tấm *(Đo thực tế)* | $I_{sc,\max,1}$ | **$2.60\text{ A}$** | **Đo thực tế khi nắng mạnh đỉnh**; trong bảng quét tải bức xạ trung bình đạt $2.00\text{--}2.28\text{ A}$ |
| Dòng ngắn mạch thiết kế bảo thủ 1 tấm | $I_{sc,1,\text{des}}$ | **$2.70\text{ A}$** | **Biên độ thiết kế bảo thủ** ($+3.8\%$ trên đỉnh đo $2.60\text{ A}$, $1.08 \times I_{mp,1}$) để dự phòng sai số đo & nhiệt độ cho PCB/MOSFET |
| Nhiệt độ môi trường thiết kế | $T_a$ | **$40^\circ\text{C}$** | Bảo thủ cho môi trường thí nghiệm ngoài trời/trong hộp tại Việt Nam |

**Tính toán toàn dàn 4S4P (Theo biên độ thiết kế bảo thủ vs. Số liệu đo thực tế 1 tấm):**
- Điện áp hở mạch cực đại chuỗi 4S:
  $$V_{oc,4S,\max} = 4 \times 8.55\text{ V} = \mathbf{34.20\text{ V}} \qquad (\text{Đỉnh đo thực tế tấm mát/nắng mạnh; bảng quét 11 điểm: } 4 \times 8.22 = \mathbf{32.88\text{ V}})$$
- Điện áp điểm công suất cực đại chuỗi 4S:
  $$V_{mp,4S,\text{nom}} = 4 \times 6.0\text{ V} = \mathbf{24.00\text{ V}} \qquad (\text{Bảng quét 11 điểm tại MPP: } 4 \times 4.68 = \mathbf{18.72\text{ V}})$$
- Dòng ngắn mạch cực đại 4P:
  $$I_{sc,4P,\text{design}} = 4 \times 2.70\text{ A} = \mathbf{10.80\text{ A}} \qquad (\text{Đỉnh đo thực tế nắng mạnh: } 4 \times 2.60 = \mathbf{10.40\text{ A}};\text{ bảng tải: } \mathbf{9.12\text{ A}})$$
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
| 11 | 1.79 | 8.22 | 2.28 | 3.67 | 1.93 | 1.90 | 7.08 | 0.378 | Hợp lệ (đỉnh bảng tải: $I_{sc}=2.28\text{ A}$, $V_{oc}=8.22\text{ V}$) |
| **Đỉnh đo** | **Hở / Chập** | **8.55** | **2.60** | — | — | — | — | — | **Đỉnh đo thực tế bổ sung (nắng mạnh / tấm mát):** $V_{oc,\max}=\mathbf{8.55\text{ V}}$, $I_{sc,\max}=\mathbf{2.60\text{ A}}$ |

**Nhận xét kỹ thuật từ bộ số liệu đo thực tế:**
1. **Khung thông số đo thực tế:**
   - **Đỉnh đo thực tế ($V_{oc,\max}, I_{sc,\max}$):** Khi tấm pin ở điều kiện mát và nắng mạnh đỉnh, thông số đo thực tế đạt **$V_{oc,\max} = 8.55\text{ V}$/tấm ($34.20\text{ V}$ cho 4S)** và **$I_{sc,\max} = 2.60\text{ A}$/tấm ($10.40\text{ A}$ cho 4P)**. Kết quả này cực kỳ nhất quán về mặt vật lý (hệ số nhiệt âm $\beta_{Voc} \approx -0.3\text{ đến }-0.4\%/^\circ\text{C}$ làm $V_{oc}$ tăng $+0.33\text{ V}$ khi mát hơn $10\text{--}15^\circ\text{C}$, còn bức xạ nắng đỉnh cao hơn $\approx 14\%$ so với lúc đo bảng tải đẩy $I_{sc}$ từ $2.28\text{ A}$ lên $2.60\text{ A}$).
   - **Trong bảng quét 11 điểm tải (tấm ấm & bức xạ trung bình):** $V_{oc} = 7.90\text{--}8.22\text{ V}$ (TB $8.07\text{ V}$), $I_{sc} = 2.00\text{--}2.28\text{ A}$ (TB $2.09\text{ A}$), $P_{mp} = 7.63\text{ W}$ tại $V_{mp} = 4.68\text{ V}, I_{mp} = 1.63\text{ A}$. Hệ số lấp đầy $FF \approx 0.457$ và điện trở nối tiếp nội $R_s \approx \frac{7.05 - 6.07}{1.17 - 0.69} \approx 2.04\,\Omega$. *(Khi bức xạ đạt đỉnh $I_{sc}=2.60\text{ A}$, dòng MPP ước tính tỷ lệ lên $I_{mp,1} \approx 2.0\text{--}2.2\text{ A} \Rightarrow I_{mp,4P} \approx 8.0\text{--}8.8\text{ A}$).*
2. **Chiến lược thiết kế kép (Giữ chặt biên độ an toàn phần cứng):**
   - **Điện áp:** Khóa chặt $V_{oc,4S,\max} = \mathbf{34.20\text{ V}}$ (giá trị đỉnh thực tế khi mát + nắng mạnh) làm chuẩn bắt buộc cho chọn MOSFET ($V_{DSS} \ge 60\text{ V}$), TVS **`1.5KE43A`** ($V_{RWM} = 36.80\text{ V} > 34.20\text{ V}$, còn dư $2.60\text{ V}$ không rò dòng) và biên độ `VBUS` của `INA228` ($85\text{ V}$, dư $2.49\times$).
   - **Dòng điện:** Đỉnh đo thực tế **$I_{sc,\max} = 2.60\text{ A}$/tấm ($10.40\text{ A}$ cho 4P)** đã rất sát khung thiết kế bảo thủ **$2.70\text{ A}$/tấm ($10.80\text{ A}$ cho 4P, dư $+3.8\%$)** — khẳng định việc giữ khung $2.70\text{ A}$ / $10.80\text{ A}$ để định cỡ cầu chì **`15A`** ($1.25 \times 10.40 = 13.0\text{ A}$) và đường đồng PCB là hoàn toàn xác đáng! Đối chiếu các điểm vận hành tại đỉnh đo thực tế $2.60\text{ A}$:
   - **MOSFET `STP55NF06L` (không tản nhiệt, $T_a = 40^\circ\text{C}$):** Tại dòng khóa biên thực đo $2.60\text{ A}$ $\Rightarrow P_1 = 0.153\text{ W}$, $P_{\text{pair}} = 0.307\text{ W}$, $\Delta T = 9.6^\circ\text{C} \Rightarrow T_j = \mathbf{49.6^\circ\text{C}}$; tại khóa giữa xấu nhất thực đo $2 \times 2.60 = \mathbf{5.20\text{ A}}$ $\Rightarrow P_1 = 0.719\text{ W}$, $P_{\text{pair}} = 1.438\text{ W}$, $\Delta T = 44.9^\circ\text{C} \Rightarrow \mathbf{T_j = 84.9^\circ\text{C}}$ (vẫn rất an toàn, dư $> 90^\circ\text{C}$ dưới $175^\circ\text{C}$; gắn thêm tản nhiệt nhôm mini hạ còn **$55.8^\circ\text{C}$**).
   - **CẢNH BÁO QUAN TRỌNG cho `INA228 R015` (`ADCRANGE = 0`, `SHUNT_CAL = 4096`):** Tại ngắn mạch đo cực đại mới (**$10.40\text{ A}$**) $\Rightarrow V_{\text{shunt}} = \mathbf{156.00\text{ mV}}$ (**$95.21\%$** thang $\pm 163.84\text{ mV}$, **chỉ còn dư $0.52\text{ A}$** dưới trần ADC $10.92\text{ A}$!), $P_{\text{shunt}} = \mathbf{1.622\text{ W}}$ (**$81.1\%$** định mức 2W, vượt nhẹ mốc 10A liên tục của module chuẩn Adafruit!). Ở trạng thái nạp thực tế (MPP/Bulk $8.0\text{--}9.5\text{ A}$, $P_{\text{shunt}} \approx 0.96\text{--}1.35\text{ W}$), shunt R015 vẫn hoạt động được nếu hàn đúng trở 2512 $\ge 2\text{ W}$ kèm tản nhiệt đồng rộng — nhưng nếu chạy nắng đỉnh kéo dài sát $10\text{ A}$, khuyến nghị cân nhắc dự phòng đổi điện trở shunt sang **`R010` ($0.010\,\Omega$, FS $\pm 16.38\text{ A}$, $P = 1.08\text{ W}$)**.
   - **Sạc PWM Suoer 30A (hệ 12V):** Vì $V_{mp,4S,\text{đo}} = 4 \times 4.68 = \mathbf{18.72\text{ V}}$ (thay vì $24.0\text{ V}$ lý tưởng), khi sạc PWM ghim áp xuống $13.5\text{ V}$ ($3.38\text{ V}$/tấm, công suất $\approx 6.7\text{ W}$/tấm $\Rightarrow 107\text{ W}$ toàn dàn so với $122.1\text{ W}$), **tổn hao ghim áp PWM thực tế giảm mạnh chỉ còn $\approx 12\text{--}15\%$** (so với $41.5\%$ ở mô hình lý tưởng 24V)! Tuy nhiên, **$V_{oc,4S,\max} = 34.20\text{ V}$** (khi tấm mát, nắng mạnh và ắc quy đầy hở mạch) vẫn vượt mức khuyến cáo $23\text{--}25\text{ V}$ ở chế độ 12V và cảnh báo Dương chung (`PV+ = BAT+`) vẫn giữ nguyên.

---

### B. Lý thuyết Ma trận 4×4 (SP, TCT, BL, HC) & Số lượng Khóa chuyển mạch

Ký hiệu ma trận tấm pin $P_{r,c}$ với hàng $r \in \{1, 2, 3, 4\}$ (từ đáy nối `PV-` lên đỉnh nối `PV+_ARRAY`) và cột $c \in \{1, 2, 3, 4\}$.
- Trong mỗi cột $c$, 4 tấm nối tiếp cố định trên PCB tạo thành 3 nút trung gian:
  - $N_{1,c} = P_{1,c}^+ = P_{2,c}^-$ (điện thế danh định $\approx 6\text{--}8.55\text{ V}$ so với `PV-`)
  - $N_{2,c} = P_{2,c}^+ = P_{3,c}^-$ (điện thế danh định $\approx 12\text{--}17.10\text{ V}$ so với `PV-`)
  - $N_{3,c} = P_{3,c}^+ = P_{4,c}^-$ (điện thế danh định $\approx 18\text{--}25.65\text{ V}$ so với `PV-`)
- Số lượng khóa chuyển mạch nối ngang hai chiều cần thiết:
  $$N_{sw} = (m - 1)(n - 1) = (4 - 1)(4 - 1) = \mathbf{9\text{ khóa}}$$
  Ký hiệu $S_{k,j}$ nối giữa nút $N_{k,j}$ và nút $N_{k,j+1}$ với $k \in \{1,2,3\}$ (tầng hàng) và $j \in \{1,2,3\}$ (khe cột giữa cột $j$ và $j+1$).
- Mỗi khóa $S_{k,j}$ gồm **2 MOSFET kênh N đấu ngược lưng kiểu Common-Source** ($S_1 \equiv S_2$, $G_1 \equiv G_2$, $D_1 = N_{k,j}$, $D_2 = N_{k,j+1}$) $\Rightarrow$ Tổng số MOSFET: **$9 \times 2 = 18$ MOSFET**.

#### Mô tả Trực quan Bài toán "Điện áp nổi" (*Floating Node*) $\rightarrow$ Kết luận Dùng Back-to-Back MOSFET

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
   - **Điện tích cổng nhân đôi:** $Q_{g,\text{pair}} = 2 \cdot Q_g = 89\text{ nC}$ $\Rightarrow$ chọn `STP55NF06L` ($Q_g$ nhỏ, $t_{on,\text{typ}} = 5.93\text{ ms}$); nối thẳng chân `4 (+)` của `VOM1271T` tới cả 2 cực Gate `G1, G2` bằng dây cực ngắn, đối xứng (đã lược bỏ cả `C_gs` và `R_g` phía Gate để tối giản tối đa phần cứng đồ án).
   - **Cách điện lưng TO-220:** Hai lưng kim loại là `D1` và `D2` khác điện thế $\Rightarrow$ tuyệt đối dùng tản nhiệt riêng từng con (hoặc lót mica cách điện).
   - **Giảm diện tích vòng kích Gate:** Đường `GATE_kj` (`F.Cu`) bắt buộc đi chồng khít ngay trên đường hồi `SRC_kj` (`B.Cu`) để triệt tiêu điện cảm ký sinh $L_{\text{loop}}$.

#### Mô hình Tổng thể Ma trận 4×4 (16 tấm pin, 16 Diode Bypass, 9 Khóa hai chiều & Khối Đo/Bảo vệ)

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

#### Minh họa Trực quan 4 Cấu hình (SP, BL, HC, TCT) trên cùng Ma trận 9 Khóa

```text
     Ký hiệu:  ═══ : Khóa đóng (ON)     ··· : Khóa mở (OFF)

     1) SP (Series-Parallel — 0 khóa ON)               2) BL (Bridge-Linked — 4 khóa ON)
     PV+ ────┬───────┬───────┬───────┬                 PV+ ────┬───────┬───────┬───────┬
           [P41]   [P42]   [P43]   [P44]                     [P41]   [P42]   [P43]   [P44]
             ● ····· ● ····· ● ····· ●  (Tầng 3)               ● ····· ●═══════● ····· ●  (S32 ON)
           [P31]   [P32]   [P33]   [P34]                     [P31]   [P32]   [P33]   [P34]
             ● ····· ● ····· ● ····· ●  (Tầng 2)               ●═══════● ····· ●═══════●  (S21, S23 ON)
           [P21]   [P22]   [P23]   [P24]                     [P21]   [P22]   [P23]   [P24]
             ● ····· ● ····· ● ····· ●  (Tầng 1)               ● ····· ●═══════● ····· ●  (S12 ON)
           [P11]   [P12]   [P13]   [P14]                     [P11]   [P12]   [P13]   [P14]
     PV- ────┴───────┴───────┴───────┴                 PV- ────┴───────┴───────┴───────┴

     3) HC (Honey-Comb — 3 khóa ON chuẩn lục giác*)    4) TCT (Total-Cross-Tied — 9 khóa ON)
     PV+ ────┬───────┬───────┬───────┬                 PV+ ────┬───────┬───────┬───────┬
           [P41]   [P42]   [P43]   [P44]                     [P41]   [P42]   [P43]   [P44]
             ● ····· ●═══════● ····· ●  (S32 ON)               ●═══════●═══════●═══════●  (Tất cả ON)
           [P31]   [P32]   [P33]   [P34]                     [P31]   [P32]   [P33]   [P34]
             ● ····· ● ····· ● ····· ●  (Tầng 2 OFF)           ●═══════●═══════●═══════●  (Tất cả ON)
           [P21]   [P22]   [P23]   [P24]                     [P21]   [P22]   [P23]   [P24]
             ●═══════● ····· ●═══════●  (S11, S13 ON)          ●═══════●═══════●═══════●  (Tất cả ON)
           [P11]   [P12]   [P13]   [P14]                     [P11]   [P12]   [P13]   [P14]
     PV- ────┴───────┴───────┴───────┴                 PV- ────┴───────┴───────┴───────┴
     (*Biến thể HC 5 khóa: bật S31, S33, S22, S11, S13 — cấu hình linh hoạt bằng bitmask trong firmware)
```

#### Cấu trúc Chi tiết 1 Khóa hai chiều $S_{k,j}$ (Back-to-Back MOSFET + `VOM1271T`)

```text
   Phía ESP32-S3 (3.3V)            Cách ly quang 3750Vrms                Phía nút nổi PV (6V – 25.65V)
  ────────────────────────      ────────────────────────────      ───────────────────────────────────────────────
                                                                          GATE_kj (đi lớp F.Cu)
  GPIO_kj ─┬─[R_LED 180Ω]──────────► 1 (+) ┌──────────────┐ 4 (+) ───────────┬────────────────────────┐
           │                               │   VOM1271T   │  (F.Cu)          │  (nối trực tiếp,       │
           └─[R_stat 1kΩ]─►|─┐             │ LED ──►  PV  │                  │   ngắn & đối xứng)     │
               (LED báo)     │             │        & JFET│                  │                        │
                             │       2 (-) │       FastOff│ 3 (-)            ▼ G1                  G2 ▼
                             │         │   └──────────────┘  (B.Cu)      ┌───────┐                ┌───────┐
                             └────┬────┘                       │         │  Q1   │                │  Q2   │
                                  ▼                            │         │STP55NF│ (Body diodes   │STP55NF│
                              GND_LOGIC                        │         │  06L  │  đối lưng nhau)│  06L  │
                                                               │         └─┬───┬─┘                └─┬───┬─┘
                                                               │        D1 │   │ S1              S2 │   │ D2
                                                               │           │   └─────────●──────────┘   │
                                                               │           │             │ (Source      │
                                                               └───────────┼─────────────┘  chung)      │
                                                                SRC_kj     ▼                            ▼
                                                             (lớp B.Cu)  N_k,j                       N_k,j+1
```

**Bảng chân trị 9 khóa chuyển mạch cho 4 cấu hình chuẩn 4×4:**

| Cấu hình | Mô tả cấu trúc liên kết | Tầng 3 ($S_{3,1}, S_{3,2}, S_{3,3}$) | Tầng 2 ($S_{2,1}, S_{2,2}, S_{2,3}$) | Tầng 1 ($S_{1,1}, S_{1,2}, S_{1,3}$) | Số khóa ON |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **SP** (Series-Parallel) | 4 chuỗi độc lập song song, không liên kết ngang | `0, 0, 0` | `0, 0, 0` | `0, 0, 0` | **0** |
| **BL** (Bridge-Linked) | Các cầu chỉnh lưu 2×2 đan xen so le giữa các khe cột | `0, 1, 0` | `1, 0, 1` | `0, 1, 0` | **4** |
| **HC** (Honey-Comb — chuẩn lục giác 6 tấm) | Các ô lục giác (3 nối tiếp × 2 song song) dịch tầng so le | `0, 1, 0` | `0, 0, 0` | `1, 0, 1` | **3** |
| **HC** *(Biến thể 5 khóa trong một số tài liệu 4×4)* | Đảo pha của BL (nhiều liên kết biên hơn) | `1, 0, 1` | `0, 1, 0` | `1, 0, 1` | **5** |
| **TCT** (Total-Cross-Tied) | Liên kết ngang toàn bộ các nút cùng hàng | `1, 1, 1` | `1, 1, 1` | `1, 1, 1` | **9** |

> *Ghi chú thiết kế:* Vì cả 9 khóa được điều khiển độc lập từ 9 GPIO của ESP32-S3, sự khác biệt giữa quy ước HC 3 khóa (ô lục giác chuẩn Wang & Hsu 2011) và HC 5 khóa chỉ là một hằng số bitmask 9-bit trong firmware — **không ảnh hưởng đến phần cứng PCB**.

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

   - **Chứng minh tính toán chọn mức an toàn $V_{DSS} \ge 60\text{ V}$ cho MOSFET (từ 4 tiêu chuẩn vật lý – kỹ thuật độc lập):**
     1. **Tiêu chuẩn 1 — Biên độ giảm tải điện áp (*Voltage Derating* chuẩn công nghiệp, $k_V = 1.6\text{--}1.7\times$):**
        - Xét điện áp hở mạch cực đại chuỗi 4S ($V_{oc,4S,\max} = 34.20\text{ V}$, có thể tăng thêm $\approx +5.25\%$ lên **$36.00\text{ V}$** nếu trời lạnh sâu hơn $15^\circ\text{C}$ theo $\beta_{Voc} \approx -0.35\%/^\circ\text{C}$).
        - Quy tắc điện tử công suất chỉ khai thác tối đa $60\text{--}65\%$ định mức $V_{DSS}$ để chống lão hóa và quá độ:
          $$V_{DSS,\text{req1}} = k_V \cdot V_{oc,4S,\max} = (1.6 \dots 1.7) \times 34.20\text{ V} = \mathbf{54.72\text{ V} \dots 58.14\text{ V}} \implies \text{Chọn cấp thương mại } \mathbf{60\text{ V}}$$
     2. **Tiêu chuẩn 2 — Xung quá áp cảm ứng đường dây ($L \cdot di/dt$) khi đóng/ngắt tải:**
        - *Bản chất vật lý (vì sao mạch không gắn cuộn cảm vẫn dùng công thức cuộn cảm $V = L \cdot \frac{\Delta I}{\Delta t}$):* Mọi sợi dây dẫn và đường mạch PCB có dòng điện chạy qua đều sinh ra từ trường bao quanh, tự nhiên hoạt động như một **cuộn cảm ký sinh** (*parasitic inductance*) nối tiếp với dàn pin. Một vòng dây đi–về thông thường có điện cảm ký sinh khoảng $0.8\text{--}1.2\,\mu\text{H/m}$ (2 sợi đi càng tách rộng thì diện tích vòng từ trường càng lớn, $L_{\text{wire}}$ càng cao). Với dàn 4×4 (32 dây từ 16 tấm pin về PCB, tổng chiều dài vòng dẫn $l \approx 3\text{--}4\text{ m}$), đường dây mang sẵn $L_{\text{wire}} \approx 3\text{--}5\,\mu\text{H}$ (lấy trị số điển hình $4\,\mu\text{H}$).
        - *Cơ chế phát sinh xung (hiện tượng "búa nước" điện từ):* Ở chế độ DC ổn định, $\frac{\Delta I}{\Delta t} = 0 \implies V_{\text{spike}} = 0\text{ V}$ nên điện cảm dây gần như "tàng hình". Nhưng khi MOSFET bộ sạc PWM Suoer cắt đột ngột dòng $I = 10.80\text{ A}$ trong $t_f \approx 2\,\mu\text{s}$ (hoặc khi rút cọc tải/ngắt khóa nhanh), năng lượng từ trường đang tích trữ dọc dây $W = \frac{1}{2} L_{\text{wire}} I^2$ sụp đổ tức thời; theo định luật Faraday–Lenz, nó sinh ra sức điện động tự cảm **cùng chiều với nguồn** cộng chồng lên điện áp dàn pin:
          $$V_{\text{spike}} = L_{\text{wire}} \cdot \frac{\Delta I}{\Delta t} \approx 4\,\mu\text{H} \times \frac{10.80\text{ A}}{2\,\mu\text{s}} = \mathbf{21.6\text{ V}}$$
          $$V_{\text{peak}} = V_{oc,4S,\max} + V_{\text{spike}} = 34.20 + 21.6 = \mathbf{55.8\text{ V}} \quad (< 60\text{ V, nhưng đánh thủng ngay MOSFET 40V!})$$
        - *Khuyến nghị thi công giảm $L_{\text{wire}}$:* Đi sát hoặc **xoắn đôi** (*twisted pair*) từng cặp dây `+`/`-` của mỗi tấm pin và cặp dây tổng `PV+`/`PV-` tới bộ sạc để từ trường 2 dây ngược chiều tự triệt tiêu (giảm $L_{\text{wire}}$ xuống còn $\approx 0.3\text{--}0.5\,\mu\text{H/m}$, giảm biên độ $V_{\text{spike}}$ 2–3 lần), kết hợp đặt Diode TVS `1.5KE43A` sát domino đầu ra để xả nhanh năng lượng $\frac{1}{2} L_{\text{wire}} I^2$.
     3. **Tiêu chuẩn 3 — Phối hợp cách điện bắt buộc với Diode TVS bảo vệ `1.5KE43A` *(Điều kiện chặt nhất)*:**
        - Để diode TVS **không rò dòng** ở điện áp hở mạch $34.20\text{ V}$ (và trời lạnh $36.0\text{ V}$), mã TVS thương mại nhỏ nhất đạt yêu cầu là **`1.5KE43A`** có $V_{RWM} = 36.80\text{ V}$, bắt đầu đánh thủng ở $V_{BR,\min} = 40.90\text{ V}$ và có **điện áp ghim cực đại $V_{C,\max} = 59.30\text{ V}$** (tỷ số ghim $V_C / V_{RWM} = 1.61$).
        - Để TVS cắt được xung **TRƯỚC KHI** MOSFET bị đánh thủng tuyết lở, bắt buộc thỏa mãn điều kiện phối hợp bảo vệ:
          $$V_{DSS,\text{MOSFET}} > V_{C,\max}(\text{1.5KE43A}) = \mathbf{59.30\text{ V}} \implies \mathbf{V_{DSS} \ge 60\text{ V}}$$
          *(MOSFET 40V bị chết trước cả ngưỡng mở $V_{BR} = 40.9\text{ V}$ của TVS; MOSFET 55V như `IRLZ44N` vẫn nằm dưới đỉnh ghim cực đại $59.3\text{ V}$ nên chỉ dùng làm phương án dự phòng khi hết hàng 60V).*
     4. **Tiêu chuẩn 4 — Tối ưu $R_{DS(on)}$ & Chi phí (Tại sao dừng ở 60V chứ không tăng lên 100V?):**
        - Trong vật lý MOSFET Silicon, điện trở dẫn tăng theo lũy thừa của áp đánh thủng: $R_{DS(on)} \propto V_{DSS}^{2.5}$ (tăng từ 60V lên 100V làm $R_{DS(on)}$ tăng lý thuyết tới $(100/60)^{2.5} \approx 3.59\times$). Thực tế ở cùng tầm giá ~10k VNĐ, `IRL540N` (100V) có $R_{DS(on)} = 53\,\text{m}\Omega$ (gấp $2.65\times$ so với `STP55NF06L` $20\,\text{m}\Omega$) dẫn tới **thermal runaway** ở $5.4\text{ A}$. Ngược lại, hạ từ 60V (`STP55NF06L`) xuống 55V (`IRLZ44N`) cũng không rẻ hơn đáng kể tại thị trường VN (cùng ~7–12k VNĐ/con). Do đó **$60\text{ V}$ là điểm tối ưu tuyệt đối** giữa an toàn phối hợp TVS, suy hao dẫn thấp và chi phí.

2. **Dòng điện liên tục cực đại qua 1 khóa khi ON:**
   - Xét bất kỳ lát cắt dọc chia 4 cột thành $k$ cột bên trái và $(4-k)$ cột bên phải:
     - **Khóa biên ($S_{k,1}$ và $S_{k,3}$, $k=1$ hoặc $3$):** Dòng chuyển hướng tối đa qua 1 nút biên bị chặn bởi dòng của 1 cột ngoài cùng $\Rightarrow I_{sw,\text{outer},\max} = 1 \times I_{sc,1} = \mathbf{2.70\text{ A}}$ *(đỉnh đo thực tế: $2.60\text{ A}$)*.
     - **Khóa giữa ($S_{k,2}$, $k=2$, giữa cột 2 và cột 3):** Trong kịch bản che bóng bàn cờ cực đoan nhất (cột 1–2 bị che nửa trên, sáng nửa dưới; cột 3–4 sáng nửa trên, bị che nửa dưới), toàn bộ dòng 2 cột trái dồn qua khóa giữa sang 2 cột phải:
       $$I_{sw,\text{mid},\max} = \min(2, 4-2) \times I_{sc,1} = 2 \times 2.70\text{ A} = \mathbf{5.40\text{ A}} \qquad (\text{Đỉnh đo thực tế: } 2 \times 2.60 = \mathbf{5.20\text{ A}})$$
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
     • 6 khóa biên (S_k,1 và S_k,3 — lát cắt 1|3): I_max = 1 × I_sc = 2.70A  (đỉnh đo: 2.60A ==> T_j = 49.6°C)
     • 3 khóa giữa (S_k,2 — lát cắt 2|2, nặng nhất): I_max = 2 × I_sc = 5.40A  (đỉnh đo: 5.20A ==> T_j = 84.9°C)
```
3. **Bảo vệ dàn pin (16 Diode Bypass, Cầu chì tổng, TVS):**
   - **16× Diode Bypass Schottky (`1N5822` — 40V, 3A, DO-201AD, gắn dựng đứng tiết kiệm diện tích):** Khi 1 tấm bị che hoàn toàn ở chế độ SP, diode bypass dẫn toàn bộ dòng chuỗi:
     - *Tại đỉnh đo thực tế ($I_{sc,\max,\text{đo}} = 2.60\text{ A}$, $V_F \approx 0.50\text{ V}$):*
       $$P_{\text{diode,đo}} = 0.50 \times 2.60 = \mathbf{1.30\text{ W}} \quad \Longrightarrow \quad \Delta T \approx 1.30 \times 30 = \mathbf{39.0^\circ\text{C}}, \quad T_j \approx \mathbf{79.0^\circ\text{C}} \ll 125^\circ\text{C}$$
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
| Tỷ lệ sử dụng dải ADC tại dòng đo thực tế ($I_{mp,4P} = 6.52\text{ A}$ / $I_{sc,4P,\text{đỉnh}} = 10.40\text{ A}$) | **$59.69\%$** ($97.8\text{ mV}$) / **$95.21\%$** ($156.0\text{ mV}$) | **Bão hòa ($>380\%$)** |
| Tỷ lệ sử dụng dải ADC tại biên độ bảo thủ ($I_{sc,4P,\text{design}} = 10.80\text{ A}$) | **$98.88\%$** ($162.0\text{ mV}$, chỉ dư $0.12\text{ A}$) | **Bão hòa ($>395\%$)** |
| Độ phân giải dòng toàn thang ($I_{LSB,FS} = I_{FS} / 2^{19}$) | **$20.8333\,\mu\text{A/LSB}$** *(mịn hơn $1.875\times$ so với R002!)* | $5.2083\,\mu\text{A/LSB}$ *(không dùng được)* |

**Kết luận:** **Bắt buộc chốt `ADCRANGE = 0`** ($\pm 163.84\text{ mV} \Rightarrow \pm 10.9227\text{ A}$). Không thể dùng `ADCRANGE = 1` vì sẽ bão hòa ADC ngay tại $2.73\text{ A}$. Điểm cộng lớn của shunt **R015** kết hợp `ADCRANGE = 0` là độ phân giải dòng lên tới **$20.8333\,\mu\text{A/LSB}$** (tận dụng $60\text{--}95\%$ dải ADC ở điều kiện thực đo, mịn hơn $1.875\times$ so với R002 + `ADCRANGE = 1`!), song cần chú ý biên độ chỉ còn dư $0.52\text{ A}$ tại đỉnh ngắn mạch đo thực tế $10.40\text{ A}$.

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
| **MPP bảng tải** ($4 \times 1.63\text{ A}$) | $6.52\text{ A}$ | **$97.80\text{ mV}$** | $59.69\%$ | **$0.638\text{ W}$** | $31.9\%$ | Rất an toàn, ấm nhẹ |
| **Ngắn mạch bảng tải** ($4 \times 2.28\text{ A}$) | $9.12\text{ A}$ | **$136.80\text{ mV}$** | $83.50\%$ | **$1.248\text{ W}$** | $62.4\%$ | An toàn (ấm ~70–85°C nếu kéo dài, dư $1.80\text{ A}$) |
| **Giới hạn định mức module R015** | $10.00\text{ A}$ | $150.00\text{ mV}$ | $91.55\%$ | $1.500\text{ W}$ | $75.0\%$ | Giới hạn liên tục khuyến cáo của Adafruit |
| **Ngắn mạch đo đỉnh nắng mạnh** ($4 \times 2.60\text{ A}$) | **$10.40\text{ A}$** | **$156.00\text{ mV}$** | **$95.21\%$** | **$1.622\text{ W}$** | **$81.1\%$** | **Cảnh báo:** Vượt nhẹ $10\text{ A}$, chỉ dư $0.52\text{ A}$ dưới trần ADC, shunt nóng mạnh nếu kéo dài! |
| **Biên độ bảo thủ** ($4 \times 2.70\text{ A}$) | $10.80\text{ A}$ | **$162.00\text{ mV}$** | **$98.88\%$** | **$1.750\text{ W}$** | **$87.5\%$** | **Cảnh báo:** Rất sát trần ADC ($10.92\text{ A}$) và nóng mạnh nếu chạy liên tục! |

- **Lưu ý triển khai phần cứng cho shunt R015:**
  1. Kiểm tra kỹ trên module thực tế phải là điện trở shunt **SMD 2512 công suất $\ge 2\text{ W}$** (tốt nhất bản 3W; tuyệt đối không dùng bản hàn trở nhỏ 1206 0.5W sẽ cháy khi dòng đạt 6–10 A).
  2. Đặt module INA228 R015 ở khu vực **thoáng khí trên PCB**, đổ vùng đồng rộng (song song 2 mặt `F.Cu`+`B.Cu` nếu dùng 1oz, hoặc 2oz) nối tới 2 chân cọc dòng `VIN+` / `VIN-` để phụ dẫn nhiệt cho điện trở shunt.
  3. Tại chế độ nạp thực tế (MPP / Bulk thường thấp hơn $I_{sc}$ khoảng 10–20%, tức $\sim 8.0\text{--}9.5\text{ A}$, $P_{\text{shunt}} \approx 0.96\text{--}1.35\text{ W}$), shunt R015 vẫn đáp ứng được; tuy nhiên vì đỉnh ngắn mạch đo thực tế nay đã đạt **$10.40\text{ A}$** (chỉ dư $0.52\text{ A}$ dưới trần $10.92\text{ A}$), nếu vận hành nắng gắt kéo dài thấy dòng thường xuyên sát $10\text{ A}$ hoặc chạm trần, khuyến nghị dự phòng đổi điện trở shunt sang **`R010` ($0.010\,\Omega$, toàn thang $\pm 16.38\text{ A}$, giảm 33% nhiệt còn $1.08\text{ W}$)** hoặc **`R005`**.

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
   - $\Rightarrow$ Đây chính là **nguyên nhân trực tiếp bắt buộc PCB phải có**: (1) **layout chồng lớp `F.Cu`/`B.Cu` ngắn & đối xứng** cho đường Gate–Source của cả 9 khóa MOSFET (đã lược bỏ cả tụ $C_{gs,\text{ext}}$ và trở $R_g$ phía Gate để tối giản tối đa mạch đồ án, chạy thí nghiệm ở chế độ Bulk $D=100\%$), và (2) **diode TVS `1.5KE43A`** ($V_{RWM} = 36.8\text{ V}$, $V_C = 59.3\text{ V} < 60\text{ V}$) ngay trên thanh `PV+`–`PV-` để cắt sạch gai quá áp bảo vệ cả MOSFET 60V lẫn `INA228` 85V!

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
- **9 LED báo trạng thái khóa** (LED SMD `1206` đỏ/xanh lá, $V_{F,\text{LED}} \approx 2.0\text{ V}$):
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
| **3. Vòng kích Gate–Source (`L_loop`)** | Nếu 2 Gate nối thẳng nhau không có $R_g$ và dây `GATE`/`SRC` đi vòng rộng ($L_{\text{loop}} \approx 50\text{ nH}$), mạch tạo cộng hưởng $LC$ tần số $f_{\text{ring}} = \frac{1}{2\pi\sqrt{50\text{nH} \times 1.7\text{nF}}} \approx \mathbf{17.3\text{ MHz}}$. | Xung dao động tắt dần (*ringing*) có đỉnh vọt lớn dễ gây lão hóa/đánh thủng oxit Gate ($|V_{GS}|_{\max} = \pm 16\text{ V}$) và biến vòng dây thành **ăng-ten phát nhiễu EMI 15–30 MHz**. |
| **4. Cảm biến `INA228` (I2C) & `ESP32-S3`** | Sóng EMI cao tần từ vòng Gate và xung dòng rò trên thanh `PV-` (nối đơn điểm với `GND_ESP32`) cảm ứng sang bus I2C (`SDA`/`SCL`) và ngõ đo vi sai siêu nhạy ($312.5\text{ nV/LSB}$) của `INA228`. | **Số đo dòng/áp bị gai nhiễu (*spikes*)**, lỗi gói tin **I2C NACK / treo bus**, hoặc **`ESP32-S3` tự reset ngẫu nhiên** khi chạy tải lớn. |

- **Đánh giá kỹ thuật & Quyết định tối giản tối đa cho Đồ án (LOẠI BỎ toàn bộ linh kiện phụ phía Gate: cả `R_gs`, `C_gs` và `R_g`):**
  - *Mức độ nguy hiểm thấp trong ma trận PV 4×4:* Không giống mạch Half-Bridge 400V (nơi kích mở giả gây ngắn mạch nguồn *shoot-through* làm nổ MOSFET ngay lập tức), trong ma trận PV 4×4 việc thoáng hé mở một khóa ngang không gây chập nguồn vì dòng điện được giới hạn tự nhiên bởi dòng ngắn mạch tấm pin ($I_{sc} \le 5.2\text{ A}$). Đồng thời, `VOM1271T` chỉ kích bằng dòng quang điện siêu nhỏ $15\,\mu\text{A}$ (không tự kích hoạt dao động chuyển mạch gắt như driver vài Ampe), còn trên mô phỏng LTspice (`03_miller_coupling_mitigation.asc`) không lắp tụ `C_gs`, đỉnh xung Miller chỉ đạt $\approx 0.64\text{ V}$ (và khi thí nghiệm ở chế độ **Bulk $D = 100\%$**, sạc Suoer không băm xung).
  - *Quyết định thực tế cho đồ án:* Do bo mạch chỉ phục vụ thí nghiệm đồ án (không vận hành liên tục dài hạn 24/7), người dùng quyết định **LOẠI BỎ hoàn toàn cả `9× R_gs`, `18× C_gs` lẫn `18× R_g = 33 Ω`** phía MOSFET — nối thẳng chân `4 (+)` của `VOM1271T` tới hai chân Gate `G1, G2` và chân `3 (-)` tới `S1, S2`. Nhờ đó phía công suất nổi của cả 9 khóa **không còn bất kỳ linh kiện thụ động rời nào** (cắt giảm tổng cộng 45 linh kiện SMD so với cấu hình đầy đủ), giữ nguyên tốc độ đóng nhanh $t_{on,\text{typ}} = 5.93\text{ ms}$ ($E_{on} = 161\text{ mJ}$) và tối đa hóa sự đơn giản khi layout/hàn tay.
  - *Biện pháp bắt buộc duy nhất (miễn phí 100% về linh kiện):*
    1. **Quy tắc Layout chồng lớp chặt chẽ (Phase 4 & 6):** Đặt `VOM1271T` **càng sát giữa 2 MOSFET `Q1, Q2` càng tốt**; đi dây **Gate trên lớp `F.Cu`** thật ngắn, rẽ nhánh chữ T đối xứng tới `G1, G2` và nằm **chồng khít ngay phía trên đường Source return ở lớp `B.Cu`** để nén tối đa điện cảm ký sinh $L_{\text{loop}}$ ($\le 10\text{--}15\text{ nH}$), hạn chế tự kích rung cao tần ngay cả khi không lắp `R_g`.
    2. *(Lưu ý mở rộng cho bản thương mại sau đồ án:* Nếu sau này nâng cấp thành sản phẩm chạy liên tục 24/7 dưới băm xung PWM nặng, chỉ cần bổ sung lại `18× R_g = 33 Ω` (tắt dần $\zeta = 3.04$, dập ringing ~17.3 MHz) và `18× C_gs = 4.7 nF` đặt sát từng chân G–S phía sau $R_g$ — đã kiểm chứng trên LTspice giảm thêm $2.5\times$ đỉnh Miller từ `640 mV` xuống `260 mV` và mức nền giảm $3.9\times$ xuống `145 mV`).

#### 4. Bảng Giải thích Ký hiệu Công thức trong Mục F

| Nhóm | Ký hiệu | Đơn vị | Ý nghĩa vật lý / kỹ thuật |
| :--- | :---: | :---: | :--- |
| **Ngõ vào ESP32-S3 & LED** | $V_{OH}$ | V | Điện áp ngõ ra mức cao (*Output High Voltage*) của chân GPIO ESP32-S3 khi đang cấp tải ($\approx 3.20\text{ V}$). |
| | $V_F$, $I_F$ | V, mA | Điện áp thuận (*Forward Voltage*, $1.40\text{ V}$) và dòng điện thuận ($10.0\text{ mA}$) qua LED hồng ngoại nội của `VOM1271T`. |
| | $R_{LED}$ | $\Omega$ | Điện trở hạn dòng mắc nối tiếp giữa chân GPIO và chân Anode (pin 1) của `VOM1271T` ($180\,\Omega$). |
| | $V_{F,\text{LED}}$, $R_{\text{stat}}$, $I_{\text{stat}}$ | V, $\Omega$, mA | Áp thuận LED báo SMD `1206` ($\approx 2.0\text{ V}$), điện trở hạn dòng ($1.0\text{ k}\Omega$) và dòng nhánh LED báo mắc song song ($1.2\text{ mA}$). |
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
| | $C_{gs}$, $C_{gs,\text{ext}}$ | pF / nF | Điện dung nội Gate–Source ($1595\text{ pF}$) và tụ gốm chống Miller lắp thêm (**đã lược bỏ** khỏi phần cứng đồ án). |
| | $V_{GS(th),\min}$ | V | Điện áp ngưỡng mở tối thiểu của MOSFET ($1.0\text{ V}$ ở $25^\circ\text{C}$, giảm còn $\sim 0.8\text{ V}$ ở $90^\circ\text{C}$). |
| | $dV_{DS}/dt$, $\Delta V_{DS}$ | $\text{V}/\mu\text{s}$, V | Tốc độ biến thiên và biên độ bước nhảy điện áp trên 2 cực Drain–Source khi khóa đang OFF. |
| | $i_{\text{Miller}}$, $V_{GS,\text{Miller}}$ | mA, V | Dòng xung bơm ngược qua $C_{gd}$ vào Gate và điện áp nhiễu cảm ứng lên cực Gate khi gặp bước nhảy $dV_{DS}/dt$. |
| | $R_{g1}$, $R_{g2}$ | $\Omega$ | Điện trở Gate nối tiếp riêng cho `Q1, Q2` (phương án tham khảo $33\,\Omega$ để dập dao động ~17.3 MHz; **đã lược bỏ** khỏi phần cứng đồ án theo yêu cầu tối giản, bù bằng layout ngắn chồng lớp `F.Cu`/`B.Cu`). |
| | $R_{gs}$ | $\Omega$ | Điện trở kéo xuống giữa Gate và Source (**đã loại bỏ hoàn toàn** vì `VOM1271T` dòng $\mu\text{A}$ và có sẵn mạch xả JFET nội). |
| | $L_{\text{loop}}$, $L \cdot di/dt$ | nH, V | Điện cảm ký sinh vòng dây kích Gate–Source trên PCB và xung áp nhiễu cảm ứng khi dòng biến thiên nhanh. |
| | $f_{\text{ring}}$, $R_{\text{crit}}$, $\zeta$ | MHz, $\Omega$, — | Tần số cộng hưởng ký sinh $LC$ vòng Gate ($\approx 17.3\text{ MHz}$ ở $L_{\text{loop}}=50\text{ nH}$), điện trở tắt dần tới hạn vi sai ($21.7\,\Omega$) và hệ số tắt dần lý thuyết khi có $R_g$ ($\zeta = 3.04$). |

---

### G. Tổng hợp Toàn bộ Nguồn Tài liệu Tham khảo & Ghi chú Ứng dụng (Đã xác thực)

Toàn bộ danh mục dưới đây tổng hợp đầy đủ các **bài báo khoa học bình duyệt quốc tế (đã xác thực DOI), Application Note chính hãng, giáo trình nền tảng, tiêu chuẩn kỹ thuật quốc tế và Datasheet linh kiện** đã được tra cứu và dùng làm cơ sở tính toán xuyên suốt dự án:

#### 1. Công trình Nghiên cứu Khoa học Bình duyệt Quốc tế (IEEE / Elsevier)

1. **Velasco-Quesada, G., Guinjoan-Gispert, F., Piqué-López, R., Román-Lumbreras, M., & Conesa-Roca, A. (2009).** *"Electrical PV Array Reconfiguration Strategy for Energy Extraction Improvement in Grid-Connected PV Systems."* **IEEE Transactions on Industrial Electronics**, 56(11), 4319–4331. DOI: `10.1109/TIE.2009.2024664`
   - *Ghi chú ứng dụng:* Công trình nền tảng về chiến lược tái cấu hình điện tử động cho dàn PV bằng ma trận khóa bán dẫn; cơ sở kiến trúc chuyển mạch ma trận 4×4 ở **mục 1.2.B**.
2. **Wang, Y.-J., & Hsu, P.-C. (2011).** *"An investigation on partial shading of PV modules with different connection configurations of PV cells."* **Energy** (Elsevier), 36(5), 3069–3078. DOI: `10.1016/j.energy.2011.02.052`
   - *Ghi chú ứng dụng:* Phân tích mô hình hóa kinh điển so sánh 4 cấu hình **SP, TCT, BL, HC** dưới che bóng cục bộ; làm chuẩn quy ước bảng chân trị 9 khóa (bao gồm chuẩn HC lục giác 3 khóa) ở **mục 1.2.B**.
3. **Shams El-Dein, M. Z., Kazerani, M., & Salama, M. M. A. (2013).** *"Optimal Photovoltaic Array Reconfiguration to Reduce Partial Shading Losses."* **IEEE Transactions on Sustainable Energy**, 4(1), 145–153. DOI: `10.1109/TSTE.2012.2208128`
   - *Ghi chú ứng dụng:* Mô hình toán học tối ưu phân bổ bức xạ theo hàng cho TCT; cơ sở phân tích cơ chế chia dòng ngang và ứng suất dòng cực đại $2 \times I_{sc}$ qua các khóa giữa ($S_{k,2}$) ở **mục 1.2.B (Hình B)**.
4. **La Manna, D., Li Vigni, V., Riva Sanseverino, E., Di Dio, V., & Romano, P. (2014).** *"Reconfigurable electrical interconnection strategies for photovoltaic arrays: A review."* **Renewable and Sustainable Energy Reviews** (Elsevier), 33, 412–426. DOI: `10.1016/j.rser.2014.01.070`
   - *Ghi chú ứng dụng:* Tổng quan hệ thống các kiến trúc ma trận chuyển mạch và thuật toán điều khiển tái cấu hình PV; cơ sở lựa chọn chu kỳ quét 4 cấu hình định kỳ 10–15 phút.
5. **Pendem, S. R., & Mikkili, S. (2018).** *"Modeling, simulation and performance analysis of solar PV array configurations (Series, Series-Parallel and Honey-Comb) to extract maximum power under Partial Shading Conditions."* **Energy Reports** (Elsevier), 4, 274–287. DOI: `10.1016/j.egyr.2018.03.003`
   - *Ghi chú ứng dụng:* So sánh chi tiết đặc tuyến $I\text{--}V / P\text{--}V$, tổn hao mismatch, đa đỉnh công suất và vai trò diode bypass trên SP, BL, HC, TCT; cơ sở kiểm định điểm làm việc thực đo và bắt buộc lắp đủ 16× `1N5822`.
6. **Belhachat, F., & Larbes, C. (2021).** *"PV array reconfiguration techniques for maximum power optimization under partial shading conditions: A review."* **Solar Energy** (Elsevier), 230, 558–582. DOI: `10.1016/j.solener.2021.09.089`
   - *Ghi chú ứng dụng:* Tổng quan cập nhật phân loại tái cấu hình tĩnh/động (DEAR) và đánh giá thực nghiệm giữa khóa MOSFET bán dẫn và rơ-le cơ khí.

#### 2. Application Notes Chính hãng (Khóa Hai chiều, Kích Gate Quang điện, Xung $L \cdot di/dt$ & Bảo vệ TVS)

7. **Texas Instruments — Application Report `SLVA948`:** *"Achieve Bidirectional Control and Protection Through Back-to-Back Connected eFuse Devices"*
   - *Ghi chú ứng dụng:* Chứng minh lý do 1 MOSFET đơn không chặn được dòng ngược do body diode; so sánh cấu hình **Common-Source** vs. **Common-Drain**; cơ sở chọn cặp MOSFET ngược lưng Common-Source (18 MOSFET cho 9 khóa) ở **mục 1.2.B**.
8. **Texas Instruments — Application Report `SLUAA58`:** *"Implementing High-Side Switches Using Half-Bridge Gate Drivers for 48-V Battery Systems"*
   - *Ghi chú ứng dụng:* Phân tích cách hai body diode chặn điện áp hai chiều ở trạng thái OFF và yêu cầu bắt buộc bộ kích Gate phải cách ly, tham chiếu động vào nút Source chung nổi ($V_S$ dao động $0\text{--}25.65\text{ V}$).
9. **Texas Instruments — Application Report `SLVAE57`:** *"Basics of Ideal Diodes"* *(mục Back-to-Back FET Driving)*
   - *Ghi chú ứng dụng:* Làm rõ cơ chế phân cực thuận/ngược body diode nội trên cặp MOSFET ngược lưng, điện thế nút Source chung khi ngắt và phương pháp kích chung hai cực Gate.
10. **Infineon Technologies — Application Note:** *"Ensuring the safe operation of MOSFETs in bidirectional protection power switch (BDPS) applications"* *(cùng tài liệu dòng EiceDRIVER `2ED4820-EM` / `2ED2410-EM`)*
    - *Ghi chú ứng dụng:* Phân tích chuyên sâu khóa hai chiều (BDPS): tổn hao dẫn $2 \times R_{DS(on)}$, vùng làm việc an toàn (SOA) và ứng suất nhiệt quá độ khi đóng cắt chậm; cơ sở kiểm chứng nhiệt & SOA cho `STP55NF06L` ở **mục 1.2.E–F**.
11. **Vishay Semiconductors — Application Note `EV06`:** *"Photovoltaic MOSFET Driver Design Considerations"*
    - *Ghi chú ứng dụng:* Hướng dẫn chọn dòng kích LED đầu vào $I_F$ ($10\text{ mA}$ trực tiếp từ GPIO qua $R_{LED}=180\,\Omega$), tính tốc độ đóng cắt $t_{on}/t_{off}$ ở dòng $\mu\text{A}$ và giải thích lý do không được lắp điện trở kéo xuống $R_{gs}$ giá trị nhỏ với dòng `VOM1271`.
12. **Texas Instruments — Technical Article `SSZT363`** (*"Selecting TVS Diodes in Hot-swap and ORing Applications"*, kế thừa bài báo *"TVS Clamping in Hot-Swap Circuits"*, *Power Electronics Technology*, 2011) & **Application Report `SLVA673`** (*"Robust Hot Swap Design"*)
    - *Ghi chú ứng dụng:* Thiết lập công thức xung quá áp cảm ứng đường dây $V_{\text{total}} = V_{\text{in}} + L_{\text{wire}} \cdot \frac{di}{dt}$ khi MOSFET cắt dòng nhanh và quy tắc đặt TVS ngay đầu vào/sau cầu chì; cơ sở trực tiếp cho **Tiêu chuẩn 2** ($V_{\text{peak}} = 55.8\text{ V}$) chứng minh $V_{DSS} \ge 60\text{ V}$ ở **mục 1.2.B**.
13. **Texas Instruments — Application Report `SLVAE30`:** *"How to Drive Resistive, Inductive, Capacitive, and Lighting Loads"*
    - *Ghi chú ứng dụng:* Phân tích năng lượng từ trường tích trữ $E = \frac{1}{2} L I^2$ trên tải/đường dây cảm tính khi cắt dòng đột ngột và yêu cầu khử từ (*demagnetization*) chống đánh thủng tuyết lở MOSFET.
14. **Littelfuse / IXYS — Application Note `AN-401`:**
    - *Ghi chú ứng dụng:* Cung cấp mốc thực nghiệm điện cảm ký sinh dây dẫn/đường mạch ($10\text{--}20\text{ nH/inch}$) và phân tích tác hại của $L \cdot \frac{di}{dt}$ gây quá áp và nhiễu vòng kích Gate–Source.
15. **Texas Instruments — Application Report `SLVAE37`** (Alec Forbes, 2019, *"How to Select a Surge Diode"*) & **Littelfuse — Application Note `AN9768`** (*"Transient Suppression Devices and Principles"*)
    - *Ghi chú ứng dụng:* Định nghĩa $V_{RWM}$, $V_{BR}$, $V_C = V_{BR} + I_{\text{surge}} \cdot R_{\text{dyn}}$ và điều kiện phối hợp bảo vệ bắt buộc ($V_{RWM} > V_{oc,\max}$ và $V_{C,\max} < V_{DSS}$); cơ sở trực tiếp cho **Tiêu chuẩn 3** chọn `1.5KE43A` ($V_{C,\max}=59.3\text{ V}$) đi cặp MOSFET $60\text{ V}$ (loại `1.5KE39A` và MOSFET $40\text{ V}$).

#### 3. Giáo trình Nền tảng & Tiêu chuẩn Kỹ thuật Quốc tế

16. **Adel S. Sedra & Kenneth C. Smith**, *Microelectronic Circuits* (Oxford University Press) — *Chương Diodes, mục Diode Logic Circuits (Diode AND / Min-Selector)*
    - *Ghi chú ứng dụng:* Cơ sở lý thuyết mạch tương đương chứng minh điện thế nút Source nổi khi 2 MOSFET tắt tuân theo $V_S \big|_{\text{OFF}} \approx \min(V_{D1}, V_{D2})$ (do 2 body diode chung Anode tạo mạch chọn cực tiểu, đối lập mạch chung Cathode Diode OR / Max-Selector của Common-Drain).
17. **B. Jayant Baliga**, *Fundamentals of Power Semiconductor Devices* (Springer, 2008; 2nd ed. 2019)
    - *Ghi chú ứng dụng:* Chứng minh giải tích "Giới hạn Silicon" (*Silicon Limit* / Baliga's Figure of Merit) $R_{on,sp} \approx 5.93 \times 10^{-9} \cdot (BV)^{2.5}\ (\Omega\cdot\text{cm}^2)$; cơ sở trực tiếp cho **Tiêu chuẩn 4** chứng minh dừng ở $60\text{ V}$ thay vì $100\text{ V}$ (tránh $R_{DS(on)}$ tăng $3.59\times$ gây *thermal runaway* như `IRL540N`).
18. **Henry W. Ott**, *Electromagnetic Compatibility Engineering* (John Wiley & Sons, 2009) & **Clayton R. Paul**, *Introduction to Electromagnetic Compatibility* / *Inductance: Loop and Partial* (Wiley)
    - *Ghi chú ứng dụng:* Quy tắc thực nghiệm kinh điển về điện cảm vòng ký sinh của dây dẫn ($20\text{--}25\text{ nH/inch} \approx 0.8\text{--}1.0\,\mu\text{H/m}$); làm cơ sở chọn $L_{\text{wire}} \approx 4\,\mu\text{H}$ cho vòng dây 3–4 m dàn PV 4×4, đề xuất **xoắn đôi dây (`twisted pair`)** và **chồng lớp Gate `F.Cu` / Source `B.Cu`** để triệt từ trường.
19. **NASA `EEE-INST-002`** (*Instructions for EEE Parts Selection, Screening, Qualification, and Derating*) & **ESA `ECSS-Q-ST-30-11C`** (*Derating — EEE Components*)
    - *Ghi chú ứng dụng:* Tiêu chuẩn giảm tải điện áp (*Voltage Derating*) cho Silicon Power MOSFET ($V_{DS} \le 75\%$ của $V_{(BR)DSS}$ cho tổng áp DC + ripple + xung, tương đương mức $60\text{--}65\%$ hay hệ số $k_V = 1.6\text{--}1.7\times$ khi tính trên áp DC tĩnh); cơ sở cho **Tiêu chuẩn 1** chọn $V_{DSS} \ge 60\text{ V}$.
20. **IPC-2221** (*Generic Standard on Printed Board Design*)
    - *Ghi chú ứng dụng:* Tiêu chuẩn tính độ rộng đường mạch đồng PCB theo dòng tải và độ tăng nhiệt cho phép ($I = k \cdot \Delta T^{0.44} \cdot A^{0.725}$); dùng kiểm chứng tính khả thi của **đồng 1oz** (nhánh $2.7\text{ A} \ge 1.18\text{ mm}$, khóa giữa $5.4\text{ A} \ge 3.08\text{ mm}$, thanh cái $10.8\text{ A}$ đổ vùng song song `F.Cu`+`B.Cu`) so với đồng 2oz cho Phase 4 & 6.

#### 4. Datasheet Linh kiện & Tài liệu Module Phần cứng Chính hãng

21. **Texas Instruments — `INA228` Datasheet (`SBOSA00`):** *"INA228 85-V, 20-Bit, Ultra-Precise I2C Output Current/Voltage/Power/Energy/Charge Monitor"* *(kèm thiết kế tham chiếu module breakout shunt `R015` 10A/2W kiểu Adafruit 5832)*
    - *Ghi chú ứng dụng:* Cơ sở toàn bộ tính toán **mục 1.2.C**: xác nhận phân cực bit `ADCRANGE = 0` ($\pm 163.84\text{ mV}, k_{\text{range}} = 1$) vs. `ADCRANGE = 1` ($\pm 40.96\text{ mV}, k_{\text{range}} = 4$), công thức hiệu chuẩn `SHUNT_CAL = 4096 (0x1000)`, độ phân giải LSB dòng/áp/công suất, bộ lọc trung bình `AVG = 64/128` và yêu cầu đi dây cảm biến Kelvin 4 dây.
22. **Vishay Semiconductors — `VOM1271` Datasheet (`Document Number 83469`, Rev. 1.9):** *"Photovoltaic MOSFET Driver with Integrated Fast Turn-Off"*
    - *Ghi chú ứng dụng:* Cơ sở tính toán kích Gate **mục 1.2.F**: dòng LED $I_F = 10\text{ mA}$ ($V_F = 1.4\text{ V}$), điện áp hở mạch $V_{OC} = 8.5\text{ V}$ typ / $6.5\text{ V}$ min, dòng ngắn mạch $I_{SC} = 15\,\mu\text{A}$ typ / $8\,\mu\text{A}$ min, cách ly $V_{ISO} = 3750\text{ V}_{\text{RMS}}$ và mạch xả JFET tích hợp (cơ sở loại bỏ $9\times R_{gs}$).
23. **STMicroelectronics — `STP55NF06L` Datasheet:** *"N-Channel 60V, 0.014Ω typ., 55A STripFET II Power MOSFET"* *(đối chiếu cùng datasheet `FQP30N06L` onsemi, `IRL540N` / `IRLZ44N` Infineon, và `STD55NF06LT4` DPAK STMicroelectronics)*
    - *Ghi chú ứng dụng:* Nguồn thông số đầu vào cho mô hình nhiệt tự nhất quán (**mục 1.2.E**) và tính toán Miller/SOA (**mục 1.2.F**): $V_{DSS}=60\text{ V}$, $V_{GS,\max}=\pm 16\text{ V}$, $V_{GS(th)}=1.0\text{--}1.7\text{ V}$, $R_{DS(on),\max}=20\,\text{m}\Omega$ (@ $5\text{ V}$), $Q_g = 44.5\text{ nC}$ (@ $10\text{ V}$), $C_{iss} = 1700\text{ pF}$, $C_{rss} = 105\text{ pF}$, $R_{\theta JA} = 62.5^\circ\text{C/W}$, $E_{AS} = 300\text{ mJ}$.
24. **Vishay / onsemi — `1N5820 / 1N5821 / 1N5822` Datasheet:** *"3.0A Schottky Barrier Rectifiers"* (40V, DO-201AD)
    - *Ghi chú ứng dụng:* Cơ sở chọn 16× diode bypass bắt buộc (**mục 1.2.B**): $V_{RRM} = 40\text{ V}$ (an toàn $4.68\times$ so với $8.55\text{ V}$), $I_F = 3.0\text{ A}$, $V_F \approx 0.50\text{ V}$ tại $2.60\text{--}2.70\text{ A}$ ($T_j \approx 79\text{--}81^\circ\text{C} \ll 125^\circ\text{C}$).
25. **Littelfuse / Vishay — `1.5KE` Series Datasheet (`1.5KE43A`):** *"1500W Axial Lead Transient Voltage Suppressor"* (DO-201AD)
    - *Ghi chú ứng dụng:* Xác nhận các ngưỡng bảo vệ quá áp đầu ra (**mục 1.2.B**): $P_{PP} = 1500\text{ W}$ ($10/1000\,\mu\text{s}$), $V_{RWM} = 36.8\text{ V} > 34.2\text{ V}$, $V_{BR} = 40.9\text{--}45.2\text{ V}$, $V_{C,\max} = 59.3\text{ V} < 60\text{ V}$ (và làm rõ lý do loại `1.5KE39A` có $V_{RWM}=33.3\text{ V}$).
26. **Espressif Systems — `ESP32-S3-DevKitC-1` User Guide & `ESP32-S3` Series Datasheet:**
    - *Ghi chú ứng dụng:* Căn cứ xác định dòng chịu tải GPIO ($V_{OH} \approx 3.2\text{ V}$, tải $11.2\text{ mA}$/chân an toàn), khóa danh sách cấm sử dụng chân **Octal PSRAM (`GPIO35, 36, 37`)** trên bản `N16R8` cùng nhóm strapping (`GPIO0, 3, 45, 46`) và USB/UART (`GPIO19, 20, 43, 44`) cho Phase 3.
27. **Suoer — Tài liệu kỹ thuật bộ sạc PWM 30A (`ST-S1230` / `ST-W1230` series):**
    - *Ghi chú ứng dụng:* Căn cứ phân tích **mục 1.2.D**: kiến trúc **Dương chung (`PV+ ≡ BAT+ ≡ LOAD+`)**, đóng cắt `Q_PWM` ở cực âm làm `PV-` nhảy $-20.7\text{ V}$ so với `BAT-`, chu trình sạc 3 giai đoạn Bulk/Absorption/Float và yêu cầu bắt buộc cấp nguồn USB cách ly cho ESP32-S3.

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
| **30 Linh kiện thụ động & 9 LED** *(đã loại 9× $R_{gs}$, 18× $C_{gs}$, 18× $R_g$)* | Cắm lỗ 1/4W, LED 3mm: $1\,320\text{ mm}^2$ | **SMD `1206` (Đã chốt)** ($338\text{ mm}^2$, nhét 50% dưới gầm ESP32 / mặt `B.Cu`): **$169\text{ mm}^2$** | **SMD `1206`** (nhét 60% mặt `B.Cu` / gầm ESP32): **$135\text{ mm}^2$** |
| **Module `ESP32-S3` + `INA228` + Cầu chì + TVS** | $2\,898\text{ mm}^2$ (TVS DO-201AD) | $2\,898\text{ mm}^2$ *(cắm ESP32 lên header cao 8.5 mm để dùng gầm dưới)* | $2\,810\text{ mm}^2$ *(TVS đổi sang SMD `SMBJ40A`)* |
| **Tổng diện tích footprint thô** | $10\,392\text{ mm}^2$ | **$7\,712\text{ mm}^2$** | **$6\,533\text{ mm}^2$** |
| **Kích thước PCB ước tính thực tế** | **~160 × 105 mm** ($16\,800\text{ mm}^2$) | **~125 × 95 mm** ($11\,875\text{ mm}^2$) — **Giảm ~35%!** | **~100 × 95 mm** ($\le 100\times 100\text{ mm}$) — **Giảm ~46%!** |
| **Độ khó hàn tay tại nhà** | Dễ | **Rất dễ** (`1206` to 3.2×1.6 mm hàn tay cực khỏe) | Trung bình–Khó (DPAK pad nhiệt lớn cần mỏ hàn ≥60W hoặc PCBA) |

#### 2. Lộ trình Triển khai Thu gọn Kích thước PCB Xuyên suốt Phase 2 → Phase 6
- **Phase 2 (Kiến trúc & BOM):**
  - Chốt chuyển toàn bộ **30 linh kiện tín hiệu/thụ động/LED** (`9× R_LED 180Ω`, `9× R_stat 1kΩ`, `9× LED SMD 1206`, `2× R_pullup 4.7kΩ [DNP]`, `1× C_decouple 100nF` — đã loại bỏ hoàn toàn `9× R_gs`, `18× C_gs` và `18× R_g`) sang chuẩn **SMD `1206`** ($3.2 \times 1.6\text{ mm}$, điện trở chịu 1/4W) — toàn bộ nằm gọn ở phía hạ áp ESP32/VOM1271T, cực gọn và siêu dễ hàn tay.
  - Chốt **bắt buộc lắp đủ 16× `1N5822`** dùng footprint **Vertical THT (`D_DO-201AD_P5.08mm_Vertical`)** (cắt giảm 50% diện tích so với nằm ngang mà không cần đổi mã linh kiện); đồng thời cung cấp phương án thay thế SMD (`STD55NF06LT4` DPAK + `SS34` SMB + `SMBJ40A` + Domino `3.81 mm`) nếu người dùng muốn chốt hẳn **Tier 2 ($\le 100\times 100\text{ mm}$)**.
- **Phase 4 (Design Rules & Nhiệt):**
  - Bổ sung quy tắc cho linh kiện SMD: kích thước pad/clearance tối thiểu cho `1206`, `SOP-4` và (nếu chọn Tier 2) thiết kế **mảng Thermal Via (`0.3/0.6 mm`)** dưới pad Drain của `DPAK` để dẫn nhiệt xuyên sang đồng mặt `B.Cu` (đạt $R_{\theta JA} \approx 40\text{--}50^\circ\text{C/W}$, mát hơn cả TO-220 trần $62.5^\circ\text{C/W}$!).
  - Kiểm tra kỹ khoảng cách cách điện (*clearance*) trên bo nhỏ cho điện áp $34.2\text{ V}$ và đường công suất $10.8\text{ A}$ trên cả đồng 2oz lẫn phương án dự phòng 1oz.
- **Phase 5 (Schematic):**
  - Gán chuẩn footprint **SMD `1206`** và `1N5822` dựng đứng ngay trong Hierarchical Sheet của cụm khóa để đồng bộ tự động cả 9 kênh sang PCB.
- **Phase 6 (Layout & Floorplanning 2 mặt):**
  - **Chiến lược "Tận dụng gầm `ESP32-S3`":** Cắm `ESP32-S3 N16R8` qua 2 thanh **Female Header cao 8.5 mm** $\Rightarrow$ giải phóng vùng $69 \times 24\text{ mm}$ ngay bên dưới thân board để xếp gọn nhóm trở `R_LED`, trở `R_stat` (`1206`) và đường bus điều khiển 9 kênh (lưu ý giữ trống vùng ăng-ten PCB ở đầu board ESP32-S3, không đi đồng công suất ngay dưới ăng-ten!).
  - **Chiến lược 2 cạnh Domino đối xứng:** Chia 32 chân Domino vào thành **2 dãy 16 chân đặt 2 bên trái–phải** (Cột 1–2 bên trái, Cột 3–4 bên phải), đặt 16 diode `1N5822` dựng đứng sát mép trong Domino, đặt 9 cụm khóa `STP55NF06L` + `VOM1271T` thành ma trận 3×3 ngay vùng trung tâm, và đặt khối `ESP32-S3 + INA228 + Cầu chì + TVS` dọc cạnh dưới/trên để thu gọn tối đa chiều dài dây công suất!
  - **Tối ưu đường kích Gate không linh kiện phụ:** Đặt `VOM1271T` ngay sát khe giữa 2 MOSFET `Q1, Q2`; đi thẳng dây Gate trên `F.Cu` (rẽ chữ T đối xứng, cực ngắn) nằm chồng khít lên dây Source return ở mặt `B.Cu` giúp thu nhỏ tối đa diện tích vòng lặp Gate–Source mà không cần đặt thêm trở hay tụ phía MOSFET.

---

## 1.3. Quyết định Thiết kế & Lý do Chọn (Phase 1)

| Quyết định | Phương án đã chọn | Lý do chọn thay vì phương án khác |
| :--- | :--- | :--- |
| **Số lượng khóa chuyển mạch** | **9 khóa nối ngang** (18 MOSFET back-to-back) | Đủ tạo chính xác 4 cấu hình SP (0), HC (3/5), BL (4), TCT (9) trên ma trận 4S4P; tránh lãng phí 20–37+ khóa nếu cắt cả từng tấm hay nối tiếp. |
| **MOSFET công suất chuẩn hóa** | **`STP55NF06L`** (60V, 55A, Logic-Level, $20\,\text{m}\Omega$ max @5V, TO-220) | Cân bằng hoàn hảo giữa $V_{DSS} \ge 60\text{ V}$, $V_{GS(th)} = 1.0\text{--}1.7\text{ V}$ tương thích `VOM1271T` $V_{OC,\min}=6.5\text{ V}$, $R_{DS(on)}$ đủ thấp để **không bị thermal runaway** ở $5.4\text{ A}$ ngay cả khi không tản nhiệt (vượt trội `FQP30N06L` và `IRL540N`), và $Q_g$ nhỏ hơn 3–4 lần so với `IRLB4030`/`STP75NF75`. |
| **Chế độ ADC của INA228 (Shunt R015)** | **`ADCRANGE = 0`** ($\pm 163.84\text{ mV} \Rightarrow \pm 10.9227\text{ A}$), **`SHUNT_CAL = 4096 (0x1000)`**, $k_{\text{range}} = 1$ | Bắt buộc dùng `ADCRANGE = 0` vì `ADCRANGE = 1` bão hòa ngay tại $2.73\text{ A}$; đạt độ phân giải cực mịn ($20.8333\,\mu\text{A/LSB}$, $66.67\,\mu\text{W/LSB}$), tận dụng $60\text{--}95\%$ dải ADC ở dòng thực đo ($6.52\text{--}10.40\text{ A}$) và không có sai số làm tròn thanh ghi. |
| **Bảo vệ quá áp TVS** | **`1.5KE43A`** (DO-201AD THT, $V_{RWM}=36.8\text{ V}$, $V_C=59.3\text{ V}$) | Vượt trên $V_{oc,4S}=34.2\text{ V}$ nên không rò dòng (tránh lỗi của `1.5KE39A` có $V_{RWM}=33.3\text{ V}$), đồng thời ghim áp $< 60\text{ V}$ bảo vệ đồng thời cả MOSFET 60V và INA228 85V. |
| **Ổn định vòng Gate & tối giản đồ án** | **Nối thẳng đối xứng + Layout chồng lớp `F.Cu`/`B.Cu`** *(đã loại bỏ toàn bộ `R_gs`, `C_gs` và `R_g` phía MOSFET)* | Tối giản triệt để phần cứng đồ án (0 linh kiện thụ động phía nổi, đóng nhanh $t_{on} = 5.93\text{ ms}$); `VOM1271T` chỉ kích dòng $15\,\mu\text{A}$ nên đi dây Gate/Source thật ngắn chồng lớp `F.Cu`/`B.Cu` là đủ ổn định cho mục đích thí nghiệm. |
| **Diode Bypass dàn pin** | **Bắt buộc lắp đủ 16× `1N5822`** (40V, 3A, DO-201AD dựng đứng) | Dư $4.68\times$ áp so với 1 tấm ($8.55\text{ V}$), chịu tốt đỉnh đo $2.60\text{ A}$ & bảo thủ $2.70\text{ A}$ ($T_j \approx 79\text{--}81^\circ\text{C} \ll 125^\circ\text{C}$), giá rẻ gấp đôi `SB560`, gắn dựng đứng giảm 50% diện tích PCB. |
| **Tối ưu kích thước PCB bằng SMD** | **Chốt toàn bộ 30 linh kiện thụ động & LED chuẩn SMD `1206`** ($3.2\times 1.6\text{ mm}$) + tận dụng gầm dưới `ESP32-S3` + dựng đứng `1N5822` (Tier 1: ~125×95 mm; hoặc Tier 2 Full-SMD DPAK + Domino 3.81 mm: $\le 100\times 100\text{ mm}$) | Cắt giảm **35–46% diện tích PCB** so với Full-THT (~160×105 mm), chỉ còn đúng 30 linh kiện `1206` phía hạ áp (hàn tay cực nhanh) và giảm mạnh chi phí đặt mạch JLCPCB. |

---

## 1.4. Thông số Sơ bộ & Tệp đã Cập nhật (Phase 1)
- **Linh kiện chủ chốt đã định hình làm đầu vào cho Phase 2:**
  - `18× STP55NF06L` (TO-220AB — hoặc dự phòng `IRLZ44N` 55V; tùy chọn Tier 2 SMD: `STD55NF06LT4` DPAK) — MOSFET khóa công suất hai chiều.
  - `9× VOM1271T` (SOP-4, pitch 2.54 mm) — Opto quang điện cách ly kích Gate.
  - `9× R_LED = 180 Ω`, `9× R_stat = 1 kΩ`, `9× LED SMD 1206`, `2× R_pullup = 4.7 kΩ` (DNP), `1× C_decouple = 100 nF` (**30 linh kiện chuẩn SMD `1206`**, đã loại bỏ toàn bộ `9× R_gs`, `18× C_gs` và `18× R_g` phía MOSFET) để tối giản tối đa mạch đồ án và cực dễ hàn tay.
  - `16× 1N5822` (DO-201AD, 40V 3A — **bắt buộc lắp đủ**, gắn dựng đứng pitch 5.08 mm; phương án SMD Tier 2: `SS34`/`SK34`) — Diode bypass Schottky.
  - `1× Cầu chì tổng 15A` + đế giữ cầu chì THT; `1× 1.5KE43A` (DO-201AD; phương án SMD Tier 2: `SMBJ40A`) — TVS bảo vệ đầu ra.
  - `1× ESP32-S3 DevKit N16R8` (cắm 2×22 Female Header 2.54 mm cao 8.5 mm); `1× Module INA228 R015` (shunt $0.015\,\Omega$, 2512 2W, 10A).
  - `17× Domino 2P` (hoặc tổ hợp 4P/8P) bước `5.08 mm` (Tier 1) hoặc `3.81 mm` cho 32 chân vào + `5.08 mm` cho 2 chân ra (Tier 2) = 34 chân.
- **Tệp đã tạo/cập nhật:**
  - `e:\dh\DoAngd1\kicad\project_log.md` (Khởi tạo và ghi đầy đủ Phase 1).

---

## 1.5. Nhật ký Vấn đề Gặp phải & Cách Giải quyết (Issues & Solutions Log — Phase 1)

### `ISS-1.1` — Xung đột điện áp, suy hao ghim áp & nhiễu băm xung khi nối dàn 4S ($34.2\text{ V}$) vào bộ sạc PWM Suoer 30A (hệ 12V)
- **(a) Mô tả vấn đề:** (1) Chuỗi 4S có $V_{oc,4S,\max} = 34.20\text{ V}$ (vượt mức khuyến cáo $23\text{--}25\text{ V}$ ở chế độ 12V của nhiều bản PWM) và bị ghim áp xuống $\sim 13.5\text{ V}$ khi sạc Bulk (mất $41.5\%$ theo lý thuyết 24V, hoặc $\sim 12\text{--}15\%$ theo tấm pin thực đo $V_{mp,4S} = 18.72\text{ V}$). (2) Ở giai đoạn Absorption/Float, sạc Suoer băm xung `Q_PWM` ($0\% < D < 100\%$) gây dao động công suất từ $P_{\max} \leftrightarrow 0\text{ W}$ và làm mất khả năng phân biệt 4 cấu hình khi ắc quy gần đầy.
- **(b) Nguyên nhân gốc rễ:** Sạc PWM không có tầng hạ áp Buck DC-DC như MPPT mà đóng cắt trực tiếp dàn PV vào ắc quy 12V qua MOSFET `Q_PWM`; khi ắc quy gần đầy, MCU chủ động bóp Duty Cycle $D$ để giữ áp ắc quy cố định ($13.8\text{--}14.4\text{ V}$).
- **(c) Giải pháp đã chọn & lý do:** Giữ nguyên đầu ra 4S4P theo đề bài; cấu hình `INA228` lấy trung bình phần cứng `AVG = 64/128` (~135–270 ms) để lọc gợn sóng PWM; khuyến nghị khi thí nghiệm đánh giá SP/BL/HC/TCT luôn giữ ắc quy ở giai đoạn Bulk ($V_{\text{bat}} < 13.5\text{ V}$) hoặc bật tải DC trên cọc `LOAD` để ép $D = 100\%$; luôn đấu ắc quy trước rồi mới đấu PV.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 & 6 trang bị đầy đủ TVS `1.5KE43A` (chống gai cảm ứng khi `Q_PWM` cắt dòng đột ngột) và layout đường Gate–Source ngắn, đối xứng, chồng lớp `F.Cu`/`B.Cu`; bo mạch sẵn sàng tương thích thẳng nếu nâng cấp lên sạc MPPT hoặc hệ ắc quy 24V.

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
- **(a) Mô tả vấn đề:** Với `STP55NF06L` ($V_{GS(th),\min} = 1.0\text{ V}$, $C_{rss}/C_{iss} = 0.0618$), một bước nhảy $dV/dt$ nhanh $34.2\text{ V}$ có thể cảm ứng xung $0.64\text{--}1.34\text{ V}$ (hoặc $2.11\text{ V}$ biên cực đoan) trên Gate khi khóa đang OFF. Mặt khác, nếu đặt $R_{gs} = 10\text{ k}\Omega$ theo thói quen thiết kế mạch MOSFET thông thường sẽ triệt tiêu hoàn toàn áp kích của `VOM1271T`.
- **(b) Nguyên nhân gốc rễ:** Dòng đầu ra của opto quang điện chỉ tính bằng $\mu\text{A}$ ($15\,\mu\text{A} \times 10\text{ k}\Omega = 0.15\text{ V}$), trong khi trở kháng xả động của mạch JFET nội trong `VOM1271T` cao hơn nhiều so với driver chủ động dòng Ampe. Tuy nhiên, trên mạch thử nghiệm đồ án (không vận hành công nghiệp 24/7 và dùng với Suoer PWM đóng ngắt tần số thấp / Bulk $D = 100\%$, kèm TVS `1.5KE43A`), một xung Miller thoáng qua cỡ micro giây ($< 10\,\mu\text{s}$) không tạo nhiệt đủ làm hỏng MOSFET.
- **(c) Giải pháp đã chọn & lý do:** Loại bỏ hoàn toàn mọi linh kiện phụ phía Gate (`9× R_gs`, `18× C_gs` và `18× R_g = 33 Ω`) theo quyết định tinh gọn triệt để mạch đồ án của người dùng (tận dụng mạch xả JFET nội của `VOM1271T`, dòng kích $15\,\mu\text{A}$ tự nhiên êm không gây dV/dt gắt khi đóng, giữ nguyên tốc độ đóng nhanh $t_{on,\text{typ}} = 5.93\text{ ms}$, $E_{on} = 161\text{ mJ}$ và cắt giảm toàn bộ 45 linh kiện SMD phía nổi). Bù lại bằng quy tắc layout miễn phí: đặt `VOM1271T` thật sát cặp `Q1`/`Q2`, đi dây Gate (`F.Cu`) cực ngắn, đối xứng, chồng khít ngay trên Source return (`B.Cu`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 không cần đưa `R_gs`, `C_gs` hay `R_g` vào BOM; Phase 4 & 6 thực thi nghiêm ngặt luật đi dây Gate (`F.Cu`) ngắn đối xứng chồng khít trên Source return (`B.Cu`) để nén $L_{\text{loop}} \le 10\text{--}15\text{ nH}$. Ghi chú rõ vào báo cáo đồ án rằng kết quả mô phỏng LTspice Khối 3 đã kiểm chứng phương án `2× 4.7 nF + 2× 33 Ω` giảm đỉnh Miller từ $640\text{ mV}$ xuống $260\text{ mV}$ và dập sạch ringing, nhưng được lược bỏ có chủ đích để tối giản phần cứng cho mục đích đồ án.

### `ISS-1.6` — Bẫy cấu hình `ADCRANGE` / `SHUNT_CAL` của `INA228` & bẫy chọn điện áp $V_{RWM}$ của diode TVS
- **(a) Mô tả vấn đề:** (1) Khi đổi sang module `INA228` shunt **R015 ($0.015\,\Omega$)**, nếu giữ thói quen cũ đặt `ADCRANGE = 1` (hoặc nhân hệ số `×4` vào `SHUNT_CAL` trong khi đang dùng `ADCRANGE = 0`) sẽ làm bão hòa ADC ở $2.73\text{ A}$ hoặc sai lệch giá trị dòng/công suất đúng 4 lần. (2) Nếu chọn diode TVS `1.5KE39A` theo điện áp đánh thủng danh định 39V sẽ bị rò dòng vì $V_{RWM} = 33.3\text{ V} < V_{oc,4S} = 34.2\text{ V}$.
- **(b) Nguyên nhân gốc rễ:** (1) Với `R015`, $40.96\text{ mV} / 0.015\,\Omega = 2.73\text{ A} \ll 10.40\text{ A}$, buộc phải dùng `ADCRANGE = 0` ($\pm 163.84\text{ mV} \Rightarrow \pm 10.9227\text{ A}$, lúc này hệ số $k_{\text{range}} = 1$, KHÔNG nhân 4). (2) Diode TVS bắt đầu có dòng rò tăng mạnh khi điện áp DC vượt $V_{RWM}$ chứ không chờ đến $V_{BR}$.
- **(c) Giải pháp đã chọn & lý do:** Khóa cứng cấu hình **`ADCRANGE = 0`**, **`SHUNT_CAL = 4096 (0x1000)`**, `CURRENT_LSB = 20.8333 µA/LSB`, `POWER_LSB = 66.6667 µW/LSB`; chọn TVS **`1.5KE43A`** ($V_{RWM} = 36.8\text{ V} > 34.2\text{ V}$, $V_C = 59.3\text{ V} < 60\text{ V}$).
- **(d) Tác động/lưu ý tới các Phase sau:** Đưa đúng mã `1.5KE43A` và footprint module `INA228 R015` vào BOM Phase 2; ghi rõ hằng số cấu hình `ADCRANGE = 0` vào Phase 3.

### `ISS-1.7` — Rủi ro sụt áp 3.3V khi mắc nối tiếp LED báo trạng thái với LED nội `VOM1271T`
- **(a) Mô tả vấn đề:** Người dùng yêu cầu thêm 9 LED báo trạng thái khóa kích trực tiếp từ GPIO 3.3V của ESP32-S3.
- **(b) Nguyên nhân gốc rễ:** $V_F(\text{VOM1271T}) \approx 1.4\text{ V}$ cộng với $V_F(\text{LED báo}) \approx 1.9\text{--}2.2\text{ V}$ cho tổng sụt áp $3.3\text{--}3.6\text{ V} \ge V_{OH}(3.2\text{ V})$, dẫn đến dòng qua VOM1271T bị sụt nghiêm trọng hoặc không dẫn nếu mắc nối tiếp.
- **(c) Giải pháp đã chọn & lý do:** Mắc **song song** 2 nhánh độc lập từ chân GPIO (nhánh 1: $R_{LED} = 180\,\Omega$ vào LED VOM1271T lấy $10.0\text{ mA}$; nhánh 2: $R_{\text{stat}} = 1\text{ k}\Omega$ vào LED báo lấy $1.2\text{ mA}$), tổng dòng chân chỉ $11.2\text{ mA}$ (an toàn cho GPIO ESP32-S3).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 bổ sung $9\times 1\text{ k}\Omega$ và $9\times \text{LED SMD 1206}$; Phase 5 vẽ mạch song song đúng cực tính trong Hierarchical Sheet cho mỗi kênh khóa.

### `ISS-1.8` — Chân Octal PSRAM bị chiếm dụng trên `ESP32-S3 DevKit N16R8` & Đối chiếu Đỉnh đo thực tế $I_{sc,\max} = 2.60\text{ A}$
- **(a) Mô tả vấn đề:** (1) Phiên bản `N16R8` (8MB Octal PSRAM) khóa cứng các chân `GPIO35, GPIO36, GPIO37` cho giao tiếp bộ nhớ nội, dễ gây crash/boot-loop nếu vô tình gán làm chân điều khiển khóa hoặc I2C. (2) Sau khi đo kiểm bổ sung ở điều kiện nắng mạnh/mát, đỉnh thực tế của 1 tấm PV đã xác nhận đạt **$V_{oc,\max,1} = 8.55\text{ V}$ ($34.20\text{ V}$ cho 4S)** và **$I_{sc,\max,1} = 2.60\text{ A}$ ($10.40\text{ A}$ cho 4P)** — cao hơn bảng tải ban đầu ($2.28\text{ A}$) và rất sát biên độ thiết kế bảo thủ $2.70\text{ A}$ ($10.80\text{ A}$).
- **(b) Nguyên nhân gốc rễ:** Trên module ESP32-S3-WROOM-1-N16R8, giao diện Octal SPI PSRAM sử dụng trực tiếp chân GPIO35–37; đồng thời các chân strapping (`GPIO0, 3, 45, 46`) và USB/UART (`GPIO19, 20, 43, 44`) cũng cần tránh cho ngõ ra công suất.
- **(c) Giải pháp đã chọn & lý do:** Lập danh sách cấm sử dụng `GPIO35, 36, 37` và nhóm strapping/USB ngay từ Phase 1 để khóa chặt phân bổ chân ở Phase 3; giữ khung thiết kế bảo thủ **$2.70\text{ A}$ ($10.80\text{ A}$ cho 4P)** (dư $+3.8\%$ trên đỉnh đo $2.60\text{ A}$ / $10.40\text{ A}$) và khóa cầu chì tổng **`15A`** ($1.25 \times 10.40 = 13.0\text{ A}$).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 3 chỉ chọn 9 chân GPIO "sạch" (ví dụ nhóm `GPIO4–7, 15–18, 21` và I2C trên `GPIO8, 9`) cho `ESP32-S3 N16R8`; ở đỉnh thực đo $5.20\text{ A}$ qua khóa giữa, `STP55NF06L` không tản nhiệt vẫn rất an toàn ($T_j = 84.9^\circ\text{C} \ll 175^\circ\text{C}$), và nên ưu tiên gắn thêm 3 miếng tản nhiệt mini cho 3 khóa giữa nếu chạy che bóng bàn cờ kéo dài ngoài trời nắng gắt.

### `ISS-1.9` — Phát hiện 2 điểm lỗi nhập liệu trong bảng đo thực nghiệm 1 tấm PV (`STT 1` và `STT 10`) & sai khác điểm $V_{mp}$ thực tế
- **(a) Mô tả vấn đề:** Trong bảng đo thực tế 11 điểm tải của 1 tấm PV do người dùng cung cấp: (1) Tại `STT 1` ($R = 15\,\Omega$, $V = 7.45\text{ V}$, $I_{sc} = 2.05\text{ A}$), cột $I_{\text{mạch}}$ ghi `6.48 A`; (2) Tại `STT 10` ($R = 2.17\,\Omega$, $I = 1.70\text{ A}$), cột $V_{\text{mạch}}$ ghi `6.07 V`. Ngoài ra, $V_{mp}$ thực tế chỉ đạt $4.68\text{ V}$ ($FF \approx 0.457$) thay vì $6.0\text{ V}$ danh định.
- **(b) Nguyên nhân gốc rễ:** Kiểm tra định luật Ohm $V/I \approx R + R_{\text{dây}}$ trên toàn bộ 9 điểm còn lại cho thấy điện trở dây đo ổn định ở mức $+0.04\text{--}0.22\,\Omega$. Tại `STT 1`, $I = 6.48\text{ A} > I_{sc} = 2.05\text{ A}$ là bất khả thi vật lý ($7.45 / 15 = 0.50\text{ A}$ $\Rightarrow$ lỗi gõ nhầm `0.48` thành `6.48`). Tại `STT 10`, $I \cdot R = 3.69\text{ V}$ ($\approx 3.85\text{ V}$ gồm dây đo) $\Rightarrow$ giá trị `6.07` bị copy nhầm từ `STT 4`. Về $FF$ thấp ($0.457$), do điện trở nội nối tiếp $R_s \approx 2.04\,\Omega$ của tấm pin thương mại và bức xạ thực tế thấp hơn chuẩn STC.
- **(c) Giải pháp đã chọn & lý do:** Ghi chú và loại trừ 2 điểm lỗi trước khi xác định MPP thực tế ($V_{mp} = 4.68\text{ V}$, $I_{mp} = 1.63\text{ A}$, $P_{mp} = 7.63\text{ W}$ tại `STT 8`); giữ nguyên biên độ thiết kế bảo thủ ($34.20\text{ V} / 10.80\text{ A}$) cho linh kiện công suất và cập nhật lại đánh giá suy hao PWM Suoer (giảm từ 41.5% xuống còn ~12–15% trên tấm pin thực tế do $V_{mp,4S} \approx 18.72\text{ V}$).
- **(d) Tác động/lưu ý tới các Phase sau:** Cấu hình `INA228 R015` (`ADCRANGE = 0`, `SHUNT_CAL = 4096`), MOSFET (`STP55NF06L`), cầu chì (`15A`) và TVS (`1.5KE43A`) đều khớp tốt với điểm làm việc thực tế. Khi viết báo cáo đồ án, người dùng cần sửa lại 2 ô lỗi `STT 1` và `STT 10` trong bảng Excel gốc trước khi vẽ đồ thị đặc tuyến I-V / P-V.

### `ISS-1.10` — Đổi sang module `INA228` shunt `R015` ($0.015\,\Omega$): Đỉnh đo mới $10.40\text{ A}$ sát trần ($10.92\text{ A}$) & Tỏa nhiệt shunt ($1.62\text{--}1.75\text{ W}$)
- **(a) Mô tả vấn đề:** Khi kết hợp module `INA228` shunt **`R015`** ($0.015\,\Omega$, chuẩn Adafruit 10A 2W) với đỉnh đo thực tế mới $I_{sc,\max,1} = 2.60\text{ A}$ (**$10.40\text{ A}$** cho 4P): (1) Chế độ `ADCRANGE = 1` ($\pm 40.96\text{ mV}$) chỉ đo được tối đa $2.73\text{ A}$ nên không dùng được; (2) Chế độ `ADCRANGE = 0` ($\pm 163.84\text{ mV}$) có trần dòng vật lý $\pm 10.9227\text{ A}$ — **chỉ còn dư $0.52\text{ A}$** so với đỉnh đo $10.40\text{ A}$ (và $0.12\text{ A}$ so với $10.80\text{ A}$); (3) Công suất tỏa nhiệt shunt đạt **$1.622\text{ W}$** ($81.1\%$ mức 2W) tại $10.40\text{ A}$ và $1.750\text{ W}$ tại $10.80\text{ A}$, vượt nhẹ định mức $10\text{ A}$ liên tục khuyến cáo của Adafruit.
- **(b) Nguyên nhân gốc rễ:** $R_{\text{shunt}} = 0.015\,\Omega$ tối ưu cho dòng liên tục $\le 10\text{ A}$ ($P = 1.5\text{ W}$, $V_{\text{shunt}} = 150\text{ mV}$). Trong thực tế làm việc với tải nạp Bulk/MPP, dòng 4P thường ở mức $80\text{--}90\%$ của $I_{sc}$ (tức $\approx 8.3\text{--}9.4\text{ A}$, $P_{\text{shunt}} \approx 1.03\text{--}1.33\text{ W}$), nên vẫn dưới $10\text{ A}$, nhưng biên độ dự phòng khi nắng cực đại không còn rộng như lúc $9.12\text{ A}$.
- **(c) Giải pháp đã chọn & lý do:** Giữ cấu hình **`ADCRANGE = 0`** (`SHUNT_CAL = 4096 = 0x1000`, $I_{LSB} = 20.8333\,\mu\text{A/LSB}$); chốt cầu chì tổng **`15A`** (tránh đứt giả khi nắng đỉnh $10.40\text{ A}$, vì $1.25 \times 10.40 = 13.0\text{ A}$); bắt buộc xác minh module hàn đúng điện trở shunt **2512 công suất $\ge 2\text{ W}$** (ưu tiên 3W) và dự phòng phương án thay trở shunt sang **`R010` ($0.010\,\Omega$, FS $\pm 16.38\text{ A}$, giảm 33% nhiệt còn $1.08\text{ W}$)** nếu thực nghiệm nắng gắt bị chạm trần hoặc shunt quá nóng.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 2 kiểm tra chân cắm, công suất trở shunt và kích thước cơ khí chuẩn của **module INA228 R015**; Phase 4 & 6 bố trí module ở vùng thoáng khí nhất trên PCB và đổ vùng đồng rộng (song song 2 mặt `F.Cu`+`B.Cu` nếu 1oz, hoặc 2oz) nối tới 2 chân `VIN+`/`VIN-` để dẫn nhiệt phụ cho shunt.

### `ISS-1.11` — Kiểm chứng Mô phỏng LTspice 3 Khối cốt lõi & Quyết định tối giản loại bỏ toàn bộ linh kiện phụ phía Gate (`C_gs` & `R_g`)
- **(a) Mô tả vấn đề:** Khi chạy bộ mô phỏng LTspice kiểm chứng 3 khối cốt lõi (`simulation/01..03`):
  1. **Khối 1 (`01_back2back_vs_single_leakage.asc`):** Khớp 100% lý thuyết — MOSFET đơn rò ngược **`+12.3 A`** khi OFF đảo chiều (`20–40 ms`), còn Back-to-Back giữ **`0.00 A`** tuyệt đối, $V_G$ nổi lên **`28.8 V`** trong khi $V_{GS} = \mathbf{+8.35\text{ V}} \ll 16\text{ V}$.
  2. **Khối 2 (`02_suoer_pwm_spike_and_tvs.asc`):** Khớp 100% lý thuyết — khi Suoer cắt dòng $10\text{ A}$ trên $L_{\text{wire}}=4\,\mu\text{H}$, không TVS bị giật **`79.5 V`** (`PV-` tụt xuống `-66 V`), có `1.5KE43A` ghim gọn ở **`48.0 V`** (`PV-` ghim `-34.5 V`, ổn định ở `-20.7 V`).
  3. **Khối 3 (`03_miller_coupling_mitigation.asc`):** File model gốc `VOM1271.lib` của Vishay gán `Roff = 1 Ω` cho mạch `FastTurnOff` nên chập cứng Gate–Source khi OFF (che giấu nhiễu Miller); khi thay bằng `VOM1271_miller.lib` (`Roff = 20 kΩ`), mạch không tụ bị xung đỉnh **`640 mV`** (plateau $560\text{ mV}$, kèm ringing ~17 MHz), và khi lắp tối ưu `2× 4.7 nF` trực tiếp tại G–S (sau `R_g = 33 Ω`), xung giảm xuống **`260 mV`** (plateau $145\text{ mV}$, sạch ringing).
- **(b) Nguyên nhân gốc rễ:** Trong bản thử V1, đặt `1× C_gs` trước `R_g = 100 Ω` khiến $i_{\text{Miller}} \cdot 100\,\Omega$ làm tăng áp trực tiếp trên Gate; sang bản V2 (`2× 4.7 nF` sát chân G–S sau `R_g = 33 Ω`), kỹ thuật chống Miller đã được xác nhận đúng về mặt vật lý. Tuy nhiên, xét ứng dụng thực tế là **mạch đồ án chạy thử nghiệm không liên tục**, dòng kích `VOM1271T` chỉ $15\,\mu\text{A}$ và thí nghiệm đánh giá cấu hình ở chế độ Bulk $D=100\%$, rủi ro hư hại nhiệt từ Miller hay ringing ký sinh là rất nhỏ khi giữ dây Gate ngắn và đối xứng.
- **(c) Giải pháp đã chọn & lý do:** Người dùng quyết định **loại bỏ hoàn toàn cả `18× C_gs` (4.7 nF) và `18× R_g` (33 Ω)** khỏi phần cứng thiết kế — nối thẳng chân `4 (+)` của `VOM1271T` tới hai chân Gate `G1, G2` nhằm tối giản triệt để số linh kiện hàn tay, giữ tốc độ đóng nhanh nhất ($t_{on,\text{typ}} = 5.93\text{ ms}$, $E_{on} = 161\text{ mJ}$) và chỉ áp dụng quy tắc layout chống nhiễu miễn phí (đặt `VOM1271T` sát `Q1, Q2`, đi dây Gate `F.Cu` ngắn đối xứng chồng khít lên Source `B.Cu`). Toàn bộ bộ mô phỏng LTspice (`01..03`) vẫn được lưu trong thư mục `simulation/` làm bằng chứng khoa học cho báo cáo đồ án.
- **(d) Tác động/lưu ý tới các Phase sau:** BOM Phase 2 rút gọn chỉ còn **`30` linh kiện thụ động & LED chuẩn SMD `1206`** (`9× R_LED 180 Ω`, `9× R_stat 1 kΩ`, `9× LED SMD 1206`, `2× R_pullup 4.7 kΩ [DNP]`, `1× C_decouple 100 nF`) — toàn bộ nằm gọn ở phía hạ áp ESP32/VOM1271T, không có bất kỳ linh kiện thụ động nào phía MOSFET; diện tích linh kiện ròng giảm xuống $7\,712\text{ mm}^2$ (Tier 1) / $6\,533\text{ mm}^2$ (Tier 2). Phase 5 & 6 nối trực tiếp chân `4 (+)` của `VOM1271T` tới `G1, G2` và chân `3 (-)` tới `S1, S2`.


---

# PHASE 2: KIẾN TRÚC MẠCH, BOM VIỆT NAM & KIỂM TRA THƯ VIỆN / FOOTPRINT

## 2.1. Mục tiêu & Trạng thái Phase 2
- **Mục tiêu:**
  1. Xây dựng **Kiến trúc Mạch Chi tiết** theo chuẩn **Hierarchical Schematic trên KiCad 10** (Root Sheet + 9 instance `Switch_Channel.kicad_sch`) cho cấu hình **Tier 1 (~125×95 mm), PCB 2 lớp đồng 2oz ($70\,\mu\text{m}$)**, khớp 100% danh mục chốt ở Phase 1 *(xem Mục 1.4 & Bảng BOM 2.4.A; đúng `30` linh kiện SMD `1206`, `0× R_gs/C_gs/R_g`, **`36` chân Domino** gồm `32× 5.08 mm` + `4× 7.62 mm` cho `J50` ra sạc và `J51` nối `INA228` lắp rời Cách 2)*.
  2. Lập **Bảng BOM Việt Nam Chi tiết** với mã SKU/MPN, đơn giá VNĐ và tình trạng kho xác minh thực tế từ các nhà cung cấp điện tử uy tín tại Việt Nam (`thegioiic.com`, `jlc.com.vn`, `linhkienhatech.com`, `chanhvinh.com`, `banlinhkien.com`, `mouser.vn`, `shopee.vn`), kèm đánh giá định mức thực tế của đế cầu chì 15A, Domino `5.08 mm` / `7.62 mm` và phương án đấu nối rời `Module INA228 R015` (Cách 2).
  3. Lập **Danh sách Thư viện KiCad 10** (tích hợp sẵn & nạp ngoài qua plugin **`impart GUI for KiCad`**) cùng **Bảng Kiểm tra Thông số Cơ khí 8 cột theo Datasheet Gốc** (tính đủ dung sai lỗ khoan mạ đồng 2oz `±0.08–0.10 mm`) và hoàn tất **Đối chiếu chéo 100%** giữa kiến trúc ↔ nguồn hàng VN ↔ cơ khí footprint.
- **Trạng thái:** **Đã chốt (Tier 1 ~125×95 mm, PCB 2 lớp đồng 2oz, J50/J51 = 2× KF7.62-2, INA228 nối rời Cách 2)** (Đã hoàn tất toàn bộ kiến trúc mạch, khảo sát BOM VN, kiểm tra thư viện/footprint 8 cột và đối chiếu chéo 100%; đã chuyển sang Phase 3).

---

## 2.2. Kiến trúc Mạch Chi tiết & Phân tích Kỹ thuật Bổ sung (Phase 2)

### A. Kiến trúc Phân cấp KiCad 10 (Hierarchical Architecture) & Sơ đồ Khối Tổng thể

Dự án được tổ chức theo mô hình **Hierarchical Schematic chuẩn KiCad 10** gồm **1 Root Sheet** và **1 Sub-sheet tái sử dụng gọi 9 lần (9 instances)**. Cách tổ chức này bảo đảm đồng nhất tuyệt đối giữa 9 kênh khóa, loại bỏ sai sót sao chép thủ công, đồng thời tương thích 100% với plugin **`Replicate Layout`** ở Phase 6 để nhân bản tự động layout vòng kích Gate chồng lớp `F.Cu`/`B.Cu` chuẩn từ 1 kênh sang 8 kênh còn lại:

- **Root Sheet (`PV_Reconfig_4x4.kicad_sch`):** Chứa Khối 1 (Đầu vào ma trận PV 4×4 & 16× `1N5822`), khung ma trận 3×3 gọi **9 instance** của `Switch_Channel.kicad_sch` (`SW_S11..SW_S33`), Khối 3 (Bảo vệ `F1`/`D50` + Domino công suất `J51` & Header tín hiệu `J3` `1×6` nối rời `Module INA228 R015` + Star Ground `NT1`), và Khối 4 (`ESP32-S3 DevKitC-1 N16R8` + 7 Test Points `TP1..TP7` + 4 lỗ bắt vít M3 `H1..H4`).
- **Sub-sheet (`Switch_Channel.kicad_sch` — 9 instances):** Giao tiếp với Root Sheet qua đúng **3 Hierarchical Pins** (`CTRL_IN` [Input], `NODE_L` [Bidirectional], `NODE_R` [Bidirectional]) và **1 Global Power Symbol** (`GND_LOGIC` — chỉ tồn tại phía hạ áp sơ cấp, tuyệt đối không vượt biên giới cách ly `3750 Vrms`).

```text
=== SƠ ĐỒ KIẾN TRÚC TỔNG THỂ HỆ THỐNG (ROOT SHEET: PV_Reconfig_4x4.kicad_sch) ===

  [KHỐI 1: MA TRẬN PV 4×4 & 16× 1N5822]       [KHỐI 2: 9× Switch_Channel.kicad_sch]
   Cột 1..4 (16× KF301-2-V 5.08mm: J11..J44)   (9× VOM1271T + 18× STP55NF06L)
   + 16× Bypass 1N5822 (D11..D44 đứng)         Cách ly quang 3750 Vrms (F.Cu / B.Cu)
         │                       │                         ▲
         │ PV_POS_RAW (34.20V)   │ 12 nút nổi              │ 9 dây SW_CTRL_11..33
         │ (I_max = 10.80A)      │ N11..N34 ◄──────────────┤ (11.2 mA/kênh, 3.3V)
         ▼                       │                         │
  ┌──────────────────────────────────────────────┐     ┌───┴─────────────────────────┐
  │ [KHỐI 3: BẢO VỆ & CỔNG ĐO INA228 (CÁCH 2)]   │     │ [KHỐI 4: ĐIỀU KHIỂN]        │
  │  PV_POS_RAW ──► [F1: 15A 6×30 sứ] ──► PV_PROT_POS  │  U1: ESP32-S3 DevKit N16R8  │
  │                                        │     │     │  (2×22 Header cao 8.5 mm;   │
  │         ┌──(Cathode) [D50: 1.5KE43A]   │     │     │   nguồn USB-C rời CÁCH LY)  │
  │         │  (Anode) ──► PV_NEG          │     │     │   • 9× GPIO → Khối 2        │
  │         ▼                              ▼     │     │   • I2C (SDA/SCL) ↔ J3      │
  │   [J51: KF7.62-2] ══(14-16 AWG)══► [U2 RỜI]  │     │   • Rail 3V3 → J3 + C1      │
  │   Pin1=PV_PROT_POS   (2-4 cm)     INA228 R015│     │   • CẤM GPIO35/36/37, Boot, │
  │   Pin2=PV_OUT_POS ◄═(14-16 AWG)═══  (VIN±)   │     │     USB/UART (chốt Phase 3) │
  │         │                            ▲       │     └──────────────┬──────────────┘
  │         │   [J3: 1×6 2.54mm] ◄─Dupont (≤5cm)─┘                    │
  │         │   (3V3,GND,SCL,SDA,ALRT,VBUS) + C1, R1/R2[DNP]          │
  │         ▼                                    │                    │
  │   PV_OUT_POS ────► [J50: KF7.62-2]           │                    │ GND_LOGIC
  │   PV_NEG ──●─────► (Liền khối 20A ra sạc)    │                    │
  │            └─[NT1: Star Ground]──────────────┼────────────────────┘ (ĐƠN ĐIỂM!)
  └──────────────────────────────────────────────┘
```

---

### B. Phân tích Chi tiết 4 Khối Mạch

#### 1. Khối 1: Đầu vào Ma trận PV 4×4 & 16× Diode Bypass `1N5822`
- **Bố trí 2 cạnh đối xứng trái–phải (tối ưu Tier 1 ~125×95 mm):** 32 dây từ 16 tấm PV đấu vào **16× Domino 2P `KF301-2-V` (`J11..J44`, bước `5.08 mm`, 10A/300V — dư $3.7\times$ dòng nhánh $2.70\text{ A}$)**: cạnh trái gồm 16 chân (Cột 1 `J11..J41` + khe phân cột `2.54 mm` + Cột 2 `J12..J42`, tổng dài $\approx 85\text{ mm} < 95\text{ mm}$); cạnh phải đối xứng gồm Cột 3–4 (`J13..J44`). *(Chi tiết đấu nối 4 chuỗi 4S, điện áp 12 nút nổi `N11..N34`, kiểm chứng nhiệt/áp ngược `16× 1N5822` và lý do không dùng Blocking Diode xem Mục 1.2.B, 1.2.E).*
- **Quy tắc sắp chân không chéo dây (`16× 1N5822` dựng đứng pitch `5.08 mm`):** Cố định cực tính mỗi Domino `(Pin 1 = -, Pin 2 = +)` dọc theo cột khiến `Pin 2 (+)` của `J_{r,c}` nằm sát ngay `Pin 1 (-)` của `J_{r+1,c}` (cùng nút $N_{r,c}$), đồng thời bước `5.08 mm` của `D11..D44` (Pin 1 Cathode → `+`, Pin 2 Anode → `-`) khớp 1:1 với Domino:

```text
  SẮP CHÂN 1 CỘT 4S (VÍ DỤ CỘT c) — KHÔNG CHÉO DÂY, KHỚP 1:1 PITCH 5.08 mm:

  Domino KF301-2-V      1N5822 đứng (P=5.08 mm)        Nút nối vào Ma trận Khóa
  ┌──────────────┐
  │ J4c: Pin2(+) ├─────────┬────◄|─(K)──┐──────────► Thanh cái PV_POS_RAW (34.2V)
  │      Pin1(-) ├─────┬───┼────────(A)─┘ D4c
  ├──────────────┤     │   │
  │ J3c: Pin2(+) ├─────┴───●───────────────────────► N3c (tầng 3)
  │      Pin1(-) ├─────┬───┴────◄|─(K)──┐ D3c
  ├──────────────┤     │            (A)─┘
  │ J2c: Pin2(+) ├─────┴───●───────────────────────► N2c (tầng 2)
  │      Pin1(-) ├─────┬───┴────◄|─(K)──┐ D2c
  ├──────────────┤     │            (A)─┘
  │ J1c: Pin2(+) ├─────┴───●───────────────────────► N1c (tầng 1)
  │      Pin1(-) ├─────────┴────◄|─(K)──┐ D1c
  └──────────────┘                  (A)─┘──────────► Thanh cái PV_NEG (0V)
```

#### 2. Khối 2: 9 Khóa hai chiều Back-to-Back MOSFET & Cách ly quang `VOM1271T` (`Switch_Channel.kicad_sch`)
- **Ánh xạ 9 instance trên Root Sheet (`3×3`, giao tiếp qua 3 Hierarchical Pins `CTRL_IN`, `NODE_L`, `NODE_R` + Global `GND_LOGIC`):**
  - Tầng 1: `SW_S11` (`N11 ↔ N12`), `SW_S12` (`N12 ↔ N13`), `SW_S13` (`N13 ↔ N14`).
  - Tầng 2: `SW_S21` (`N21 ↔ N22`), `SW_S22` (`N22 ↔ N23`), `SW_S23` (`N23 ↔ N24`).
  - Tầng 3: `SW_S31` (`N31 ↔ N32`), `SW_S32` (`N32 ↔ N33`), `SW_S33` (`N33 ↔ N34`).
- *(Sơ đồ nguyên lý 1 kênh `Switch_Channel` với 0 linh kiện `R_gs/C_gs/R_g`, tính toán dòng sơ cấp song song `10.0 + 1.2 = 11.2 mA/kênh` và kiểm chứng nhiệt MOSFET xem Mục 1.2.B, 1.2.E, 1.2.F.1).*
- **Các ràng buộc kiến trúc KiCad 10 của Khối 2:**
  1. **Biên giới cách ly `3750 Vrms`:** Đặt **Keepout Zone cấm đồng cả `F.Cu` & `B.Cu`** rộng $\ge 4.9\text{ mm}$ dưới bụng cả 9 con `VOM1271T` (giữa cặp chân `1–2` `GND_LOGIC` và `3–4` miền nổi PV).
  2. **Tách nhánh Kelvin tại `S1 ≡ S2` & Chồng lớp `F.Cu`/`B.Cu`:** Nối thẳng chân `4 (+)` → `G1, G2` trên `F.Cu` và chân `3 (-)` → tâm `S1 ≡ S2` trên `B.Cu` (tách riêng đường hồi Kelvin khỏi cầu đồng công suất `S1—S2` gánh `2.7–5.4 A`) để nén $L_{\text{loop}} \le 10\text{--}15\text{ nH}$.
  3. **Cách điện lưng TO-220 (`Tab = Drain`, xem `ISS-1.3`):** Chừa khe `5–6 mm` quanh thân từng MOSFET; 3 khóa giữa (`SW_S12/22/32`) dự trù 6 cánh nhôm độc lập kèm lót silicone + hạt nhựa M3 cách điện.

#### 3. Khối 3: Bảo vệ Quá dòng / Quá áp & Đo lường Công suất `INA228 R015` (Đấu nối Rời Cách 2: `J51` + `J3`)
- **Thứ tự đấu nối chuẩn trên thanh dương tổng (`PV+`):**
  $$\text{PV\_POS\_RAW} \xrightarrow{\text{F1 (15A, 6×30 sứ)}} \text{PV\_PROT\_POS} \xrightarrow{\text{TVS D50 (1.5KE43A) xuống PV\_NEG}} \text{J51.1} \xrightarrow{\text{U2 (INA228 R015 rời, dây 14--16 AWG)}} \text{J51.2} \longrightarrow \text{PV\_OUT\_POS} \longrightarrow \text{J50 (+)}$$

```text
  SƠ ĐỒ CHI TIẾT KHỐI 3 (BẢO VỆ, HIGH-SIDE INA228 R015 NỐI RỜI CÁCH 2 & STAR GROUND):

  PV_POS_RAW (từ đỉnh 4 cột PV, 34.20V max, 10.80A des)
      │
      ├──[ TP1 ]
      │
  ┌───┴─────────────────┐
  │ F1/FH1: Cầu chì sứ  │  (Ống sứ 15A 6×30 mm IC11734 + Đế PCB IC20074 ≥15A!)
  │         tổng 15A    │
  └───┬─────────────────┘
      │
      ●───[ TP2 ]─── PV_PROT_POS (Thanh dương sau bảo vệ)
      ├──────────────────────────────┬────────────────────────────────────────┐
      │                              │ (Thanh đồng 2oz rộng 5–6 mm)           │ (Stub 0.30 mm)
   (Cathode, vạch trắng)             ▼                                        ▼
      ▼                    ┌──────────────────┐        Dây 14–16 AWG    ┌───────────────┐
  ┌───────────┐            │ J51: KF7.62-2    │        ngắn 2–4 cm      │  J3: Header   │
  │   D50     │            │ (20A/300V, chung │   ┌──────────────────►  │ 1×6 (2.54 mm) │
  │ 1.5KE43A  │            │  footprint J50!) │   │    ┌─────────────┐  │ Pin6 = VBUS ──┼──┐
  │ (TVS đơn  │            │ Pin1=PV_PROT_POS ├───┘    │ U2: Module  │  │ Pin5 = ALRT ◄─┼──┤
  │  hướng)   │            │ Pin2=PV_OUT_POS  ◄───┐    │ INA228 R015 │  │ Pin4 = SDA  ◄─┼──┤ Dây Dupont
  └─────┬─────┘            └─────────┬────────┘   │    │ (LẮP RỜI!)  │  │ Pin3 = SCL  ◄─┼──┤ ngắn ≤5 cm
   (Anode)                           │            │    │ VIN+─[R015]─┤  │ Pin2 = GND  ──┼──┤ (tách xa
      │                              │            └────┤ ─► VIN-     │  │ Pin1 = 3V3  ──┼──┘  dây J51!)
      │                        PV_OUT_POS              │ (4-wire     │  └───────┬───────┘
      │                     (Đồng 2oz 5–6 mm)          │  Kelvin nội)│          │
      │                              │                 └─────────────┘          ├── 3V3 (ESP32) ──[TP5]
      │                              │       [C1: 100nF 1206] (≤2–3 mm sát J3.1/J3.2)
      │                              │       [R1, R2: 4.7kΩ DNP] → I2C_SDA [TP6], I2C_SCL [TP7]
      │                              │       INA_ALERT → GPIO9 (INPUT_PULLUP nội)
      │                              ▼
      │                        ┌───────────┐
      │                        │ J50 (+,-) │
  PV_NEG ────●───[ TP3 ]───────┤ KF7.62-2  │   (Liền khối 20A/300V ra sạc PWM Suoer 30A)
  (đáy 4 cột)│                 └───────────┘
             │
             └──[ NT1: NetTie_2 (STAR GROUND ĐƠN ĐIỂM) ]──► GND_LOGIC ──[TP4] (Sát J3.2 ≤5 mm!)
                (Cấm dòng 10.80A chạy ngang qua vùng GND_LOGIC của ESP32-S3!)
```

- **Quy tắc kết nối & Tương thích biến thể `Module INA228 R015` (ĐÃ CHỐT CÁCH 2 — Lắp rời qua `J51` + `J3`):**
  1. **Tách biệt hoàn toàn đường dòng `10.80 A` (`J51`) khỏi Header tín hiệu `2.54 mm` (`J3`):** Chân header `2.54 mm` (`0.64 mm` vuông) chỉ chịu tối đa `2–3 A`/chân, đồng thời các bản `Module INA228` tại VN khác nhau về kích thước PCB và vị trí chân công suất. Do đó người dùng chốt **Cách 2 (Lắp `U2` rời ngoài bo chính)**:
     - **Đường dòng `10.80 A` qua Domino `J51` (`KF7.62-2`, `IC5404`, `20A/300V`, dùng chung 100% footprint `KF7.62_1x02_P7.62mm_D1.65mm` với `J50`):** Nối `J51.1 (PV_PROT_POS)` → dây đồng **`14–16 AWG` cực ngắn (`2–4 cm`)** → cọc `VIN+` trên `U2`; cọc `VIN-` trên `U2` → dây **`14–16 AWG` (`2–4 cm`)** → `J51.2 (PV_OUT_POS)`. Loại bỏ hoàn toàn rủi ro lệch kích thước/chân giữa mọi biến thể clone `INA228` (**không cần đo thước kẹp `U2` cho PCB chính!**), đồng thời giữ nguyên mạch **4-wire Kelvin Sensing** sẵn có trên bo `U2`.
     - **Đường tín hiệu & `3.3 V` qua Header `J3` (`PinSocket_1x06_P2.54mm_Vertical`, đúng 6 chân):** Cố định đúng 6 chân `J3.1=3V3, J3.2=GND_LOGIC, J3.3=I2C_SCL, J3.4=I2C_SDA, J3.5=INA_ALERT, J3.6=PV_PROT_POS (VBUS)` — **chỉ giữ đúng 6 chân tín hiệu/nguồn (`0` chân NC trên `J3`, không đặt pad công suất `U2` trên PCB chính)**. Cắt miễn phí từ 2 thanh `IC1328` có sẵn (`22 + 1 + 6 = 29 ≤ 40`, 0 đồng phát sinh), nối sang hàng header đực của `U2` bằng dây **Dupont đực–cái ngắn `≤ 5 cm`** đi tách xa cặp dây công suất `J51` *(tương thích 1:1 nếu muốn hàn `PinHeader_1x06_P2.54mm_Vertical` trên cùng footprint `2.54 mm / drill 1.00 mm` để dùng dây Dupont cái–cái)*.
     - **Đánh đổi nhiệt shunt `R015` (cần lưu ý):** Lắp `U2` rời ngoài bo không có đồng 2oz của PCB chính phụ tản nhiệt cho shunt, nhưng ở dòng làm việc dài hạn (`Bulk/MPP 6.5–9.1 A`) công suất tỏa chỉ `0.64–1.25 W < 2 W` (đỉnh `10.40 A` = `1.62 W < 2 W` vẫn nằm trong giới hạn trở shunt `2512 ≥ 2 W` khi đặt `U2` thoáng khí và dùng dây `14–16 AWG` ngắn `2–4 cm`).
  2. **Trạng thái Jumper `VBUS` & Địa chỉ `A0/A1` (`0x40`) đã xác minh trực tiếp từ `learn.adafruit.com`:**
     - Trên **Adafruit INA228 `#5832`** (và bản tương đương `IC43553`), **`A0` và `A1` nằm ở mặt lưng mặc định MỞ (Open) $\Rightarrow$ địa chỉ I2C 7-bit mặc định là `0x40`**; **jumper `VBUS` mặt lưng (nối `VBUS ↔ VIN+`) mặc định MỞ (Open — chế độ Low-side!)** $\Rightarrow$ **bắt buộc phải hàn cầu (Soldered Closed)** jumper `VBUS` ở mặt lưng **hoặc** nối dây `J3.6 (VBUS)` từ PCB chính sang chân `VBUS` của `U2` để chạy High-side Sensing!
     - Để tương thích an toàn cả bản Adafruit `#5832` lẫn mọi bản clone Trung Quốc (6-pin/8-pin), Schematic Khối 3 luôn trích sẵn nhánh mảnh `0.30 mm` `J51.1 (PV_PROT_POS) → J3.6 (VBUS)` và đặt sẵn `R1, R2 = 4.7 kΩ [DNP]` (mặc định không hàn vì `#5832` đã tích hợp sẵn pull-up `10 kΩ`; chỉ hàn nếu bản clone thiếu pull-up hoặc chạy Fast-Mode `400 kHz`). Ngoài ra, việc nối `J3 ↔ U2` bằng dây Dupont rời giúp dễ dàng hoán đổi vị trí chân nếu bản clone đảo thứ tự `SDA/SCL`.
  3. **Lọc nguồn & cấu hình thanh ghi:** Đặt tụ gốm **`C1 = 100 nF`** (SMD `1206`, X7R 50V) cách chân `J3.1 (3V3)` và `J3.2 (GND)` $\le 2\text{--}3\text{ mm}$ *(cấu hình thanh ghi `ADCRANGE = 0`, `SHUNT_CAL = 4096`, `AVG = 64/128` xem Mục 1.2.C & Bảng 3.2.C.3)*.
  4. **Star Ground `NT1` (`NetTie_2`) & In cảnh báo Dương chung Suoer:** Đặt **`J51` và `J3` kề sát nhau**; tách cứng 2 lưới `PV_NEG` (`10.80 A`) và `GND_LOGIC`, chỉ nối tại **duy nhất 1 điểm `NT1`** đặt cách chân `J3.2 (GND)` $\le 5\text{ mm}$ để loại sụt áp khỏi `VBUS` và chống ground-bounce cho I2C. *(Phân tích kiến trúc Dương chung nhảy `-20.7 V` so với `BAT-` và yêu cầu nguồn USB cách ly xem Mục 1.2.D & `ISS-1.2`).* Bắt buộc in cảnh báo trên `F.SilkS`: `WARNING: FLOATING GND (-20.7V vs BAT-) - ISOLATED USB ONLY!`.

#### 4. Khối 4: Khối Điều khiển `ESP32-S3 DevKitC-1 N16R8`
- **Cơ khí gầm cao `8.5 mm` & Bố trí LED lộ thiên:**
  - `U1` (`2×22` chân, bước `2.54 mm`) cắm trên 2 thanh **Female Header `1×22` nhựa cao `8.5 mm`** (`J1, J2`). Trừ chân hàn đáy DevKit nhô `~1.5–2.0 mm`, thông thủy hữu ích dưới gầm đạt **`~6.5 mm`** (dư `10×` trở SMD `1206` $\le 0.65\text{ mm}$) dùng xếp gọn `R111..R332`, `R1, R2`.
  - **9× LED báo `D111..D331` (SMD `1206`) đặt lộ thiên ngoài courtyard `U1`** thành ma trận 3×3 đánh nhãn `S11..S33` để đọc trực quan 4 cấu hình.
  - **Vùng cấm đồng ăng-ten (*Antenna Keepout*):** Đặt đầu ăng-ten PCB của `U1` sát mép ngoài bo; cấm đi dây công suất và cấm đổ đồng bên dưới.
- **Cấp nguồn, Giao diện & Tiện ích đo kiểm:** Cấp nguồn 5V qua cổng USB-C rời cách ly; rail `3V3` của `U1` cấp cho `U2` (`0.64 mA`, tổng dòng toàn hệ nằm gọn trong ngưỡng LDO nội — *chi tiết ngân sách GPIO 12/18 chân sạch và danh sách chân cấm xem `ISS-1.8` & Bảng 3.4.A*). Bố trí **`7× Test Points` SMD (`TP1..TP7`)** cho `PV_POS_RAW`, `PV_PROT_POS`, `PV_NEG`, `GND_LOGIC`, `3V3`, `I2C_SDA`, `I2C_SCL` (0 đồng BOM) và **`4× Lỗ M3` NPTH `3.2 mm` (`H1..H4`)** lắp 4 trụ nhựa nylon cách điện nâng bo nổi `-20.7 V` khỏi mặt bàn.

---

### C. Phân tích & Tính toán Xác minh Kỹ thuật Bổ sung (Phase 2)

#### 1. Kiểm chứng Sụt áp & Tỏa nhiệt Thanh cái Đồng `2oz` ($70\,\mu\text{m}$)
- *(Công thức `IPC-2221` và bảng độ rộng đầy đủ cho cả `2oz` chính & `1oz` dự phòng ở 3 cấp dòng `2.70 / 5.40 / 10.80 A` xem chi tiết tại **Mục 4.2.B & 4.4.A**).*
- Tại $T_{\text{cu}} = 50^\circ\text{C}$, điện trở vuông đồng `2oz` đạt $R_{\square,2\text{oz}} = 1.878\times 10^{-8} / (70\times 10^{-6}) = \mathbf{0.268\,\text{m}\Omega/\square}$; với thanh cái tổng dài $60\text{ mm} \times$ rộng $5.0\text{ mm}$ ($12\,\square$), điện trở $R_{\text{bus}} = 3.22\,\text{m}\Omega \Rightarrow \Delta V_{\text{bus}} = \mathbf{34.8\text{ mV}}$, $P_{\text{bus}} = \mathbf{0.376\text{ W}}$ (suy hao $< 0.2\%$, rất mát).

#### 2. Kiểm chứng Thực tế Đế giữ Cầu chì 15A tại Thị trường Việt Nam
Khảo sát thực tế tại thị trường VN (`Thegioiic`, `Dientudat`, `Caka`) phát hiện **2 bẫy thông số nghiêm trọng** nếu chọn theo thói quen:

| Phương án Cầu chì 15A + Đế PCB | Mã thực tế VN (`Thegioiic`) | Dòng định mức thực tế | Điện áp định mức | Kết luận Kỹ thuật cho dàn PV 4S ($34.20\text{ V}$, $10.80\text{ A}$) |
| :--- | :--- | :---: | :---: | :--- |
| 1. Ống `5×20 mm` 15A + Đế `BLX-A`/`FH043`/`IC2179` | Lõi `IC11737` + Đế `BLX-A` / `FH043` | **Chỉ `6 A – 10 A`!** | `250 VAC` | **LOẠI!** Đế nhựa/kẹp mảnh quá tải nhiệt và chảy nhựa ở dòng liên tục `10.4–10.8 A`. |
| 2. Lưỡi ô tô `ATO/Mini Blade` 15A + Đế PCB | Cầu chì `ATO 15A` + Đế `IC34096` | `15 A – 30 A` | **Chỉ `32 VDC`!** | **LOẠI!** $32\text{ VDC} < V_{oc,4S} = 34.20\text{ VDC}$ $\Rightarrow$ không đảm bảo cắt dập hồ quang DC khi đứt lúc hở mạch lạnh (bản lưỡi `58 VDC` chuyên dụng không sẵn lẻ tại VN). |
| **3. Ống sứ `6×30 mm` 15A + Đế `6×30 mm` PCB *(ĐÃ CHỐT)*** | **Lõi sứ `IC11734` + Đế `IC20074`** | **`15 A – 20 A`** | **`250 V` (ống sứ cát dập hồ quang)** | **ĐẠT TOÀN DIỆN!** Đủ cả dòng $\ge 15\text{ A}$ lẫn khả năng dập hồ quang DC tốt hơn ống thủy tinh, tồn kho lớn tại VN. *(Bắt buộc đo thước kẹp `IC20074` trước Phase 6).* |

#### 3. Kiểm chứng Thực tế Domino 36 Chân (`32` chân `5.08 mm` + `4` chân `7.62 mm`)
- Khảo sát thực tế VN cho thấy **cả `KF301-2-V` (`IC7864`, bước `5.08 mm`) lẫn `KF128-2-V` (`IC1167`) phổ thông đều chỉ định mức `10 A / 300 V`**, KHÔNG đủ biên an toàn cho các cọc công suất tổng `10.80 A` (`J50` ra sạc & `J51` nối `INA228`, cầu chì `15 A`).
- Nghiêm trọng hơn, mã `KF128-2-V` (`IC1167`) trên Thegioiic có **bước chân hệ mét `5.00 mm`** thay vì `5.08 mm`; nếu ghép 8 khối liên tiếp (16 chân/cạnh) trên PCB bước `5.08 mm`, sai số tích lũy đạt $16 \times 0.08 = \mathbf{1.28\text{ mm}}$ khiến không thể cắm lọt vào bo mạch.
- **Giải pháp đã chốt (Phương án B `KF7.62-2` cho `J50` + Cách 2 `KF7.62-2` cho `J51`):**
  - `J11..J44` (16 khối vào PV = `32 chân`, dòng $\le 2.70\text{ A}$): Khóa cứng **`KF301-2-V` (`IC7864`, đúng `5.08 mm`, 10A/300V)** — dư dòng $3.7\times$, ghép gọn 2 cạnh trái–phải (`85 mm < 95 mm`).
  - `J50` & `J51` (**2 khối công suất tổng = `4 chân`**, dòng `10.80 A`, cầu chì `15 A`): **Chốt `2× KF7.62-2` (`IC5404`, bước `7.62 mm`, liền khối 20A UL / 24A IEC, 300V, 22–12 AWG)** — dùng chung 100% footprint cho cả `J50` (ra sạc Suoer) và `J51` (nối `VIN+/VIN-` của `Module INA228 R015` lắp rời bằng dây `14–16 AWG` `2–4 cm`), dư dòng $1.85\times$, thấp gọn (`12.4–12.6 mm`), không có tiếp điểm phích cắm trung gian.
    - *Kiểm chứng lỗ khoan đồng 2oz cho `KF7.62-2`:* Chân đồng thau chữ nhật **`0.80–0.85 × 1.20 mm`** có đường chéo cực đại $\sqrt{0.85^2 + 1.20^2} = \mathbf{1.471\text{ mm}}$. Trong khi đó footprint `P7.62mm` mặc định KiCad (`TerminalBlock_Phoenix:GMKDS-3`, lưu ý KiCad 10 không có `MKDS-3-2-7.62`) chỉ có drill **`1.30 mm`** (biên âm 2oz còn `1.20 mm` $\Rightarrow$ tắc lỗ 100%!), và ngay cả lỗ `1.50 mm` khuyến nghị cho 1oz cũng còn biên âm `1.40 mm < 1.471 mm`. Vì vậy **bắt buộc tạo footprint dự án `KF7.62_1x02_P7.62mm_D1.65mm`** (dùng chung cho cả `J50` và `J51`) với **drill `1.65–1.70 mm`**, pad tròn **`Ø3.60 mm`** (khe đồng `4.02 mm`).
    - *(Phương án thay thế Plug-in không chọn: bộ `2EDGV-5.08-2-V` `IC43465` + `2EDGK-5.08-2` `IC43434`, 15A/300V, bước `5.08 mm` — cao tới `~26–27 mm` khi cắm phích và dư dòng thấp hơn `20 A`).*

---

## 2.3. Quyết định Thiết kế & Lý do Chọn (Phase 2)

| Hạng mục | Phương án ĐÃ CHỌN | Phương án Thay thế (Loại bỏ) | Lý do Kỹ thuật & Thực tiễn Thị trường VN |
| :--- | :--- | :--- | :--- |
| **1. Thứ tự bảo vệ trên thanh `PV+`** | **`PV_POS_RAW → F1 (15A) → D50 (TVS) → J51 (INA228 rời) → J50`** | (a) Đặt `TVS` trước `F1`; (b) Đặt `F1` sau `INA228` | Cô lập hoàn toàn dàn PV `34.2 V` khi tháo `F1` đo kiểm `INA228`/TVS và cắt mạch nếu TVS chập; TVS kẹp sát `J51.1/VBUS` (`≤59.3 V`) bảo vệ cả `INA228` và MOSFET `60 V`. Kết hợp yêu cầu lắp cầu chì ngoài `20–30 A` sát cọc `+` ắc quy 12V. |
| **2. Vị trí đo `INA228` & Star Ground** | **High-side trên `PV+`** + **`NT1` (`NetTie_2`)** tách `PV_NEG` và `GND_LOGIC` (đặt sát `J3.2 GND ≤ 5 mm`) | Low-side trên `PV-` hoặc đổ chung 1 lưới Mass | Low-side chèn sụt áp shunt `162 mV` vào đường mass gây sai lệch `VBUS` và nhiễu I2C; `NT1` sát chân `J3.2` ngăn dòng `10.80 A` chạy qua vùng mass ESP32/I2C và tương thích sạc Dương chung Suoer khi cấp USB cách ly. |
| **3. Cầu chì tổng `15A` & Đế hàn PCB** | **Cầu chì sứ `15A 6×30 mm` (`IC11734`) + Đế `6×30 mm` (`IC20074`, 15–20A)** | (a) Ống `5×20 mm` (`BLX-A` 6A / `FH043` 10A); (b) Lưỡi ô tô `ATO/Mini` (`32 VDC`) | Loại bỏ đồng thời 2 rủi ro chí mạng: quá nhiệt đế `5×20` 10A và không đạt áp cắt hồ quang DC của cầu chì ô tô `32 VDC < 34.2 V`; ống sứ `6×30 mm` dập hồ quang DC tốt và sẵn hàng lớn tại VN. |
| **4. Phân bổ 36 chân Domino (`32× 5.08 mm` + `4× 7.62 mm`) & Đấu nối `INA228` Cách 2** | **`16× KF301-2-V` (`5.08 mm`, 10A) cho `J11..J44` + `2× KF7.62-2` (`IC5404`, `7.62 mm`, 20A liền khối) cho `J50` (ra sạc) & `J51` (`INA228` rời) + `J3` (`PinSocket_1x06`)** | (a) Hàn trực tiếp module `U2` lên PCB chính (Cách 1); (b) Dùng `KF301` 10A cho `J50/J51`; (c) Dùng `KF128-2-V` (`IC1167`, `5.00 mm`); (d) Plug-in `2EDGV/2EDGK-5.08-2` (`~26–27 mm`) | `KF301-2-V` khớp 1:1 với 16 tấm PV & 16 diode `1N5822` dựng đứng (0 chéo dây, dài cạnh 85 mm < 95 mm); **`2× KF7.62-2`** dùng chung 1 footprint đạt **20A/300V** (dư $1.85\times$, nhận dây `14–16 AWG`, thấp gọn `12.5 mm`, chỉ thêm `+1.824 đ`); lắp `U2` rời qua `J51` + `J3 (1×6)` **triệt tiêu 100% rủi ro lệch footprint bản clone `INA228` (bỏ khỏi nhóm đo thước kẹp!)** và bảo toàn 4-wire Kelvin nội trên module. |
| **5. Chiến lược mua `VOM1271T` & Linh kiện hiếm** | **Mua `10 con VOM1271T` tại `jlc.com.vn` (bậc giá 10+ = `72.400 đ`)** hoặc gom chung đơn LCSC/JLCPCB cùng `STP55NF06L`, `1.5KE43A` | Mua đúng 9 con `VOM1271T` (`85.700 đ/con`) hoặc thay bằng MOSFET không chữ `L` | Mua 10 con (`724.000 đ`) **rẻ hơn mua 9 con (`771.300 đ`) đúng `47.300 đ`** lại dư 1 con dự phòng! Cấm tuyệt đối dùng `STP55NF06` (không `L`) hay `IRFZ44N` vì không mở bão hòa ở `6.5 V`. |
| **6. Phương án dự phòng TVS `1.5KE43A`** | Chính: **`1.5KE43A`**; Dự phòng 1: **`1.5KE43CA`** (drop-in); Dự phòng 2: `P6KE43A` (600W); Khẩn SMD: `SMBJ36CA` (`IC11408`) | `1.5KE39A` ($V_{RWM}=33.3\text{ V}$) hoặc `1.5KE47A` ($V_C=64.8\text{ V}$) | Giữ chặt điều kiện kép $V_{RWM} > 34.20\text{ V}$ và $V_{C,\max} < 60\text{ V}$; `1.5KE43CA` thay thế trực tiếp cùng footprint DO-201AD mà không cần phân cực. |
| **7. Kiến trúc Hierarchical, Gầm `ESP32-S3` & 9 LED báo** | **Root + `9× Switch_Channel.kicad_sch`**; chỉ đặt trở `1206` dưới gầm `8.5 mm`; **9 LED `D111..D331` đặt lộ thiên**; khóa **Antenna Keepout** | Vẽ phẳng 9 kênh rời; nhét 9 LED xuống dưới thân DevKit; bỏ Test Points | Tận dụng plugin `Replicate Layout` Phase 6 cho vòng Gate `F.Cu`/`B.Cu`; gầm `~6.5 mm` thông thủy dư `10×` cho trở `1206`; 9 LED lộ thiên đọc trực quan 4 cấu hình; 7 TP miễn phí hỗ trợ đo dao động ký. |

---

## 2.4. Danh sách Linh kiện (BOM Việt Nam), Thư viện KiCad 10 & Bảng Kiểm tra Cơ khí theo Datasheet

### A. Master Component Count & Bảng BOM Việt Nam Chi tiết (Tier 1, Đồng 2oz)

> **Minh bạch phương pháp xác minh nguồn hàng VN:** Toàn bộ mã SKU (`ICxxxx` trên `thegioiic.com`, mã kho `chanhvinh.com`, báo giá bậc số lượng `jlc.com.vn`, tồn kho `linhkienhatech.com`, `banlinhkien.com`, `mouser.vn`, `shopee.vn`) đều được truy vấn xác thực trực tiếp theo từng domain nhà cung cấp bằng tìm kiếm web (không tự bịa slug URL hay đơn giá). Người dùng chỉ cần nhập đúng **Mã SKU** vào ô tìm kiếm của website tương ứng để mở chính xác trang sản phẩm.

#### 1. Bảng BOM Chính cho 1 Bo mạch (Khớp 100% Master Component Count Phase 1)

| STT | RefDes chuẩn hóa | Hạng mục Linh kiện | Mã linh kiện / MPN | Đóng gói (Package) | SL | Shop VN & Mã tra cứu đã xác minh | Đơn giá (VNĐ) | Thành tiền 1 bo (VNĐ) | Tình trạng kho, Phương án thay thế & Lưu ý kỹ thuật thực tế |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | --: | --: | :--- |
| 1 | `Q111, Q112 .. Q331, Q332` | MOSFET kênh N khóa 2 chiều (60V, 55A, Logic-Level) | **`STP55NF06L`** (STMicro) | TO-220AB (đứng) | **18** | **`linhkienhatech.com`** (tra `STP55NF06L`) / Chính hãng: **`jlc.com.vn`** (LCSC) hoặc **`mouser.vn`** | 16.000 | 288.000 | **Hiếm ở shop lẻ lớn** (`Thegioiic`/`Nshop`/`Hshop`/`Banlinhkien` không có). Xác nhận đúng vỏ **`TO-220AB`** (không lấy `STP55NF06LFP` vỏ nhựa kín) và **bắt buộc có chữ `L`**! **CẤM mua nhầm `STP55NF06` (không `L`) hoặc `IRFZ44N`** (`IC36749`). Dự phòng Logic-Level: **`IRLZ44N`** (55V 47A, `jlc.com.vn` ~5–23k đ hoặc Shopee ~8–15k đ). |
| 2 | `U11..U13, U21..U23, U31..U33` | Opto quang điện cách ly kích Gate (3750 Vrms, xả JFET) | **`VOM1271T`** (Vishay) | SOP-4 (pitch `2.54 mm`) | **9** | **`jlc.com.vn`** (tra `VOM1271T`) / **`chanhvinh.com`** (mã `1807174`) / **`mouser.vn`** | 85.700 | 771.300 | **KHÔNG sẵn ở shop bán lẻ phổ thông VN.** **`jlc.com.vn` có hàng:** 1–9 con = `85.700 đ`, **10–29 con = `72.400 đ`** $\Rightarrow$ **MẸO: Mua 10 con = `724.000 đ` (rẻ hơn mua 9 con `47.300 đ`, dư 1 con dự phòng!)**. Đặt gộp LCSC: ~38–65k đ/con. Thay thế chức năng (khác chân, không drop-in): `TLP3906` (SO6), `APV1121`. |
| 3 | `D11..D14, D21..D24, D31..D34, D41..D44` | Diode Schottky Bypass dàn PV (40V, 3A) | **`1N5822`** (STMicro) | DO-201AD **dựng đứng** (`P=5.08 mm`) | **16** | **`thegioiic.com`** — Mã **`IC11255`** *(phụ: `banlinhkien.com`, `chotroihn.vn`)* | 1.254 | 20.064 | **Sẵn hàng lớn (~2.722 con tại Thegioiic, giao trong ngày).** Bắt buộc lắp đủ 16 con; chân dây to `1.22–1.32 mm` $\Rightarrow$ dùng footprint `DO-201AD` drill `1.60 mm`. |
| 4 | `D50` | Diode TVS đơn hướng bảo vệ quá áp (36.8V / 59.3V, 1500W) | **`1.5KE43A`** | DO-201AD nằm ngang (`P=15.24 mm`) | **1** | **`jlc.com.vn`** (LCSC, gộp cùng `VOM1271T`) / **`shopee.vn`** / **`mouser.vn`** | 5.000 | 5.000 | **Shop lẻ VN không sẵn đúng áp 43V.** Giá LCSC ~2.5–3k đ, Shopee ~4–10k đ. Dự phòng drop-in 1:1: **`1.5KE43CA`**; dự phòng 600W: `P6KE43A` (DO-15); khẩn SMD: `SMBJ36CA` (`IC11408`). |
| 5 | `F1` | Cầu chì tổng bảo vệ quá dòng (15A, 250V, ống sứ dập hồ quang DC) | **Cầu chì sứ 15A `6×30 mm`** | Ống sứ `Ø6 × 30 mm` | **1** | **`thegioiic.com`** — Mã **`IC11734`** | 1.710 | 1.710 | **Còn ~435 cái tại Thegioiic.** Chọn ống sứ `6×30 mm` thay `5×20` (đế chỉ 6–10A) và thay `ATO` (chỉ `32 VDC < 34.2 V`). Khuyên mua thêm 3 con dự phòng. |
| 6 | `FH1` | Đế giữ cầu chì hàn PCB chịu dòng **≥15A** | **Đế cầu chì `6×30 mm` hàn PCB** | THT kẹp/đế `6×30 mm` | **1** *(dự trù 2 kẹp)* | **`thegioiic.com`** — Mã **`IC20074`** *(phụ: `dientudat.com`, `caka.vn`)* | 1.026 | 2.052 | **Còn ~1.195 cái tại Thegioiic.** **CẤM dùng đế `5×20 mm` `BLX-A` (6A) / `FH043` (10A)!** Xác nhận `IC20074` bán theo 1 đầu kẹp hay nguyên bộ (đã tính bảo thủ ×2) và **đo thước kẹp chân thực tế trước Phase 6**. |
| 7 | `U1` | Module Vi điều khiển trung tâm (16MB Flash, 8MB Octal PSRAM) | **`ESP32-S3-DevKitC-1 N16R8`** | Board 44 chân (`2×22`, Dual USB-C) | **1** | **`thegioiic.com`** — Mã **`IC42459`** *(phụ: `banlinhkien.com` 240.000 đ)* | 192.660 | 192.660 | **Còn 157 cái tại Thegioiic.** Tránh bản UNO/WeAct khác chân. **Bắt buộc mua trước và đo thước kẹp khoảng cách 2 hàng chân** (`22.86 mm` chính hãng vs `25.40 mm` clone `YD-ESP32-S3`)! |
| 8 | `J1, J2, J3` | Female Header `2.54 mm` **nhựa cao `8.5 mm`** (cắm `U1` & cổng tín hiệu `J3` `1×6` sang `U2`) | **Female Header `1×40 pin` 2.54 mm** (cao nhựa `8.5 mm`) | THT `2.54 mm` thẳng, tổng cao `11.8 mm` | **2 thanh** *(cắt `2×22` + `1×6`)* | **`thegioiic.com`** — Mã **`IC1328`** | 2.622 | 5.244 | **Còn 756 thanh tại Thegioiic.** Kiểm tra toán học cắt bỏ 1 chân/nhát: thanh 1 cắt `22 + 1 + 6 = 29 ≤ 40`, thanh 2 cắt `22` $\Rightarrow$ cắt dư cho `J3` `1×6` (0 đồng phát sinh; tương thích 1:1 nếu muốn hàn `PinHeader_1x06` cắm Dupont cái–cái). Khuyên mua **3 thanh** (`7.866 đ`) phòng hao hụt. |
| 9 | `U2` | Module cảm biến dòng/áp 20-bit I2C, 85V 10A, shunt **R015** *(lắp rời ngoài bo)* | **`Module INA228 R015`** (Shunt `15 mΩ` 0.1%, 2512 ≥2W) | Breakout chuẩn Adafruit `#5832` (`25.8×20.2 mm`, lắp rời qua `J51 + J3`) | **1** | **`thegioiic.com`** — Mã **`IC43553`** *(phụ: `shopee.vn` / `lazada.vn` 140k–300k đ)* | 241.680 | 241.680 | **`IC43553` Thegioiic hiện HẾT HÀNG (đặt order sớm); shop lẻ lớn khác không bán.** Shopee/Lazada có hàng OEM (7–14 ngày). **Bắt buộc xác nhận ký tự `R015` trên shunt** (tránh nhầm `R002`) và kiểm tra jumper `VBUS`; **KHÔNG cần đo thước kẹp footprint** vì đấu rời qua `J51 + J3`! |
| 10 | `J11..J14, J21..J24, J31..J34, J41..J44` | Domino 2P đầu vào 16 tấm PV (32 chân, dòng ≤2.70 A) | **`KF301-2-V`** (Kefa-Maixu, **`5.08 mm`**, 300V 10A) | THT 2P thẳng **`5.08 mm`**, có ngàm ghép | **16** | **`thegioiic.com`** — Mã **`IC7864`** *(phụ: `banlinhkien.com`, `nshopvn.com`, `caka.vn`)* | 1.710 | 27.360 | **Còn ~992 cái tại Thegioiic.** Dư $3.7\times$ cho dòng nhánh `2.70 A`. **CẤM mua nhầm `KF128-2-V` (`IC1167`)** vì bước **`5.00 mm`** gây lệch `1.28 mm` khi ghép 8 khối! |
| 11 | `J50, J51` | Domino 2P công suất tổng: `J50` ra sạc Suoer & `J51` nối `INA228` rời (4 chân, **`10.80 A`**, cầu chì `15 A`) | **`KF7.62-2`** (Cixi Kefa, **`7.62 mm`**, **20A/300V**, 22–12 AWG) | THT 2P thẳng liền khối **`7.62 mm`** | **2** | **`thegioiic.com`** — Mã **`IC5404`** | 1.824 | 3.648 | **Còn ~7.300 cái tại Thegioiic.** Dùng chung 100% footprint `KF7.62_1x02_P7.62mm_D1.65mm` cho cả `J50` & `J51`; dư $1.85\times$ dòng `10.80 A`, nhận dây `14–16 AWG` (tới `12 AWG`), thấp gọn `12.5 mm`, không tiếp điểm rút cắm trung gian. |
| 12 | `R111..R131, R211..R231, R311..R331` | Điện trở hạn dòng LED Opto (`R_LED`, 10.0 mA) | **`180 Ω`** 1/4W ±1% (`1800`) | **SMD `1206`** (3216M) | **9** | **`thegioiic.com`** — Mã **`IC6134`** | 114 | 1.026 | Sẵn kho VN (`Min` bán lẻ 25 con ≈ `2.850 đ`). |
| 13 | `R112..R132, R212..R232, R312..R332` | Điện trở hạn dòng LED báo (`R_stat`, 1.2 mA) | **`1.0 kΩ`** 1/4W ±1% (`1001`) | **SMD `1206`** (3216M) | **9** | **`thegioiic.com`** — Mã **`IC6142`** *(phụ: `banlinhkien.com`)* | 114 | 1.026 | Sẵn kho VN (`Min` 25 con ≈ `2.850–4.400 đ`). |
| 14 | `D111..D131, D211..D231, D311..D331` | LED báo trạng thái 9 khóa (xếp lộ thiên ngoài ESP32) | **LED SMD 1206 Đỏ / Xanh lá** ($V_F \approx 1.9\text{--}2.2\text{ V}$) | **SMD `1206`** (`3.2×1.6 mm`) | **9** | **`thegioiic.com`** — Đỏ **`IC5905`** hoặc Xanh lá **`IC5906`** | 342 | 3.078 | Sẵn kho (`Min` 10–20 con ≈ `3.420–6.840 đ`). Khuyên dùng **Đỏ** (`IC5905`, $V_F \approx 1.9\text{--}2.0\text{ V}$) cho dòng đúng `1.2 mA` ở 3.3V. |
| 15 | `R1, R2` | Điện trở kéo lên I2C dự phòng **`[DNP]`** | **`4.7 kΩ`** 1/4W ±1% **[DNP]** | **SMD `1206`** (3216M) | **2** | **`thegioiic.com`** — Mã **`IC55037`** | 176 | 352 | Sẵn kho (`Min` 25 con ≈ `4.400 đ`). Mặc định không hàn nếu `U2` đã có pull-up `10 kΩ`. |
| 16 | `C1` | Tụ gốm lọc nguồn `VS–GND` cho `INA228` | **`100 nF` (0.1 µF)** 50V ±10% X7R | **SMD `1206`** (3216M) | **1** | **`thegioiic.com`** — Mã **`IC7222`** | 570 | 570 | Sẵn kho (`Min` 10 con ≈ `5.700 đ`). Đặt cách chân `J3.1/J3.2` $\le 2\text{--}3\text{ mm}$. |
| — | **TỔNG BOM CHÍNH (1 BO)** | **Đúng 100% cấu hình Tier 1** *(30 SMD `1206`, `0× R_gs/C_gs/R_g`, 32 chân Domino `5.08 mm` + 4 chân `7.62 mm`)* | — | — | — | — | — | **1.564.770 đ** | **Áp dụng mẹo mua `10× VOM1271T` (`72.400 đ/con` tại `jlc.com.vn`):** Giảm còn **`1.517.470 đ`** (tiết kiệm `47.300 đ` + dư 1 opto!). |

#### 2. Bảng Phụ kiện Cơ khí & Tản nhiệt Dự phòng (Tùy chọn phụ — khuyến nghị mua đủ)

| STT | Vị trí lắp | Hạng mục | Quy cách | SL | Shop VN & Mã tra cứu | Đơn giá (VNĐ) | Thành tiền (VNĐ) | Ghi chú kỹ thuật |
| :-: | :--- | :--- | :--- | :-: | :--- | --: | --: | :--- |
| P1 | `Q121/122, Q221/222, Q321/322` (3 khóa giữa) | Nhôm tản nhiệt mini đơn TO-220 | 20×15×10 mm đen (chân hàn PCB) / bạc | **6** | **`thegioiic.com`** — Đen **`IC6189`** (1.277 cái) / Bạc **`IC1097`** (1.710 đ) | 2.052 | 12.312 | Lắp **riêng từng cánh cho từng MOSFET**, cấm bắt chung 1 thanh trần! |
| P2 | Kèm `P1` | Miếng lót cách điện Silicone TO-220 | Silicon `13×18` / `19×13 mm` | **6** | **`thegioiic.com`** (`TO-220 Miếng Cách Nhiệt Silicon`) | 1.710 | 10.260 | Cách điện lưng `Tab = Drain` với cánh nhôm. |
| P3 | Kèm `P1` | Hạt nhựa cách điện lỗ ốc M3 TO-220 | Hạt nhựa trắng M3 | **6** | **`thegioiic.com`** — Mã **`IC19098`** (734 cái) | 114 | 684 | Bắt buộc dùng kèm `P2` tránh thân ốc M3 nối tắt Drain ra nhôm. |
| P4 | Kèm `P1` | Bộ ốc + đai ốc M3 | Ốc M3×8/10 mm + đai ốc M3 | **6** | **`thegioiic.com`** (`Ốc M3`, `Đai ốc M3`) | ~1.000 | ~6.000 | Chọn chiều dài vừa đủ, không thò chạm linh kiện kế bên. |
| P5 | `H1..H4` (4 góc PCB) | **Trụ nhựa cách điện HEX-M3** + đai ốc nhựa | Nylon M3 dài 15–20 mm | **4 bộ** | **`thegioiic.com`** (`Trụ nhựa HEX-M3` + `Đai ốc nhựa M3`, tồn >10.000) | 1.026 | 4.104 | **Bắt buộc dùng trụ nhựa cách điện** (không dùng trụ đồng) vì mặt dưới bo nổi `-20.7 V`! |
| — | **Tổng phụ kiện tùy chọn** | — | — | — | — | — | **33.360 đ** | — |

#### 3. Bảng So sánh Thay thế Diode TVS `1.5KE43A` tại Thị trường VN

| Mã TVS | Gói chân | Công suất $P_{PP}$ | $V_{RWM}$ (phải $> 34.2\text{ V}$) | $V_{C,\max}$ (phải $< 60\text{ V}$) | Tình trạng hàng VN & Đánh giá kỹ thuật |
| :--- | :--- | :-: | :-: | :-: | :--- |
| **`1.5KE43A`** *(Chính)* | DO-201AD (THT) | **1500 W** | `36.8 V` (PASS) | `59.3 V` (PASS) | Đặt gộp `jlc.com.vn`/LCSC (~3k đ) hoặc Shopee (~5–10k đ). **Tốt nhất.** |
| **`1.5KE43CA`** *(Dự phòng 1)* | DO-201AD (THT) | **1500 W** | `36.8 V` (PASS) | `59.3 V` (PASS) | **Drop-in 1:1 cùng footprint**; loại 2 chiều (không phân cực khi hàn, không kẹp ngược $-0.7\text{ V}$). **Chấp nhận tốt.** |
| **`P6KE43A`** *(Dự phòng 2)* | DO-15 (THT nhỏ hơn) | **600 W** *(giảm $2.5\times$)* | `36.8 V` (PASS) | `59.3 V` (PASS) | Đặt `jlc.com.vn` / `mouser.vn` (~2–6k đ). Chịu xung $I_{PP} \approx 10.1\text{ A}$ (đủ dập xung $L=4\,\mu\text{H}$ nhưng biên thấp hơn); chân mảnh Ø0.8 mm. |
| **`SMBJ36CA`** *(Khẩn SMD)* | DO-214AA (**SMD**) | **600 W** | `36.0 V` (PASS) | `58.1 V` (PASS) | **Sẵn kho Thegioiic (`IC11408`, 570 đ, Min 10).** Chỉ dùng nếu đổi footprint `D50` sang SMD SMB. |
| `1.5KE39A` / `1.5KE47A` | DO-201AD | 1500 W | `33.3 V` (**FAIL!**) / `40.2 V` | `53.9 V` / `64.8 V` (**FAIL!**) | **CẤM DÙNG!** `39A` rò dòng ở `34.2 V`; `47A` kẹp $> 60\text{ V}$ làm thủng `STP55NF06L`. |

#### 4. Tổng Dự toán Chi phí Thực chi (Chưa gồm Gia công PCB 2 lớp đồng 2oz JLCPCB)
- **BOM thuần đúng 1 bo mạch:** **`1.564.770 VNĐ`** *(tăng `+1.824 đ` cho `J51 = KF7.62-2`)* $\longrightarrow$ áp dụng mẹo mua **`10× VOM1271T`** tại `jlc.com.vn` (`72.400 đ/con`): còn **`1.517.470 VNĐ`** *(tiết kiệm `47.300 đ` + dư 1 opto)*.
- **Cộng Phụ kiện cơ khí & tản nhiệt tùy chọn (6× tản nhiệt + cách điện + 4× trụ nhựa M3):** `+ 33.360 VNĐ`.
- **Cộng chênh lệch MOQ mua lẻ SMD `1206` (`Min` 10–25 con/mã) + 1 thanh header dư + 3 cầu chì sứ dự phòng:** `+ 24.340 VNĐ`.
- **Cộng phí vận chuyển dự kiến (gom 3 nguồn `Thegioiic` + `jlc.com.vn` + `linhkienhatech.com`/`Shopee`):** `+ ~90.000 – 120.000 VNĐ`.
- **$\Rightarrow$ Tổng dự toán thực chi mua tại VN (trọn gói đủ dự phòng & cơ khí):** **`~1.66 – 1.70 triệu VNĐ`**.
  - *Mẹo tối ưu ngân sách sinh viên:* Nếu gộp đặt `10× VOM1271T`, `20× STP55NF06L` (hoặc `IRLZ44N`), và `2× 1.5KE43A` trực tiếp từ kho **LCSC** đi kèm chung đơn gia công PCB tại **JLCPCB**, chi phí cụm bán dẫn giảm được **`~250.000 – 400.000 VNĐ`**, tổng thực chi chỉ còn **`~1.30 – 1.45 triệu VNĐ`**.

---

### B. Danh sách Thư viện KiCad 10 & Quy trình Nạp `impart GUI for KiCad`

#### 1. Đánh giá Thư viện đã Cài sẵn & Quy trình Nạp Ngoài bằng `impartGUI`
- **Plugin trên máy người dùng:** **`impartGUI`** (GitHub: `Steffen-W/Import-LIB-KiCad-Plugin`, mở từ PCB Editor: `Tools → External Plugins → impartGUI`). Hỗ trợ chính thức 4 nguồn: **SnapEDA (SnapMagic)**, **Ultra Librarian**, **SamacSys / Component Search Engine / Octopart** (ZIP định dạng KiCad `.kicad_sym`/`.kicad_mod`/`.step`) và **EasyEDA / LCSC** (nhập gói EasyEDA hoặc qua `easyeda2kicad` theo mã C-code, ví dụ **`C146286`** cho `VOM1271T`).
- **Thư viện đã cài sẵn trên máy:**
  - **KiCad 10 mặc định:** Phủ ~90% linh kiện (bao gồm toàn bộ 30 linh kiện SMD `1206`, `1N5822`, `1.5KExxA`, `Q_NMOS_GDS`, `TO-220-3_Vertical` *[cần sửa drill]*, `Domino 5.08 mm`, `Female Header` gồm cả `J3 1×6`, `NetTie_2`, `TestPoint`, `MountingHole`; riêng cặp `J50, J51` bước `7.62 mm` tạo chung 1 footprint dự án sửa drill vì họ `GMKDS-3`/`P7.62mm` mặc định KiCad chỉ có drill `1.30 mm`).
  - **`Espressif Library` (`espressif/kicad-libraries`):** Có sẵn `Espressif:ESP32-S3-DevKitC` cho **bản chính hãng rộng hàng chân `22.86 mm` (900 mil)** — cần đo kiểm bản clone VN (`25.40 mm` / 1000 mil).
  - **`SparkFun KiCad Libraries` & `Simple Libraries`:** Không dùng trực tiếp footprint bo Qwiic `INA2XX` của SparkFun; với Cách 2 lắp rời `U2`, PCB chính chỉ đặt `J3` (`PinSocket_1x06`) và `J51` (`KF7.62-2`) nên độc lập 100% với kích thước cơ khí mọi bản module `INA228`.
- **Quy tắc kiểm duyệt bắt buộc:** Mọi footprint tải qua `impartGUI` phải mở bằng **KiCad Footprint Editor** đối chiếu lại đủ 5 thông số: *(1) Pin Pitch, (2) Drill Hole cộng dung sai đồng 2oz `±0.08–0.10 mm`, (3) Pad Size & Annular Ring, (4) Thứ tự chân Pin 1/2/3/4 & cực tính Cathode, (5) Courtyard / chiều cao cơ khí*.

#### 2. Bảng Phân loại Thư viện KiCad 10 (Phủ 100% BOM Tier 1)

| Nhóm / RefDes | Linh kiện & SL | Nguồn Thư viện KiCad 10 | Tên Symbol chuẩn | Tên Footprint chuẩn / Khuyến nghị | Trạng thái / Hành động bắt buộc (2oz) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. MOSFET khóa** `Q111..Q332` | `18× STP55NF06L` *(dự phòng `IRLZ44N`)* | **KiCad 10 mặc định** *(nhân bản sửa drill)* | `Device:Q_NMOS_GDS` *(1=G, 2=D, 3=S)* | Gốc: `Package_TO_SOT_THT:TO-220-3_Vertical` $\rightarrow$ Lưu riêng **`TO-220-3_Vertical_D1.30mm`** | **BẮT BUỘC SỬA DRILL:** Drill gốc `1.10 mm` nhỏ hơn đường chéo chân max `1.124 mm`! Tăng drill **`1.25–1.30 mm`**, pad oval `2.00 × 2.40 mm`. |
| **2. Opto Gate Driver** `U11..U33` | `9× VOM1271T` (SOP-4, P=2.54 mm) | **Tải ngoài qua `impart GUI`** | Nạp từ **EasyEDA/LCSC `C146286`** hoặc **SnapEDA** (`VOM1271T`) | Footprint LCSC **`C146286`** / SnapEDA *(đối chiếu Vishay Doc `#83469`)* | **ĐỐI CHIẾU PAD SPAN:** Pitch `2.54 mm`, pad `0.95 × 1.35–1.40 mm`, khe trong `4.90–5.10 mm`, biên ngoài `7.40–7.70 mm` (không dùng `Package_SO:SOIC-4_4.55x3.7mm_P2.54mm` pad hẹp `0.55 mm`). |
| **3. Diode Bypass** `D11..D44` | `16× 1N5822` (DO-201AD **đứng**) | **KiCad 10 mặc định** | `Diode:1N5822` *(Pin 1=K, 2=A)* | `Diode_THT:D_DO-201AD_P5.08mm_Vertical_KathodeUp` *(hoặc `AnodeUp`)* | **SẴN DÙNG (PASS 2oz):** Drill `1.60 mm`, pad `Ø3.20 mm` — đút lọt tốt dây `1.22–1.32 mm`. Cấm chọn `DO-41` (`1.0 mm`)! |
| **4. Diode TVS** `D50` | `1× 1.5KE43A` (DO-201AD ngang) | **KiCad 10 mặc định** | `Diode:1.5KExxA` *(Pin 1=K, 2=A)* | `Diode_THT:D_DO-201AD_P15.24mm_Horizontal` | **SẴN DÙNG (PASS 2oz):** Drill `1.60 mm`, pad `Ø3.20 mm` — vừa cả Vishay (`1.32 mm`) & Littelfuse (`1.07 mm`). Chọn `P15.24mm` (không chọn `P12.70mm`). |
| **5. Cầu chì 15A + Đế** `F1` / `FH1` | `1× Cầu chì sứ 6×30 mm` (`IC11734`) + `1× Đế PCB` (`IC20074`) | **Tự tạo theo mẫu thật** *(tham chiếu `Fuse:Fuseholder_Cylinder-6.3x32mm_*`)* | `Device:Fuse` | Lưu thư viện dự án **`Fuseholder_6x30mm_IC20074`** | **`[Cần tạo thủ công / Đo thước kẹp thực tế]`** — Loại `BLX-A` (6A) & `ATO` (`32 VDC`). Đo trực tiếp bước 2 chân và tiết diện chân `IC20074` trước Phase 6! |
| **6. Vi điều khiển** `U1` + Header `J1, J2` | `1× ESP32-S3-DevKitC-1 N16R8` + `2× Header 1×22` (cao 8.5 mm) | **`Espressif Library`** + **KiCad 10 mặc định** | `Espressif:ESP32-S3-DevKitC` *(hoặc 2× `Connector_Generic:Conn_01x22`)* | Chính hãng (`22.86 mm`): `Espressif:ESP32-S3-DevKitC`; Linh hoạt: `2× Connector_PinSocket_2.54mm:PinSocket_1x22_P2.54mm_Vertical` | **`[Cần tạo thủ công / Đo thước kẹp thực tế]`** — Chính hãng rộng hàng chân `22.86 mm`, clone `YD-ESP32-S3` VN rộng `25.40 mm`! Phải đo bo thật `IC42459` trước khi xuất Gerber. |
| **7. Cổng tín hiệu `INA228`** `J3` *(+ `U2` lắp rời)* | `1× Header 1×6` (`J3`) nối dây Dupont `≤5 cm` sang `1× Module INA228 R015` (`U2` rời) | **KiCad 10 mặc định** *(không cần tạo footprint `U2` trên PCB chính!)* | `Connector_Generic:Conn_01x06` *(tín hiệu `J3`; `U2` chú thích khối rời)* | `Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Vertical` *(tương thích 1:1 `PinHeader_1x06_P2.54mm_Vertical`)* | **SẴN DÙNG (PASS 2oz — ĐÃ LOẠI KHỎI NHÓM ĐO THƯỚC KẸP!):** Đúng 6 chân `3V3, GND, SCL, SDA, ALRT, VBUS` (`drill 1.00 mm`, pad `Ø1.70 mm`); đường dòng `10.80 A` đi hoàn toàn qua **`J51` (`KF7.62-2`)**! |
| **8a. Domino vào PV** `J11..J44` (16×) | `16× KF301-2-V` (`IC7864`, **`5.08 mm`**, 10A) | **KiCad 10 mặc định** | `Connector:Screw_Terminal_01x02` | `TerminalBlock:TerminalBlock_bornier-2_P5.08mm` | **SẴN DÙNG (PASS 2oz):** Drill `1.52 mm`, pad `Ø3.00 mm`. **Cấm mua `KF128-2-V` (`IC1167`, `5.00 mm`)!** |
| **8b. Domino công suất tổng** `J50, J51` (2× — **ĐÃ CHỐT**) | **`2× KF7.62-2`** (`IC5404`, bước **`7.62 mm`**, **20A/300V**, liền khối) | **Tự tạo từ mẫu `TerminalBlock`** *(hoặc nạp `KF7.62-2P` từ EasyEDA/LCSC qua `impartGUI` & sửa drill 2oz)* | `Connector:Screw_Terminal_01x02` | Lưu thư viện dự án **`KF7.62_1x02_P7.62mm_D1.65mm`** *(dùng chung 100% cho cả `J50` & `J51`; **KHÔNG** dùng footprint `GMKDS-3`/`P7.62mm` mặc định KiCad drill `1.30 mm`!)* | **BẮT BUỘC TẠO/SỬA DRILL 2oz:** Chân chữ nhật `0.80–0.85 × 1.20 mm` (chéo max `1.471 mm`) > drill `1.30 mm` gốc KiCad (tắc lỗ 100%) và vượt biên âm `1.40 mm` của lỗ `1.50 mm`! Đặt **drill `1.65–1.70 mm`**, pad tròn **`Ø3.60 mm`** (khe đồng `4.02 mm`); đo thước kẹp kiểm lại khoảng cách tâm chân tới mép thân `IC5404` thực tế trước Phase 6. |
| **9a. Điện trở SMD 1206** `R111..R332`, `R1, R2` | `9× 180 Ω` + `9× 1 kΩ` + `2× 4.7 kΩ [DNP]` = **20×** | **KiCad 10 mặc định** | `Device:R` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` | **SẴN DÙNG:** Pad hàn tay rộng, cao `≤0.65 mm` lọt gọn gầm `ESP32-S3`. |
| **9b. LED SMD 1206** `D111..D331` | `9× LED SMD 1206` (Đỏ / Xanh lá) | **KiCad 10 mặc định** | `Device:LED` *(Pin 1=K, 2=A)* | `LED_SMD:LED_1206_3216Metric_Pad1.42x1.75mm_HandSolder` | **SẴN DÙNG:** Pad 1 = Cathode (vạch `F.SilkS`); đặt lộ thiên ngoài thân ESP32. |
| **9c. Tụ SMD 1206** `C1` | `1× 100 nF` 50V X7R | **KiCad 10 mặc định** | `Device:C` | `Capacitor_SMD:C_1206_3216Metric_Pad1.30x1.75mm_HandSolder` | **SẴN DÙNG:** Đặt sát chân `J3.1/J3.2` (`3V3–GND`) $\le 2\text{--}3\text{ mm}$. |
| **10. Phụ trợ PCB** `NT1`, `TP1..TP7`, `H1..H4` | `1× Net-Tie`, `7× TP`, `4× Lỗ M3` | **KiCad 10 mặc định** | `Device:NetTie_2`, `Connector:TestPoint`, `Mechanical:MountingHole` | `NetTie:NetTie-2_SMD_Pad2.0mm`, `TestPoint:TestPoint_Pad_D1.5mm`, `MountingHole:MountingHole_3.2mm_M3` | **SẴN DÙNG (0 đồng BOM):** `H1..H4` NPTH `3.2 mm`, courtyard đầu trụ nhựa M3 `Ø6.2 mm`. |

---

### C. Bảng Kiểm tra Thông số Cơ khí theo Datasheet Gốc (Đầy đủ 8 cột — Chuẩn đồng 2oz)

*(Quy tắc khoan lỗ cho PCB đồng 2oz có dung sai mạ Finished Hole Size `±0.08–0.10 mm`: $D_{\text{drill}} \ge d_{\text{lead,max}} + 0.20\text{--}0.30\text{ mm}$; với chân chữ nhật $b \times c$, đường chéo $d_{\text{lead,max}} = \sqrt{b_{\max}^2 + c_{\max}^2}$.)*

| Linh kiện & Package | Nguồn Datasheet Gốc (Hãng + Mã tài liệu) | Pin Pitch (mm) | Kích thước chân & **Drill Hole khuyến nghị (2oz)** | Kích thước Pad đồng khuyến nghị (mm) | Thứ tự chân (*Pin Numbering* & Cực tính) | Đường bao cơ khí (*Body / Courtyard*, mm) | Độ cao (*Height*, mm) & Kiểm tra khe hở |
| :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| **`STP55NF06L`** (TO-220AB đứng) *(dự phòng `IRLZ44N`)* | **STMicroelectronics** `STP55NF06L / STB55NF06L` Datasheet (JEDEC TO-220) | **2.54** (`e=2.40–2.70`; tổng `e1=4.95–5.15`) | `b=0.61–0.88`, `c=0.49–0.70` $\Rightarrow$ **chéo max `1.124 mm`** *(vai `b1=1.14–1.70` không ấn lún)*.<br>**Drill: `1.25–1.30 mm`** *(sửa từ `1.10 mm` gốc KiCad!)* | **Oval `2.00 × 2.40`** *(Pin 1 vuông bo góc; khe đồng `0.54 mm`)* | Nhìn mặt có chữ, chân hướng xuống: **1=G, 2=D, 3=S, Tab lưng=D** | Body `10.40 × 4.60` max; Courtyard `11.0 × 5.2`; **chừa khe `5–6 mm` quanh thân** gắn tản nhiệt đơn | **`~19.5–20.5 mm`** (thân `15.75` + chân đứng `~4 mm` tới vai `b1`). Đặt ngoài gầm ESP32 |
| **`VOM1271T`** (SOP-4 SMD) | **Vishay Semiconductors** `VOM1271` Datasheet (**Doc `#83469`**, Rev. 1.9) | **2.54** *(giữa 1–2 và 3–4)* | Chân gull-wing rộng `~0.40 mm`; tổng sải `~6.8–7.0 mm`.<br>**SMD (0 drill)** | **`0.95 × 1.35–1.40`** *(hàn tay)*; khe trong `4.90–5.10`, biên ngoài `7.40–7.70` (tâm–tâm `6.25`) | Chấm tròn đánh dấu Pin 1: **1=Anode (+LED), 2=Cathode (-LED), 3=Source (-VOUT), 4=Gate (+VOUT)** | Body `~4.40 × 3.80–4.30`; Courtyard `~8.0 × 5.0` *(**Cấm đồng khe giữa `≥4.9 mm`** giữ `3750 Vrms`)* | **`≤2.00 mm`** max (thấp, đặt sát khe giữa `Q1–Q2` nén $L_{\text{loop}}$) |
| **`1N5822`** (DO-201AD **dựng đứng**) | **Vishay** `1N5820–1N5822` (**Doc `#88526`**) & **onsemi** `1N5822` Datasheet | **5.08** *(khớp 1:1 Domino!)* | Đường kính dây chân **`1.22–1.32 mm`** (`0.048"–0.052"`).<br>**Drill: `1.60 mm`** *(PASS 2oz)* | **Tròn `Ø3.20`** *(Pin 1=K vuông `3.20×3.20`; khe đồng `1.88 mm`)* | **Pin 1 = Cathode (K)** (vạch trắng, nối `PV+` tấm); **Pin 2 = Anode (A)** (nối `PV-` tấm) | Thân `Ø4.80–5.30` max; Courtyard đứng `~8.5 × 5.8` | **`~13.0–14.0 mm`** (thân `7.20–9.50` + bán kính uốn chân đỉnh `~3.5–4.0 mm`) |
| **`1.5KE43A`** (DO-201AD nằm ngang) | **Vishay** `1.5KE` (**Doc `#88301`**) & **Littelfuse** `1.5KE` Datasheet | **15.24** *(tránh `12.70` uốn quá gắt)* | Littelfuse `0.96–1.07 mm`; Vishay `1.22–1.32 mm`.<br>**Drill: `1.60 mm`** *(vừa cả 2 hãng)* | **Tròn `Ø3.20`** *(Pin 1=K vuông `3.20×3.20`)* | **Unidirectional:** **Pin 1 = Cathode (K)** (vạch trắng → `PV_PROT_POS`); **Pin 2 = Anode (A)** (→ `PV_NEG`) | Body `Ø4.79–5.30 × L 7.24–9.53`; Courtyard ngang `18.8 × 5.8` | **`~5.5–6.0 mm`** (nằm sát PCB) |
| **Cầu chì sứ `15A 6×30 mm` (`IC11734`) + Đế/Kẹp `6×30 mm` (`IC20074`)** | Tiêu chuẩn cầu chì `6×30 mm` / `6.3×32 mm` & thông số kẹp PCB OEM `IC20074` (`Thegioiic`) | **`~24.0–30.0`** *(**đo thước kẹp `IC20074`!**)* | Chân kẹp tròn hoặc dẹt `~1.2×0.5` đến `1.5×0.8 mm`.<br>**Drill: `1.50–1.80 mm`** *(hoặc rãnh oval mạ đồng nếu chân dẹt `≥1.8 mm` — đo thực tế)* | **Tròn/Oval `Ø3.50–4.00`** *(nối vùng đồng 2oz rộng tản nhiệt `10.8–15 A`)* | **Không phân cực** (2 đầu đối xứng `PV_POS_RAW → PV_PROT_POS`) | Ống sứ `Ø6.0 × L 30.0`; Courtyard cả bộ `~34.0 × 10.0` *(chừa khoảng rút/lắp cầu chì phía trên)* | **`~11.0–15.0 mm`** (kẹp hở) |
| **`ESP32-S3-DevKitC-1 N16R8`** (`U1`) + **`2× Header 1×22`** (`J1, J2`) | **Espressif Systems** `ESP32-S3-DevKitC-1 v1.0/v1.1` User Guide & `PinSocket 2.54mm` | Dọc **`2.54`**; **2 hàng chân**: Chính hãng **`22.86`** (900 mil) vs Clone `YD-ESP32-S3` **`25.40`** (1000 mil) | Chân header cái `~0.60 × 0.40 mm` (chéo `0.72 mm`).<br>**Drill: `1.00 mm`** *(khớp sẵn KiCad)* | **Tròn `Ø1.70`** *(Pin 1 vuông; khe đồng `0.84 mm`)* | 2×22 chân (`J1` trái Pin 1=`3V3`..22=`GND`, `J2` phải — soi kỹ in lụa bo `IC42459` thật; **cấm `GPIO35/36/37`**) | Chính hãng: `25.40 × 62.74`; Clone VN: `~27.94 × 69–70` *(giữ trống **Antenna Keepout**)* | Header cao **`8.50 mm`** (chân đáy DevKit nhô `1.5–2.0 mm` $\Rightarrow$ **thông thủy gầm `~6.5 mm`**, dư `10×` trở `1206`!); tổng cao `~16–18 mm` |
| **Header tín hiệu `J3` (`1×6` 2.54 mm) + `Module INA228 R015` (`U2` lắp rời)** | **TI `INA228` (`SBOSA00`)** + **Adafruit PID `#5832`** (`learn.adafruit.com`) & `PinSocket 2.54mm` | Header `J3` trên PCB: **`2.54`** (6 chân); `U2` lắp rời ngoài bo qua `J51` + `J3` | Chân header `0.60 × 0.40 mm` (chéo `0.72 mm`).<br>**`J3` Drill: `1.00 mm`** *(PASS 2oz, tương thích 1:1 `PinSocket_1x06` & `PinHeader_1x06`; 0 dòng công suất qua `J3` — `10.80 A` đi qua `J51`!)* | **`J3`: Tròn `Ø1.70`** *(Pin 1 vuông; khe đồng `0.84 mm`)* | **`J3` cố định 6 chân:** `1=3V3, 2=GND_LOGIC, 3=I2C_SCL, 4=I2C_SDA, 5=INA_ALERT, 6=PV_PROT_POS (VBUS)` *(khớp 6 chân đầu `#5832`; nếu bản clone đảo thứ tự chỉ cần hoán đổi đầu dây Dupont `≤5 cm`! Jumper `VBUS–VIN+` & `A0/A1` mặt lưng `#5832` mặc định MỞ, địa chỉ `0x40`)* | `J3` trên PCB: `15.24 × 2.54` (Courtyard `~16.2 × 3.5`); `U2` rời ngoài bo (`#5832`: `25.8 × 20.2`, có 2 lỗ M2/M2.5 gắn cách điện) | `J3` `PinSocket`: **`8.50 mm`** *(hoặc `PinHeader` `~8.5 mm`)*; đặt `J3` kề sát `J51` trên mép bo, không vướng cơ khí PCB chính |
| **Domino vào PV `KF301-2-V`** (`J11..J44`, 16×, ≤2.7A) | **Cixi Kefa `KF301-5.08`** Datasheet (300V / 10A) | **5.08** *(16 chân/cạnh + khe 2.54 = `85 mm < 95 mm`)* | Chân `~0.7 × 0.8 mm` (chéo `1.06 mm`).<br>**Drill: `1.45–1.52 mm`** *(khớp `bornier-2`: `1.52 mm`)* | **Tròn `Ø3.00`** *(Pin 1 vuông; khe đồng `2.08 mm`)* | Cố định **Pin 1 = `(-)`**, **Pin 2 = `(+)`** dọc cột; miệng cắm dây hướng ra mép ngoài PCB | Rộng `10.16 × sâu 7.6` (ghép khối bằng ngàm) | **`~10.0–14.0 mm`** |
| **Domino công suất tổng `KF7.62-2`** (`J50, J51`, 2×, `IC5404` — **ĐÃ CHỐT**, liền khối 20A/300V) | **Cixi Kefa Elec `KF7.62`** Series Datasheet (20A UL / 24A IEC, 300V, 22–12 AWG) | **7.62** (`0.300"`) | Chân chữ nhật **`0.80–0.85 × 1.20 mm`** $\Rightarrow$ **chéo max `1.471 mm`** *(hãng khuyến nghị `1.50 mm` cho 1oz)*.<br>**Drill 2oz: `1.65–1.70 mm`** *(sửa từ `1.30 mm` gốc KiCad `GMKDS-3`/`P7.62mm`!)* | **Tròn `Ø3.60`** (`3.50–3.80`, Pin 1 vuông; khe đồng `4.02 mm`, chịu lực siết vít 20A & tản nhiệt `10.8 A`) | **`J50`:** `Pin 1 = PV_NEG`, `Pin 2 = PV_OUT_POS` (ra sạc Suoer); **`J51`:** `Pin 1 = PV_PROT_POS` (→ `U2 VIN+`), `Pin 2 = PV_OUT_POS` (← `U2 VIN-`); miệng bắt vít hướng ra mép ngoài PCB | Body rộng **`15.24`** × sâu **`12.00`** (`12.0–12.7`, sâu hơn `KF301` `4.4 mm`); Courtyard **`16.3 × 13.0`** | **`12.40–12.60 mm`** *(thấp gọn hơn bộ plug-in `2EDGV+2EDGK` `~26–27 mm` tới `~14 mm`!)* |
| **Điện trở SMD `1206`** (`20×`: `R111..R332`, `R1, R2`) | **Yageo `RC1206`** Datasheet (3216 Metric) | Pad tâm–tâm `~3.20` | Điện cực `0.45 ± 0.20 mm`. **SMD (0 drill)** | **`1.30 × 1.75`** (`HandSolder`, chuẩn KiCad 10) | **Không phân cực** | Body `3.10 × 1.60 ± 0.10`; Courtyard `~5.10 × 2.25` | **`0.55 ± 0.10 mm`** (max `0.65 mm`) — **PASS gầm ESP32 `6.5 mm` dư `>5.8 mm`!** |
| **LED SMD `1206`** (`9×`: `D111..D331`) | **Kingbright / Everlight `1206`** SMD LED Datasheet (3216 Metric) | Pad tâm–tâm `~3.10` | Điện cực `~0.50 mm`. **SMD (0 drill)** | **`1.42 × 1.75`** (`HandSolder`, chuẩn KiCad 10) | **PHÂN CỰC:** **Pad 1 = Cathode (K)** (vạch `F.SilkS`, → `GND_LOGIC`), **Pad 2 = Anode (A)** (→ `R_stat`) | Body `3.20 × 1.60`; Courtyard `~5.15 × 2.25` | **`0.80–1.10 mm`** — **Xếp lộ thiên** ma trận 3×3 ngoài thân ESP32 |
| **Tụ gốm SMD `1206`** (`1×`: `C1` 100nF) | **Samsung `CL31` / Murata `GRM31`** 1206 MLCC 100nF X7R 50V | Pad tâm–tâm `~3.20` | Điện cực `0.50 ± 0.25 mm`. **SMD (0 drill)** | **`1.30 × 1.75`** (`HandSolder`, chuẩn KiCad 10) | **Không phân cực** | Body `3.20 × 1.60 ± 0.15`; Courtyard `~5.10 × 2.25` | **`0.85–1.25 mm`** (đặt sát chân `J3.1/J3.2` $\le 2\text{--}3\text{ mm}$) |

---

### D. Tóm tắt Kết quả Đối chiếu Chéo 100% (`Phase 1 ↔ Kiến trúc ↔ BOM VN ↔ Thư viện/Footprint`)
- **Kiểm đếm & Số học BOM (`PASS 100%`):** Khớp toàn bộ danh mục Phase 1 (`18× STP55NF06L`, `9× VOM1271T`, `16× 1N5822`, `1× 1.5KE43A`, `30× SMD 1206`, `0× R_gs/C_gs/R_g`, **`36` chân Domino** = `32× 5.08 mm` + `4× 7.62 mm`); tổng 16 dòng BOM chính = **`1.564.770 đ`** (`10× VOM1271T` = **`1.517.470 đ`**), phụ kiện = `33.360 đ`.
- **Chốt cầu chì sứ `6×30 mm` (`F1/FH1`):** Loại đế `5×20 mm` (`6–10 A`) và loại cầu chì lưỡi ô tô `ATO` (`32 VDC < 34.2 V`) $\Rightarrow$ đồng bộ `IC11734` + `IC20074` (`Fuseholder_6x30mm_IC20074` `[Đo thước kẹp]`).
- **Chốt Domino 36 chân (`J11..J44` & `J50, J51`):** Chặn bẫy `KF301`/`KF128` (`10 A`) và `IC1167` (`5.00 mm`) $\Rightarrow$ đồng bộ `16× KF301-2-V` (`5.08 mm`) + **`2× KF7.62-2` (`IC5404`, `20A/300V`) cho `J50` & `J51`** dùng chung footprint **`KF7.62_1x02_P7.62mm_D1.65mm`** (nâng từ `1.30 mm` gốc KiCad `GMKDS-3` cho chân chéo `1.471 mm`).
- **Sửa lỗ khoan `2oz` cho MOSFET & xác nhận `DO-201AD`:** Nhân bản **`TO-220-3_Vertical_D1.30mm`** (nâng từ `1.10 mm` gốc KiCad cho chân chéo `1.124 mm`); xác nhận `DO-201AD` (`1.60 mm`) PASS cho cả `1N5822` & `1.5KE43A`.
- **Đấu nối `INA228 R015` Cách 2 & Rút gọn danh sách đo thước kẹp còn đúng `2` hạng mục:** Chuyển `U2` sang lắp rời qua **`J51` (`KF7.62-2`, dây `14–16 AWG` `2–4 cm`) + `J3` (`PinSocket_1x06`, dây Dupont `≤ 5 cm`)** giúp **loại bỏ hoàn toàn `U2` khỏi danh sách `[Cần đo thước kẹp thực tế]`** — toàn dự án chỉ còn đúng **`2` hạng mục cần đo thực tế** là **`U1` (`ESP32-S3 DEV KIT V2.0`, `22.86 mm` vs `25.40 mm`)** và **`FH1` (`IC20074`)**! Giữ nguyên xác thực `learn.adafruit.com` rằng jumper mặt lưng `VBUS–VIN+` & `A0/A1` của `#5832` **mặc định MỞ** (`0x40`) nên trích sẵn `J51.1 → J3.6 (VBUS)` trên PCB chính.

---

### E. Danh sách Tệp đã Cập nhật (Phase 2)
- `e:\dh\DoAngd1\kicad\project_log.md` — Cập nhật trạng thái Phase 1 sang **Đã chốt (Tier 1 ~125×95 mm, PCB 2 lớp đồng 2oz, 30 linh kiện phụ SMD 1206)** và bổ sung đầy đủ 5 mục Phase 2 (`2.1` đến `2.5`).

---

## 2.5. Nhật ký Vấn đề Gặp phải & Cách Giải quyết (Issues & Solutions Log — Phase 2)

### `ISS-2.1` — Linh kiện lõi hiếm ở shop bán lẻ VN (`VOM1271T`, `STP55NF06L`, `1.5KE43A`, `INA228 R015`) & Bẫy mua nhầm MOSFET Standard-Level
- **(a) Mô tả vấn đề:** Cả 4 linh kiện trọng yếu nhất của đồ án (`VOM1271T`, `STP55NF06L`, `1.5KE43A`, `Module INA228 R015`) đều không đồng thời có sẵn tại các shop bán lẻ lớn VN (`Thegioiic`, `Nshop`, `Hshop`, `Banlinhkien`); đặc biệt các shop VN phổ biến mã `STP55NF06` (không hậu tố `L`) và `IRFZ44N` rất dễ bị tư vấn thay nhầm.
- **(b) Nguyên nhân gốc rễ:** Thị trường bán lẻ trong nước chủ yếu nhập MOSFET Standard-Level kích 10–12 V và module `INA219`/`INA226`; opto quang điện `VOM1271T` và TVS đúng ngưỡng `43 V` là linh kiện chuyên dụng công nghiệp *(xem `ISS-1.4` về lý do bắt buộc dùng MOSFET Logic-Level có chữ `L` cho `VOM1271T`)*.
- **(c) Giải pháp đã chọn & lý do:** Gom đơn theo 3 đầu mối xác thực: (1) `Thegioiic.com` cho toàn bộ linh kiện phổ thông, cơ khí, `ESP32-S3`, `1N5822`, SMD `1206`, Domino, cầu chì `6×30 mm`; (2) `jlc.com.vn` (hoặc đặt trực tiếp **LCSC** gộp đơn PCB **JLCPCB** để tiết kiệm `250–400k đ`) cho **`10× VOM1271T`** (tận dụng bậc giá 10+ rẻ hơn mua 9 con `47.300 đ`!), `1.5KE43A` (dự phòng `1.5KE43CA`), và `STP55NF06L` (hoặc `linhkienhatech.com` xác nhận đúng vỏ `TO-220AB` có chữ `L`; dự phòng Logic-Level `IRLZ44N`); (3) đặt sớm `Module INA228 R015` (`IC43553` order hoặc Shopee xác nhận chữ `R015` trên shunt).
- **(d) Tác động/lưu ý tới các Phase sau:** Người dùng cần đặt mua sớm `VOM1271T`, `INA228 R015`, `ESP32-S3` và `IC20074` (song song Phase 3–5) để có mẫu thật đo thước kẹp đúng **`2` hạng mục `U1` và `FH1`** trước khi xuất Gerber Phase 6 *(riêng `U2` đã đấu nối rời Cách 2 qua `J51 + J3` nên không chặn tiến độ PCB chính)*.

### `ISS-2.2` — Bẫy đế cầu chì `5×20 mm` chỉ `6–10 A`, giới hạn `32 VDC` của cầu chì lưỡi ô tô `ATO/Mini Blade` & đánh đổi vị trí `F1` với dòng ngược ắc quy
- **(a) Mô tả vấn đề:** (1) Đế cầu chì `5×20 mm` phổ thông VN (`BLX-A` 6A, `FH043` 10A) quá tải nhiệt ở dòng `10.8–15 A`; (2) Cầu chì lưỡi ô tô `ATO/Mini Blade` 15A bán lẻ VN chỉ định mức **`32 VDC < V_{oc,4S} = 34.20 VDC`**; (3) Với thứ tự `F1 → TVS → INA228 → J50`, nếu sạc Suoer hỏng chập ngược cực từ ắc quy 12V 20Ah, dòng ngược đi qua `R015` trước khi tới `F1`.
- **(b) Nguyên nhân gốc rễ:** Đế `5×20 mm` dân dụng tối ưu cho tải AC nhỏ, còn cầu chì ô tô thiết kế cho hệ 12/24V (ngưỡng 32VDC, không cắt dập hồ quang DC an toàn ở 34.2V); mặt khác hệ PV–ắc quy có nguồn năng lượng ở cả hai đầu vào/ra.
- **(c) Giải pháp đã chọn & lý do:** (1) Loại bỏ cả đế `5×20 mm` 10A lẫn cầu chì ô tô `32 VDC`, chốt cặp **`Cầu chì sứ 15A 6×30 mm` (`IC11734`, 250V cát dập hồ quang) + `Đế cầu chì 6×30 mm hàn PCB` (`IC20074`, 15–20A)** gắn nhãn **`[Cần tạo thủ công / Đo thước kẹp thực tế]`** (kiểm tra bước chân `24–30 mm`, tiết diện chân và lực kẹp đồng dày khi nhận hàng); (2) Giữ nguyên thứ tự `F1 → TVS → INA228 → J50` để cô lập dàn PV `34.2 V` khi tháo `F1` sửa mạch và bảo vệ chập TVS, đồng thời bắt buộc lắp **cầu chì bảo vệ ngoài `20–30 A` sát cọc dương ắc quy 12V**.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5–6 tạo footprint custom `Fuseholder_6x30mm_IC20074` theo số đo thật, đổ vùng đồng 2oz rộng ôm sát 2 pad `FH1` tản nhiệt và in cảnh báo thứ tự đấu nối ắc quy lên `F.SilkS`.

### `ISS-2.3` — Bẫy định mức `10 A` & bước chân `5.00 mm` trên Domino VN và lỗ khoan gốc `1.30 mm` của KiCad `P7.62mm` nhỏ hơn chân `KF7.62-2` (`1.471 mm`)
- **(a) Mô tả vấn đề:** (1) Cả `KF301` lẫn `KF128` phổ thông tại VN đều chỉ chịu `10 A < 10.80 A` (không đạt cho `J50, J51`); (2) Mã `KF128-2-V` (`IC1167`) tại Thegioiic có bước mét **`5.00 mm`** gây lệch tích lũy `1.28 mm` sau 8 khối ghép trên bo `5.08 mm`; (3) Khi chốt `J50` & `J51` dùng **`2× KF7.62-2` (`IC5404`, 20A/300V, bước `7.62 mm`)**, chân đồng chữ nhật `0.80–0.85 × 1.20 mm` có **đường chéo cực đại `1.471 mm`** — lớn hơn lỗ khoan mặc định **`1.30 mm`** của họ `TerminalBlock_Phoenix:GMKDS-3` / `P7.62mm` trong KiCad 10 (lưu ý KiCad 10 không có `MKDS-3-2-7.62`) và vượt cả biên âm `1.40 mm` của lỗ `1.50 mm` trên mạch đồng 2oz.
- **(b) Nguyên nhân gốc rễ:** Thị trường VN trộn lẫn chuẩn mét `5.00 mm` / inch `5.08 mm` với lá kẹp mỏng 10A; các footprint `P7.62mm` mặc định trong KiCad thiết kế theo chân mảnh của hãng châu Âu trên đồng 1oz, trong khi `KF7.62-2` (20A) dùng chân bản rộng dày chịu tải lớn trên PCB 2oz có dung sai lỗ mạ `-0.10 mm`.
- **(c) Giải pháp đã chọn & lý do:** Cố định `J11..J44` dùng **`KF301-2-V` (`IC7864`, đúng `5.08 mm`, 10A)** với footprint `TerminalBlock_bornier-2_P5.08mm` (`drill 1.52 mm`); chốt cả **`J50` và `J51`** dùng **`2× KF7.62-2` (`IC5404`, 20A/300V liền khối)** và **tạo 1 footprint dự án dùng chung `KF7.62_1x02_P7.62mm_D1.65mm`** với **drill `1.65–1.70 mm`** (biên âm 2oz vẫn đạt `1.55–1.60 mm > 1.471 mm`), pad tròn **`Ø3.60 mm`** (`khe đồng 4.02 mm`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 lưu `KF7.62_1x02_P7.62mm_D1.65mm` vào thư viện dự án `.pretty` cùng `TO-220-3_Vertical_D1.30mm` và gán cho cả `J50, J51`; Phase 6 lưu ý thân `KF7.62-2` sâu `12.0–12.7 mm` (sâu hơn `KF301` `4.4 mm`) và đo thước kẹp xác nhận khoảng cách tâm chân tới mép vỏ `IC5404` thực tế trước khi khóa vị trí sát mép PCB.

### `ISS-2.4` — Nguy cơ nghẽn dòng `10.80 A` qua Header `2.54 mm`, Sai khác biến thể `Module INA228` (`R015` vs `R002`, Adafruit `#5832` vs Clone VN) & Đánh đổi nhiệt khi lắp rời Cách 2
- **(a) Mô tả vấn đề:** (1) Chân pin header `2.54 mm` (`0.64 mm` vuông) chỉ định mức `2–3 A`/chân nên sẽ quá nhiệt nghiêm trọng nếu dẫn dòng tổng `10.80 A` vào shunt `INA228`; (2) Các shop TMĐT VN bán lẫn lộn bản `R015` (`15 mΩ`, 10A) với `R002` (`2 mΩ`, 20A+), khác kích thước PCB, số chân header (`1×6`/`1×8`), khoảng cách cọc `VIN±`, vị trí pull-up I2C và trạng thái jumper `VBUS`; (3) Khi chuyển sang lắp rời ngoài bo (Cách 2), shunt `R015` không còn nhận tản nhiệt phụ từ đồng 2oz của PCB chính.
- **(b) Nguyên nhân gốc rễ:** Module breakout bên thứ ba không theo chuẩn cơ khí duy nhất nên việc vẽ footprint hàn cứng `U2` lên PCB chính mang rủi ro sai kích thước/chân rất cao trước khi có hàng thật; trên bản Adafruit `#5832` (`IC43553`), cả jumper `VBUS–VIN+` lẫn `A0/A1` ở mặt lưng đều **mặc định MỞ (Open)** (địa chỉ mặc định `0x40`, nhưng `VBUS` mặc định tách rời cho Low-side).
- **(c) Giải pháp đã chọn & lý do:** Chốt **Cách 2 (Lắp `U2` rời ngoài bo qua Domino `J51` + Header `J3` `1×6`)**: (1) Đường dòng `10.80 A` đi độc lập qua **`J51` (`KF7.62-2`, 20A/300V, dùng chung footprint `J50`)** nối dây **`14–16 AWG` cực ngắn (`2–4 cm`)** tới cọc `VIN+/VIN-` trên `U2` — triệt tiêu 100% rủi ro lệch footprint bản clone (**loại bỏ hoàn toàn `U2` khỏi danh sách đo thước kẹp PCB chính, cả dự án chỉ còn `2` mục đo là `U1` và `FH1`**) và bảo toàn nguyên vẹn mạch 4-wire Kelvin trên bo `U2`; (2) Đường tín hiệu/nguồn logic đi qua **`J3` (`PinSocket_1x06_P2.54mm_Vertical`**, cắt miễn phí từ `2× IC1328`, tương thích 1:1 với `PinHeader_1x06`) nối dây **Dupont ngắn `≤ 5 cm`** đi tách xa dây công suất `J51`, cho phép hoán đổi dây dễ dàng nếu clone đảo thứ tự chân; (3) Schematic trích sẵn nhánh `0.30 mm` `J51.1 (PV_PROT_POS) → J3.6 (VBUS)` và giữ `R1, R2 = 4.7 kΩ [DNP]`; (4) Về đánh đổi nhiệt: ở chế độ dài hạn `Bulk/MPP` (`6.5–9.1 A`), shunt `R015` chỉ tỏa `0.64–1.25 W < 2 W` (đỉnh `10.40 A` = `1.62 W < 2 W` vẫn nằm gọn trong định mức trở shunt `2512 ≥ 2 W` khi đặt `U2` thoáng khí và dùng dây `14–16 AWG` ngắn).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 không cần tạo custom footprint cho `U2` (chỉ đặt `J51` và `J3` `1×6` chuẩn KiCad trên Schematic); Phase 6 đặt **`J51` và `J3` kề sát nhau** trên mép Khối 3, `NT1` sát `J3.2 (≤ 5 mm)`, `C1` sát `J3.1/J3.2 (≤ 2–3 mm)`, và khi lắp ráp giữ dây `14–16 AWG` ngắn `2–4 cm` tách xa dây Dupont `≤ 5 cm`.

### `ISS-2.5` — Bẫy lệch khoảng cách 2 hàng chân `ESP32-S3-DevKitC-1 N16R8` (`22.86 mm` vs `25.40 mm`), che khuất 9 LED báo & nhiễu ăng-ten dưới gầm `8.5 mm`
- **(a) Mô tả vấn đề:** (1) Footprint `Espressif:ESP32-S3-DevKitC` chính hãng có khoảng cách tâm 2 hàng chân **`22.86 mm` (900 mil)** (PCB `25.40 × 62.74 mm`), trong khi bản clone phổ biến VN (`YD-ESP32-S3` N16R8 Dual USB-C) có khoảng cách 2 hàng chân **`25.40 mm` (1000 mil)** (PCB `~27.94 × 69–70 mm`) — lệch đúng 1 bước lưới khiến không thể cắm vào PCB; (2) Nếu nhét 9 LED báo xuống gầm `U1` sẽ bị che khuất hoàn toàn; (3) Đổ đồng hoặc đi dây công suất dưới đầu ăng-ten PCB làm suy hao RF và tăng EMI.
- **(b) Nguyên nhân gốc rễ:** Các nhà sản xuất clone Trung Quốc nới rộng PCB thêm `2.54 mm` để bố trí 2 cổng USB-C mà không giữ bản vẽ gốc Espressif; chân hàn mặt đáy DevKit nhô xuống `1.5–2.0 mm` làm giảm thông thủy gầm thực tế từ `8.5 mm` xuống `~6.5 mm`.
- **(c) Giải pháp đã chọn & lý do:** Đánh dấu `U1` là **`[Cần đo thước kẹp thực tế]`** trước khi chốt vị trí `J1, J2` (đo trực tiếp `IC42459` và đối chiếu tên chân trên in lụa); chỉ đặt điện trở SMD `1206` (`≤ 0.65 mm`, dư khe hở `> 5.8 mm`) dưới gầm `U1`; **tách toàn bộ 9× LED báo `D111..D331` ra ngoài courtyard của `U1`** xếp thành ma trận 3×3 lộ thiên; đặt đầu ăng-ten sát mép PCB và khóa vùng **Antenna Keepout**.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 3 kiểm tra lại sơ đồ chân in lụa bo thật; Phase 6 chỉ khóa khoảng cách `J1–J2` sau khi có số đo thước kẹp và kiểm tra bằng **3D Viewer** KiCad 10.

### `ISS-2.6` — Nguy cơ không đút lọt chân `1N5822` & `1.5KE43A` (`DO-201AD`, dây `1.22–1.32 mm`) trên PCB đồng 2oz
- **(a) Mô tả vấn đề:** Cả `16× 1N5822` và `1× 1.5KE43A` dùng vỏ `DO-201AD` có đường kính dây đồng tới **`1.22–1.32 mm`** (lớn gần gấp đôi diode 1A `DO-41`). Nếu gán nhầm footprint lỗ `1.0–1.2 mm`, dây linh kiện sẽ không thể xỏ qua lỗ sau khi gia công PCB.
- **(b) Nguyên nhân gốc rễ:** Dây tải dòng 3A / xung 1500W có tiết diện lớn, đồng thời PCB mạ đồng **2oz (`70 µm`)** có dung sai hoàn thiện lỗ `±0.08–0.10 mm` làm lỗ thực tế dễ thu nhỏ `~0.1 mm`.
- **(c) Giải pháp đã chọn & lý do:** Khóa cứng footprint chuẩn KiCad 10 **`Diode_THT:D_DO-201AD_P5.08mm_Vertical_KathodeUp`** (cho `1N5822`) và **`Diode_THT:D_DO-201AD_P15.24mm_Horizontal`** (cho `1.5KE43A`), cả hai đều có **drill `1.60 mm` và pad `Ø3.20 mm`** (kể cả biên dung sai `-0.10 mm` vẫn còn `1.50 mm` dư khe `≥0.18 mm` cho dây `1.32 mm`). Chọn bước `P15.24mm` cho `1.5KE43A` (không dùng `P12.70mm`) để bảo vệ chân khỏi nứt khi uốn sát thân dài `9.53 mm`.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 chạy script kiểm tra trường `Footprint` cả 17 diode phải mang tiền tố `D_DO-201AD_`; Phase 6 đồng bộ hướng vạch Cathode dọc 4 cột PV.

### `ISS-2.7` — Lỗ khoan mặc định `TO-220-3_Vertical` (`1.10 mm`) nhỏ hơn đường chéo chân max `STP55NF06L` (`1.124 mm`) & Rủi ro lật chân / chập `Tab = Drain`
- **(a) Mô tả vấn đề:** Footprint `Package_TO_SOT_THT:TO-220-3_Vertical` gốc của KiCad có lỗ khoan **`1.10 mm`**, nhỏ hơn đường chéo cực đại của chân `STP55NF06L` (`b_max = 0.88 mm`, `c_max = 0.70 mm` $\Rightarrow d_{\max} = \mathbf{1.124\text{ mm}}$). Ngoài ra dễ mắc lỗi chọn nhầm symbol `Q_NMOS_DGS` thay vì `Q_NMOS_GDS` hoặc đặt 2 lưng TO-220 chạm nhau.
- **(b) Nguyên nhân gốc rễ:** Khi cộng dung sai lỗ mạ đồng 2oz (`1.10 - 0.10 = 1.00 mm`), việc cắm 18 con MOSFET sẽ bị kẹt cứng hoặc phải giũa chân; đồng thời lưng kim loại TO-220 nối thẳng cực Drain nên 2 MOSFET trong cặp back-to-back ở 2 điện thế khác nhau.
- **(c) Giải pháp đã chọn & lý do:** Nhân bản tạo footprint **`TO-220-3_Vertical_D1.30mm`** trong thư viện dự án với **drill `1.25–1.30 mm`** và **pad oval `2.00 × 2.40 mm`** (khe đồng giữa 2 pad vẫn đạt `0.54 mm`, dư $2.7\times$ luật 2oz `0.20 mm`); khóa cứng symbol **`Device:Q_NMOS_GDS`** (`1=G, 2=D, 3=S`); chừa khoảng trống `5–6 mm` quanh mỗi vỏ TO-220.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 gán `TO-220-3_Vertical_D1.30mm` ngay trong `Switch_Channel.kicad_sch` để tự động áp dụng cho cả 18 MOSFET; khi hàn tay không ấn vai rộng `b1` (`1.14–1.70 mm`) lún sát PCB (chừa cao `~3–4 mm`).

### `ISS-2.8` — Rủi ro nhầm gói `SOP-4` của `VOM1271T`, suy giảm khe cách ly `3750 Vrms` & Xung đột RefDes / Star Ground trong Hierarchical Sheet
- **(a) Mô tả vấn đề:** (1) `VOM1271T` chưa có sẵn theo MPN trong thư viện mặc định KiCad 10; chọn bừa `Package_SO` dễ lấy nhầm `P1.27mm` (sai bước chân), `PC817` (sai sải chân `10.16 mm`) hoặc `SOIC-4_4.55x3.7mm_P2.54mm` (pad rộng chỉ `0.55 mm` khó hàn tay); (2) Khi lặp 9 kênh trên bo 2 lớp Tier 1, dễ bị đổ đồng `GND_LOGIC` tràn qua khe cách ly dưới `VOM1271T` hoặc đặt RefDes hậu tố chữ (`Q11A/Q11B`) gây lỗi Multi-Unit Symbol trong KiCad 10.
- **(b) Nguyên nhân gốc rễ:** Ký hiệu `SOP-4` không đặc tả duy nhất bước chân & độ rộng thân; công cụ copper pour tự động sẽ nối liền vùng đồng nếu thiếu Keepout Zone và Net-Tie.
- **(c) Giải pháp đã chọn & lý do:** Nạp `VOM1271T` qua **`impartGUI`** từ nguồn xác thực **EasyEDA/LCSC `C146286`** hoặc **SnapEDA** và kiểm định theo **Vishay Doc `#83469`** (`P=2.54 mm`, pad `0.95 × 1.35–1.40 mm`, **khe hở trong `4.90–5.10 mm`**, `1=A, 2=K, 3=S(-), 4=G(+)`); chuẩn hóa 100% RefDes số nguyên theo tọa độ (`Q111/Q112..Q331/Q332`, `U11..U33`, `R111..R332`, `D111..D331`); khóa cứng Star Ground bằng **`NT1` (`NetTie_2`)** và **Keepout Zone cấm đồng dưới bụng 9 con `VOM1271T`**.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 4 thiết lập Net Classes và clearance cách ly; Phase 5 viết Python script kiểm tra chéo Netlist xác nhận 0 đường nối trái phép giữa miền `GND_LOGIC` và 12 nút nổi `N11..N34`.

### `ISS-2.9` — Rủi ro ngược cực `LED SMD 1206` & xoay ngược miệng cắm dây Domino `5.08 mm` / `7.62 mm`
- **(a) Mô tả vấn đề:** (1) LED SMD `1206` của nhiều nhà sản xuất có ký hiệu mặt đáy khác nhau (mũi tên xanh, hình chữ T, vạch cắt góc) rất dễ hàn ngược cực so với `Pad 1 = Cathode` của KiCad; (2) Nếu đặt xoay ngược `180°` footprint Domino `J11..J44` (`5.08 mm`) hoặc `J50, J51` (`KF7.62-2`, sâu `12.0–12.7 mm`), miệng cắm dây quay vào trong bo va thẳng vào diode `1N5822` dựng đứng hoặc vùng `J3`/`TVS`.
- **(b) Nguyên nhân gốc rễ:** Không có chuẩn ký hiệu in mặt đáy thống nhất cho LED SMD giá rẻ và đường vẽ Silkscreen miệng cắm dây của Domino (`bornier-2` & `KF7.62`) dễ bị bỏ sót khi xoay hàng loạt.
- **(c) Giải pháp đã chọn & lý do:** Dùng đúng `LED_SMD:LED_1206_3216Metric_Pad1.42x1.75mm_HandSolder` (`Pad 1 = Cathode` đánh dấu khung chữ U trên `F.SilkS`), bắt buộc đo kiểm từng LED bằng thang đo diode đồng hồ vạn năng trước khi hàn; kiểm tra kỹ mặt mở dây trên Silkscreen & mô hình 3D của toàn bộ 16 Domino `J11..J44` (`5.08 mm`) và `J50, J51` (`KF7.62-2`, `7.62 mm`) đều hướng ra mép ngoài PCB.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 thực hiện rà soát bắt buộc bằng **KiCad 10 3D Viewer** trước khi xuất Gerber (kiểm tra hướng miệng Domino `J11..J44` và `J50, J51`, độ sâu thân `12.0–12.7 mm` của `KF7.62-2` sát mép bo, hướng Cathode 16 diode `1N5822`, khe `5–6 mm` giữa các TO-220, và thông thủy gầm `ESP32-S3`).


---

# PHASE 3: SƠ ĐỒ KHỐI CHỨC NĂNG, PHÂN BỔ CHÂN PINOUT ESP32-S3 & NETLIST CHI TIẾT

## 3.1. Mục tiêu & Trạng thái Phase 3
- **Mục tiêu:**
  1. Xây dựng **Sơ đồ Khối Chức năng Hệ thống (System Functional Block Diagram)** thể hiện trọn vẹn luồng công suất DC (`34.20 V / 10.80 A`), luồng điều khiển 9 kênh (`3.3 V / 11.2 mA`), bus `I2C` (`0x40`), biên giới cách ly quang **`3750 Vrms`** qua `9× VOM1271T`, điểm Star Ground `NT1`, miền điện thế nổi `-20.7 V` (so với `BAT-`) và chu trình quét tự động `SP → BL → HC → TCT` (10–15 phút/lần).
  2. Chuẩn hóa **Bảng Phân bổ Đầy đủ 44 Chân (Pinout)** theo đúng ảnh phần cứng thật của bo **`ESP32-S3 DEV KIT V2.0`** (`N16R8`, Dual USB-C, 3 nút `RESET`/`BOOT`/`KEY`, `RGB_LED = GPIO48`), kiểm chứng ngân sách GPIO (chứng minh **KHÔNG cần IC mở rộng `74HC595`/`MCP23017`**), kiểm chứng trạng thái reset/boot-glitch an toàn tuyệt đối (100% NGẮT `SP` khi khởi động) và liệt kê đủ **2 chuẩn đánh số hàng phải `J2`** chống cắm ngược ở Phase 5–6.
  3. Chốt **Bảng Ánh xạ Bitmask 9-bit** (`SP`, `BL`, `HC` 3 & 5 khóa, `TCT`), quy trình chuyển mạch **Break-Before-Make**, bảng **Thanh ghi Khởi tạo `INA228 R015`** (xác thực theo TI `SBOSA00`), và lập **Bảng Kết nối Mạng dây (Master Pin-to-Pin Netlist)** đầy đủ **100% (`66 Nets`)** phủ mọi linh kiện & mọi chân từ BOM Phase 2 với **0 vi phạm biên giới cách ly `3750 Vrms`**.
- **Trạng thái:** **Đã chốt (ESP32-S3 DEV KIT V2.0, 66 Nets, 285/285 chân — INA228 nối rời Cách 2)** (Đã đối chiếu 100% với ảnh bo thật `ESP32-S3 DEV KIT V2.0`, Phase 1–2 và kiểm định tự động RefDes/Pinout/KaTeX; đã chuyển sang Phase 4).

---

## 3.2. Sơ đồ Khối Chức năng, Phân tích Ngân sách GPIO & Đặc tả Phần cứng ↔ Firmware (Phase 3)

### A. Sơ đồ Khối Chức năng Hệ thống (System Functional Block Diagram)

```text
========================================================================================================
    SƠ ĐỒ KHỐI CHỨC NĂNG HỆ THỐNG TÁI CẤU HÌNH DÀN PV 4×4 (LUỒNG BUS, GPIO & CÁCH LY 3750 Vrms)
========================================================================================================

  [16 TẤM PV P11..P44] ── 32 dây (16× KF301-2-V: J11..J44) ──►
  ┌──────────────────────────────────────────────┐          ┌──────────────────────────────────────────┐
  │ KHỐI 1: MA TRẬN 4S4P CỐ ĐỊNH & 16× BYPASS    │ 12 nút   │ KHỐI 2: MA TRẬN 9 KHÓA HAI CHIỀU (3×3)   │
  │ • 4 chuỗi 4S cố định + 16× 1N5822 (D11..D44) │ nổi PV   │ • 9× Switch_Channel.kicad_sch            │
  │ • Không Blocking Diode (xem Mục 1.2.B)       ├─────────►│ • 18× STP55NF06L + 9× VOM1271T (U11..U33)│
  └───────┬───────────────────────────────┬──────┘ N11..N34 │ • GATE_kj (F.Cu) / SRC_kj (B.Cu)         │
          │ PV_POS_RAW                    │ PV_NEG          └────────────────────▲─────────────────────┘
          ▼                               │                    ═══ BIÊN GIỚI CÁCH LY QUANG 3750 Vrms ═══
  ┌───────────────────────────────────────┴──────┐                               │ (Keepout ≥4.9 mm)
  │ KHỐI 3: BẢO VỆ & CỔNG ĐO INA228 (CÁCH 2)     │                               │
  │ • F1/FH1 (15A 6×30 sứ) → PV_PROT_POS         │             9 kênh SW_CTRL_11..33 (J1.4..J1.12)
  │ • D50 (1.5KE43A): PV_PROT_POS(K) ↔ PV_NEG(A) │             (GPIO4,5,6,7,15,16,17,18,8 → 11.2 mA/ch)
  │ • J51 (KF7.62-2): J51.1→U2(R015 rời)→J51.2   │                               │
  │   (dây 14–16 AWG 2–4cm); J3 (1×6 ↔ Dupont)   │          ┌────────────────────┴─────────────────────┐
  │ • J3.3 SCL(IO11), J3.4 SDA(IO10), ALRT(IO9)  │◄─I2C────►│ KHỐI 4: ESP32-S3 DEV KIT V2.0 N16R8 (U1) │
  │   J3.6(VBUS)→PV_PROT_POS; C1=100nF; R1/R2 DNP│ (0x40)   │ • 2×22 Header 8.5mm (J1 trái, J2 phải)   │
  └───────┬───────────────────────────────┬──────┘          │ • 12/18 GPIO sạch nằm gọn trên hàng J1   │
          │ PV_OUT_POS                    │ PV_NEG ◄──3V3───┤ • 12/18 GPIO sạch nằm gọn trên hàng J1   │
          │                               ├──[NT1: NetTie]──┤ • Nguồn 5V USB-C rời CÁCH LY (Mục 1.2.D) │
          ▼                               ▼  (STAR GROUND)  │ • 9 LED D111..D331 lộ thiên 3×3          │
  ┌──────────────────────────────────────────────┐          └────────────────────┬─────────────────────┘
  │ J50: KF7.62-2 (20A/300V) → SẠC PWM SUOER 30A │    CHU TRÌNH FIRMWARE (MỖI 10–15 PHÚT):
  │  Pin 1 = PV_NEG | Pin 2 = PV_OUT_POS         │    [Boot: SP 0x000] → Break-Before-Make (All-OFF 10ms)
  │  (Lưu ý Dương chung -20.7V: xem ISS-1.2!)    │    → Quét SP/BL/HC/TCT → Chờ 50–100ms → Đọc INA228
  └──────────────────────────────────────────────┘    → Chốt P_max (hysteresis 1–2%), giữ tĩnh 600–900s
```

---

### B. Phân tích Ngân sách 44 Chân `ESP32-S3 DEV KIT V2.0` & Chứng minh KHÔNG cần IC Mở rộng

Căn cứ trực tiếp ảnh phần cứng thật của bo **`ESP32-S3 DEV KIT V2.0`** (`N16R8`, Dual USB-C, 3 nút `RESET`/`BOOT`/`KEY` [`GPIO45`], `RGB_LED` [`GPIO48`]; quy ước **`PCB J2 ≡ Espressif J3`**, còn `J3` trên PCB dành cho header `INA228` — *chi tiết từng chân xem **Bảng 3.4.A***):

- **Kiểm đếm 44 chân & Kết luận ngân sách:**
  $$8\text{ (Nguồn/RST)} + 12\text{ (Cấm: PSRAM/Strapping/KEY/USB/UART0/RGB48)} + 6\text{ (Tránh: JTAG/IO38/IO47)} + 18\text{ (GPIO sạch)} = \mathbf{44\text{ chân}}$$
  *(Lưu ý: `GPIO38` trống trên bo `V2.0` nhưng vẫn khóa `NC` để tương thích ngược `DevKitC-1 v1.1`; `FSPI/SUBSPI` trên `GPIO9–14` là SPI2 người dùng, hoàn toàn độc lập với Flash/PSRAM nội).*
  Toàn hệ thống chỉ cần **`12` chân GPIO** (`9× SW_CTRL` + `2× I2C` + `1× INA_ALERT`) $\ll$ **`18` chân sạch** (còn dư **`6` chân sạch** `GPIO1, 2, 12, 13, 14, 21`) $\Longrightarrow$ **KHÔNG cần IC mở rộng `74HC595` hay `MCP23017`**!
- **Chiến lược gom `12/12` tín hiệu trên hàng `J1` (0 cắt chéo):** Đặt `U1` nằm ngang dọc cạnh dưới PCB (2 cổng USB-C sang trái, đầu ăng-ten sang phải có `Antenna Keepout`, hàng `J1` quay lên trên đối diện ma trận 3×3 và cụm `J3/J51`):
  - **9 chân khóa liền mạch `J1.12 → J1.4`** chia 3 bó theo 3 cột khe từ Trái sang Phải: Cột 1 (`J1.12/11/10 = IO8/18/17`), Cột 2 (`J1.9/8/7 = IO16/15/7`), Cột 3 (`J1.6/5/4 = IO6/5/4`) $\Rightarrow$ **0 cắt chéo**.
  - **Khe cách ly tự nhiên `7.62 mm`** qua 2 chân strapping `NC` (`J1.13 = IO3`, `J1.14 = IO46`) tách nhóm khóa khỏi I2C.
  - **3 chân `INA228` liền mạch `J1.17 → J1.15`** (`IO11 = SCL`, `IO10 = SDA`, `IO9 = ALRT`) khớp thẳng hàng 1:1 với `J3.3/J3.4/J3.5` của `Adafruit #5832` (cùng `J1.22 GND ↔ J3.2 GND`) $\Rightarrow$ **0 cắt chéo, 0 via** (khởi tạo qua GPIO Matrix bằng `Wire.begin(10, 11)`).
- **Xác minh An toàn Khởi động (Fail-Safe Boot Proof):** Cả 9 chân `SW_CTRL` (`GPIO4, 5, 6, 7, 8, 15, 16, 17, 18`) đều ở trạng thái **Hi-Z (không `WPU`)** lúc reset và chỉ có xung **mức THẤP `~60 µs`** (Datasheet ESP32-S3 Table 2-2). Do nhánh sơ cấp `VOM1271T` kích Active-HIGH ($t_{on,\text{typ}} = 5.93\text{ ms} \approx 100\times 60\,\mu\text{s}$), **toàn bộ 9 khóa đảm bảo 100% NGẮT (`SP = 0x000`) khi bật nguồn hoặc reset MCU!**

---

### C. Bảng Ánh xạ Bitmask 4 Cấu hình, Quy trình Firmware & Thanh ghi `INA228 R015`

#### 1. Bảng Chân trị Bitmask 9-bit Gắn Đúng Chân GPIO `ESP32-S3 DEV KIT V2.0`
*(Khớp 100% cấu hình `SP/BL/HC/TCT` và dòng điều khiển `11.2 mA/kênh` đã tính ở Mục 1.2.B & 1.2.F.1)*

| Bit | Khóa $S_{k,j}$ | Nút nổi kết nối | Chân `J1` → GPIO | Opto / 2× MOSFET | **SP** (`0x000`) | **BL** (`0x0AA`) | **HC — 3 khóa** (`0x085`) | **HC — 5 khóa** (`0x155`) | **TCT** (`0x1FF`) |
| :-: | :---: | :---: | :---: | :--- | :-: | :-: | :-: | :-: | :-: |
| `0` | **`S11`** | `N11 ↔ N12` | `J1.12` → **`GPIO8`** | `U11` / `Q111, Q112` | `0` | `0` | **`1`** | **`1`** | **`1`** |
| `1` | **`S12`** | `N12 ↔ N13` | `J1.9` → **`GPIO16`** | `U12` / `Q121, Q122` | `0` | **`1`** | `0` | `0` | **`1`** |
| `2` | **`S13`** | `N13 ↔ N14` | `J1.6` → **`GPIO6`** | `U13` / `Q131, Q132` | `0` | `0` | **`1`** | **`1`** | **`1`** |
| `3` | **`S21`** | `N21 ↔ N22` | `J1.11` → **`GPIO18`** | `U21` / `Q211, Q212` | `0` | **`1`** | `0` | `0` | **`1`** |
| `4` | **`S22`** | `N22 ↔ N23` | `J1.8` → **`GPIO15`** | `U22` / `Q221, Q222` | `0` | `0` | `0` | **`1`** | **`1`** |
| `5` | **`S23`** | `N23 ↔ N24` | `J1.5` → **`GPIO5`** | `U23` / `Q231, Q232` | `0` | **`1`** | `0` | `0` | **`1`** |
| `6` | **`S31`** | `N31 ↔ N32` | `J1.10` → **`GPIO17`** | `U31` / `Q311, Q312` | `0` | `0` | `0` | **`1`** | **`1`** |
| `7` | **`S32`** | `N32 ↔ N33` | `J1.7` → **`GPIO7`** | `U32` / `Q321, Q322` | `0` | **`1`** | **`1`** | `0` | **`1`** |
| `8` | **`S33`** | `N33 ↔ N34` | `J1.4` → **`GPIO4`** | `U33` / `Q331, Q332` | `0` | `0` | `0` | **`1`** | **`1`** |
| — | **Bitmask 9-bit** | — | — | **Nhị phân (`Hex`)** | `0b000_000_000` (`0x000`) | `0b010_101_010` (`0x0AA`) | `0b010_000_101` (`0x085`) | `0b101_010_101` (`0x155`) | `0b111_111_111` (`0x1FF`) |

#### 2. Trình tự Điều khiển Firmware An toàn (Break-Before-Make)
*(Cơ sở thời gian đóng/ngắt $t_{on}, t_{off}$ và chu kỳ quét 10–15 phút xem Mục 1.2.F.2 & `ISS-1.4`)*
1. **Khởi tạo (`setup()`):** Gọi `digitalWrite(pin, LOW)` trước `pinMode(pin, OUTPUT)` cho cả 9 chân `SW_CTRL` (khóa `SP = 0x000`); cấu hình `GPIO9 (INA_ALERT)` chế độ **`INPUT_PULLUP`** (`~45 kΩ` nội); khởi tạo tường minh **`Wire.begin(10, 11)`** (`100 kHz`, hoặc `400 kHz` nếu hàn `R1, R2`); ghi thanh ghi khởi tạo `INA228` tại `0x40`.
2. **Chuyển mạch & đo (`applyConfig(target_mask)`):**
   - Xuất **`All-OFF (0x000)` chờ `10 ms`** (Break-Before-Make, triệt dòng cân bằng quá độ).
   - Xuất **`target_mask` chờ ổn định `50–100 ms`**.
   - Kích hoạt đo trung bình phần cứng `INA228` (`AVG = 64/128`), chờ ngắt **`INA_ALERT` (`CNVR`) kéo `LOW`** rồi đọc `POWER (0x08)`, `VBUS (0x05)`, `CURRENT (0x07)`.
   - Lặp cho `SP → BL → HC → TCT`, chọn $P_{\max}$ kèm ngưỡng trễ *hysteresis* `≥ 1–2%`, chốt cấu hình thắng và giữ tĩnh `600–900 s`.

#### 3. Bảng Ánh xạ Thanh ghi Khởi tạo `INA228 R015` (TI `SBOSA00`, I2C `0x40`)
*(Chi tiết công thức tính `SHUNT_CAL = 4096` và độ phân giải `LSB` dòng/áp/công suất xem **Mục 1.2.C**)*

| Thanh ghi | Địa chỉ Hex | Kích thước | Giá trị Khởi tạo | Ý nghĩa Bitfield Cấu hình |
| :--- | :---: | :---: | :---: | :--- |
| **`CONFIG`** | **`0x00`** | 16-bit | **`0x0000`** *(sau reset `0x8000`)* | `RST=0`, `RSTACC=0`, `CONVDLY=0`, `TEMPCOMP=0`, **`ADCRANGE = 0` (Bit 4 = `0`)** — bắt buộc cho shunt `R015`. |
| **`ADC_CONFIG`** | **`0x01`** | 16-bit | Liên tục: **`0xBB6B`** (`AVG=64`) / **`0xBB6C`** (`AVG=128`)<br>Triggered: **`0x3B6B`** / **`0x3B6C`** | `MODE` [15:12] = `0xB` (Cont. Bus+Shunt) hoặc `0x3` (Triggered); `VBUSCT/VSHCT/VTCT` = `5h` (`1052 µs`); `AVG` [2:0] = `3h` (64 mẫu, `134.66 ms`) hoặc `4h` (128 mẫu, `269.31 ms`). |
| **`SHUNT_CAL`** | **`0x02`** | 16-bit | **`0x1000` (`4096`)** | Khớp chính xác `R015` & `ADCRANGE = 0` (`0%` sai số lượng tử hóa). |
| **`DIAG_ALRT`** | **`0x0B`** | 16-bit | **`0x4000`** *(hoặc `0xC000` latch)* | **`CNVR = 1` (Bit 14)** xuất ngắt Active-LOW ra `INA_ALERT` (`GPIO9`); đọc lại kiểm cờ `CNVRF` (Bit 1), `MATHOF`, `SHNTOL`. |
| **`VSHUNT` / `VBUS` / `CURRENT` / `POWER`** | `0x04 / 0x05 / 0x07 / 0x08` | 24-bit *(20-bit `>>4` cho `04/05/07`)* | *(Thanh ghi đọc)* | Đọc kết quả đo vi sai shunt, áp bus `PV_PROT_POS`, dòng (`20.8333 µA/LSB`) và công suất (`66.6667 µW/LSB`). |

---

## 3.3. Quyết định Thiết kế & Lý do Chọn (Phase 3)

| Hạng mục | Phương án ĐÃ CHỌN | Phương án Thay thế (Loại bỏ) | Lý do Kỹ thuật & Tối ưu Layout PCB |
| :--- | :--- | :--- | :--- |
| **1. Điều khiển trực tiếp vs. IC mở rộng** | **Điều khiển trực tiếp từ `12/18` GPIO sạch trên `ESP32-S3 DEV KIT V2.0`** (`0× IC mở rộng`) | Dùng `2× 74HC595` (SPI) hoặc `1× MCP23017` (I2C) | Sau khi loại toàn bộ 18 chân cấm/tránh vẫn còn `18` GPIO sạch (dư `6` chân); điều khiển trực tiếp giảm BOM, giảm diện tích Tier 1 và loại bỏ rủi ro sai trạng thái thanh ghi dịch lúc mới cấp nguồn. |
| **2. Gom 12/12 tín hiệu trên hàng `J1` & định tuyến `I2C` trên `GPIO10/11`** | **`J1.4..J1.12` = 9 khóa liền mạch; `J1.15..J1.17` = `ALRT/SDA/SCL` (`GPIO9/10/11`)** | Đặt `I2C` ở `GPIO8/9` (`J1.12, J1.15`) và đẩy khóa thứ 9 sang `J2.18 (GPIO21)` | Gom cả 9 khóa thành 1 khối 9 chân liên tiếp theo 3 cột khe (`j=1, 2, 3`, **0 chéo dây**); tận dụng `J1.13, J1.14` (strapping NC) làm **khe cách ly `7.62 mm`** giữa nhóm khóa và I2C; khớp thẳng hàng 1:1 `SCL–SDA–ALRT` của `Adafruit #5832` (**0 chéo dây**); `ESP32-S3` định tuyến I2C phần cứng qua GPIO Matrix (`Wire.begin(10, 11)`). |
| **3. Kết nối chân `INA_ALERT` (`GPIO9`) dùng `INPUT_PULLUP` nội** | **Nối `J3.5 (ALRT) → J1.15 (GPIO9)`** + bật điện trở kéo lên nội `~45 kΩ` | Bỏ trống `ALRT` hoặc thêm 1 điện trở `10 kΩ` ngoài | Giữ nguyên đúng **`30` linh kiện SMD `1206`** đã chốt ở Phase 1–2, đồng thời hỗ trợ ngắt phần cứng `CNVR` (báo xong 64/128 mẫu) và phát hiện quá dòng `SHNTOL` tức thì. |
| **4. Quy trình Break-Before-Make (`All-OFF 10 ms`)** | **Xuất `0x000` (`10 ms`) → xuất `target_mask` → chờ `50–100 ms` → đọc `INA228 AVG=64/128`** | Đảo trực tiếp giữa 2 cấu hình không qua `0x000` | Do `VOM1271T` ngắt nhanh (`0.3–0.8 ms`) nhưng đóng chậm (`5.93–11.13 ms`), bước `All-OFF 10 ms` bảo đảm toàn bộ khóa cũ cách ly tuyệt đối trước khi đóng cấu hình mới, triệt tiêu dòng tuần hoàn quá độ. |
| **5. Chuẩn hóa bo `ESP32-S3 DEV KIT V2.0` & giữ `GPIO38 = NC`** | **Khóa cấm `GPIO45 (KEY/VSPI)` & `GPIO48 (RGB_LED)` theo ảnh thật `V2.0`, giữ `GPIO38 = NC`, dùng Chuẩn A `2× PinSocket_1x22`** | Dùng `GPIO38` hoặc chỉ ghi 1 chuẩn đánh số hàng phải `J2` | Vừa khớp 100% phần cứng thật `V2.0` người dùng đang có, vừa tương thích ngược 100% nếu thay sang `DevKitC-1 v1.1` (RGB `GPIO38`); ghi song song Chuẩn A (`J2.1..22`) & Chuẩn B (`Pin 44..23`) chống cắm ngược 180° ở Phase 5–6. |

---

## 3.4. Bảng Phân bổ 44 Chân `ESP32-S3 DEV KIT V2.0`, Master Pin-to-Pin Netlist (`66 Nets`) & Kiểm định Chéo

### A. Bảng Phân bổ Đầy đủ 44 Chân `ESP32-S3 DEV KIT V2.0` (Đối chiếu 100% Ảnh Bo Thật)

> **Quy tắc chống lật chân / cắm ngược ở Phase 5–6:**
> - **Chuẩn A (Dùng chính thức cho `2× PinSocket_1x22_P2.54mm_Vertical` & Master Netlist KiCad 10):** Đánh số **từ trên (đầu ăng-ten PCB) xuống dưới (đầu 2 cổng USB-C)** cho **CẢ HAI HÀNG** (`J1.1..J1.22` bên trái và `J2.1..J2.22` bên phải — khớp 1:1 pad vuông góc trên trong ảnh bo thật và quy ước `J1`/`J3` của Espressif). Khi đó `J1.1 (3V3)` đối diện `J2.1 (GND)`, còn `J1.22 (GND)` đối diện `J2.22 (GND)`.
> - **Chuẩn B (Tham chiếu đối chiếu nếu dùng ký hiệu IC DIP-44 ngược chiều kim đồng hồ):** Bên trái đi xuống `Pin 1 → 22`, bên phải đi **ngược từ dưới lên trên `Pin 23 → 44`** (`J2.22 = Pin 23` ở mép USB-C, `J2.1 = Pin 44` ở mép ăng-ten).

#### 1. Hàng Trái `J1` (22 chân — từ đầu ăng-ten xuống đầu 2 cổng USB-C)

| Chân `J1` (Chuẩn A & B) | In lụa bo `V2.0` | Nhãn ảnh `V2.0` / Chức năng ngoại vi | Trạng thái Reset & Boot-Glitch | Phân loại | Net gán KiCad 10 | Chức năng trong Hệ thống 4×4 |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| **`J1.1`** | `3V3` | `3V3` (Nguồn ra LDO 3.3V) | Rail 3.3V nội | **DÙNG** | **`3V3`** | Cấp nguồn `U2` (`INA228`), `C1`, `R1/R2 [DNP]`, `TP5` |
| **`J1.2`** | `3V3` | `3V3` (Nguồn ra LDO 3.3V) | Rail 3.3V nội | **DÙNG** | **`3V3`** | Nối song song `J1.1` giảm trở tiếp xúc |
| `J1.3` | `RST` | `RST` / `RESET` (nút `RESET` trên bo) | Có mạch RC nội | NC | *NC* | Để trống (chống nhiễu reset giả) |
| **`J1.4`** | `4` | `GPIO4` (`RTC, TOUCH4, ADC1_3`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_33`** | Khóa $S_{3,3}$ (`U33`, Bit 8, cột khe 3) |
| **`J1.5`** | `5` | `GPIO5` (`RTC, TOUCH5, ADC1_4`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_23`** | Khóa $S_{2,3}$ (`U23`, Bit 5, cột khe 3) |
| **`J1.6`** | `6` | `GPIO6` (`RTC, TOUCH6, ADC1_5`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_13`** | Khóa $S_{1,3}$ (`U13`, Bit 2, cột khe 3) |
| **`J1.7`** | `7` | `GPIO7` (`RTC, TOUCH7, ADC1_6`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_32`** | Khóa $S_{3,2}$ (`U32`, Bit 7, **khóa giữa `5.4 A`**) |
| **`J1.8`** | `15` | `GPIO15` (`RTC, U0RTS, ADC2_4, XTAL_32K_P`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_22`** | Khóa $S_{2,2}$ (`U22`, Bit 4, **khóa giữa `5.4 A`**) |
| **`J1.9`** | `16` | `GPIO16` (`RTC, U0CTS, ADC2_5, XTAL_32K_N`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_12`** | Khóa $S_{1,2}$ (`U12`, Bit 1, **khóa giữa `5.4 A`**) |
| **`J1.10`** | `17` | `GPIO17` (`RTC, U1TXD, ADC2_6`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_31`** | Khóa $S_{3,1}$ (`U31`, Bit 6, cột khe 1) |
| **`J1.11`** | `18` | `GPIO18` (`RTC, U1RXD, ADC2_7, CLK_OUT3`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_21`** | Khóa $S_{2,1}$ (`U21`, Bit 3, cột khe 1) |
| **`J1.12`** | `8` | `GPIO8` (`RTC, TOUCH8, ADC1_7`) | Hi-Z, low-glitch ~60 µs | **DÙNG** | **`SW_CTRL_11`** | Khóa $S_{1,1}$ (`U11`, Bit 0, cột khe 1) |
| `J1.13` | `3` | `GPIO3` (**`JTAG` STRAP**, `RTC, TOUCH3, ADC1_2`) | **Strapping**, `IE` | **CẤM** | *NC* | Tạo khe cách ly `7.62 mm` giữa 9 khóa & I2C |
| `J1.14` | `46` | `GPIO46` (**`LOG` STRAP**) | **Strapping**, `IE+WPD` | **CẤM** | *NC* | Tạo khe cách ly `7.62 mm` giữa 9 khóa & I2C |
| **`J1.15`** | `9` | `GPIO9` (`RTC, TOUCH9, ADC1_8, FSPIHD`) | `IE`, low-glitch ~60 µs | **DÙNG** | **`INA_ALERT`** | Ngắt `ALRT` từ `U2` (`J3.5`, bật `INPUT_PULLUP` nội) |
| **`J1.16`** | `10` | `GPIO10` (`RTC, TOUCH10, ADC1_9, FSPICS0`) | `IE`, low-glitch ~60 µs | **DÙNG** | **`I2C_SDA`** | I2C Data → `J3.4`, `R1 [DNP]`, `TP6` (`Wire.begin(10, 11)`) |
| **`J1.17`** | `11` | `GPIO11` (`RTC, TOUCH11, ADC2_0, FSPID`) | `IE`, low-glitch ~60 µs | **DÙNG** | **`I2C_SCL`** | I2C Clock → `J3.3`, `R2 [DNP]`, `TP7` (`Wire.begin(10, 11)`) |
| `J1.18` | `12` | `GPIO12` (`RTC, TOUCH12, ADC2_1, FSPICLK`) | `IE`, low-glitch ~60 µs | Dự phòng | *NC* | GPIO sạch dự phòng #1 |
| `J1.19` | `13` | `GPIO13` (`RTC, TOUCH13, ADC2_2, FSPIQ`) | `IE`, low-glitch ~60 µs | Dự phòng | *NC* | GPIO sạch dự phòng #2 |
| `J1.20` | `14` | `GPIO14` (`RTC, TOUCH14, ADC2_3, FSPIWP`) | `IE`, low-glitch ~60 µs | Dự phòng | *NC* | GPIO sạch dự phòng #3 |
| `J1.21` | `5V` | `5V0` (Nguồn 5V từ cổng USB-C) | Nguồn 5V USB | NC | *NC* | Không cấp tải ngoài |
| **`J1.22`** | `G` | `GND` | Mass logic DevKit | **DÙNG** | **`GND_LOGIC`** | Nối mặt phẳng `GND_LOGIC` (thẳng hàng `J3.2 GND`) |

#### 2. Hàng Phải `J2` (22 chân — từ đầu ăng-ten xuống đầu 2 cổng USB-C; `PCB J2 ≡ Espressif J3`)

| Chân `J2` (Chuẩn A: `PinSocket`) | Chân DIP-44 (Chuẩn B: CCW) | In lụa bo `V2.0` | Nhãn ảnh `V2.0` / Chức năng ngoại vi | Trạng thái Reset / Đặc thù `V2.0` | Phân loại | Net gán KiCad 10 | Ghi chú cho Phase 5–6 |
| :---: | :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| **`J2.1`** | `Pin 44` | `G` | `GND` | Mass logic (đối diện `J1.1 3V3`) | **DÙNG** | **`GND_LOGIC`** | Nối mặt phẳng `GND_LOGIC` |
| `J2.2` | `Pin 43` | `TX` | `GPIO43` (`U0TXD, CLK_OUT1`) | Xuất log boot (`WPU`) | **CẤM** | *NC* | Cầu USB-UART nạp/Serial |
| `J2.3` | `Pin 42` | `RX` | `GPIO44` (`U0RXD, CLK_OUT2`) | `IE+WPU` | **CẤM** | *NC* | Cầu USB-UART nạp/Serial |
| `J2.4` | `Pin 41` | `1` | `GPIO1` (`RTC, TOUCH1, ADC1_0`) | `IE`, low-glitch ~60 µs | Dự phòng | *NC* | GPIO sạch dự phòng #4 |
| `J2.5` | `Pin 40` | `2` | `GPIO2` (`RTC, TOUCH2, ADC1_1`) | `IE`, low-glitch ~60 µs | Dự phòng | *NC* | GPIO sạch dự phòng #5 |
| `J2.6` | `Pin 39` | `42` | `GPIO42` (`MTMS`) | JTAG phần cứng, `IE` | **TRÁNH** | *NC* | Giữ nguyên cho JTAG |
| `J2.7` | `Pin 38` | `41` | `GPIO41` (`MTDI, CLK_OUT1`) | JTAG phần cứng, `IE` | **TRÁNH** | *NC* | Giữ nguyên cho JTAG |
| `J2.8` | `Pin 37` | `40` | `GPIO40` (`MTDO, CLK_OUT2`) | JTAG (`WPU` ở Download mode) | **TRÁNH** | *NC* | Tránh nhiễu lúc nạp ROM |
| `J2.9` | `Pin 36` | `39` | `GPIO39` (`MTCK, CLK_OUT3, SUBSPICS1`) | **JTAG, `IE + WPU` lúc boot!** | **TRÁNH** | *NC* | **Tránh `WPU` mặc định lúc reset** |
| `J2.10` | `Pin 35` | `38` | `GPIO38` (`FSPIWP, SUBSPIWP`) | **Trống trên `V2.0`** *(RGB trên `v1.1`)* | **TRÁNH** | *NC* | Giữ `NC` tương thích ngược `v1.1` |
| `J2.11` | `Pin 34` | `37` | `GPIO37` (`SPIDQS, FSPIQ, SUBSPIQ`) | **Octal PSRAM nội `N16R8`** | **CẤM** | *NC* | **CẤM TUYỆT ĐỐI** trên `N16R8` |
| `J2.12` | `Pin 33` | `36` | `GPIO36` (`SPIIO7, FSPICLK, SUBSPICLK`) | **Octal PSRAM nội `N16R8`** | **CẤM** | *NC* | **CẤM TUYỆT ĐỐI** trên `N16R8` |
| `J2.13` | `Pin 32` | `35` | `GPIO35` (`SPIIO6, FSPID, SUBSPID`) | **Octal PSRAM nội `N16R8`** | **CẤM** | *NC* | **CẤM TUYỆT ĐỐI** trên `N16R8` |
| `J2.14` | `Pin 31` | `0` | `GPIO0` (**`BOOT` STRAP + nút `BOOT`**) | `IE+WPU`, nút `BOOT` vật lý | **CẤM** | *NC* | Kéo thấp lúc reset sẽ treo ROM |
| `J2.15` | `Pin 30` | `45` | `GPIO45` (**`VSPI` STRAP + nút `KEY` `V2.0`!**) | `IE+WPD`, nối **nút `KEY`** trên `V2.0` | **CẤM** | *NC* | Sai mức đổi `VDD_SPI` 1.8V + đụng nút `KEY` |
| `J2.16` | `Pin 29` | `48` | `GPIO48` (`SPICLK_N`, **`RGB_LED` `V2.0`!**) | Nối trực tiếp LED **WS2812 `RGB`** | **CẤM** | *NC* | Đèn RGB tích hợp của bo `V2.0` |
| `J2.17` | `Pin 28` | `47` | `GPIO47` (`SPICLK_P`) | Có thể theo `VDD_SPI` ở bản R8V | **TRÁNH** | *NC* | Không dùng khi đã dư 6 chân sạch |
| `J2.18` | `Pin 27` | `21` | `GPIO21` (`RTC`) | Hi-Z, không ghi nhận glitch | Dự phòng | *NC* | GPIO sạch dự phòng #6 |
| `J2.19` | `Pin 26` | `20` | `GPIO20` (**`USB_D+`**, `RTC, U1CTS, ADC2_9`) | Cổng Native USB-C `D+` | **CẤM** | *NC* | Giữ cho cổng USB-C Native |
| `J2.20` | `Pin 25` | `19` | `GPIO19` (**`USB_D-`**, `RTC, U1RTS, ADC2_8`) | Cổng Native USB-C `D-` | **CẤM** | *NC* | Giữ cho cổng USB-C Native |
| **`J2.21`** | `Pin 24` | `G` | `GND` | Mass logic DevKit | **DÙNG** | **`GND_LOGIC`** | Nối mặt phẳng `GND_LOGIC` |
| **`J2.22`** | `Pin 23` | `G` | `GND` | Mass logic (đối diện `J1.22 GND`) | **DÙNG** | **`GND_LOGIC`** | Nối mặt phẳng `GND_LOGIC` |

---

### B. Bảng Kết nối Mạng dây (Master Pin-to-Pin Netlist — Đầy đủ 100% `66 Nets` & Mọi Linh kiện Phase 2)

*(Khớp 100% số chân với Bảng Cơ khí 2.4.C: `STP55NF06L` `1=G, 2=D [Tab], 3=S`; `VOM1271T` `1=A, 2=K, 3=S(-), 4=G(+)`; `1N5822` / `1.5KE43A` / `LED 1206` `1=K (Cathode), 2=A (Anode)`; `KF301-2-V` `1=(-), 2=(+)`; `J50` (`KF7.62-2`) `1=PV_NEG, 2=PV_OUT_POS`; `J51` (`KF7.62-2`) `1=PV_PROT_POS, 2=PV_OUT_POS` nối `U2` rời bằng dây `14–16 AWG` `2–4 cm`; `J3` (`PinSocket_1x06`, tương thích `PinHeader_1x06`) `1=3V3, 2=GND_LOGIC, 3=I2C_SCL, 4=I2C_SDA, 5=INA_ALERT, 6=VBUS` nối `U2` rời bằng dây Dupont `≤ 5 cm`.)*

#### 1. Nhóm 1 — Thanh cái Công suất Chính & Star Ground (`5 Nets`, Dòng tới `10.80 A` / Áp tới `34.20 V`)

| Tên Net KiCad 10 | Net Class (Phase 4) | Miền Điện thế / Cách ly | Danh sách Đầy đủ `RefDes.Pin` kết nối | Ghi chú Layout / Kiểm tra Cách ly |
| :--- | :---: | :---: | :--- | :--- |
| **`PV_POS_RAW`** | `PWR_MAIN_11A` | `PV_MAIN` (`+34.20 V` max) | `J41.2`, `J42.2`, `J43.2`, `J44.2`, `D41.1`, `D42.1`, `D43.1`, `D44.1`, `F1.1`, `TP1.1` | Đỉnh chung 4 cột PV trước cầu chì `F1`; đồng 2oz rộng `5–6 mm` / Filled Zone |
| **`PV_PROT_POS`** | `PWR_MAIN_11A` | `PV_MAIN` (`+34.20 V` max) | `F1.2`, `D50.1`, **`J51.1`**, `J3.6`, `TP2.1` | Thanh dương sau `F1`, ghim bởi Cathode `D50`, cấp dòng `10.80 A` ra **`J51.1`** (tới `VIN+` của `U2` rời bằng dây `14–16 AWG`) & trích nhánh áp `0.30 mm` sang `J3.6 (VBUS)` |
| **`PV_OUT_POS`** | `PWR_MAIN_11A` | `PV_MAIN` (`+34.20 V` max) | **`J51.2`**, `J50.2` | Đầu hồi sau shunt `R015` từ `VIN-` của `U2` rời về **`J51.2`**, đi thanh đồng `2oz` rộng `5–6 mm` sang cực `+` Domino `J50.2` |
| **`PV_NEG`** | `PWR_MAIN_11A` | `PV_MAIN` (`0 V` PV; **`-20.7 V` vs `BAT-`**) | `J11.1`, `J12.1`, `J13.1`, `J14.1`, `D11.2`, `D12.2`, `D13.2`, `D14.2`, `D50.2`, `J50.1`, `TP3.1`, **`NT1.1`** | Thanh cái âm công suất `10.80 A`; nối đơn điểm sang `GND_LOGIC` **CHỈ qua `NT1`**! |
| **`GND_LOGIC`** | `GND_LOGIC` | `LOGIC_3V3` (`0 V` tham chiếu `PV_NEG`) | **`NT1.2`**, `J1.22`, `J2.1`, `J2.21`, `J2.22`, `J3.2`, `C1.2`, `TP4.1`, **`U11.2, U12.2, U13.2, U21.2, U22.2, U23.2, U31.2, U32.2, U33.2`**, **`D111.1, D121.1, D131.1, D211.1, D221.1, D231.1, D311.1, D321.1, D331.1`** | Đúng **26 chân** miền hạ áp; **0 chân** thuộc miền nổi PV! Cấm đổ đồng tràn qua khe `≥4.9 mm` dưới `U11..U33` |

#### 2. Nhóm 2 — 12 Nút Nội Trung gian Nổi của Ma trận PV 4×4 (`12 Nets`, Điện áp nổi `6.0–25.65 V`)

| Tên Net KiCad 10 | Net Class (Phase 4) | Miền Điện thế / Cách ly | Danh sách Đầy đủ `RefDes.Pin` kết nối | Dòng cực đại thiết kế |
| :--- | :---: | :---: | :--- | :---: |
| **`N11`** | `PWR_BRANCH_3A` | `PV_FLOAT_R1` (`6.0–8.55 V`) | `J11.2`, `J21.1`, `D11.1`, `D21.2`, `Q111.2` *(via `SW_S11.NODE_L`)* | `2.70 A` (`1.5–2.0 mm`) |
| **`N12`** | **`PWR_MID_6A`** | `PV_FLOAT_R1` (`6.0–8.55 V`) | `J12.2`, `J22.1`, `D12.1`, `D22.2`, `Q112.2` *(`SW_S11.NODE_R`)*, `Q121.2` *(`SW_S12.NODE_L`)* | **`5.40 A`** (`2.5–3.0 mm`) |
| **`N13`** | **`PWR_MID_6A`** | `PV_FLOAT_R1` (`6.0–8.55 V`) | `J13.2`, `J23.1`, `D13.1`, `D23.2`, `Q122.2` *(`SW_S12.NODE_R`)*, `Q131.2` *(`SW_S13.NODE_L`)* | **`5.40 A`** (`2.5–3.0 mm`) |
| **`N14`** | `PWR_BRANCH_3A` | `PV_FLOAT_R1` (`6.0–8.55 V`) | `J14.2`, `J24.1`, `D14.1`, `D24.2`, `Q132.2` *(via `SW_S13.NODE_R`)* | `2.70 A` (`1.5–2.0 mm`) |
| **`N21`** | `PWR_BRANCH_3A` | `PV_FLOAT_R2` (`12.0–17.10 V`) | `J21.2`, `J31.1`, `D21.1`, `D31.2`, `Q211.2` *(via `SW_S21.NODE_L`)* | `2.70 A` (`1.5–2.0 mm`) |
| **`N22`** | **`PWR_MID_6A`** | `PV_FLOAT_R2` (`12.0–17.10 V`) | `J22.2`, `J32.1`, `D22.1`, `D32.2`, `Q212.2` *(`SW_S21.NODE_R`)*, `Q221.2` *(`SW_S22.NODE_L`)* | **`5.40 A`** (`2.5–3.0 mm`) |
| **`N23`** | **`PWR_MID_6A`** | `PV_FLOAT_R2` (`12.0–17.10 V`) | `J23.2`, `J33.1`, `D23.1`, `D33.2`, `Q222.2` *(`SW_S22.NODE_R`)*, `Q231.2` *(`SW_S23.NODE_L`)* | **`5.40 A`** (`2.5–3.0 mm`) |
| **`N24`** | `PWR_BRANCH_3A` | `PV_FLOAT_R2` (`12.0–17.10 V`) | `J24.2`, `J34.1`, `D24.1`, `D34.2`, `Q232.2` *(via `SW_S23.NODE_R`)* | `2.70 A` (`1.5–2.0 mm`) |
| **`N31`** | `PWR_BRANCH_3A` | `PV_FLOAT_R3` (`18.0–25.65 V`) | `J31.2`, `J41.1`, `D31.1`, `D41.2`, `Q311.2` *(via `SW_S31.NODE_L`)* | `2.70 A` (`1.5–2.0 mm`) |
| **`N32`** | **`PWR_MID_6A`** | `PV_FLOAT_R3` (`18.0–25.65 V`) | `J32.2`, `J42.1`, `D32.1`, `D42.2`, `Q312.2` *(`SW_S31.NODE_R`)*, `Q321.2` *(`SW_S32.NODE_L`)* | **`5.40 A`** (`2.5–3.0 mm`) |
| **`N33`** | **`PWR_MID_6A`** | `PV_FLOAT_R3` (`18.0–25.65 V`) | `J33.2`, `J43.1`, `D33.1`, `D43.2`, `Q322.2` *(`SW_S32.NODE_R`)*, `Q331.2` *(`SW_S33.NODE_L`)* | **`5.40 A`** (`2.5–3.0 mm`) |
| **`N34`** | `PWR_BRANCH_3A` | `PV_FLOAT_R3` (`18.0–25.65 V`) | `J34.2`, `J44.1`, `D34.1`, `D44.2`, `Q332.2` *(via `SW_S33.NODE_R`)* | `2.70 A` (`1.5–2.0 mm`) |

#### 3. Nhóm 3 — Nguồn Logic `3V3`, Bus I2C `INA228` & 9 Đường Điều khiển Khóa (`13 Nets`, Miền `LOGIC_3V3`)

| Tên Net KiCad 10 | Net Class (Phase 4) | Miền Điện thế / Cách ly | Danh sách Đầy đủ `RefDes.Pin` kết nối | Ghi chú Tín hiệu |
| :--- | :---: | :---: | :--- | :--- |
| **`3V3`** | `PWR_3V3` | `LOGIC_3V3` (`+3.3 V`) | `J1.1`, `J1.2`, `J3.1`, `C1.1`, `R1.1`, `R2.1`, `TP5.1` | Rail `3.3 V` cấp `U2` (`0.64 mA`); `C1` đặt cách `J3.1/J3.2` $\le 2\text{--}3\text{ mm}$ |
| **`I2C_SCL`** | `I2C_BUS` | `LOGIC_3V3` (`3.3 V`) | `J1.17`, `J3.3`, `R2.2`, `TP7.1` | Xung nhịp I2C (`GPIO11`); `R2` (`4.7 kΩ [DNP]`) |
| **`I2C_SDA`** | `I2C_BUS` | `LOGIC_3V3` (`3.3 V`) | `J1.16`, `J3.4`, `R1.2`, `TP6.1` | Dữ liệu I2C (`GPIO10`); `R1` (`4.7 kΩ [DNP]`) |
| **`INA_ALERT`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`) | `J1.15`, `J3.5` | Ngắt `ALRT` từ `INA228` (`GPIO9`, bật `INPUT_PULLUP` nội) |
| **`SW_CTRL_11`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.12`, `R111.1`, `R112.1` *(via `SW_S11.CTRL_IN`)* | `GPIO8` → Khóa $S_{1,1}$ |
| **`SW_CTRL_12`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.9`, `R121.1`, `R122.1` *(via `SW_S12.CTRL_IN`)* | `GPIO16` → Khóa $S_{1,2}$ |
| **`SW_CTRL_13`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.6`, `R131.1`, `R132.1` *(via `SW_S13.CTRL_IN`)* | `GPIO6` → Khóa $S_{1,3}$ |
| **`SW_CTRL_21`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.11`, `R211.1`, `R212.1` *(via `SW_S21.CTRL_IN`)* | `GPIO18` → Khóa $S_{2,1}$ |
| **`SW_CTRL_22`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.8`, `R221.1`, `R222.1` *(via `SW_S22.CTRL_IN`)* | `GPIO15` → Khóa $S_{2,2}$ |
| **`SW_CTRL_23`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.5`, `R231.1`, `R232.1` *(via `SW_S23.CTRL_IN`)* | `GPIO5` → Khóa $S_{2,3}$ |
| **`SW_CTRL_31`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.10`, `R311.1`, `R312.1` *(via `SW_S31.CTRL_IN`)* | `GPIO17` → Khóa $S_{3,1}$ |
| **`SW_CTRL_32`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.7`, `R321.1`, `R322.1` *(via `SW_S32.CTRL_IN`)* | `GPIO7` → Khóa $S_{3,2}$ |
| **`SW_CTRL_33`** | `CTRL_3V3` | `LOGIC_3V3` (`3.3 V`, `11.2 mA`) | `J1.4`, `R331.1`, `R332.1` *(via `SW_S33.CTRL_IN`)* | `GPIO4` → Khóa $S_{3,3}$ |

#### 4. Nhóm 4 — 36 Mạng Nội bộ Bên trong 9 Instance `Switch_Channel.kicad_sch` (`4 Nets/kênh × 9 = 36 Nets`)

*(Bên trong `Switch_Channel.kicad_sch` dùng **Local Label** `OPTO_ANODE`, `LED_ANODE`, `GATE_DRV`, `SRC_COMMON` để KiCad 10 tự sinh 36 net độc lập `/SW_S{kj}/...` tương thích 100% plugin `Replicate Layout`, tuyệt đối không chập lẫn nhau!)*

| Kênh `SW_Skj` | `OPTO_ANODE_kj`<br>(`CTRL_3V3` \| `LOGIC_3V3`) | `LED_ANODE_kj`<br>(`CTRL_3V3` \| `LOGIC_3V3`) | **`GATE_kj`** *(Lớp `F.Cu`)*<br>(`GATE_FLOAT` \| `PV_FLOAT_kj`) | **`SRC_kj`** *(Cầu công suất + hồi `B.Cu`)*<br>(`SRC_FLOAT` \| `PV_FLOAT_kj`) |
| :---: | :--- | :--- | :--- | :--- |
| **`SW_S11`** | `R111.2`, `U11.1` | `R112.2`, `D111.2` | `U11.4`, `Q111.1`, `Q112.1` | `U11.3`, `Q111.3`, `Q112.3` *(cầu `S1–S2` `2.70 A`)* |
| **`SW_S12`** | `R121.2`, `U12.1` | `R122.2`, `D121.2` | `U12.4`, `Q121.1`, `Q122.1` | `U12.3`, `Q121.3`, `Q122.3` *(cầu `S1–S2` **`5.40 A`**)* |
| **`SW_S13`** | `R131.2`, `U13.1` | `R132.2`, `D131.2` | `U13.4`, `Q131.1`, `Q132.1` | `U13.3`, `Q131.3`, `Q132.3` *(cầu `S1–S2` `2.70 A`)* |
| **`SW_S21`** | `R211.2`, `U21.1` | `R212.2`, `D211.2` | `U21.4`, `Q211.1`, `Q212.1` | `U21.3`, `Q211.3`, `Q212.3` *(cầu `S1–S2` `2.70 A`)* |
| **`SW_S22`** | `R221.2`, `U22.1` | `R222.2`, `D221.2` | `U22.4`, `Q221.1`, `Q222.1` | `U22.3`, `Q221.3`, `Q222.3` *(cầu `S1–S2` **`5.40 A`**)* |
| **`SW_S23`** | `R231.2`, `U23.1` | `R232.2`, `D231.2` | `U23.4`, `Q231.1`, `Q232.1` | `U23.3`, `Q231.3`, `Q232.3` *(cầu `S1–S2` `2.70 A`)* |
| **`SW_S31`** | `R311.2`, `U31.1` | `R312.2`, `D311.2` | `U31.4`, `Q311.1`, `Q312.1` | `U31.3`, `Q311.3`, `Q312.3` *(cầu `S1–S2` `2.70 A`)* |
| **`SW_S32`** | `R321.2`, `U32.1` | `R322.2`, `D321.2` | `U32.4`, `Q321.1`, `Q322.1` | `U32.3`, `Q321.3`, `Q322.3` *(cầu `S1–S2` **`5.40 A`**)* |
| **`SW_S33`** | `R331.2`, `U33.1` | `R332.2`, `D331.2` | `U33.4`, `Q331.1`, `Q332.1` | `U33.3`, `Q331.3`, `Q332.3` *(cầu `S1–S2` `2.70 A`)* |

#### 5. Nhóm 5 — Danh mục Chân Không Kết nối (`NC` — Đặt cờ `No-Connect X` cho KiCad 10 ERC) & Cơ khí Cách ly
- **Header `J1` (`7 chân NC`):** `J1.3 (RST)`, `J1.13 (GPIO3)`, `J1.14 (GPIO46)`, `J1.18 (GPIO12)`, `J1.19 (GPIO13)`, `J1.20 (GPIO14)`, `J1.21 (5V0)`.
- **Header `J2` (`19 chân NC`):** `J2.2 (TX/43)`, `J2.3 (RX/44)`, `J2.4 (GPIO1)`, `J2.5 (GPIO2)`, `J2.6 (42)`, `J2.7 (41)`, `J2.8 (40)`, `J2.9 (39)`, `J2.10 (38)`, `J2.11 (37)`, `J2.12 (36)`, `J2.13 (35)`, `J2.14 (0)`, `J2.15 (45/KEY)`, `J2.16 (48/RGB)`, `J2.17 (47)`, `J2.18 (21)`, `J2.19 (20)`, `J2.20 (19)`.
- **Header `J3` (`0 chân NC`):** Dùng bản `1×6` (`J3.1..J3.6`) chỉ mang tín hiệu/nguồn logic và `VBUS` nối `U2` rời qua Dupont `≤ 5 cm` (dòng `10.80 A` đi hoàn toàn qua **`J51`** `KF7.62-2`); tổng toàn bo có đúng **`26` chân NC**.
- **Cơ khí cách ly hoàn toàn (`4 lỗ NPTH`):** `H1, H2, H3, H4` (`MountingHole_3.2mm_M3` bắt 4 trụ nhựa nylon M3).

---

### C. Xác nhận Kiểm định Chéo 100% Phase 3
- **Pinout `ESP32-S3 DEV KIT V2.0` (`PASS`):** `44/44` chân khớp 100% ảnh bo thật (cả Chuẩn A & Chuẩn B); `12` GPIO sử dụng `{4..11, 15..18}` có `0` trùng lặp, `0` chân cấm, `9/9` khóa Hi-Z Fail-Safe khi reset.
- **Bitmask & Thanh ghi `INA228` (`PASS`):** Khớp 100% Phase 1 (`SP/BL/HC3/HC5/TCT`) và xác thực từng bit `0x00/0x01/0x02/0x0B` theo TI `SBOSA00`.
- **Master Netlist `66 Nets` (`PASS`):** Kiểm tra tự động phủ **`285/285` chân & lỗ M3** (`255` chân nối mạng trên `66 Nets` + `26` chân NC trên `J1/J2` + `4` lỗ NPTH `H1..H4`, `MISSING_PINS = 0`) từ BOM Phase 2; `GND_LOGIC` (`26` chân) có **`0` vi phạm cách ly `3750 Vrms`**, chỉ nối `PV_NEG` tại duy nhất `NT1`.

### D. Danh sách Tệp đã Cập nhật (Phase 3)
- `e:\dh\DoAngd1\kicad\project_log.md` — Cập nhật trạng thái Phase 2 sang **Đã chốt (Tier 1 ~125×95 mm, PCB 2 lớp đồng 2oz, J50/J51 = 2× KF7.62-2, INA228 nối rời Cách 2)** và bổ sung đầy đủ 5 mục Phase 3 (`3.1` đến `3.5`).

---

## 3.5. Nhật ký Vấn đề Gặp phải & Cách Giải quyết (Issues & Solutions Log — Phase 3)

### `ISS-3.1` — Xung khởi động (*Power-Up Glitches*) trên `ESP32-S3` & Điện trở kéo lên nội `WPU` trên `GPIO39` gây nguy cơ kích mở giả khóa MOSFET lúc bật nguồn
- **(a) Mô tả vấn đề:** Theo Datasheet Espressif `ESP32-S3` (Bảng 2-1 & 2-2), nhóm `GPIO1–20` xuất hiện xung quá độ `~60 µs` khi cấp nguồn, còn `GPIO39` (JTAG `MTCK`) mặc định bật `WPU` lúc khởi động (và `GPIO40` bật `WPU` khi vào Download mode). Nếu gán nhầm chân có mức `HIGH`/`WPU` cho `SW_CTRL`, khóa MOSFET có thể bị kích mở ngoài ý muốn trước khi firmware chạy.
- **(b) Nguyên nhân gốc rễ:** Khi rail `VDD3P3_CPU`/`VDD3P3_RTC` ổn định trước lúc ROM cấu hình `IO_MUX`, các chân JTAG và UART0 mang sẵn bias nội phục vụ debug/nạp ROM; còn nhóm `GPIO4–18` chỉ tạo xung quá độ **mức THẤP (`low-level glitch`) ~60 µs** và mặc định ở trạng thái trở kháng cao (Hi-Z, không `WPU`).
- **(c) Giải pháp đã chọn & lý do:** Loại bỏ hoàn toàn nhóm JTAG `GPIO39–42`; chỉ gán 9 khóa vào 9 chân sạch `GPIO4, 5, 6, 7, 8, 15, 16, 17, 18` (đều Hi-Z + chỉ low-glitch `~60 µs`). Do mạch kích `VOM1271T` là **Active-HIGH** kéo tự nhiên về `GND_LOGIC` (ngưỡng $V_F \approx 1.4\text{ V}$, $t_{on,\text{typ}} = 5.93\text{ ms} \approx 100\times 60\,\mu\text{s}$), toàn bộ 9 khóa đảm bảo **100% NGẮT (`SP = 0x000`)** trong suốt quá trình bật nguồn và reset.
- **(d) Tác động/lưu ý tới các Phase sau:** Trong firmware `setup()`, bắt buộc gọi `digitalWrite(pin, LOW)` trước `pinMode(pin, OUTPUT)` cho cả 9 chân `SW_CTRL` để giữ cứng cấu hình `SP` an toàn.

### `ISS-3.2` — Đặc thù phần cứng bo thật `ESP32-S3 DEV KIT V2.0` (`GPIO45 = KEY`, `GPIO48 = RGB`) & Rủi ro lật thứ tự chân hàng phải `J2` giữa 3 quy ước đánh số
- **(a) Mô tả vấn đề:** (1) Trên bo thật `ESP32-S3 DEV KIT V2.0` của người dùng, `GPIO45` vừa là chân strapping `VSPI` vừa nối nút nhấn vật lý **`KEY`**, `GPIO48` nối đèn **`RGB_LED`**, còn `GPIO38` để trống (trái với `DevKitC-1 v1.1` đặt `RGB_LED` tại `GPIO38`); (2) Có tới 3 quy ước đánh nhãn hàng header phải (`PCB J2.1..22` từ trên xuống cho `PinSocket_1x22`, `Espressif J3.1..22`, và kiểu IC DIP-44 ngược chiều kim đồng hồ `Pin 44..23`), rất dễ gây xoay ngược `180°` hoặc đảo `Pin 23 ↔ Pin 44` khi vẽ Schematic/Footprint Phase 5; (3) Cần đo thước kẹp xác nhận khoảng cách 2 hàng chân `J1–J2` (`25.40 mm` vs `22.86 mm`).
- **(b) Nguyên nhân gốc rễ:** Các bản `ESP32-S3 DEV KIT V2.0` thương mại bổ sung nút `KEY` (`GPIO45`) và nới rộng PCB cho 2 cổng USB-C, đồng thời KiCad dùng quy ước đánh số khác nhau giữa 2 thanh `PinSocket_1x22` độc lập (`1→22` cùng chiều) và ký hiệu DIP-44 đơn (`23→44` ngược chiều).
- **(c) Giải pháp đã chọn & lý do:** Chuẩn hóa bảng 44 chân theo đúng ảnh bo thật `ESP32-S3 DEV KIT V2.0`, cấm cả `GPIO45 (KEY/VSPI)` và `GPIO48 (RGB_LED)`, đồng thời giữ `GPIO38 = NC` để tương thích ngược `DevKitC-1 v1.1`; cố định dùng **Chuẩn A (`2× PinSocket_1x22`, `J1.1..22` & `J2.1..22` cùng chiều từ đầu ăng-ten xuống đầu USB-C)** trong Schematic & Master Netlist kèm cột đối chiếu Chuẩn B (`Pin 44..23`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 kiểm tra 1:1 nhãn in lụa `J1.1=3V3`, `J2.1=G`, `J1.22=G`, `J2.22=G`; Phase 6 in rõ ký hiệu `3V3 / USB-C / ANT` + vùng `ANTENNA KEEPOUT` trên `F.SilkS` chống cắm ngược và khóa khoảng cách `J1–J2` theo số đo thước kẹp trực tiếp trên bo `V2.0`.

### `ISS-3.3` — Sai khác thứ tự chân Header giữa `Adafruit #5832` vs Clone `INA228`, Jumper `VBUS` mặc định MỞ & Kéo lên cho chân `INA_ALERT`
- **(a) Mô tả vấn đề:** (1) Bản `Adafruit #5832` (`IC43553`) có thứ tự 6 chân tín hiệu `1=VIN, 2=GND, 3=SCL, 4=SDA, 5=ALRT, 6=VBUS` (jumper `VBUS` mặt lưng mặc định **MỞ**), trong khi một số bản clone Shopee (`6-pin`/`8-pin`) có thể đảo vị trí `SDA/SCL`, đưa `A0/A1` ra chân hoặc thiếu pull-up `10 kΩ`; (2) Chân `ALRT` của `INA228` là cực máng hở (*Open-Drain*), sẽ bị thả nổi nếu không có điện trở kéo lên `3V3`.
- **(b) Nguyên nhân gốc rễ:** Thiếu chuẩn cơ khí chung cho các module breakout `INA228` OEM; nếu bổ sung 1 điện trở pull-up ngoài cho `ALRT` sẽ phá vỡ đúng mốc `30` linh kiện SMD `1206` đã chốt.
- **(c) Giải pháp đã chọn & lý do:** Khóa cứng trên PCB chính cổng tín hiệu **`J3` (`PinSocket_1x06`, tương thích `PinHeader_1x06`)** đúng 6 chân `1=3V3, 2=GND_LOGIC, 3=I2C_SCL, 4=I2C_SDA, 5=INA_ALERT, 6=PV_PROT_POS (VBUS)` nối sang `U2` rời bằng dây Dupont ngắn `≤ 5 cm` (còn dòng `10.80 A` đi độc lập qua **`J51` `KF7.62-2`** bằng dây `14–16 AWG` `2–4 cm`). Lợi ích kép: (1) nếu bản clone đảo thứ tự chân header, chỉ cần hoán đổi đầu dây Dupont mà **không cần sửa PCB hay cắt mạch**; (2) trích sẵn `J51.1 → J3.6 (VBUS)` (an toàn ngay cả khi quên hàn cầu jumper `VBUS` mặt lưng `#5832`), giữ `R1, R2 = 4.7 kΩ [DNP]` cho I2C và bật **`INPUT_PULLUP` nội (`~45 kΩ`)** trên `GPIO9` cho `INA_ALERT` (0 linh kiện phát sinh).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 đặt `J3` (`Conn_01x06`) và `J51` (`Screw_Terminal_01x02`) chuẩn KiCad trên Schematic; Phase 6 in nhãn rõ từng chân `3V3/GND/SCL/SDA/ALRT/VBUS` cạnh `J3` trên `F.SilkS` bằng `KiBuzzard` để cắm dây Dupont sang `U2` không bao giờ nhầm thứ tự.

### `ISS-3.4` — Đồng bộ Tên Net Phân cấp (`GATE_kj`, `SRC_kj`) cho `Replicate Layout` & Tách nhánh Kelvin trên cùng 1 Net `SRC_kj`
- **(a) Mô tả vấn đề:** Trong `Switch_Channel.kicad_sch` lặp 9 lần: (1) Nếu đặt Global Label `GATE` hoặc `SRC` thay vì Local Label, cả 9 kênh khóa sẽ bị chập chung cực Gate/Source phá hủy hoàn toàn mạch; (2) Trên mỗi kênh, cùng 1 net `SRC_kj` vừa phải dẫn dòng công suất `2.70–5.40 A` giữa `Qkj1.3` và `Qkj2.3`, vừa làm đường hồi tín hiệu Gate-drive quay về `Ukj.3` nằm dưới `GATE_kj` (`B.Cu`).
- **(b) Nguyên nhân gốc rễ:** KiCad 10 gộp mọi Global Label trùng tên trên toàn dự án, trong khi Local Label bị cô lập bên trong từng Hierarchical Sheet instance; đồng thời đi chung đoạn dài giữa đường công suất và đường hồi `SRC_kj` sẽ đưa sụt áp $I \cdot R_{\text{trace}}$ vào vòng $V_{GS}$ và làm nở diện tích vòng lặp $L_{\text{loop}}$.
- **(c) Giải pháp đã chọn & lý do:** Bắt buộc dùng **Local Label** (`OPTO_ANODE`, `LED_ANODE`, `GATE_DRV`, `SRC_COMMON`) bên trong `Switch_Channel.kicad_sch` để KiCad tự sinh 36 net độc lập `/SW_S{kj}/...` tương thích 100% plugin `Replicate Layout`; chỉ dùng `GND_LOGIC` làm Power Symbol toàn cục phía sơ cấp. Về layout, tách nhánh chữ T kiểu Kelvin ngay tại tâm nút `S1 ≡ S2`: cầu công suất `Qkj1.3—Qkj2.3` bản rộng (`1.5–3.0 mm`) và đường hồi `SRC_kj` (`0.4–0.5 mm`) đi trên `B.Cu` chồng khít ngay dưới `GATE_kj` (`F.Cu`) về `Ukj.3`.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 4 định nghĩa luật riêng cho Net Class `GATE_FLOAT`, `SRC_FLOAT` và `PWR_MID_6A`; Phase 5 viết Python script kiểm tra Netlist xác nhận đủ 9 net `GATE_kj` và 9 net `SRC_kj` độc lập, 0 chập lẫn nhau hay chạm `GND_LOGIC`.

### `ISS-3.5` — Bẫy Firmware Quên khai báo chân I2C tùy chỉnh (`GPIO10 = SDA`, `GPIO11 = SCL`) & Kiểm soát 0 vi phạm Cách ly `3750 Vrms` trên `66 Nets`
- **(a) Mô tả vấn đề:** Trong Arduino-ESP32 mặc định cho `ESP32-S3-DevKitC-1`, gọi `Wire.begin()` không tham số sẽ gán `SDA = GPIO8, SCL = GPIO9` — khi đó xung I2C sẽ đánh trực tiếp vào khóa **`S11` (`GPIO8`)** và chân ngắt **`INA_ALERT` (`GPIO9`)**, gây mất kết nối `INA228` và nhấp nháy khóa `S11`.
- **(b) Nguyên nhân gốc rễ:** Ta chủ động dịch nhóm I2C sang cụm 3 chân liền kề `J1.15–J1.17` (`GPIO9=ALRT, GPIO10=SDA, GPIO11=SCL`) để gom liền mạch 9 khóa trên `J1.4–J1.12` và khớp thẳng hàng `0` chéo dây với `Adafruit #5832` (`SCL–SDA–ALRT`), nên chân I2C khác hằng số mặc định của framework Arduino.
- **(c) Giải pháp đã chọn & lý do:** Khóa cứng hằng số phần mềm trong đặc tả Phase 3: **`#define PIN_I2C_SDA 10`**, **`#define PIN_I2C_SCL 11`**, **`#define PIN_INA_ALERT 9`**, bắt buộc gọi tường minh **`Wire.begin(10, 11)`** (hoặc `i2c_param_config` trên ESP-IDF) và in nhãn trực tiếp cạnh `TP6/TP7` (`SDA:IO10`, `SCL:IO11`). Đồng thời xác nhận toàn bộ `66 Nets` phân vùng sạch thành 3 miền (`LOGIC_3V3`, `PV_MAIN`, `PV_FLOAT_kj`), chỉ giao nhau duy nhất tại `NT1` (`PV_NEG ↔ GND_LOGIC`) và `J3.6` (`VBUS` trở kháng cao vào `INA228`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5 chạy ERC & Python script đối chiếu Netlist/Pinout tự động; Phase 6 in nhãn `IO10/IO11` cạnh `TP6/TP7` bằng `KiBuzzard` để không bao giờ cấu hình nhầm firmware khi thử nghiệm.


---

# PHASE 4: DESIGN RULES, NET CLASSES, KELVIN SENSING & LUẬT CHỒNG LỚP F.Cu/B.Cu (KiCad 10)

## 4.1. Mục tiêu & Trạng thái Phase 4
- **Mục tiêu:**
  1. Thiết lập bộ **Design Rules & Constraints** chuẩn gia công 2 lớp đồng **`2oz (70 µm)`** tại **JLCPCB / PCBWay** (kèm phương án dự phòng **`1oz / 35 µm`**) cho bo mạch **Tier 1 (~125×95 mm)** trên **KiCad 10**.
  2. Định lượng chi tiết 7 nhóm quy tắc kỹ thuật cốt lõi: **(1)** Board Setup Constraints `2oz`/`1oz`; **(2)** Đầy đủ **`10 Net Classes`** khớp 100% với **`66 Nets`** của Phase 3 (`IPC-2221`); **(3)** Clearance, Creepage & biên giới cách ly `3750 Vrms` (`IPC-2221B` Table 6-1); **(4)** Khả năng chịu dòng Via (`IPC-2152`), mảng Stitching Via & quy tắc Heavy Thermal Relief `4 × 1.00 mm` trên `2oz`; **(5)** Tản nhiệt `18× STP55NF06L` & Shunt `INA228 R015` lắp rời Cách 2 (`0.64–1.25 W` dài hạn, đỉnh `1.62 W`); **(6)** Kelvin Sensing 2 cấp, đi dây `J51`/`J3` & Star Ground `NT1`; **(7)** Định lượng điện cảm vòng lặp $L_{\text{loop}}$ và hình học chồng lớp **`GATE_kj (F.Cu)` / `SRC_kj (B.Cu)`** (`0× R_gs/C_gs/R_g`).
  3. Tạo và kiểm định cú pháp hoàn chỉnh tệp Custom Design Rules **`e:\dh\DoAngd1\kicad\PV_Reconfig_4x4.kicad_dru`** chuẩn KiCad 10 (`(version 1)`, **`29` luật**, `0` lỗi cú pháp & `0` xung đột ưu tiên DRC).
- **Trạng thái:** **Đã chốt (Đồng 2oz, 10 Net Classes, 29 luật `.kicad_dru`, Cách 2 `INA228` `J51 + J3`)** (Người dùng đã xác nhận chốt Phase 4 và chuyển sang Phase 5).

---

## 4.2. Thông số, Tính toán Định lượng & Phân tích 7 Nhóm Design Rules (Phase 4)

### A. Nhóm 1 — Giới hạn Chế tạo PCB 2 Lớp Đồng `2oz` vs. `1oz` (`Board Setup → Constraints`)

*(Xác thực trực tiếp năng lực sản xuất của **JLCPCB** và **PCBWay** cho mạch 2 lớp đồng `2oz / 70 µm` — do quá trình ăn mòn đồng dày `70 µm` sâu hơn gấp đôi `1oz`, biên giới hạn chế tạo tối thiểu bị nới rộng hơn so với `1oz`!)*

| Thông số `Board Setup → Constraints` | Năng lực JLCPCB (`2oz` / `1oz`) | Năng lực PCBWay (`2oz` / `1oz`) | **Giá trị Khóa cứng Dự án (`2oz` chính)** | Dự phòng (`1oz`) | Lý do kỹ thuật & Biên hàn tay |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Min Track Width** (Độ rộng dây tối thiểu) | `0.16 mm` (6.5 mil) / `0.10 mm` | Khuyến cáo `0.15–0.20 mm` / `0.10 mm` | **`0.20 mm` (8 mil)** | `0.15 mm` (6 mil) | Tránh ăn mòn hụt chân (*undercut*) trên `70 µm`; dây tín hiệu thực tế đi `≥ 0.25–0.30 mm`. |
| **Min Clearance** (Khe hở đồng tối thiểu) | `0.16 mm` (6.5 mil) / `0.10 mm` | Khuyến cáo `0.15–0.20 mm` / `0.10 mm` | **`0.20 mm` (8 mil)** | `0.15 mm` (6 mil) | Đạt 100% chuẩn 2 lớp `2oz` cả JLCPCB & PCBWay (0 phụ phí). |
| **Min Via Drill / Diameter** | `0.30 mm` / `0.60 mm` (2-layer std) | `0.20 mm` / `0.50 mm` | **Min `0.30 / 0.65 mm`**<br>**Opt `0.35 / 0.75 mm`** | `0.30 / 0.60 mm` | Via tín hiệu chuẩn **`0.35 / 0.75 mm`** cho annular `0.20 mm` bền khi hàn tay/sửa mạch. |
| **Min Annular Width** (Vành đồng tối thiểu) | `0.15 mm` (khuyến cáo `≥ 0.20 mm`) | `0.15 mm` (6 mil) | **Min `0.15 mm`** (Opt **`0.20 mm`**) | `0.15 mm` | Bù sai lệch mũi khoan CNC trên đồng dày `2oz`. |
| **Finished Hole Tolerance** (Dung sai lỗ mạ) | `±0.08 mm` (`+0.13 / -0.08 mm`) | `±0.08–0.10 mm` | Tính bảo thủ **`-0.10 mm`** | `±0.08 mm` | Đã áp dụng khóa drill ở Phase 2 (`TO-220`: `1.30 mm`, `KF7.62-2`: `1.65 mm`, `DO-201AD`: `1.60 mm`). |
| **Copper-to-Hole Clearance** | `0.25–0.30 mm` | `0.35 mm` (PTH) / `0.20 mm` (NPTH) | **`0.30 mm`** *(lỗ M3 `H1..H4`: **`1.50 mm`**)* | `0.25 mm` | Chống chạm đồng cạnh lỗ khoan. |
| **Hole-to-Hole Clearance** | `0.50 mm` | `0.50 mm` | **`0.50 mm`** | `0.50 mm` | Thực tế các pad THT trên bo đều cách lỗ `≥ 1.24 mm`. |
| **Copper-to-Edge Clearance** (`Edge.Cuts`) | `≥ 0.30 mm` (khuyến cáo `0.3–0.5 mm`) | `≥ 0.30 mm` | **`0.50 mm`** *(áp cho đồng)* | `0.50 mm` | Tránh phay cạnh làm sờn đồng `2oz` mang điện thế nổi `-20.7 V`. |
| **Solder Mask Expansion / Min Bridge** | `0.05 mm` / `0.10 mm` (`≥ 0.15` cho `2oz`) | `0.05 mm` / `0.10 mm` | Expansion **`0.05 mm`**, Bridge **`≥ 0.15 mm`** | `0.05 mm` / `0.10 mm` | Bảo đảm cầu sơn phủ không bong tróc giữa các chân `SOP-4` / `TO-220`. |
| **Min Silkscreen Width / Height / Clearance** | `0.15 mm` / `0.80–1.00 mm` / `0.15 mm` | `0.15 mm` / `0.80 mm` / `0.15 mm` | **`0.15 mm` / `1.00 mm` / `0.15 mm`** | `0.15 / 1.00 / 0.15` | Nhãn `KiBuzzard` rõ nét, không đè lên pad hàn. |

---

### B. Nhóm 2 — Phân tích Độ rộng Đường mạch `IPC-2221` & Tổng hợp `10 Net Classes` (`66 Nets`)

Theo chuẩn `IPC-2221` lớp ngoài ($k = 0.048$, $1\text{ oz} = 1.378\text{ mil} \approx 35\,\mu\text{m}$, $2\text{ oz} = 2.756\text{ mil} \approx 70\,\mu\text{m}$):
$$A\,[\text{mil}^2] = \left(\frac{I}{0.048 \cdot \Delta T^{0.44}}\right)^{1/0.725}, \qquad w\,[\text{mm}] = \frac{A}{t_{\text{mil}}} \times 0.0254$$

- Tại $I = 10.80\text{ A}$ (`PWR_MAIN_11A`): $A = 434.0\text{ mil}^2 \Rightarrow$ **2oz:** **`4.00 mm`** ($\Delta T = 10^\circ\text{C}$) / `2.63 mm` ($\Delta T = 20^\circ\text{C}$) | **1oz:** **`8.00 mm`** / `5.25 mm`.
- Tại $I = 5.40\text{ A}$ (`PWR_MID_6A`): $A = 166.8\text{ mil}^2 \Rightarrow$ **2oz:** **`1.54 mm`** ($\Delta T = 10^\circ\text{C}$) / `1.01 mm` ($\Delta T = 20^\circ\text{C}$) | **1oz:** **`3.08 mm`** / `2.02 mm`.
- Tại $I = 2.70\text{ A}$ (`PWR_BRANCH_3A`): $A = 64.1\text{ mil}^2 \Rightarrow$ **2oz:** **`0.59 mm`** ($\Delta T = 10^\circ\text{C}$) / `0.39 mm` ($\Delta T = 20^\circ\text{C}$) | **1oz:** **`1.18 mm`** / `0.78 mm`.

*(Bảng cấu hình đầy đủ cả 10 Net Classes khớp 100% 66 Nets Phase 3 trình bày chi tiết tại Mục **4.4.A**).*

---

### C. Nhóm 3 — Clearance, Creepage & Biên giới Cách ly `3750 Vrms` (`IPC-2221B` Table 6-1)

- **Định mức `IPC-2221B` Table 6-1** cho $V_{oc,4S} = 34.20\text{ V}$ và đỉnh kẹp xung TVS $V_{C,\max} = 59.30\text{ V}$ (cùng dải `31–50 V` và `51–100 V`):
  - **B4 (Lớp ngoài có phủ solder mask — đường mạch & Filled Zone):** tối thiểu **`0.13 mm`**.
  - **B2 (Lớp ngoài trần không phủ sơn — pad/chân hàn lộ thiên):** tối thiểu **`0.60 mm`**.
- **5 Quy tắc áp dụng thực tế trên bo Tier 1:**
  1. **Giữa các Net PV với nhau (`PV_MAIN` / `PV_FLOAT`):** Khóa cứng **`≥ 0.50 mm`** trong `.kicad_dru` (khuyến nghị `0.60–0.80 mm` ở vùng thoáng). Chọn `0.50 mm` vì khe đồng vật lý giữa 3 chân `TO-220-3_Vertical_D1.30mm` (`pitch 2.54 mm`, pad `2.00 mm`) bằng đúng **`0.54 mm`** — vừa đạt hệ số an toàn **$3.85\times$** trên chuẩn `B4 (0.13 mm)` vừa tránh `36` lỗi DRC giả tại `18× STP55NF06L`.
  2. **Giữa miền `LOGIC_3V3` (`GND_LOGIC, PWR_3V3, I2C_BUS, CTRL_3V3`) và miền PV (`PV_MAIN, PV_FLOAT`):** Khóa cứng **`≥ 1.50 mm`** toàn bo (gấp `11.5×` chuẩn `B4` và `2.5×` chuẩn `B2`), kèm **3 luật ngoại lệ có độ ưu tiên cao hơn** đặt phía sau trong `.kicad_dru`:
     - `NT1` (`NetTie_2` Star Ground): `0.25 mm` tại điểm nhập pad `PV_NEG`/`GND_LOGIC` vào `NT1` (đặt trước) và **`0.00 mm`** bên trong footprint `NT1` (đặt sau để có độ ưu tiên cao nhất!).
     - `J3` (Header `INA228`): **`0.60 mm`** giữa `J3.6 (PV_PROT_POS / VBUS)` và `J3.5 (INA_ALERT)` vì khe đồng vật lý `J3` là `2.54 - 1.70 = 0.84 mm` (đạt đúng chuẩn `IPC-2221B B2 = 0.60 mm` cho `51–100 V`).
  3. **Biên giới Cách ly Quang `3750 Vrms` dưới bụng `9× VOM1271T` (`U11..U33`):** Theo Vishay Doc `#83469`, khe trong giữa chân `1–2` (`GND_LOGIC`) và chân `3–4` (miền nổi `25.65 V`) là `4.90–5.10 mm`. Phase 6 đặt **Rule Area / Keepout Zone cấm đồng (`Tracks, Vias, Copper Pours`) trên cả `F.Cu` và `B.Cu`** rộng **`≥ 4.90 mm`** dưới bụng cả 9 opto.
  4. **Vùng Cấm đồng Ăng-ten (`Antenna Keepout`):** Đặt đầu ăng-ten PCB của `ESP32-S3 DEV KIT V2.0` sát mép phải PCB; khóa Rule Area cấm đồng & linh kiện cả 2 lớp phủ trọn đầu ăng-ten + lề `≥ 3.0 mm`.
  5. **Vùng Cách ly quanh `4× Lỗ M3 NPTH` (`H1..H4`, `Ø3.20 mm`):** Khóa cứng `hole_clearance = 1.50 mm` & `clearance = 1.50 mm` $\Rightarrow$ vùng sạch đồng quanh mỗi góc = `3.20 + 2×1.50 =` **`Ø6.20 mm`** (khớp đầu trụ nhựa nylon M3, chống chạm đồng nổi `-20.7 V`).

---

### D. Nhóm 4 — Khả năng Chịu dòng Via (`IPC-2152`), Stitching Via, Heavy Thermal Relief `2oz` & Pad/Drill

#### 1. Tính toán Dòng Via & Số lượng Stitching Via Tối thiểu
Mô hình ống đồng mạ xuyên lỗ ($L = 1.60\text{ mm}$, $\rho_{50^\circ\text{C}} = 1.878\times 10^{-8}\,\Omega\cdot\text{m}$, độ dày đồng mạ vách lỗ tiêu chuẩn JLCPCB/PCBWay Class 2: **bảo thủ min $t_{\text{plate}} = 20\,\mu\text{m}$**, điển hình **$25\,\mu\text{m}$** — **lưu ý:** dù đồng bề mặt là `2oz = 70 µm`, vách lỗ Via vẫn chỉ mạ `20–25 µm`!):
$$A_{\text{via}} = \pi \cdot d_{\text{drill}} \cdot t_{\text{plate}}, \qquad R_{\text{via}} = \frac{\rho_{50^\circ\text{C}} \cdot L}{A_{\text{via}}}, \qquad I_{\text{via}}(10^\circ\text{C}) \approx 0.048 \cdot 10^{0.44} \cdot (A_{\text{mil}^2})^{0.725}$$

| Loại Via (Drill / Pad) | Annular Ring | Tiết diện $A$ (`20 µm` / `25 µm`) | Dòng tính toán $\Delta T = 10^\circ\text{C}$ (`20 µm` / `25 µm`) | Điện trở $R_{\text{via}}$ (`20 µm`) | Dòng thiết kế bảo thủ / 1 via | Ứng dụng & Số lượng Stitching Via |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Via Tín hiệu chuẩn** (`Ø0.35 / Ø0.75 mm`) | `0.20 mm` | `0.0220` / `0.0275 mm²` (`34.1` / `42.6 mil²`) | `1.71 A` / `2.01 A` | `1.366 mΩ` | `≤ 1.00 A` | `CTRL_3V3`, `I2C_BUS`, `PWR_3V3`, `GND_LOGIC` stitching, 1 via hồi `SRC_kj` tại `Ukj.3` |
| **Via Công suất chuẩn** (**`Ø0.50 / Ø1.00 mm`**) | **`0.25 mm`** | **`0.0314` / `0.0393 mm²`** (`48.7` / `60.9 mil²`) | **`2.21 A` / `2.60 A`** | **`0.956 mΩ`** | **`≤ 1.80 A`** | • Thanh **`10.80 A` (`PWR_MAIN_11A`)**: Min **`6 via`**, **Khuyến nghị `8–10 via`** ($R_{\text{eq}} \approx 0.10\,\text{m}\Omega$)<br>• Nhánh **`5.40 A` (`PWR_MID_6A`)**: Min **`3 via`**, **Khuyến nghị `4–6 via`**<br>• Nhánh **`2.70 A` (`PWR_BRANCH_3A`)**: Min **`2 via`**, **Khuyến nghị `2–3 via`** |
| **Via Công suất lớn** (`Ø0.60 / Ø1.10 mm`, tùy chọn) | `0.25 mm` | `0.0377` / `0.0471 mm²` | `2.52 A` / `2.97 A` | `0.797 mΩ` | `≤ 2.00 A` | Giảm còn `6–8 via` cho `10.80 A` nếu vùng chuyển lớp hẹp |

- **Phương án Dự phòng đồng `1oz` (`35 µm`):** Bắt buộc đổ song song 2 mặt `F.Cu + B.Cu` rộng `≥ 5.0 mm` cho thanh `10.80 A` và khâu **hàng đôi Stitching Via `Ø0.50/1.00 mm` cách đều `5–6 mm`** dọc thanh cái (tổng **`≥ 12–16 via`**) chia dòng 50/50 giữa 2 lớp.

#### 2. Quy tắc Heavy Thermal Relief 4 Nan trên Đồng `2oz` & Tóm tắt Pad/Drill
- **Pad công suất `10.80 A` hàn tay (`J50`, `J51`, `F1/FH1`, `D50`, `J11..J44`, `D11..D44`):** Áp dụng đồng nhất **Heavy Thermal Relief 4 nan** (`thermal_spoke_width = 1.00 mm`, min `0.80 mm`; `thermal_relief_gap = 0.40 mm`):
  - Tổng bề rộng đồng 4 nan $= 4 \times 1.00 = \mathbf{4.00\text{ mm}}$ — **khớp đúng ngưỡng `4.00 mm` IPC-2221 `2oz` cho `10.80 A`**!
  - Tổn hao điện trên 4 nan song song dài `0.40 mm` ($R_{\square,2\text{oz}} = 0.268\,\text{m}\Omega/\square$):
    $$R_{\text{4spokes}} = \frac{1}{4} \times 0.268\,\text{m}\Omega/\square \times \frac{0.40}{1.00} = \mathbf{0.0268\,\text{m}\Omega} \implies P_{\text{loss}} = 10.80^2 \times 0.0268\,\text{m}\Omega = \mathbf{3.13\text{ mW}} \approx 0$$
  - Vừa không bóp dòng vừa hạn chế tản nhiệt tức thời ra tấm đồng `70 µm` để **hàn tay mượt bằng mỏ hàn `60 W`** không bị mối hàn nguội.
- **Đồng bộ Cách 2 (`J51 = KF7.62-2`, `U2` lắp rời):** Do `Module INA228 R015` lắp rời ngoài bo qua `J51` và `J3 (1×6)`, trên PCB chính không còn pad công suất trực tiếp của shunt nên **không cần luật ghi đè `zone_connection solid`**; cả `J50` lẫn `J51` cùng dùng chung luật **`Thermal_Relief_PWR_MAIN_11A_Pads`** (`4 × 1.00 mm`, `3.13 mW`).
- **Đối chiếu nhanh Pad/Drill `2oz` đã khóa (Phase 2 Bảng 2.4.C):** `TO-220-3_Vertical_D1.30mm` (`1.25–1.30 mm`, oval `2.00×2.40 mm`); `DO-201AD` (`1.60 mm`, `Ø3.20 mm`); `KF301-2-V` (`1.52 mm`, `Ø3.00 mm`); `KF7.62_1x02_P7.62mm_D1.65mm` cho cả **`J50` & `J51`** (`1.65–1.70 mm`, `Ø3.60 mm`); `PinSocket_1x06` / `1x22` (`1.00 mm`, `Ø1.70 mm`); `Fuseholder_6x30mm_IC20074` (`1.50–1.80 mm` `[Đo thước kẹp]`, `Ø3.50–4.00 mm`).

---

### E. Nhóm 5 — Quy tắc Tản nhiệt MOSFET (`STP55NF06L`) & Shunt `INA228 R015` Lắp rời Cách 2

1. **18× MOSFET `STP55NF06L` (TO-220AB đứng):** Chừa khe cơ khí tối thiểu **`5.0–6.0 mm`** xung quanh thân từng MOSFET, đặc biệt 3 khóa giữa (`Q121/122, Q221/222, Q321/322`, $5.40\text{ A}$, $T_j = 89.4^\circ\text{C}$ trần / $57.2^\circ\text{C}$ có tản nhiệt) để gắn **6 cánh nhôm đơn `20×15×10 mm` (`IC6189`) + lót silicone + hạt nhựa M3** mà lưng `Tab = Drain` không bao giờ chạm nhau; đổ đảo đồng `2oz` rộng `≥ 3.0 mm` vào chân `Drain (Pin 2)` trên 6 nút giữa `N12/13, N22/23, N32/33`.
2. **Shunt `R015` của `Module INA228` lắp rời Cách 2 (`0.64–1.25 W` dài hạn, đỉnh `1.622 W` @ `10.40 A`):** Khi lắp `U2` rời ngoài bo qua `J51`, shunt `R015` không còn nhận tản nhiệt phụ từ đồng `2oz` của PCB chính; tuy nhiên ở dòng làm việc dài hạn Bulk/MPP (`6.5–9.1 A`), công suất tỏa chỉ `0.64–1.25 W < 2 W` (ngay cả đỉnh `10.40 A` = `1.622 W < 2 W`, thiết kế bảo thủ `10.80 A` = `1.750 W < 2 W` vẫn nằm gọn trong định mức trở shunt `2512 ≥ 2 W`). Bắt buộc đặt `U2` ở vị trí thoáng khí riêng (tránh luồng khí nóng từ 3 khóa MOSFET giữa) và dùng **2 đoạn dây đồng `14–16 AWG` cực ngắn (`2–4 cm`)** nối `J51 ↔ U2`; trên PCB chính đổ **Filled Zone `2oz` rộng `≥ 5.0–6.0 mm`** (khâu `8–10` Stitching Via `Ø0.50/1.00 mm` khi chuyển lớp) ôm quanh `F1/FH1`, `D50`, `J51`, `J50` để thanh cái `10.80 A` luôn mát ($\Delta T < 10^\circ\text{C}$).

---

### F. Nhóm 6 — Quy tắc Kelvin Sensing (2 Cấp), Đi dây `J51`/`J3` & Star Ground cho `Module INA228 R015`

1. **Cấp 1 (Nội bộ module Adafruit `#5832` / `IC43553`):** Giữ nguyên vẹn 100% mạch Kelvin 4 dây tích hợp sẵn trên bo `U2` đo vi sai trực tiếp 2 đầu điện trở shunt `R015`.
2. **Cấp 2 (Trên PCB chính & dây nối rời Cách 2 — 5 quy tắc bắt buộc bảo vệ độ phân giải ADC 20-bit `312.5 nV/LSB`):**
   - **Tách hoàn toàn dòng `10.80 A` (`J51`) khỏi Header tín hiệu `J3` (`1×6`):** Dòng `10.80 A` đi độc lập qua `J51.1 (PV_PROT_POS)` → dây **`14–16 AWG` ngắn `2–4 cm`** → `U2 (VIN+ → R015 → VIN-)` → dây **`14–16 AWG` ngắn `2–4 cm`** → `J51.2 (PV_OUT_POS)`; header `J3 (1×6)` chỉ mang tín hiệu/nguồn logic và nhánh áp `VBUS` (**0 dòng công suất qua `J3`**). Bố trí **`J51` và `J3` kề sát nhau** trên mép Khối 3 để rút ngắn tối đa cả hai bó dây.
   - **Trích áp `VBUS` không tải dòng:** Đi một đường mảnh **`0.30 mm`** trích trực tiếp từ chân **`J51.1 (PV_PROT_POS)`** sang **`J3.6 (VBUS)`** (dòng cỡ `µA` $\Rightarrow$ sụt áp bằng `0`); không đổ Zone `PV_PROT_POS` tràn qua chân `J3.6`.
   - **Star Ground đơn điểm `NT1` (`NetTie_2`):** Đặt **`NT1`** cách chân **`J3.2 (GND)` `≤ 5 mm`** nối đơn điểm giữa mép thanh công suất `PV_NEG` và vùng `GND_LOGIC`; dòng công suất `10.80 A` chạy thẳng `J11..J14 → D50.2 → J50.1` tuyệt đối không băng qua vùng `GND_LOGIC` (loại bỏ `~34.8 mV` sai số sụt áp trên `VBUS` và chống ground-bounce cho I2C).
   - **Lọc nguồn `C1 = 100 nF`:** Đặt cách `J3.1 (3V3)` và `J3.2 (GND)` **`≤ 2.0–3.0 mm`**.
   - **Cặp `I2C_SDA` (`J1.16 → J3.4`) & `I2C_SCL` (`J1.17 → J3.3`) + đi dây Dupont ngoài bo:** Trên PCB chính đi song song ngắn (`≤ 25 mm`) trên `F.Cu` phía trên mặt `GND_LOGIC` (`B.Cu`), cách nhau **`≥ 0.40 mm`** (giảm crosstalk) và cách mọi đường PV **`≥ 1.50 mm`** (trừ ngoại lệ tại pad `J3.6`); bó dây **Dupont ngoài bo từ `J3` sang `U2` bắt buộc ngắn `≤ 5 cm` và đi tách rời, không bó song song sát 2 dây công suất `10.80 A` của `J51`** để chống nhiễu cảm ứng PWM lên bus I2C và đường `VBUS`.

---

### G. Nhóm 7 — Chứng minh Định lượng & Hình học Chồng lớp `GATE_kj (F.Cu)` / `SRC_kj (B.Cu)` (`0× R_gs/C_gs/R_g`)

#### 1. Định lượng Điện cảm Vòng lặp $L_{\text{loop}}$ theo Mô hình 2 Dải đồng Chữ nhật (Grover / Paul)
Với tiết diện dây $w \times t$ ($2\text{oz}: t = 0.07\text{ mm}$), $\text{GMD}_{\text{self}} = 0.2235(w + t)$, khoảng cách tâm–tâm $d$:
$$L' = \frac{\mu_0}{\pi} \ln\left(\frac{d}{0.2235(w + t)}\right)\ [\text{H/m}], \qquad L_{\text{loop}} = L' \cdot l, \qquad Z_0 = \sqrt{\frac{L_{\text{loop}}}{C_{iss}}}$$

| Kịch bản Layout Vòng Gate–Source | Thông số hình học ($w, d, l$) | $L'$ (nH/mm) | **Tổng $L_{\text{loop}}$ (nH)** | $Z_0$ (1 FET `1.7 nF` / Cặp `3.4 nF`) | Đánh giá Chống Ringing (khi bỏ `R_g`/`C_gs`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Đi dây đồng phẳng xấu (vòng xa)** | $w=0.50\text{ mm}, d=12.0\text{ mm}, l=30\text{ mm}$ | `1.818` | **`54.54 nH`** | `5.66 Ω` / `4.01 Ω` | Ringing mạnh `~16.5 MHz`, thu nhiễu EMI PWM Suoer |
| **Đi dây đồng phẳng trung bình** | $w=0.50\text{ mm}, d=6.0\text{ mm}, l=20\text{ mm}$ | `1.541` | **`30.82 nH`** | `4.26 Ω` / `3.01 Ω` | Điện cảm còn lớn gấp `2.5–3×` so với chồng lớp |
| **CHỒNG LỚP `F.Cu`/`B.Cu` chuẩn *(CHỌN)*** | $w=0.50\text{ mm}, h=1.60\text{ mm}\,(d=1.67), l=10\text{--}12\text{ mm}$ | **`1.029`** | **`10.29–12.35 nH`** | **`2.46–2.70 Ω`** / `1.74–1.91 Ω` | **Giảm `3.0–5.3×` $L_{\text{loop}}$**, cắt `> 2×` $Z_0$ giúp điện trở nội Gate tự dập dao động! |
| **CHỒNG LỚP `F.Cu`/`B.Cu` bản rộng `0.80 mm`** | $w=0.80\text{ mm}, h=1.60\text{ mm}\,(d=1.67), l=12\text{ mm}$ | **`0.860`** | **`10.32 nH`** | **`2.46 Ω`** / `1.74 Ω` | Tối ưu nhất nếu không gian khe TO-220 cho phép `w = 0.80 mm` |

#### 2. Hình học Layout Chuẩn cho 1 Kênh `Switch_Channel` (Sẵn sàng Nhân bản bằng `Replicate Layout` Phase 6)

```text
  HÌNH HỌC LAYOUT 1 KÊNH KHÓA (SẴN SÀNG CHẠY PLUGIN "Replicate Layout" CHO 8 KÊNH CÒN LẠI):

        MIỀN LOGIC (F.Cu)   │ KEEPOUT CẤM ĐỒNG │         MIỀN NÚT NỔI PV (TO-220 ĐỨNG)
                            │ CẢ F.Cu & B.Cu   │
      Rkj1(180Ω) ─► Pin1(A) │    ≥ 4.90 mm     │ Pin4(+) ═══►═══┬═══►═══[ Qkj1.1 (G) ]  (GATE_kj: F.Cu ONLY,
                            │ ┌──────────────┐ │   (F.Cu)       │        0.50mm, chữ T     CẤM B.Cu & CẤM VIA!)
      GND_LOGIC ◄── Pin2(K) │ │  VOM1271T    │ │                └───►═══[ Qkj2.1 (G) ]
                            │ │   (Ukj)      │ │
                            │ └──────────────┘ │ Pin3(-) ──[1 Via 0.35/0.75]──┐
                            │                  │   (F.Cu)                     │ (SRC_kj hồi: B.Cu 0.50mm
                            │                  │         CHỒNG KHÍT DƯỚI GATE ▼  ngay dưới trục GATE_kj!)
                            │                  │   [ Qkj1.3 (S) ]═══════●═══════[ Qkj2.3 (S) ]
                            │                  │         ▲  Cầu công suất S1-S2 bản rộng  ▲
                            │                  │         │  (1.8-2.0mm biên / 2.5-3.0mm giữa)
                            │                  │   [ Qkj1.2 (D) ]               [ Qkj2.2 (D) ]
                            │                  │         │                             │
                            │                  │      N_k,j                         N_k,j+1
```

---

## 4.3. Quyết định Thiết kế & Lý do Chọn (Phase 4)

| Hạng mục | Phương án ĐÃ CHỌN | Phương án Thay thế (Loại bỏ) | Lý do Kỹ thuật |
| :--- | :--- | :--- | :--- |
| **1. Biên chế tạo đồng `2oz` tối thiểu** | **Khóa cứng `0.20 mm` (8 mil)** cho min track/clearance | Dùng `0.16 mm` (sát biên JLCPCB) hoặc `0.127 mm` (`5 mil` của `1oz`) | Tránh ăn mòn hụt chân (*over-etching*) và lỗi cầu sơn trên đồng `70 µm`, đạt 100% chuẩn cả JLCPCB & PCBWay không phụ phí. |
| **2. Độ rộng tối thiểu `PWR_MAIN_11A` & `PWR_MID_6A`** | `PWR_MAIN_11A`: Board Floor `0.20 mm` + **Custom Rule Warning `< 4.00 mm`** (opt `5.00 mm`); `PWR_MID_6A`: **min `1.60 mm`** (opt `2.50 mm`) | Đặt Error cứng `min 4.00 mm` cho `PWR_MAIN_11A` và `min 2.50 mm` cho `PWR_MID_6A` | Error cứng `4.00 mm` chặn đường cảm biến `VBUS` vào pad `Ø1.70 mm` (`J3.6`) & `TP1..3`; Error `2.50 mm` chặn cổ chai `1.8–2.0 mm` vào pad Drain `2.00 mm` của `TO-220`. Phương án chọn vừa đạt chuẩn `IPC-2221 2oz` vừa **0 lỗi DRC giả**. |
| **3. Clearance giữa các Net PV** | **Khóa cứng `0.50 mm`** (khuyến nghị `0.60–0.80 mm` vùng thoáng) | Khóa cứng `0.60 mm` trên toàn bộ Net PV | Khe đồng vật lý giữa 3 chân `TO-220-3_Vertical_D1.30mm` là **`0.54 mm`**; đặt `0.50 mm` tránh `36` lỗi DRC giả tại 18 MOSFET mà vẫn đạt **$3.85\times$** chuẩn phủ sơn `IPC-2221B B4 (0.13 mm)`. |
| **4. Thermal Relief cho `10.80 A` trên `2oz`** | **Heavy Thermal Relief `4 × 1.00 mm` (`gap 0.40 mm`)** đồng nhất cho mọi pad `10.80 A` (`F1/FH1, D50, J50, J51`) | Solid Connect toàn bộ hoặc Thermal Relief mặc định `0.50 mm` | `4 × 0.50 mm` bóp tiết diện còn 50% (`2.0 < 4.0 mm`); Solid trên `2oz` gây dính mỏ hàn `60 W` và mối hàn nguội tại `KF7.62-2`/`FH1`. Heavy `4 × 1.00 mm` đạt trọn `4.00 mm` (`P = 3.13 mW`) mà vẫn hàn tay mượt; khi lắp `U2` rời Cách 2 qua `J51` không còn nhu cầu `Solid` override trên PCB chính. |
| **5. Cưỡng chế Luật Chồng lớp `F.Cu`/`B.Cu` bằng DRC** | **`GATE_FLOAT` cấm `track` & `via` trên `B.Cu`**; **`SRC_FLOAT` giữ mở 2 lớp** cho cầu `S1-S2` + 1 via hồi `Ukj.3` | Không có luật DRC hoặc cấm luôn `F.Cu` trên `SRC_FLOAT` | `Ukj.4` ở `F.Cu` và `Qkj1.1/Qkj2.1` là lỗ xuyên nên `GATE_kj` không bao giờ cần `B.Cu`/via (DRC bắt 100% lỗi sai lớp); ngược lại `SRC_kj` bắt buộc cần 1 via sát `Ukj.3` (pad SMD `F.Cu`) để chui xuống `B.Cu`. |

---

## 4.4. Bảng `10 Net Classes`, Tệp `PV_Reconfig_4x4.kicad_dru`, Hướng dẫn Nạp & Kiểm định Chéo

### A. Bảng Đầy đủ `10 Net Classes` KiCad 10 (Khớp 100% `66 Nets` Phase 3)

| STT | Tên Net Class | Số Net & Danh sách Net (Phase 3) | Dòng max | Độ rộng **2oz chính** (Min / **Rec** / Max, mm) | Dự phòng **1oz** (Rec / Phương án, mm) | Clearance (mm) | Via (Drill / Pad, mm) | Ưu tiên đi dây & Filled Zone |
| :-: | :--- | :--- | :---: | :---: | :---: | :-: | :---: | :--- |
| 1 | **`Default`** | *(0 net gán; fallback dự phòng)* | `< 0.5 A` | `0.25 / 0.30 / 1.00` | `0.30` | `0.25` | `0.35 / 0.75` | Không dùng cho lưới chính |
| 2 | **`PWR_MAIN_11A`** | **4 Nets:** `PV_POS_RAW`, `PV_PROT_POS`, `PV_OUT_POS`, `PV_NEG` | **`10.80 A`** | Floor `0.20` (warn `< 4.00`) / **`5.00–6.00`** / Zone | **`8.0–10.0`** hoặc **2 mặt `F.Cu+B.Cu` `5.0 mm` + `12–16 via`** | **`0.50`** (`1.50` tới Logic) | **`0.50 / 1.00`** (`8–10 via`) | **Ưu tiên #1:** Filled Zone `2oz`; riêng 4 stub cảm biến `J3.6`, `TP1..3` đi `0.30 mm` |
| 3 | **`PWR_MID_6A`** | **6 Nets:** `N12, N13, N22, N23, N32, N33` | **`5.40 A`** | `1.60` / **`2.50–3.00`** / Zone | **`3.5–4.0`** hoặc 2 mặt + `4–6 via` | **`0.50`** (`1.50` tới Logic) | **`0.50 / 1.00`** (`4–6 via`) | **Ưu tiên #2:** Neck-down `1.8–2.0 mm` vào pad Drain TO-220 (`2.00 mm`), bung `2.5–3.0 mm` / Polygon |
| 4 | **`PWR_BRANCH_3A`** | **6 Nets:** `N11, N14, N21, N24, N31, N34` | **`2.70 A`** | `1.20` / **`1.50–2.00`** / `3.00` | **`1.8–2.2`** | **`0.50`** (`1.50` tới Logic) | **`0.50 / 1.00`** (`2–3 via`) | **Ưu tiên #3:** Đi ngắn thẳng từ Domino `J11..J44` qua `1N5822` vào Drain khóa biên |
| 5 | **`GATE_FLOAT`** | **9 Nets:** `GATE_11..33` (`/SW_Skj/GATE_DRV`) | `15 µA` nạp / mA xả | `0.35` / **`0.50`** / `0.80` | `0.50` | **`0.50`** (`1.50` tới Logic) | **CẤM VIA!** (`0 via`) | **Ưu tiên #1:** **CHỈ LỚP `F.Cu`**, rẽ chữ T đối xứng `10–12 mm`, chồng khít lên `SRC_FLOAT` (`B.Cu`) |
| 6 | **`SRC_FLOAT`** | **9 Nets:** `SRC_11..33` (`/SW_Skj/SRC_COMMON`) | Cầu `S1-S2`: `2.7/5.4 A`; Hồi: `µA–mA` | `0.40` / Hồi **`0.50`** (`B.Cu`); Cầu **`1.8–3.0`** | Cầu `2.0–3.5`; Hồi `0.50` | **`0.50`** (`1.50` tới Logic) | Hồi `U.3`: `0.35 / 0.75` (`1 via` sát `Ukj.3`) | **Ưu tiên #1:** Tách Kelvin tại tâm `S1≡S2`: cầu công suất rộng + nhánh hồi `0.50 mm` trên `B.Cu` dưới `GATE_FLOAT` |
| 7 | **`PWR_3V3`** | **1 Net:** `3V3` | `≤ 0.20 A` (`0.64 mA` tới `U2`) | `0.40` / **`0.50–0.60`** / `1.00` | `0.50–0.60` | `0.25` (`1.50` tới PV) | `0.35 / 0.75` | Đi gọn từ `J1.1/J1.2` sang `J3.1` qua `C1 (100 nF)` đặt cách `J3` `≤ 2–3 mm` |
| 8 | **`I2C_BUS`** | **2 Nets:** `I2C_SDA`, `I2C_SCL` | `~1 mA` (`100–400 kHz`) | `0.25` / **`0.30`** / `0.40` | `0.25–0.30` | **`0.40`** giữa `SDA–SCL` (`1.50` tới PV) | `0.35 / 0.75` | Đi song song ngắn trực tiếp `J1.16/17 → J3.4/3` trên `F.Cu` (**0 via, 0 cắt chéo**) |
| 9 | **`CTRL_3V3`** | **28 Nets:** `SW_CTRL_11..33` (9), `INA_ALERT` (1), `OPTO_ANODE_11..33` (9), `LED_ANODE_11..33` (9) | `11.2 mA`/kênh | `0.25` / **`0.30`** / `0.50` | `0.25–0.30` | `0.25` (`1.50` tới PV) | `0.35 / 0.75` | Xếp gọn gầm `ESP32-S3` (chỉ trở `1206`), chia 3 bó 3 đường tới `U11..U33` & 9 LED lộ thiên |
| 10 | **`GND_LOGIC`** | **1 Net:** `GND_LOGIC` (`26` chân hạ áp) | `≤ 182 mA` (TCT) | `0.40` / **`0.60`** / Zone | `0.60` / Zone | `0.25` (`1.50` tới PV, trừ `NT1`) | `0.35 / 0.75` | **Filled Zone `B.Cu`** riêng miền hạ áp; **chỉ nối `PV_NEG` tại duy nhất `NT1`** sát `J3.2` |

*(Kiểm đếm: $4 + 6 + 6 + 9 + 9 + 1 + 2 + 28 + 1 = \mathbf{66\text{ Nets}}$ — khớp 100% Phase 3!)*

---

### B. Tóm tắt Tệp Custom Rules `e:\dh\DoAngd1\kicad\PV_Reconfig_4x4.kicad_dru` & Hướng dẫn Nạp vào KiCad 10

- **Đường dẫn tệp thực tế:** `e:\dh\DoAngd1\kicad\PV_Reconfig_4x4.kicad_dru` (**`218` dòng, `29` Custom Rules**, chuẩn cú pháp KiCad 10 `(version 1)` đã đối chiếu trực tiếp với `docs.kicad.org` và kiểm định tự động `0` lỗi ngoặc/từ khóa/ưu tiên).
- **Cấu trúc 6 phần trong tệp `.kicad_dru`:**
  1. **Section 1 (`7 luật`):** Biên chế tạo `2oz` JLCPCB/PCBWay (`min 0.20 mm` track & clearance, via `0.30/0.65 mm` opt `0.35/0.75 mm`, annular `0.15/0.20 mm`, hole clearance `0.30 mm` & `hole_to_hole 0.50 mm`, `edge_clearance 0.50 mm` cho đồng, `silk_clearance 0.15 mm`).
  2. **Section 2 (`13 luật`):** Khóa độ rộng dây & Via công suất `Ø0.50/1.00 mm` cho toàn bộ 9 Net Classes tùy chỉnh (`NC_PWR_MAIN_11A_Trunk_Width_Audit` mức `severity warning < 4.00 mm` opt `5.00 mm`, `NC_PWR_MID_6A_Track` min `1.60 mm` opt `2.50 mm`, `NC_PWR_BRANCH_3A_Track` min `1.20 mm` opt `1.80 mm`, `NC_I2C_BUS_Crosstalk_Spacing` `0.40 mm`).
  3. **Section 3 (`1 luật`):** **`GATE_FLOAT_F_Cu_Only_Disallow_B_Cu`** (`(layer B.Cu)` `(constraint disallow track via)`) — DRC tự động bắt lỗi nếu bất kỳ dây hay via nào của `GATE_FLOAT` đi xuống `B.Cu`.
  4. **Section 4 (`5 luật`):** `PV_To_PV_Min_Clearance_0p50mm`, `Logic_To_PV_Isolation_Min_1p50mm`, và **3 luật ngoại lệ xếp đúng thứ tự tăng dần độ ưu tiên**:
     - `Exception_NT1_StarGround_Pad_Entry` (`min 0.25 mm`, loại trừ nội bộ `NT1` — đặt trước)
     - `Exception_NT1_StarGround_Internal` (`min 0.0 mm` bên trong `NT1` — đặt sau để có ưu tiên cao nhất!)
     - `Exception_J3_INA228_VBUS_Header_Pin` (`min 0.60 mm` tại `J3.6`, khớp `IPC-2221B B2`).
  5. **Section 5 (`2 luật`):** Heavy Thermal Relief `4 × 1.00 mm` (`gap 0.40 mm`) đồng nhất cho toàn bộ pad `PWR_MAIN_11A` (gồm `F1/FH1`, `D50`, `J50` và `J51`), và `4 × 0.80 mm` cho `PWR_MID_6A`/`PWR_BRANCH_3A` *(đã gỡ luật `Solid` cũ của `U2` khi chuyển sang lắp rời Cách 2 qua `J51 + J3`)*.
  6. **Section 6 (`1 luật`):** **`MountingHole_M3_NPTH_Clearance`** (`1.50 mm` quanh `H*` $\Rightarrow$ vùng sạch đồng `Ø6.20 mm`).
- **Hướng dẫn nạp vào KiCad 10 (Phase 5–6):**
  1. Khi tạo dự án KiCad 10 tại `e:\dh\DoAngd1\kicad\`, đặt tên dự án trùng **`PV_Reconfig_4x4.kicad_pro`** để KiCad 10 **tự động nạp** `PV_Reconfig_4x4.kicad_dru` (hoặc copy nội dung vào **PCB Editor → File → Board Setup → Design Rules → Custom Rules**).
  2. Khai báo đầy đủ 10 Net Classes trên trong **Board Setup → Design Rules → Net Classes** và gán mẫu khớp (`PV_POS_RAW`, `N12`, `/SW_S*/GATE_DRV`, v.v.).
  3. Bấm nút **Check Rule Syntax** trong tab Custom Rules để KiCad 10 xác nhận `0` lỗi trước khi đi dây & chạy DRC.

---

### C. Bảng Kiểm định Chéo Phase 4 & Danh sách Tệp đã Cập nhật

| Hạng mục Kiểm định Chéo Phase 4 | Kết quả Kiểm chứng Độc lập (`@verifier`) | Trạng thái |
| :--- | :--- | :---: |
| **Cú pháp KiCad 10 `.kicad_dru` (`docs.kicad.org`)** | Xác thực toàn bộ từ khóa (`(version 1)`, `#`, `severity`, `layer`, `disallow track via`, `memberOfFootprint`, `hasNetclass`, `zone_connection thermal_reliefs`, `thermal_spoke_width`, `thermal_relief_gap`, `hole_size`, `via_diameter`, `hole_to_hole`, `edge_clearance`). Đã phát hiện & khắc phục triệt để lỗi đảo thứ tự ưu tiên giữa 2 luật ngoại lệ `NT1` (`Pad_Entry` đặt trước `Internal`). | **PASS** |
| **Độ phủ `10 Net Classes` ↔ `66 Nets` Phase 3** | Khớp 100% toàn bộ 9 Net Class tùy chỉnh + `Default` (`4 + 6 + 6 + 9 + 9 + 1 + 2 + 28 + 1 = 66 Nets`); 0 sai tên lớp trong `.kicad_dru`. | **PASS** |
| **Kiểm chứng Toán học (`IPC-2221`, `IPC-2152`, `L_loop`)** | Đã chạy script PowerShell kiểm tra lại từng công thức: `IPC-2221` 2oz/1oz (`4.00/1.54/0.59 mm`), Via `Ø0.50 mm` (`2.21/2.60 A`, `0.956 mΩ`), `R_4spokes = 0.0268 mΩ` (`3.13 mW`), Grover/Paul `L_loop` (`10.29–12.35 nH` vs `54.54 nH`, giảm `3.0–5.3×`). | **PASS** |

- **Danh sách tệp đã tạo / cập nhật (Phase 4):**
  - `e:\dh\DoAngd1\kicad\PV_Reconfig_4x4.kicad_dru` — Tệp Custom Design Rules KiCad 10 hoàn chỉnh (`218` dòng, `29` luật, đồng bộ Cách 2 `J51 + J3`).
  - `e:\dh\DoAngd1\kicad\project_log.md` — Cập nhật trạng thái Phase 3 sang **Đã chốt (ESP32-S3 DEV KIT V2.0, 66 Nets, 285/285 chân — INA228 nối rời Cách 2)**, đồng bộ Cách 2 xuyên suốt Phase 2–4 và bổ sung đầy đủ 5 mục Phase 4 (`4.1` đến `4.5`).

---

## 4.5. Nhật ký Vấn đề Gặp phải & Cách Giải quyết (Issues & Solutions Log — Phase 4)

### `ISS-4.1` — Bẫy Luật Chế tạo Đồng `2oz` (`8 mil / 0.20 mm` vs. `5 mil` của `1oz`) & Mạ vách Via chỉ `20–25 µm`
- **(a) Mô tả vấn đề:** Giữ nguyên giới hạn mặc định `1oz` (`0.127 mm` trace/space, via `0.20/0.45 mm`) khi gia công đồng `2oz` dễ gây lỗi ăn mòn đứt dây/phát sinh phụ phí; đồng thời nhiều thiết kế nhầm tưởng vách lỗ Via cũng dày `70 µm` như đồng bề mặt nên chỉ dùng `1–2` via cho dòng `10.80 A`.
- **(b) Nguyên nhân gốc rễ:** Đồng `2oz` (`70 µm`) dày gấp đôi `1oz` đòi hỏi thời gian khắc lâu hơn (JLCPCB 2oz min `0.16 mm` / khuyến nghị `0.20 mm`); trong khi lớp đồng mạ trong vách lỗ Via chuẩn IPC Class 2 chỉ dày **`20–25 µm`**, khiến 1 via `Ø0.50 mm` chỉ chịu bảo thủ `≤ 1.80 A` (`2.21 A` @ `20 µm`).
- **(c) Giải pháp đã chọn & lý do:** Khóa cứng biên `2oz` an toàn **`0.20 mm`** trong `Board Setup` và `PV_Reconfig_4x4.kicad_dru`; chuẩn hóa Via công suất **`Ø0.50 / Ø1.00 mm`** (annular `0.25 mm`) kèm định mức **`8–10 via`** cho `10.80 A`, **`4–6 via`** cho `5.40 A`, **`2–3 via`** cho `2.70 A` (và `≥ 12–16 via` khâu đôi song song 2 lớp nếu đặt dự phòng `1oz`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 đặt đủ mảng Stitching Via ở mọi vị trí chuyển lớp công suất trước khi chạy DRC và xuất Gerber `2oz`.

### `ISS-4.2` — Xung đột DRC Giả (*False-Positive DRC*) tại `NT1`, `J3.6 (VBUS)`, `TO-220 (0.54 mm)` và `VBUS`/`TP` Stubs trên `PWR_MAIN_11A`
- **(a) Mô tả vấn đề:** Nếu áp cứng đồng loạt `Logic ↔ PV ≥ 1.50 mm`, `PV ↔ PV ≥ 0.60 mm` và `PWR_MAIN_11A ≥ 4.00 mm`, DRC KiCad 10 sẽ báo hàng chục lỗi giả tại: (1) cặp pad nối nhau của `NT1` (`PV_NEG ↔ GND_LOGIC`); (2) cặp chân `J3.5 (INA_ALERT)` ↔ `J3.6 (VBUS)` (khe vật lý `0.84 mm < 1.50 mm`); (3) 18 vỏ `TO-220` (khe pad `0.54 mm < 0.60 mm`); (4) 4 nhánh trích áp trở kháng cao `0.30 mm` tới `J3.6` và `TP1..TP3`.
- **(b) Nguyên nhân gốc rễ:** Luật toàn cục theo Net Class không phân biệt được điểm nối có chủ đích (`NT1`, `J3.6`), khe vật lý cố định của vỏ `TO-220`, hay nhánh cảm biến không mang dòng `10.80 A`.
- **(c) Giải pháp đã chọn & lý do:** (1) Khóa `PV_To_PV = 0.50 mm` (qua sạch `0.54 mm` của `TO-220`, vẫn đạt $3.85\times$ chuẩn `B4`); (2) Viết **3 luật ngoại lệ độ ưu tiên cao** phía sau `Logic_To_PV_Isolation_Min_1p50mm` cho `NT1` (`0.25 mm` nhập pad / `0.0 mm` nội bộ) và `J3` (`0.60 mm`, đạt chuẩn `B2` `51–100 V`); (3) Đặt `NC_PWR_MAIN_11A_Trunk_Width_Audit` mức **`severity warning`** (`< 4.00 mm`) trên floor `0.20 mm` để vừa đi gọn 4 stub `0.30 mm` vừa bắt buộc kiểm duyệt thân chính `10.80 A`; (4) Giới hạn `edge_clearance = 0.50 mm` chỉ cho đối tượng đồng (`Track/Pad/Via/Zone`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 khi chạy DRC chỉ cần xác nhận đúng 4 cảnh báo `< 4.00 mm` của `PWR_MAIN_11A` nằm tại 4 stub `J3.6, TP1, TP2, TP3` rồi đánh dấu Exclusion có ghi chú lý do.

### `ISS-4.3` — Đánh đổi giữa Thermal Relief bóp dòng `10.80 A` và Direct Connect gây dính mỏ hàn trên đồng `2oz`
- **(a) Mô tả vấn đề:** Dùng Thermal Relief mặc định KiCad (`4 nan × 0.50 mm = 2.00 mm`) tại `J50`, `J51`, `F1/FH1`, `D50` sẽ bóp tiết diện còn 50% yêu cầu `4.00 mm` của dòng `10.80 A`; ngược lại nếu đặt `Solid` cho toàn bộ pad `10.80 A` thì tấm đồng `70 µm` hút nhiệt rất mạnh làm mỏ hàn tay `60 W` khó làm chảy thiếc đều qua lỗ `KF7.62-2`/`DO-201AD`, dễ sinh mối hàn nguội.
- **(b) Nguyên nhân gốc rễ:** Độ dẫn nhiệt mặt phẳng của đồng `2oz` gấp đôi `1oz`, tạo xung đột giữa trở kháng điện thấp và khả năng hàn tay thủ công.
- **(c) Giải pháp đã chọn & lý do:** Áp dụng đồng nhất **`Thermal_Relief_PWR_MAIN_11A_Pads`** với **4 nan dày `1.00 mm` (min `0.80 mm`), khe `0.40 mm`** cho toàn bộ pad công suất `10.80 A` (`F1/FH1`, `D50`, `J50` và `J51`) — đạt tổng bề rộng đồng đúng `4.00 mm`, tổn hao chỉ `3.13 mW` @ `10.80 A` mà vẫn hàn tay mượt bằng mỏ hàn `60 W`. Khi chuyển `U2` sang lắp rời Cách 2 qua `J51`, không còn pad shunt trực tiếp trên PCB chính nên đã gỡ bỏ luật `Solid` override cũ.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 thiết lập mặc định Zone Properties `spoke = 1.00 mm, gap = 0.40 mm`; khi lắp ráp thực tế, hàn các chân lớn `KF7.62-2` (`J50, J51`) và `FH1` bằng đầu mỏ hàn dao (chisel tip) ở `350–360°C` để thiếc ngấu đều 2 mặt.

### `ISS-4.4` — Bẫy Cú pháp & Thứ tự Ưu tiên KiCad `.kicad_dru` (Phát hiện & Sửa đảo ưu tiên `NT1`) & Tách nhánh Kelvin `SRC_kj`
- **(a) Mô tả vấn đề:** (1) Trong bản nháp đầu của `PV_Reconfig_4x4.kicad_dru`, luật `Exception_NT1_StarGround_Internal` (`0.0 mm`) bị đặt **trước** `Exception_NT1_StarGround_Pad_Entry` (`0.25 mm`, dùng toán tử `||`), khiến luật `0.25 mm` ghi đè xóa mất luật `0.0 mm` bên trong `NT1`; (2) Viết `.kicad_dru` dễ nhầm từ khóa không hợp lệ (`via_drill` thay vì `hole_size`, comment `;` thay vì `#`); (3) Không thể áp lệnh cấm `F.Cu`/`via` cho `SRC_FLOAT` như `GATE_FLOAT` vì pad `Ukj.3` nằm trên `F.Cu`.
- **(b) Nguyên nhân gốc rễ:** Trong KiCad Custom Rules, **luật viết sau có độ ưu tiên cao hơn luật viết trước**; đồng thời `VOM1271T` là linh kiện SMD mặt `F.Cu` nên chân `3 (-)` bắt buộc phải xuyên 1 via xuống `B.Cu` để chồng khít dưới `GATE_kj`.
- **(c) Giải pháp đã chọn & lý do:** Đã kiểm định chéo toàn bộ **`29` luật** với `docs.kicad.org`, **đảo `Exception_NT1_StarGround_Pad_Entry` (`0.25 mm`, thêm điều kiện loại trừ `!(A.memberOfFootprint('NT1') && B.memberOfFootprint('NT1'))`) lên TRƯỚC `Exception_NT1_StarGround_Internal` (`0.0 mm`)**; giữ `GATE_FLOAT` cấm tuyệt đối `track` & `via` trên `B.Cu`, còn `SRC_FLOAT` mở 2 lớp để đi cầu `S1—S2` bản rộng + đúng 1 via Kelvin sát `Ukj.3`.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 5–6 bấm **Check Rule Syntax** ngay khi nạp `.kicad_dru`, dựng chuẩn 1 kênh mẫu `SW_S11` (kèm 1 via sát `U11.3` và trục `SRC_11` trên `B.Cu` chồng khít `GATE_11`) trước khi chạy `Replicate Layout` sang 8 kênh còn lại.

### `ISS-4.5` — Nguy cơ Sai lệch Kelvin Sensing & Nhiễu Bus I2C của `INA228` Lắp rời Cách 2 do Sụt áp `PV_NEG` hoặc Đi Dây Dupont Sát Dây Công suất `J51`
- **(a) Mô tả vấn đề:** Nếu đổ tràn `GND_LOGIC` hòa vào `PV_NEG` (không qua `NT1`), hoặc nối dây công suất `J51 ↔ U2` quá dài/mảnh (`> 5 cm`) gây tăng trở kháng nối tiếp, hoặc bó chụm chùm dây Dupont I2C (`J3 ↔ U2`) chạy song song sát 2 dây công suất `10.80 A` của `J51`, sụt áp `30–50 mV` trên `PV_NEG` và từ trường chuyển mạch PWM từ sạc Suoer sẽ ghép thẳng vào phép đo `VBUS`/`POWER` 20-bit và bus I2C `3.3 V`.
- **(b) Nguyên nhân gốc rễ:** Ngay cả trên đồng `2oz`, thanh `PV_NEG` dài `60 mm × 5 mm` ở `10.80 A` vẫn có sụt áp `~34.8 mV` (gấp `178` lần `VBUS_LSB = 195.3 µV`), còn bó dây Dupont ngoài bo không có mặt phẳng mass liền kề phía dưới như mạch in nên nhạy cảm với hỗ cảm khi bó song song sát đường dòng lớn.
- **(c) Giải pháp đã chọn & lý do:** Bố trí **`J51` (`KF7.62-2`) và `J3` (`1×6`) kề sát nhau** trên mép Khối 3; khóa cứng Star Ground bằng **`NT1`** đặt cách `J3.2 (GND)` `≤ 5 mm`; trích nhánh **`VBUS` (`0.30 mm`)** trực tiếp từ chân **`J51.1`** sang **`J3.6`**; đặt `C1 (100 nF)` sát `J3.1/J3.2` (`≤ 2–3 mm`); dùng dây **`14–16 AWG` cực ngắn (`2–4 cm`)** nối `J51 ↔ U2` và bó dây **Dupont `≤ 5 cm`** nối `J3 ↔ U2` đi tách xa cặp dây công suất `J51` (bảo toàn 100% mạch 4-wire Kelvin nội trên `U2` và loại bỏ hoàn toàn dòng công suất khỏi `J3`).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 đặt `J51` kề sát `J3`, kiểm tra trực quan luồng `PV_NEG` (`J11..J14 → D50.2 → J50.1` không đi vòng qua vùng `ESP32-S3`), và khi lắp ráp thực tế siết chặt dây `14–16 AWG` tại `J51`/`U2` rồi kiểm chứng sụt áp bằng đồng hồ millivolt dưới tải.


---

# PHASE 5: VẼ SCHEMATIC PHÂN CẤP KICAD 10, THƯ VIỆN DỰ ÁN NỘI BỘ & SCRIPT KIỂM ĐỊNH

## 5.1. Mục tiêu & Trạng thái Phase 5
- **Mục tiêu:**
  1. Xây dựng **Thư viện Dự án Nội bộ tự chứa 100%** ngay trong thư mục dự án `e:\dh\DoAngd1\kicad\libs\` (kèm `sym-lib-table`, `fp-lib-table` dùng biến tương đối `${KIPRJMOD}`, thư mục `libs/impartGUI/` sẵn sàng cho plugin `impart GUI for KiCad`, và tệp dự án `PV_Reconfig_4x4.kicad_pro` nạp sẵn `10/10` Net Classes + biên chế tạo `2oz`), đảm bảo mở trên bất kỳ máy KiCad 10 nào với **`0` lỗi thiếu thư viện**.
  2. Vẽ hoàn chỉnh **2 tệp Schematic phân cấp KiCad 10** (`PV_Reconfig_4x4.kicad_sch` khổ A2 ngang + `Switch_Channel.kicad_sch` khổ A4 ngang lặp `9` lần `SW_S11..SW_S33`), khớp 100% cấu hình **Tier 1 (`2oz`), Cách 2 `Module INA228 R015` (`J51: KF7.62-2` + `J3: PinSocket_1x06`), `66/66 Nets`, `285/285` chân & lỗ M3, `0× R_gs/C_gs/R_g`, `R1/R2 [dnp yes]`**, thẩm mỹ, **`0` giao cắt dây**, **`0` chồng đè**, và **`0` lỗi ERC**.
  3. Viết và chạy kiểm định hoàn chỉnh **`e:\dh\DoAngd1\kicad\scripts\verify_schematic.py`** (thuần Python 3 stdlib, hỗ trợ kiểm tra trực tiếp file dự án + tùy chọn `--netlist <file>` + `--self-test` tiêm 7 lỗi âm tính; **KHÔNG tích hợp chức năng xuất BOM** theo đúng yêu cầu của người dùng).
- **Trạng thái:** **Đang chờ người dùng xác nhận** (Đã tạo hoàn chỉnh toàn bộ thư viện dự án nội bộ, tệp dự án `.kicad_pro`, 2 tệp Schematic phân cấp, script `verify_schematic.py`, đạt `PASS 100%` + `--self-test PASS 7/7` cùng kiểm định độc lập bởi `@verifier` và `0` lỗi KaTeX; chưa chuyển sang Phase 6).

---

## 5.2. Kiến trúc Dự án Tự chứa, Đặc tả Schematic Phân cấp & Hướng dẫn Mở KiCad 10 (Phase 5)

### A. Cấu trúc Thư mục Dự án Tự chứa (`${KIPRJMOD}`) & Cấu hình `PV_Reconfig_4x4.kicad_pro`

```text
e:\dh\DoAngd1\kicad\
├── PV_Reconfig_4x4.kicad_pro       # Dự án KiCad 10 (10 Net Classes, 66 Net Patterns, biên 2oz)
├── PV_Reconfig_4x4.kicad_dru       # 29 Custom Design Rules 2oz (từ Phase 4, đồng bộ Cách 2)
├── PV_Reconfig_4x4.kicad_sch       # Root Schematic (A2 ngang 594×420 mm, 4 khối + 9 sub-sheets)
├── Switch_Channel.kicad_sch        # Sub-sheet 1 kênh khóa (A4 ngang, 9 instances SW_S11..SW_S33)
├── sym-lib-table                   # Khai báo 2 thư viện dự án qua ${KIPRJMOD} (PV_Reconfig_4x4, impartGUI)
├── fp-lib-table                    # Khai báo 2 thư viện footprint dự án qua ${KIPRJMOD}
├── libs\
│   ├── PV_Reconfig_4x4.kicad_sym   # 21 Symbols tự chứa 100% (mọi chân đúng lưới 2.54 mm)
│   ├── PV_Reconfig_4x4.pretty\     # 15 Footprints .kicad_mod chuẩn đồng 2oz (Tables 2.4.B/C)
│   └── impartGUI\                  # Thư mục đích nội bộ cho plugin impart GUI for KiCad
│       ├── impartGUI.kicad_sym     # File thư viện rỗng hợp lệ (version 20231120, 0 lỗi missing lib)
│       ├── impartGUI.pretty\       # Thư mục footprint đích (.gitkeep)
│       └── README.md               # Hướng dẫn cấu hình plugin impartGUI trỏ vào ${KIPRJMOD}
└── scripts\
    └── verify_schematic.py         # Script kiểm định toàn diện Schematic/Lib/Netlist/Pinout (0 xuất BOM)
```

- **Tự chứa 100% & tương thích `impart GUI for KiCad`:** Cả `sym-lib-table` và `fp-lib-table` đều dùng đường dẫn tương đối `${KIPRJMOD}/libs/...`, đồng thời toàn bộ `18` symbol dùng trên Root Sheet và `5` symbol dùng trên Sub-sheet đều được nhúng nguyên bản `(lib_symbols ...)` bên trong `.kicad_sch` (khớp byte-for-byte với `libs/PV_Reconfig_4x4.kicad_sym`). Nếu người dùng tải thêm mô hình 3D `.step` hoặc linh kiện mới bằng plugin **`impart GUI for KiCad`**, chỉ cần trỏ đích lưu về `e:\dh\DoAngd1\kicad\libs\impartGUI` (xem hướng dẫn trong `libs\impartGUI\README.md`).
- **Tệp dự án `PV_Reconfig_4x4.kicad_pro` (JSON chuẩn KiCad 8/9/10):** Khai báo đầy đủ biên chế tạo đồng `2oz` (`min_track_width: 0.2`, `min_clearance: 0.2`, `min_via_diameter: 0.65`, `min_via_annular_width: 0.15`, `min_hole_clearance: 0.3`, `min_hole_to_hole: 0.5`, `min_copper_edge_clearance: 0.5`, `solder_mask_min_width: 0.15`), **`10/10` Net Classes** khớp tuyệt đối Bảng `4.4.A`, và bộ **`netclass_patterns`** đã kiểm thử khớp chính xác **`66/66` tên Net thực tế** mà KiCad 10 sinh ra (bao gồm cả dạng không có dấu `/` như `PV_POS_RAW`, `PV_PROT_POS`, `PV_NEG`, `GND_LOGIC`, `3V3`, dạng `/N12`, `/SW_CTRL_*`, `/I2C_*`, và dạng phân cấp `/SW_S*/GATE_DRV`, `/SW_S*/SRC_COMMON`, `/SW_S*/OPTO_ANODE`, `/SW_S*/LED_ANODE`).

---

### B. Đặc tả Hình học, Phân cấp & Cơ chế ERC của 2 Tệp Schematic KiCad 10

1. **Sub-sheet `Switch_Channel.kicad_sch` (A4 ngang `297×210 mm`, `version 20231120`, UUID `27e88a22-e447-519b-9006-b496f0e488dd`):**
   - **Cấu trúc linh kiện (`6` linh kiện vật lý + `1` Power Symbol `GND_LOGIC`):** `R_LED` (`180R 1%`), `R_stat` (`1.0k 1%`), `LED_1206` (`LED_1206_Red`), `VOM1271T` (`U11..U33`), và cặp MOSFET back-to-back đối xứng `Q1` (`(mirror y)` ở `rot=0`) ↔ `Q2` (`rot=0`) nối chung cực Source (`SRC_COMMON`) và chung cực Gate (`GATE_DRV`) — **`0× R_gs/C_gs/R_g`**.
   - **Giao tiếp phân cấp & Cách ly `3750 Vrms`:** Đúng **3 Hierarchical Labels** (`CTRL_IN` [input], `NODE_L` [bidirectional], `NODE_R` [bidirectional]), **4 Local Labels** (`OPTO_ANODE`, `LED_ANODE`, `GATE_DRV`, `SRC_COMMON`), **`0` Global Labels** (bảo đảm 9 kênh độc lập tuyệt đối, không chập chéo Gate/Source), vẽ đường nét đứt đỏ ngăn cách `3750 Vrms` dọc tâm `VOM1271T` và hộp ghi chú luật chồng lớp `F.Cu / B.Cu` tương thích `Replicate Layout`.
   - **Ánh xạ `9` Hierarchical `(instances ...)`:** Cả `6` symbol linh kiện và Power Symbol `GND_LOGIC` đều khai báo đủ `9` đường dẫn `"/3258a342-19b6-504b-a3c4-42a030976f02/<sheet_uuid_kj>"` tương ứng `SW_S11..SW_S33` $\Rightarrow$ KiCad 10 tự động hiển thị chính xác đủ **`54` RefDes vật lý** (`U11..U33`, `Q111..Q332`, `R111..R332`, `D111..D331`) và `9` `#PWR0101..#PWR0109`.
   - **Thống kê hình học:** `7` symbols, `26` wires, `4` junctions, `7` labels, **`0` giao cắt dây**, **`0` dây lơ lửng**, **`0` điểm chữ T thiếu junction**, `100%` lưới `2.54 mm`.

2. **Root Sheet `PV_Reconfig_4x4.kicad_sch` (A2 ngang `594×420 mm`, `version 20231120`, UUID `3258a342-19b6-504b-a3c4-42a030976f02`):**
   - **Khối 1 (Trái):** 4 chuỗi 4S (`16× J11..J44` `KF301-2-V` + `16× D11..D44` `1N5822`), nhãn `N11..N34`, thanh dương `PV_POS_RAW` và thanh âm `PV_NEG` gắn **`2× PWR_FLAG`**.
   - **Khối 2 (Giữa trên):** Ma trận 3×3 gồm đúng **`9` khối `(sheet ...)`** (`SW_S11..SW_S33`, đánh số trang `"2"` đến `"10"`) trỏ tới `Switch_Channel.kicad_sch`, nối trực tiếp `N11..N34` vào `NODE_L`/`NODE_R` và `SW_CTRL_11..33` vào `CTRL_IN`.
   - **Khối Phụ trợ (Giữa dưới):** `4× H1..H4` (`MountingHole_M3` `0`-pin cơ khí, `in_bom no`), bảng bitmask 4 cấu hình (`SP/BL/HC/TCT`), hằng số firmware (`Wire.begin(10, 11)`, `ADCRANGE = 0`, `SHUNT_CAL = 4096`), và hộp nhắc đo thước kẹp **đúng `2` hạng mục `U1 (J1/J2)` & `FH1 (F1)`**.
   - **Khối 3 (Phải trên — Cách 2 `INA228`):** `F1` (`15A 6×30`), `D50` (`1.5KE43A`), **`J51` (`KF7.62-2`)**, **`J50` (`KF7.62-2`)**, **`J3` (`1×6` 2.54 mm, `0` NC)**, `C1` (`100 nF`), **`R1, R2` (`4.7 kΩ`, gắn cờ `(dnp yes)`)**, `NT1` (`NetTie_2` Star Ground), `TP1..TP7`, cặp **`2× global_label "PV_PROT_POS"`** (tại nhánh sau `F1/D50/J51.1` và chân `J3.6 VBUS`), hộp chú thích đấu dây rời Cách 2 (`14–16 AWG 2–4 cm` + Dupont `≤ 5 cm`) và cảnh báo Dương chung `-20.7 V` sạc Suoer.
   - **Khối 4 (Phải dưới):** `J1` (`ESP32_S3_V2_J1`, `1×22`) & `J2` (`ESP32_S3_V2_J2`, `1×22`) Chuẩn A khớp 100% ảnh bo thật `ESP32-S3 DEV KIT V2.0`, đặt đủ **`26` cờ `(no_connect ...)`** (`7` ở `J1` + `19` ở `J2`), **`2× PWR_FLAG`** trên `3V3` & `GND_LOGIC`, toàn bộ linh kiện/chữ cách khung tên A2 (`y ≥ 378 mm`) hơn **`17 mm`** (`max_y = 363.22 mm`).
   - **Thống kê hình học:** `69` symbols (`57` vật lý + `12` nguồn/`PWR_FLAG`), `197` wires, `72` junctions, `51` labels, `26` `no_connect`, `9` sub-sheets — **`0` giao cắt dây**, **`0` dây lơ lửng**, **`0` chân hở**, **`0` chồng đè**, `100%` lưới `2.54 mm`.

---

### C. Hướng dẫn Mở, Chạy ERC & Đồng bộ sang PCB trên KiCad 10 (Cho Người dùng)

1. **Mở dự án:** Khởi động **KiCad 10** → `File → Open Project...` → chọn **`e:\dh\DoAngd1\kicad\PV_Reconfig_4x4.kicad_pro`**. KiCad 10 tự động nhận diện `sym-lib-table`, `fp-lib-table` (`${KIPRJMOD}/libs/`), `PV_Reconfig_4x4.kicad_dru` (`29` luật) và `10/10` Net Classes mà không cần cấu hình thư viện toàn cục.
2. **Kiểm tra Schematic phân cấp:** Nhấp đúp `PV_Reconfig_4x4.kicad_sch` để xem 4 khối trên khổ A2; nhấp đúp bất kỳ khối `SW_S11..SW_S33` (hoặc dùng `Hierarchy Navigator`) để kiểm tra 9 trang con — xác nhận RefDes tự đổi chính xác (`U11..U33`, `Q111..Q332`, `R111..R332`, `D111..D331`) và `R1, R2` có dấu gạch chéo đỏ `DNP`.
3. **Chạy ERC trên KiCad 10:** Vào **`Inspect → Electrical Rules Checker → Run ERC`**. Kỳ vọng **`0` lỗi** (nhờ `4× PWR_FLAG`, `26× No-Connect`, và cặp `2× global_label "PV_PROT_POS"`). *(Tùy chọn: xuất Netlist bằng `File → Export → Netlist...` rồi chạy `E:\Tool\Python\python.exe scripts\verify_schematic.py --netlist <file.xml/.net>` để đối chiếu chéo thêm với Netlist sinh bởi KiCad 10).*
4. **Chạy lại kiểm định tự động (khi có chỉnh sửa):**
   ```text
   E:\Tool\Python\python.exe e:\dh\DoAngd1\kicad\scripts\verify_schematic.py
   E:\Tool\Python\python.exe e:\dh\DoAngd1\kicad\scripts\verify_schematic.py --self-test
   ```
5. **Chuyển sang PCB (Phase 6):** Sau khi xác nhận chốt Phase 5, mở PCB Editor → **`Tools → Update PCB from Schematic...` (`F8`)** và **bắt buộc đo thước kẹp thực tế đúng `2` hạng mục trước khi xuất Gerber**: *(1) `U1` (`J1–J2` trên bo `ESP32-S3 DEV KIT V2.0`: `22.86 mm` vs `25.40 mm`); (2) `FH1` (`Fuseholder_6x30mm_IC20074_PRELIM`: bước chân `~24–30 mm` & bề dày lá chân)*.

---

## 5.3. Quyết định Thiết kế & Lý do Chọn (Phase 5)

| Hạng mục | Phương án ĐÃ CHỌN | Phương án Thay thế (Loại bỏ) | Lý do Kỹ thuật |
| :--- | :--- | :--- | :--- |
| **1. Quản lý Thư viện KiCad 10** | **Tự chứa 100% trong `${KIPRJMOD}/libs/PV_Reconfig_4x4.*` + khai báo sẵn `impartGUI`** | Tham chiếu thư viện toàn cục trên máy cá nhân hoặc thư viện rời ngoài dự án | Mở dự án trên bất kỳ máy KiCad 10 nào cũng đạt `0` lỗi *"Library not found"*, đồng thời khóa cứng ngay thông số drill `2oz` (`TO-220 1.30`, `KF7.62 1.65`, `VOM1271T gap 5.00 mm`) tránh bị ghi đè khi cập nhật KiCad. |
| **2. Ký hiệu Header `ESP32-S3` (`J1, J2`)** | **Tách riêng `ESP32_S3_V2_J1` (chân sang phải) & `ESP32_S3_V2_J2` (chân sang trái)** có in tên chân thật `V2.0` | Dùng 2 symbol `Conn_01x22` vô danh hoặc 1 symbol DIP-44 đơn | Đọc trực quan 100% nhãn chức năng (`IO4..18`, `PSRAM 35..37`, `KEY 45`, `RGB 48`) khớp Chuẩn A; ở Phase 6 vẫn di chuyển độc lập khoảng cách `J1–J2` (`22.86` vs `25.40 mm`) theo số đo thước kẹp thật. |
| **3. Nhãn Net `PV_PROT_POS` trên Root Sheet** | **Cặp `2× global_label "PV_PROT_POS"`** (tại nhánh sau `F1/D50/J51.1` và chân `J3.6 VBUS`) | Dùng Local Label (`label`) hoặc chỉ đặt 1 `global_label` | Local Label sinh tên `/PV_PROT_POS` (lệch điều kiện `A.NetName == 'PV_PROT_POS'` trong `.kicad_dru`), còn 1 Global Label đơn gây cảnh báo ERC `global_label_dangling`; dùng đúng cặp `2×` đạt đồng thời khớp DRC 100% và `0` cảnh báo ERC. |
| **4. Phân cấp `Switch_Channel.kicad_sch`** | **Nhúng đủ `9` `(instances ...)` theo UUID sheet + chỉ dùng Local Labels (`0` Global Labels)** | Vẽ phẳng 9 kênh rời trên Root Sheet hoặc dùng Global Label `GATE_DRV` | Tương thích 100% plugin **`Replicate Layout`** Phase 6, tự động đánh đủ `54` RefDes con (`U11..U33`, `Q111..Q332`, `R111..R332`, `D111..D331`), và loại trừ hoàn toàn nguy cơ chập 9 miền nổi. |
| **5. Phạm vi Script `verify_schematic.py`** | **Thuần kiểm định Schematic/Lib/Footprint/Netlist/Pinout/Cách ly + `--self-test` (7 lỗi âm tính), `0` xuất BOM** | Tích hợp thêm bộ xuất CSV/BOM | Tuân thủ chính xác yêu cầu *"không cần xuất bom"* của người dùng, tập trung 100% vào xác minh toàn vẹn điện–cơ khí–cách ly bằng tái dựng hình học độc lập. |

---

## 5.4. Danh mục Tệp Dự án, Thư viện Nội bộ (`21` Symbols / `15` Footprints) & Kết quả Kiểm định Độc lập

### A. Danh sách Tệp đã Tạo / Cập nhật (Phase 5)

| STT | Đường dẫn Tệp (`e:\dh\DoAngd1\kicad\...`) | Quy mô | Vai trò & Trạng thái |
| :-: | :--- | :---: | :--- |
| 1 | `sym-lib-table`, `fp-lib-table` | `383` / `371 B` | Bảng thư viện dự án dùng `${KIPRJMOD}` (`PV_Reconfig_4x4` & `impartGUI`). |
| 2 | `libs\PV_Reconfig_4x4.kicad_sym` | `43.5 KB` (`21` symbols) | Thư viện Symbol tự chứa 100% (`version 20231120`), mọi chân đúng lưới `2.54 mm`. |
| 3 | `libs\PV_Reconfig_4x4.pretty\*.kicad_mod` | `15` tệp (`24.8 KB`) | Thư viện Footprint chuẩn đồng `2oz` (`version 20240108`), khớp Bảng `2.4.C`. |
| 4 | `libs\impartGUI\` (`impartGUI.kicad_sym`, `impartGUI.pretty\`, `README.md`) | `3` mục | Thư viện đích hợp lệ sẵn sàng cho plugin `impart GUI for KiCad`. |
| 5 | `PV_Reconfig_4x4.kicad_pro` | `12.1 KB` (`509` dòng) | Cấu hình dự án KiCad 10: `10/10` Net Classes, `66/66` Net Patterns, biên `2oz`. |
| 6 | `Switch_Channel.kicad_sch` | `37.8 KB` (`924` dòng) | Sub-sheet 1 kênh khóa (A4, `9` instances `SW_S11..SW_S33`, `54` RefDes con). |
| 7 | `PV_Reconfig_4x4.kicad_sch` | `186.4 KB` (`4.607` dòng) | Root Schematic đầy đủ 4 khối (A2 ngang, `66 Nets`, `285/285` chân & lỗ M3). |
| 8 | `scripts\verify_schematic.py` | `76.7 KB` (stdlib) | Script kiểm định 7 hạng mục + `--netlist` + `--self-test` (`0` chức năng xuất BOM). |
| 9 | `project_log.md` | Cập nhật Phase 4 & 5 | Chốt Phase 4 và bổ sung đầy đủ 5 mục Phase 5 (`5.1` đến `5.5`). |

### B. Tóm tắt `21` Symbols & `15` Footprints `2oz` trong `libs/PV_Reconfig_4x4.*`

| Nhóm | Symbol trong `PV_Reconfig_4x4.kicad_sym` | Footprint trong `PV_Reconfig_4x4.pretty` | Thông số Cơ khí `2oz` đã Xác minh |
| :--- | :--- | :--- | :--- |
| **Khóa MOSFET & Opto** | `STP55NF06L` (`1=G,2=D,3=S`), `VOM1271T` (`1=A,2=K,3=S-,4=G+`) | `TO-220-3_Vertical_D1.30mm`, `VOM1271T_SOP-4_P2.54mm_HandSolder` | TO-220 drill **`1.30 mm`** (`2.00×2.40`, gap `0.54 mm`); VOM1271T **khe trong `5.00 mm ≥ 4.90 mm`** |
| **Diode & Bảo vệ** | `1N5822` (`1=K,2=A`), `1.5KE43A` (`1=K,2=A`), `Fuse_15A_6x30` | `D_DO-201AD_P5.08mm_Vertical_KathodeUp`, `D_DO-201AD_P15.24mm_Horizontal`, `Fuseholder_6x30mm_IC20074_PRELIM` | DO-201AD drill **`1.60 mm`** (`Ø3.20`, `1=K` vuông); `FH1` prelim `P=26.0`, drill `1.70 mm` (**`[Đo thước kẹp]`**) |
| **Domino & Header** | `KF301_2P_5.08`, `KF7.62_2P`, `ESP32_S3_V2_J1`, `ESP32_S3_V2_J2`, `Conn_01x06_INA228` | `TerminalBlock_KF301_1x02_P5.08mm`, `KF7.62_1x02_P7.62mm_D1.65mm`, `PinSocket_1x22_P2.54mm_Vertical_H8.5mm`, `PinSocket_1x06_P2.54mm_Vertical` | `KF301`: `P=5.08`, drill `1.52 mm`; `KF7.62` (`J50, J51`): `P=7.62`, drill **`1.65 mm`**, `Ø3.60`; Header: `P=2.54`, drill `1.00 mm` (**`U1` `[Đo thước kẹp]`**) |
| **SMD `1206` & Phụ trợ** | `R_1206`, `C_1206`, `LED_1206` (`1=K,2=A`), `NetTie_2`, `TestPoint`, `MountingHole_M3` (`0` pin) | `R_1206_3216Metric_HandSolder`, `C_1206_3216Metric_HandSolder`, `LED_1206_3216Metric_HandSolder`, `NetTie-2_SMD_Pad2.0mm`, `TestPoint_Pad_D1.5mm`, `MountingHole_3.2mm_M3` | `HandSolder` pad rộng; `NetTie-2` có `(net_tie_pad_groups "1,2")` + cầu đồng `F.Cu`; `M3` NPTH `Ø3.20` (courtyard `Ø6.20`) |
| **Power Symbols (5)** | `GND_LOGIC`, `3V3`, `PV_NEG`, `PV_POS_RAW` (`power_in`), `PWR_FLAG` (`power_out`) | *(Không có footprint — `on_board no`, `in_bom no`)* | Đủ `4× PWR_FLAG` trên 4 rail nguồn phục vụ KiCad 10 ERC `0` lỗi |

### C. Bảng Kết quả Kiểm định Kép (`verify_schematic.py --self-test` + Kiểm định Độc lập `@verifier`)

| Hạng mục Kiểm định Phase 5 | Kết quả Thực chạy (`E:\Tool\Python\python.exe`) | Trạng thái |
| :--- | :--- | :---: |
| **1. `verify_schematic.py` (7 nhóm chính)** | Tables + `.kicad_pro` (`10/10` NC) + `.kicad_dru` (`29` rules, `NT1` order OK) + `21` symbols + `15` footprints `2oz` + `66/66` Master Nets + `285/285` chân (`255` nối + `26` NC + `4` NPTH) + `54/54` RefDes con + `44/44` ESP32-S3 + `0` vi phạm cách ly `3750 Vrms` + `R1/R2 (dnp yes)` + `0× R_gs/C_gs/R_g`. | **PASS 7/7** |
| **2. Tiêm lỗi âm tính (`--self-test`)** | Tự động bắt 100% cả 7 kịch bản lỗi: chập `PV_NEG↔GND_LOGIC` bỏ qua `NT1`; dùng `GPIO35 (J2.13)`; xóa dây gây chân hở; hạ drill `TO-220` xuống `1.10 mm`; thu khe `VOM1271T` còn `3.60 mm`; rò `global_label GATE_DRV` trong Sub-sheet; thiếu `(dnp yes)` trên `R1`. | **PASS 7/7** |
| **3. Kiểm định Độc lập (`@verifier`)** | Xác thực cú pháp KiCad 8/9/10 (`version 20231120`/`20240108`, `(fill solid/none)` trong `pcb_io_kicad_sexpr_parser.cpp`, `(hide yes)`/`bold`), đối chiếu `21/21` symbol ↔ `15/15` footprint khớp 1:1 chân–pad, `18+5` embedded `lib_symbols` khớp byte-for-byte thư viện gốc (`0` drift), `695/695` UUID duy nhất (`0` trùng), `0` giao cắt dây & `0` chữ T thiếu junction, `max_y = 363.22 < 378 mm` (`0` đè khung tên A2), `66/66` tên Net KiCad 10 khớp `netclass_patterns` trong `.kicad_pro`, **`0` hàm xuất BOM** trong `verify_schematic.py`. | **PASS 100%** |

---

## 5.5. Nhật ký Vấn đề Gặp phải & Cách Giải quyết (Issues & Solutions Log — Phase 5)

### `ISS-5.1` — Đồng bộ tên Net `PV_PROT_POS` giữa Schematic & luật DRC `.kicad_dru` và tránh cảnh báo ERC `global_label_dangling`
- **(a) Mô tả vấn đề:** Trong `PV_Reconfig_4x4.kicad_dru` (Phase 4), luật ngoại lệ khe hở chân `J3.6` (`Exception_J3_INA228_VBUS_Header_Pin`) so khớp điều kiện `A.NetName == 'PV_PROT_POS'`. Tuy nhiên trên Root Sheet KiCad 8/9/10, nếu đặt Local Label (`(label "PV_PROT_POS" ...)`) thì KiCad tự thêm tiền tố `/` thành `/PV_PROT_POS` làm luật ngoại lệ DRC không kích hoạt (gây lỗi giả `1.50 mm` tại `J3.5–J3.6`); ngược lại nếu chỉ đặt duy nhất `1` Global Label `"PV_PROT_POS"` thì ERC báo cảnh báo `global_label_dangling`.
- **(b) Nguyên nhân gốc rễ:** KiCad gắn tiền tố đường dẫn phân cấp `/` cho mọi Local Label (kể cả trên Root Sheet), chỉ giữ nguyên tên không có `/` cho Power Symbol và Global Label; đồng thời ERC yêu cầu mỗi Global Label phải xuất hiện tối thiểu tại 2 điểm kết nối.
- **(c) Giải pháp đã chọn & lý do:** Sử dụng đúng cặp **`2× global_label "PV_PROT_POS"`** trên `PV_Reconfig_4x4.kicad_sch` — một tại cụm bảo vệ sau `F1/D50/J51.1` và một trích thẳng vào chân `J3.6 (VBUS)` — giúp tên Net tạo ra chính xác là `PV_PROT_POS` (khớp 1:1 luật `.kicad_dru`), đường vẽ gọn sạch không kéo dây dài xuyên khối, và sạch hoàn toàn `0` cảnh báo `global_label_dangling`.
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 khi đồng bộ sang PCB (`F8`), kiểm tra tên net trên pad `J3.6` hiển thị đúng `PV_PROT_POS` và xác nhận DRC áp đúng ngoại lệ `0.60 mm` giữa `J3.5` và `J3.6`.

### `ISS-5.2` — Chuẩn hóa cú pháp S-expression KiCad 8/9/10 (`version 20231120` / `20240108`) & Ma trận xoay/lật không mơ hồ
- **(a) Mô tả vấn đề:** Khi sinh tự động tệp `.kicad_sch`, `.kicad_sym` và `.kicad_mod` mà không có `kicad-cli` cục bộ để kiểm thử nạp trực tiếp, các lỗi cú pháp tinh vi (như viết `(bold yes)` thay vì cờ `bold` trong `(font ...)`, đặt `(fields_autoplaced yes)` trên `(label)`/`(global_label)`, hoặc kết hợp đồng thời `(mirror y)` với góc xoay `rot ≠ 0` gây đảo ngược thứ tự phép biến đổi giữa các phiên bản) có thể khiến KiCad 10 báo lỗi nạp file hoặc lệch tọa độ chân khỏi dây nối.
- **(b) Nguyên nhân gốc rễ:** Bộ phân tích `sch_io_kicad_sexpr_parser.cpp` và `pcb_io_kicad_sexpr_parser.cpp` của KiCad 8+ quy định chặt chẽ cấu trúc từng token (ví dụ `bold` là cờ đơn trong `(font ...)`, `(fill solid)`/`(fill none)` được `pcb_io_kicad_sexpr_parser.cpp` ánh xạ tương đương `T_yes`/`T_no`, còn phép xoay + lật không giao hoán nếu `rot ≠ 0`).
- **(c) Giải pháp đã chọn & lý do:** Đối chiếu trực tiếp từng cấu trúc S-expression với tài liệu chính thức KiCad 8/9/10: dùng cờ `bold` chuẩn trong `(font ...)`, loại bỏ `(fields_autoplaced yes)` khỏi mọi nhãn, giữ `100%` symbol có `(mirror ...)` ở góc `rot = 0` (ví dụ `Q1` trong `Switch_Channel.kicad_sch` dùng `(mirror y)` tại `rot = 0` đối xứng hoàn hảo với `Q2`), nhúng nguyên bản `(lib_symbols ...)` khớp byte-for-byte với `libs/PV_Reconfig_4x4.kicad_sym`, và kiểm chứng độc lập bằng cả `verify_schematic.py` lẫn script kiểm tra tọa độ pin–wire của `@verifier`.
- **(d) Tác động/lưu ý tới các Phase sau:** Khi mở `PV_Reconfig_4x4.kicad_pro` lần đầu trên KiCad 10 và bấm Save, KiCad sẽ tự động điền mảng `"sheets"` trong `.kicad_pro` và chuẩn hóa siêu dữ liệu nếu cần mà không làm thay đổi bất kỳ kết nối điện hay RefDes nào.

### `ISS-5.3` — Cơ chế `9` Hierarchical `(instances ...)` (`54` RefDes con), `4× PWR_FLAG` & Khớp `66/66` Net Patterns trong `.kicad_pro`
- **(a) Mô tả vấn đề:** (1) Một Sub-sheet `Switch_Channel.kicad_sch` được gọi 9 lần sẽ bị KiCad 10 gán dấu `?` hoặc trùng RefDes nếu thiếu khối `(instances (project "PV_Reconfig_4x4" (path "/<root_uuid>/<sheet_uuid_kj>" ...)))` cho từng kênh (thực tế gồm `6 × 9 = 54` RefDes vật lý + `9` `#PWR0101..0109`); (2) Các rail `PV_POS_RAW`, `PV_NEG`, `3V3`, `GND_LOGIC` đều lấy nguồn từ Domino/Header (chân `passive`) nên ERC mặc định báo lỗi `power_pin_not_driven`; (3) Nếu `netclass_patterns` trong `.kicad_pro` chỉ khai báo tên không có dấu `/` (ví dụ `N12` thay vì `/N12`, `GATE_*` thay vì `*/GATE_DRV`), toàn bộ net phân cấp sẽ rơi về `Default` khi sang PCB!
- **(b) Nguyên nhân gốc rễ:** KiCad 8+ lưu RefDes theo từng đường dẫn UUID đầy đủ từ Root Sheet xuống Sub-sheet; ERC yêu cầu mỗi lưới có chân `power_in` phải có ít nhất 1 chân `power_out` (`PWR_FLAG`); và bộ gán Net Class khớp chuỗi theo tên đầy đủ có dấu `/` của KiCad.
- **(c) Giải pháp đã chọn & lý do:** Khóa đồng bộ UUID gốc (`3258a342-...`) và 9 UUID sheet con (`SW_S11..SW_S33`, trang `2..10`) vào đủ 9 đường dẫn `(instances ...)` của cả `7` symbol trong `Switch_Channel.kicad_sch`; đặt đủ **`4× PWR_FLAG`** trên `PV_POS_RAW`, `PV_NEG`, `3V3`, `GND_LOGIC`; và viết `netclass_patterns` trong `PV_Reconfig_4x4.kicad_pro` phủ cả 2 dạng có/không có `/` cùng wildcard `*/GATE_DRV`, `*/SRC_COMMON`, `*/OPTO_ANODE`, `*/LED_ANODE` (đã kiểm thử khớp **`66/66` Nets, `0` net rơi về `Default`**).
- **(d) Tác động/lưu ý tới các Phase sau:** Phase 6 có ngay đủ `10/10` Net Classes tự gán cho toàn bộ `66` Nets sau khi nhấn `F8` (`Update PCB from Schematic`) và sử dụng trực tiếp 9 hierarchical sheet paths để chạy plugin `Replicate Layout`.

### `ISS-5.4` — Khử triệt để `6` điểm giao cắt dây bậc thang tại `J3` (`J3.4–J3.6`) & Tránh chồng lấn khung tên A2
- **(a) Mô tả vấn đề:** Trong phiên bản sinh nháp đầu của `PV_Reconfig_4x4.kicad_sch`, 3 đường tín hiệu `I2C_SDA`, `INA_ALERT`, `PV_PROT_POS (VBUS)` rẽ từ cụm `J3.4..J3.6` tạo ra `6` điểm giao cắt dây trực giao làm rối sơ đồ, đồng thời phần đáy Khối 4 (`J1/J2`) dễ tiến sát khung tên chuẩn A2 (`y ≥ 378 mm`).
- **(b) Nguyên nhân gốc rễ:** Khi các đường rẽ từ hàng chân dọc không xếp bậc thang theo thứ tự từ dưới lên trên (chân thấp nhất rẽ ở cột trong cùng), các đoạn ngang và đoạn dọc buộc phải cắt ngang nhau; ngoài ra cần trừ dư biên dưới cho bảng Title Block góc phải khổ A2.
- **(c) Giải pháp đã chọn & lý do:** Đảo thứ tự bậc thang rẽ dây tại `J3` (`J3.6 VBUS` rẽ trong cùng `x = 538.48 mm`, `J3.5 ALRT` tại `x = 530.86 mm`, `J3.4 SDA` tại `x = 523.24 mm`) đưa cả 2 tệp schematic về chính xác **`0` giao cắt dây (`crossings = 0`)**, và nâng đáy Khối 4 lên `y = 363.22 mm` tạo khoảng thở **`> 14.5 mm`** (`> 17 mm` cho cụm chân/nhãn) phía trên khung tên A2.
- **(d) Tác động/lưu ý tới các Phase sau:** Sơ đồ nguyên lý A2 & A4 đạt chuẩn xuất PDF trực tiếp đưa vào báo cáo đồ án (qua `File → Plot → PDF`) mà không cần chỉnh tay lại dây hay di chuyển khối.
