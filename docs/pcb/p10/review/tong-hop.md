# P10 — Đối chiếu 20 nhận định của Gemini và đề xuất sửa bo

**17/12/2026 · Giữ P10 làm mốc thiết kế GĐ1. Chưa duyệt gia công bản chạy đủ dàn.** Ưu tiên xử lý giao diện đo J3. Cùng lúc phải chốt đường mass, bảo vệ hai phía và kích thước linh kiện trước khi cố định layout. Chưa có căn cứ buộc đi lại toàn bộ I²C, đổi điện trở VOM hoặc tăng số via mass theo [review Gemini](gemini-neon.md).

## Căn cứ kiểm tra

Đã chạy lại [bộ kiểm P10](../README.md#kiểm-lại-từ-thư-mục-gốc) bằng KiCad 10.0.6 trên bản sao có đủ thư viện. SHA-256 [PCB gốc](../../../../kicad/PV_Reconfig_4x4.kicad_pcb) là `E99D0587784E5DF52F2067CDB5827AEB1EA8E5AB3ED0813A79FFA1CCBDE0B36C`, trùng bản Gemini. Tọa độ dưới đây tính từ góc trên trái bo, đơn vị mm. Cộng (50, 40) khi tìm trong KiCad.

- [ERC](../erc.rpt) có 0 lỗi, 0 cảnh báo. [DRC](../check.rpt) sau đổ đồng có 0 lỗi, 0 hở, 0 sai khác sơ đồ và 6 cảnh báo bề rộng. Giữ nguyên các mục bỏ qua của project.
- [verify.py](../verify.py) xác nhận 142 vị trí, cực tính 16 cặp tấm–diode, 9 khóa và 512/512 mặt nạ GPIO. [audit.py](../audit.py) xác nhận 530 đoạn, 121 via và 9 vùng cấm đồng VOM. BOM, tọa độ và kết quả kiểm hình học xuất lại trùng từng byte với bản lưu.
- Dùng pcbnew đọc thêm pad, đường đồng, vùng đã đổ và thử bỏ một via trên bản sao riêng. Đối chiếu dữ liệu CSV đã có và tài liệu hãng. Chưa đo phần cứng hoặc chạy lại MATLAB. Các mức 38,85 V, 6,775 A qua diode và 6,875 A qua khóa là **các kịch bản kiểm biên riêng** trong [Phase 1](../../4x4-phan-tich-phase-1.md).

## Ghi chú nhiệt khi thử mẫu

> [!WARNING]
> **#1 Diode bypass và #11 MOSFET.** [Mô phỏng từng diode](../../../../pvreconfig-sim/results/candidate_4x4_diode.csv) cho D22 đạt 5,416 A và 2,824 W ở mã 233, `split-22`, 12,5 V. Ở [mã 194](../../../../pvreconfig-sim/results/candidate_4x4_heat.csv), tám diode cùng tỏa tổng 9,62 W. Đây là hai ca riêng. Chưa có số đo cho thấy P10 quá nhiệt hay đủ mát khi giữ mã lâu.
>
> Giữ nguyên hai dãy diode và BOM. Khi thử mẫu, đo nhiệt độ vỏ diode, MOSFET và không khí trong hộp ở cả chế độ quét và giữ mã. Đối chiếu [tính toán nhiệt Phase 1](../../4x4-phan-tich-phase-1.md#nhiệt-đồng-thời) trước khi chạy liên tục.

## Việc cần quyết định trước khi đặt bo

### Bỏ điện áp PV khỏi header logic

**#2 — Xác nhận vị trí nguy hiểm. Cần đổi phương án khắc phục.** J3.6 nối thẳng F1.2 qua 5 đoạn rộng 0,30 mm, tổng 23,76 mm. Khe tới J3.5/GPIO15 là 2,54 − 1,70 = 0,84 mm, đúng [ngoại lệ 0,60 mm trong luật J3](../../../../kicad/PV_Reconfig_4x4.kicad_dru#L180). Rủi ro chính là cắm lệch, chập sang logic hoặc tạo đường tải thứ hai. Chưa biết dòng sự cố và thời gian đứt đồng. Không dùng con số 5–7 A như định mức cầu chì.

- **Ưu tiên** dùng J3 có khóa chỉ mang 3V3, GND, SCL, SDA và ALERT nếu dùng. Lấy VBUS tại VIN+ ngay trên module, trước shunt, bằng một liên kết duy nhất. Bỏ đường F1.2 → J3.6. Kiểm tra khi mất điện xem VBUS nối VIN+, VIN− hay để hở. [Adafruit](https://learn.adafruit.com/adafruit-ina228-i2c-power-monitor/pinouts) để jumper VBUS–VIN+ hở mặc định. Module R005 của nhóm chưa xác định.
- Khi lấy áp tại VIN+ của module, sụt áp dây từ J51.1 tới module đi vào sai số so với điểm đo trên bo. Nếu cần đo đúng tại F1.2, dùng đầu sense riêng có khóa, không nối song song với VIN± trên module. Tính mạng hạn dòng tại gốc nhánh theo điện áp, công suất sự cố kéo dài, xung và sai số đo.
- Nếu chập xuống PV− và nguồn giữ 38,85 V, 1 kΩ chịu **38,85 mA và 1,51 W**, 100 Ω chịu **388,5 mA và 15,09 W**. Một [CRCW1206 thông dụng](https://www.vishay.com/docs/20035/dcrcwe3.pdf) chỉ định mức 0,25 W ở 70 °C. Điện trở nối tiếp cũng không bảo đảm GPIO an toàn khi chập chéo. [INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=5) có ZVBUS 0,8–1,2 MΩ khi hoạt động, nên 1 kΩ gây sai số chia áp khoảng 0,083–0,125% nếu không có nhánh khác.

### Chốt cách ly và bảo vệ theo đường xảy ra sự cố

| Mục | Đối chiếu | Phương án |
|---|---|---|
| **#3 D50** | **Giữ HOLD.** [Vishay 1.5KE43A](https://www.vishay.com/docs/88301/15ke.pdf#page=2) có VRWM 36,8 V, VBR 40,9–45,2 V ở 1 mA và VC tối đa 59,3 V ở 25,3 A. Kịch bản 38,85 V vượt VRWM nhưng chưa chứng minh đánh thủng. VC ở dòng thử cũng chưa phải đỉnh xung thực. | [Suoer ST-S1230](https://chinasuoer.com/upload/soft/2023%20catalogue/2023-New-Inverter-Charger-catalogue.pdf#page=13) ghi đầu vào dưới 50 V. Bản 47A có VRWM 40,2 V nhưng VC tới 64,8 V ở 23,1 A. Không thay trực tiếp. Xác nhận đúng sạc, Voc lạnh, dòng và năng lượng xung. Chọn điểm kẹp theo nút cần bảo vệ, giảm diện tích vòng đi–về và đo lại ngay tại J50 lẫn đầu sạc. |
| **#4 F1** | **Giữ HOLD.** Không thể dựa vào cầu chì 15 A để cắt dòng PV khoảng 11 A. Dòng giữa các cột có thể không qua F1. Nếu có nguồn cấp ngược từ J50 và D50 chập, vòng qua shunt và D50 cũng bỏ qua F1. | Lập bảng dòng sự cố từ từng phía, rà bảo vệ gần nguồn bình và dòng ngược cho phép của tấm với từng cấu hình. Chọn theo [điện áp DC, khả năng cắt tính bằng A và đường thời gian–dòng](https://www.littelfuse.com/assetdocs/littelfuse-fuseology?assetguid=c81c1a21-b903-44b6-b46d-180c48f7c3c5). Đặc tuyến MINI 997 không thay cho loại 6×30 chưa chọn. Đo đế thật trước khi giữ pitch 26 mm, lỗ 1,70 mm. |
| **#5 NT1** | **Rủi ro phụ thuộc hệ thống.** [Đo trên Suoer](../../../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) xác nhận PV+ thông BAT+, GND USB sạc thông BAT−, PV− không thông BAT− khi đo tĩnh. Chưa xác nhận dạng PWM. NT1 nối PV− với GND_LOGIC. Phải có thêm đường về BAT− mới khép vòng ngoài ý muốn. | Với bàn thí nghiệm thường cắm máy tính và máy đo, ưu tiên [nguồn đo cách ly và ISO1640](../../4x4-nguon-do.md), bỏ NT1, giữ INA228 tham chiếu PV−. Đọc cờ qua I²C hoặc cách ly riêng ALERT. Chỉ giữ kết nối trực tiếp nếu đã loại trừ đường về BAT− khi chạy, nạp và đo. Không cấp ESP từ USB Suoer với NT1 hiện tại. Dùng [đầu đo vi sai phù hợp, giữ tiếp địa bảo vệ](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection). |

**Sửa số liệu #3.** Theo [đường tâm track](../layout.py#L420), J51.1 → D50.1 dài 6,50 + 23 + 7,07 + 1,50 = 38,07 mm. D50.2 → J50.1 dài 7,50 + 23,24 + 7,50 = 38,24 mm. Tổng hai đoạn **76,31 mm**. Vòng thực còn phụ thuộc shunt ngoài, dây, điểm kích xung và đường hồi. Chưa có cơ sở chốt 50–65 nH hoặc cộng cố định 5 V. D50 ở phía trước shunt, J50.2 ở phía sau.

## Điều khiển, nhiễu và nhiệt MOSFET

| Mục | Kết quả kiểm lại | Quyết định đề xuất |
|---|---|---|
| **#6 Pull-up** | [BOM](../bom.csv) thiếu cả ba vị trí. Chưa biết trở có sẵn trên module. [TI INA228, trang 3 và 7](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=7) ghi ALERT open-drain và sườn lên **SCL** tối đa 300 ns ở 1–400 kHz. | Dự phòng pad kéo lên 3,3 V đúng miền nguồn. Đo điện trở tương đương gồm cả module. Với 80 pF, [tính theo 0,8473 × R × C](https://www.ti.com/lit/an/slva689/slva689.pdf), 4,7 kΩ cho 319 ns, 2,2 kΩ cho 149 ns. Thử 2,2–3,3 kΩ nếu phù hợp dòng kéo thấp, đo sườn thực và VOL. ALERT chỉ cần kéo lên khi dùng. |
| **#7 Đường mass** | **Sai ở kết luận chỉ có một via.** Track 0,55 × 83,25 mm đã nhập GND_CTRL_F ở X = 60,35 từ khoảng Y = 110,5. Bỏ via (60,35, 115,50) trên bản sao, đổ đồng lại và chạy DRC vẫn có **0 pad hở**. Hai hàng nhập dọc đường, không cùng đi hết 83,25 mm. | Với 0,274 mΩ/ô, giả sử cả 67,2 mA qua toàn đoạn cũng chỉ sụt khoảng 2,8 mV DC. J3.2 và NT1 cùng ở đầu trên. Không cộng thẳng mức này vào sai số VBUS. Đo chênh mass J3.2–ESP khi chuyển nhiều khóa. Giữ via hiện tại, chỉ tách đường hồi nếu cần. |
| **#8 N33** | **Đúng hình học.** B.Cu phủ Y = 110,80–114,80, trùng hình chiếu U33.1/2 và R331, chạm một phần hình chiếu pad R332/D331. Vùng cấm VOM kết thúc ở 110,45, còn 0,35 mm tới mép track. [Kiểm hình học](../audit.txt) đạt. | Chưa chứng minh kích nhầm. Nếu đổi bố trí, tránh phần chồng khi vẫn giữ được bề rộng, khe và vòng dòng ngắn. Đo IF, VGS và so kênh S33 với kênh lân cận dưới PWM. Không đi vòng dài chỉ để tránh hình chiếu. |
| **#9 I²C** | Đúng ba giao cắt khác lớp. 118,34/110,80 mm là tổng chiều dài đồng SDA/SCL, mỗi net gồm nhánh TP dài 6 mm. Từ J1 tới J3 còn khoảng 112,34/104,80 mm. 21/96 là số điểm có đồng GND bên dưới ở **một đường X = 62**, chưa mô tả toàn bus. Có GND song song tại X = 60,35. | Bắt đầu thử 100 kHz, cáp ngắn kèm mass, kiểm sườn, lỗi NACK, timeout và sai số khi PWM, Wi-Fi, đổi mã. Đặt tụ sát nguồn module. Chỉ dời J3 nếu giảm được cả đường trên bo lẫn dây ngoài. |
| **#10 Dòng VOM và LDO** | Sụt VOH là có thể. 9 × 11,2 = 100,8 mA theo giả định sơ đồ. [VOM1271](https://www.vishay.com/docs/83469/vom1271.pdf#page=2) cho ISC tối thiểu 6 µA, điển hình 15 µA tại IF = 10 mA. Dòng nạp thay đổi theo VGS. Các mức 5–18 ms, trở GPIO 25–35 Ω và quá tải LDO chưa được xác nhận. | Giữ 180 Ω cho mẫu thử. Đo VOH, IF, nguồn 3V3, VGS, VDS và dòng khi đóng/mở một kênh, rồi cả chín có Wi-Fi. Đối chiếu vùng làm việc an toàn của từng MOSFET và thời gian ổn định trước khi đọc INA. Chưa giảm còn 150 Ω hay chốt chờ 50 ms. Nếu thiếu biên, [thử tầng đệm](../../4x4-kich-gate.md). |
| **#11 MOSFET · Cảnh báo** | 112,7 °C ở 5,5 A và 163 °C ở 6,875 A khớp [mô hình tại Ta = 55 °C](../../4x4-phan-tich-phase-1.md). Biên 12 °C chỉ ứng với ca dự phòng liên tục, chưa tính nung lẫn nhau. | Đo nhiệt của cả cặp khi chuyển và giữ mã. |

**Điểm ảnh hưởng mô phỏng.** [run_candidate_4x4.m](../../../../pvreconfig-sim/grid/run_candidate_4x4.m#L28) dùng 18/24 mΩ cho **cả cặp**. [STP55NF06L, bảng 3](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf#page=4) cho tối đa 20 mΩ **mỗi con** tại VGS = 5 V, 25 °C theo điều kiện bảng. Khi đánh giá biên P10, chạy lại cùng mô hình diode với 40 mΩ/cặp và trường hợp nóng có xét phân bố lại dòng. [Lượt quét riêng ở 40 mΩ](../../../../pvreconfig-sim/results/stress_4x4.csv) vẫn có bypass 5,412 A, mã 428, NOCT, inv-22, 12,5 V. Do đó rủi ro dòng gom vẫn còn, dù cực trị có thể chuyển sang mã khác.

## Cơ khí, nhãn và kiểm tra tự động

| Mục | Kết luận và cách xử lý |
|---|---|
| **#12 ESP32** | Đúng bước 22,86 mm. Khoảng 1,56 mm tính tới courtyard J2. Với [DevKitC-1 chuẩn](../../esp32-s3-n16r8.md), mép module dự kiến còn 150 − 146,86 − 1,27 = **1,87 mm**. Chưa thấy tràn mép. Biến thể rộng cần đo. Thêm thẳng hàng 25,40 mm sẽ đưa tâm J2 tới Y = 149,40, nên phải bố trí lại nếu dùng. Dùng tài liệu cũ này cho kích thước, giữ quy tắc nguồn ở #5. |
| **#13 Nhãn J51** | Đúng. [Nhãn ở (38, 22)](../layout.py#L448) nằm dưới F1, lệch tâm J51 hơn 34 mm theo X. Dời sát cọc. In rõ hai chân J51 đều thuộc nhánh dương, qua shunt. |
| **#14 NT1 cố định** | Đúng. [Footprint](../../../../kicad/libs/PV_Reconfig_4x4.pretty/NetTie-2_SMD_Pad2.0mm.kicad_mod) chỉ có F.Cu. Có thể làm cầu tháo được để đo khi mất nguồn. Tháo cầu trong mạch I²C trực tiếp sẽ mất tham chiếu PV− và vẫn còn các đường tín hiệu. Muốn cách ly phải xử lý cả nguồn và tín hiệu theo #5. |
| **#15 Cực diode** | Đúng. Có vạch định hướng nhưng thiếu K/A. Thêm K tại chân 1 và A tại chân 2 ở cả hai dãy, kiểm sau khi xoay footprint. |
| **#16 TP1–TP3** | Đúng pad phẳng Ø1,5 mm. Nếu thường kẹp đo, dùng điểm móc có khoảng trống hoặc đồ gá giữ đầu đo. Không dùng kẹp mass nối đất làm mốc PV−. |
| **#17 KF301** | Đúng pitch 5,08 mm và lỗ 1,52 mm. Chưa chứng minh sai footprint. [Danh sách nguồn mua](../mua-hang-vn.md) có cả 5,00 và 5,08 mm. Chốt theo bản vẽ, dung sai và mẫu cọc, không tự thu lỗ về 1,30 mm. |
| **#18 ERC** | Đúng về giới hạn kiểm tra. Chân linh kiện chức năng khai báo passive, PWR_FLAG có power_out. Có 26 no-connect. Giữ đầu nối thụ động nếu chỉ mô tả đầu nối. Muốn kiểm hướng, mô hình hóa đúng module, rà PWR_FLAG khi thêm power_out và duy trì verify.py. |
| **#19 DRC** | Xác nhận đủ sáu cảnh báo. Năm đoạn VBUS sẽ mất nếu bỏ đường J3.6. Một đoạn PV_NEG 0,60 × 1,45 mm tới NT1 vẫn bị cảnh báo nếu giữ nguyên đồng, dù đã xác minh đường mass. Không nới luật 6 mm toàn bus. |
| **#20 Bus 6 mm** | Phép tính 0,553 W và 50,2 mV cho **một đoạn** 100 mm mang đủ 11 A với 0,274 mΩ/ô là hợp lý. Các cột nhập dòng tại nhiều điểm. Chưa có căn cứ cho tổng 0,5–1 W hoặc kết luận nhiệt đạt. Cộng I²R theo từng đoạn cùng trạng thái, ưu tiên đoạn chung và cổ hẹp trước khi đổ thêm đồng. |

Trên bản 16/12, khoảng từ tâm H1/H2 đến đồng dương là 3,20 mm, nên long đền kim loại Ø7 mm sẽ chồng hình chiếu đồng. Dùng phần gá cách điện hoặc mở vùng trống theo đồ gá. J3 cách thân J51 khoảng 7,5 mm và thân Q121 khoảng 9,7 mm theo Y. Q121 đã được dời ngày 17/12. Nếu cắm module trực tiếp, kiểm lại khoảng trống, chiều cao và hướng nhô theo [bản in 1:1 hiện tại](../pdf/layout-P10.pdf), xác nhận vạch 50 mm.

## Điều kiện chuyển sang mẫu tiếp theo

1. **Trước khi cố định layout** — Chọn đúng module đo, shunt, điểm lấy áp và phương án cách ly. Xác nhận công suất R005, riêng 13,75 A đã cho 0,945 W. Chốt cơ khí ESP32, cọc, F1 và vị trí bảo vệ. Giữ F1/D50 ở HOLD tới khi có dữ liệu phù hợp.
2. **Trước khi xuất Gerber** — Cập nhật đồng bộ sơ đồ, thư viện, luật J3/NT1, layout, BOM và bộ kiểm. Chạy lại ERC, DRC, ánh xạ GPIO và kiểm vùng cấm. Rà khả năng [gia công 2 oz của xưởng](https://jlcpcb.com/capabilities/pcb-capabilities) theo cấu hình đặt thực tế.
3. **Trước khi ghép dàn** — Dùng nguồn giới hạn dòng thử riêng một khóa, rồi tải đồng thời. Kiểm reset, mất USB, nhiệt, xung ở sạc và từng khóa, đo lường dưới PWM và đường hồi của mọi cáp. [Espressif](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=18) mô tả xung thấp điển hình lúc cấp nguồn. Điều này chưa xác nhận khóa luôn mở khi reset. [Hệ số INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=31) 0x1000 đúng khi ADCRANGE = 0, shunt 5 mΩ, CURRENT_LSB = 62,5 µA. Kiểm lại nếu thay module. Xác nhận riêng giới hạn sạc của bình 20 Ah theo [kế hoạch phần cứng](../../4x4-phan-tich-phase-1.md#điều-kiện-ghép-suoer-và-bình).
