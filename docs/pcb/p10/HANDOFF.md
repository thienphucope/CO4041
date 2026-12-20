# Bàn giao PCB PA1 và PA2 ngày 20/12/2026

[Mục 5.2.1](../../../report/final/report.pdf#page=30) trình bày dòng và áp của từng bo. [Bảng 5.2](../../../report/final/report.pdf#page=31) ghi dòng có dự phòng và thông số R005. [Bảng 5.11 và 5.12](../../../report/final/report.pdf#page=47) đối chiếu chi phí và tách sụt áp đường đồng khỏi shunt ngoài bo.

**Chưa duyệt đặt bo hoặc ghép dàn.** [PA1](../pa1/README.md) là bo 3 × 3. [PA2](../../../kicad/PV_Reconfig_4x4.kicad_pro) là P10 dùng dàn 4 × 4, bo 150 × 150 mm hai lớp đồng 2 oz. R8 và R9 chỉ để đối chiếu. [Báo cáo 65 trang](../../../report/final/report.pdf#page=29) trình bày cả hai bo.

## PA1 3 × 3 · Bàn giao ngày 20/12/2026

Tiếp tục với [KiCad PA1](../../../kicad-pa1/PV_Reconfig_3x3.kicad_pro) cho chín tấm 9 V. Giữ bo vuông 120 × 120 mm, 78 vị trí, 5 cặp cọc–diode bên trái và 4 bên phải, bước 16 mm. J31–D31 nằm cạnh đầu USB của ESP32. Khung 120 × 100 mm chỉ là bản thử. Khối đo bình trong kế hoạch IoT chưa có trên bo. Giữ P10 làm PA2.

Đã đồng bộ [18 đoạn cọc–diode](../../../output/pdf/pa1/copper-PA1.pdf) trên F.Cu về 4 mm, giữ bus gom dòng 6 mm. [Kiểm hình học](../pa1/audit.txt) đạt, GPIO đạt 16/16 mã. ERC và DRC có 0 lỗi, 0 chân hở và 0 sai khác sơ đồ. [12 cảnh báo độ rộng](../pa1/check.rpt) gồm 6 đoạn 4 mm trên PV_POS_RAW và PV_NEG cùng 6 cảnh báo cũ tại NT1 và VBUS. Giữ luật 6 mm.

**Phiên sau** xem [bảng cảnh báo và lệnh kiểm lại](../pa1/README.md). Ưu tiên kiểm dòng và nhiệt tại các nhánh 4 mm với thông số tấm thực, rà đường hồi USB tại NT1 và nhánh đo J3.6. Thử đầu cáp thật gần D31 trên [bản in 1:1](../../../output/pdf/pa1/layout-PA1.pdf). Khe tới mép DevKit tham chiếu là 3,06 mm. Giữ F1 và D50 ở trạng thái HOLD. Chưa duyệt đặt bo hoặc ghép dàn.

## Bàn giao phiên sau ngày 19/12/2026

Hai việc dưới đây còn mở cho GĐ2. Giữ nguyên thiết kế P10 và kết quả 4 × 4 của GĐ1 làm mốc đối chiếu. Nhóm chưa chọn phương án phần cứng cho GĐ2.

### 1. Chọn giữa dàn 3 × 3 dùng tấm mới và dàn 4 × 4 dùng tấm hiện tại

#### Phân tích điều kiện để tái cấu hình có lợi

[Bản phân tích cho báo cáo](../../info/dieu-kien-gain-3x3-4x4.md) tổng hợp công thức, số liệu hiện có và giới hạn so sánh. [MATLAB đã so 72 trường hợp tĩnh](../../../pvreconfig-sim/results/compare_pwm_arrays.csv). Đã [kiểm tra Simulink cho cả hai phương án](../../../report/final/report.pdf#page=23). Còn so Wh ròng trên cùng lịch che và tính tổng chi phí.

- [ ] **Đối chiếu MATLAB và Simulink cho cả hai kích thước dàn.** Dùng 3 × 3 với [TEKI 6 V 15 W đã đo](../../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) làm đối chứng. So với 4 × 4 giữ nguyên tấm để tách ảnh hưởng của số tấm nối tiếp, rồi so với 3 × 3 thay tấm để tách ảnh hưởng của đường I–V. Giải thích khi nào đổi mã không tăng công suất, khi nào tăng quá ít để bù chi phí quét và khi nào có lợi ròng.

**Mốc đã có với TEKI cũ.** Ở cùng điện áp dàn, tính mức tăng theo từng kiểu che bằng 100 × (P tốt nhất / P TCT − 1). Các số dưới đây là trung bình của các tỉ lệ đó, trước khi trừ chi phí quét.

| Dàn và nguồn | Kết quả ở 13 V theo NOCT | Phạm vi |
|---|---:|---|
| [3 × 3, MATLAB, bộ measured6](../../../pvreconfig-sim/results/screen_3x3_9v.csv) | +0,37% | 512 kiểu sáng/che, 16 mã. Chỉ 12 kiểu vượt 5%. Ở 14 và 14,3 V, cả 512 kiểu đều không tăng trong sai số tính toán. |
| [4 × 4, MATLAB](../../../pvreconfig-sim/results/exhaustive_4x4_summary_full_noct_do.csv) | +8,38% | 65.506 kiểu che, 512 mã. |
| [4 × 4, Simulink](../../info/ket-qua-mo-phong-4x4.md) | +3,52% | Chín kịch bản chuẩn, tấm che ở 300 W/m². |

Với tấm cũ, **ưu tiên 4 × 4 nếu mục tiêu là thấy rõ lợi ích khi dàn nóng và sạc bình 12 V**. Ở 25 °C, mô hình 3 × 3 vẫn tăng trung bình 3,55% tại 13 V. Không kết luận tấm 6 V luôn cho mức tăng bằng 0. Ba hàng trên dùng các tập che khác nhau, cần đối chiếu trên cùng hình bóng trước khi chọn dàn.

**Vì sao số tấm nối tiếp quan trọng?** Xét một chuỗi SP có một tấm được diode bypass nối tắt, các tấm còn lại sáng như nhau. Với sụt áp diode tạm lấy 0,52 V, điện áp mỗi tấm sáng xấp xỉ (V dàn + 0,52 V) / (số tấm nối tiếp − 1). Bỏ qua sụt áp dây, khóa và bộ sạc.

| Điện áp dàn | 3 × 3 còn hai tấm sáng | 4 × 4 còn ba tấm sáng |
|---|---:|---:|
| 12,5 V | 6,51 V/tấm | 4,34 V/tấm |
| 13,0 V | 6,76 V/tấm | 4,51 V/tấm |
| 14,3 V | 7,41 V/tấm | 4,94 V/tấm |

Với bộ số đo TEKI, mô hình cho Vmp nóng khoảng 5,06 V ở 61,25 °C. Trong chuỗi 3 × 3, dòng chỉ còn 0,71 A ở 6,76 V và 0,34 A ở 7,41 V. Trong chuỗi 4 × 4, ba tấm sáng chia nhau điện áp nên điểm làm việc vẫn dưới Vmp nóng, nơi tấm giữ được dòng lớn hơn. Đây là một ca minh họa. Khi đóng khóa ngang, phải giải lại dòng và áp trong toàn dàn.

**Điều kiện sàng lọc cho 3 × 3.** Ưu tiên tấm có Vmp khoảng 9 V ở 25 °C, còn ít nhất khoảng 7,41 V khi nóng nếu muốn giữ gần Imp tới 14,3 V trong ca trên. Kiểm tra trực tiếp dòng ở 6,76 V và 7,41 V cùng phần dự phòng cho sụt áp thực. [Các mô hình 9 V](../khao-sat-tam-pv-3x3.md#cách-sàng-lọc) còn Vmp nóng 7,62–7,70 V. Vmp riêng lẻ không đảm bảo có lợi. Với từng kiểu che, phải có ít nhất một mã cho dòng tổng lớn hơn TCT tại cùng điện áp. Muốn có lợi ròng, Wh thu thêm phải bù được thời gian quét và tổn hao phần cứng.

- [ ] **Kiểm chứng trên cùng điều kiện.** Trong MATLAB, khảo sát độ nhạy theo Vmp, Voc, hình dạng đường I–V và nhiệt độ. Trong Simulink, kiểm lại các ca sáng đều, che một tấm, hàng, cột và bóng cắt nhiều nhánh, gồm cả ca TCT đã tối ưu. Dùng cùng hình bóng theo tọa độ tương đối, ghi rõ phần diện tích bị che, mức bức xạ, 25 °C và NOCT, điện áp 12,5 / 13 / 14,3 V. Báo riêng kết quả theo từng ca và kết quả quét toàn bộ. Ghi rõ vùng điều kiện đã thử và các giả định còn cần đo.

#### Hai hướng phần cứng cho GĐ2

- [x] **Khảo sát 3 × 3 ngày 19/12.** [Các mẫu PV, link và giá chín tấm](../khao-sat-tam-pv-3x3.md#nơi-bán-và-giá-tham-khảo) · [Phân tích 16 mã](../khao-sat-tam-pv-3x3.md#so-sánh-với-mã-cố-định-tốt-nhất) · [Tập mã tối thiểu](../khao-sat-tam-pv-3x3.md#tập-mã-cho-lượt-quét-ngắn). Với giả định 9 V 20 W, Voc 10,8 V, không có mã cố định nào gần tối ưu trên mọi kiểu che ở 13 V theo NOCT. Chọn mã theo bóng tăng 7,82% theo tỉ số công suất trung bình so với mã cố định tốt nhất. Trung bình các tỉ lệ tăng so với TCT là 8,27%.
- [ ] **Hướng A · Giữ 3 × 3, đổi sang chín tấm có Vmp khoảng 9 V, bốn khóa ngang, 16 mã.** Ưu tiên TEKI 20 W nếu cần công suất sáng đều gần dàn cũ và Hames HM15Wp-18M nếu cần minh họa tác dụng đổi mã. [Xác minh thông số](../khao-sat-tam-pv-3x3.md#nội-dung-hỏi-shop), đo I–V nóng, kiểm Voc lạnh và giới hạn đúng mẫu Suoer. Chạy lại với số đo trước khi dùng tập tám mã. Tính chi phí chín tấm cùng lô và mạch bốn khóa.
- [ ] **Hướng B · Giữ loại TEKI 6 V 15 W đã đo, dùng 16 tấm thành dàn 4 × 4, chín khóa ngang, 512 mã.** Dùng [kết quả mô phỏng](../../info/ket-qua-mo-phong-4x4.md) làm mốc. Rà lại [BOM P10](bom.csv) theo điện áp, dòng, nhiệt, giá và khả năng mua. Chú ý MOSFET, mạch kích, diode bypass, INA228 R005, F1 và D50. Đối chiếu giới hạn đầu vào đúng mẫu Suoer.

**Đầu ra cần có** là bảng đối chiếu ba trường hợp gồm 3 × 3 dùng tấm cũ làm đối chứng, hướng A và hướng B. Ghi P TCT, P tốt nhất, chênh lệch W và % ở cùng điện áp, Wh ròng sau quét theo cùng lịch che, tổng chi phí, linh kiện cần đổi và phần phải kiểm chứng. Phân biệt lợi ích đổi mã trên từng dàn với chênh lệch công suất do dùng 9 hay 16 tấm. Nêu điều kiện chọn từng hướng và đề xuất để nhóm quyết định.

### 2. Chốt hướng lấy dữ liệu Suoer và ắc quy đưa lên IoT

**Cập nhật 20/12.** Đã đưa đề xuất dùng chung PA1 và PA2 vào [mục 7.3, trang 55–57](../../../report/final/report.pdf#page=55). Dùng INA228 phía PV và thêm khối đo bình cách ly nguồn cùng I²C. Thử gửi dữ liệu giả lập, sau đó thử đo PV trước khi bổ sung phía bình. W1 chưa rõ chức năng. Chờ kiểm chứng và quyết định phần cứng, giữ nguyên hai PCB.

- [x] Đã đối chiếu khả năng đọc W1 với [phương án đo ngoài](../../progress/undone/13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất). Đã ghi [tín hiệu, nhịp ghi và cách kiểm chứng](../../progress/undone/13-du-lieu-suoer-va-acquy.md#tín-hiệu-và-nhịp-ghi).
- [ ] Thử [bản tin MQTT](../../progress/undone/13-du-lieu-suoer-va-acquy.md#bản-tin-thử) cho cả hai bo. Khi có mẫu, kiểm nguồn, I²C cách ly, địa chỉ, shunt hai chiều và đường hồi USB. So Wh nạp và Wh ròng theo [kế hoạch thực nghiệm](../../progress/undone/07-thuc-nghiem.md).

## Việc ngày 18/12/2026

**Giữ P10 ngày 17/12 làm nền cho GĐ2.** GĐ1 dừng ở thiết kế và mô phỏng. Phiên 17/12 đã kiểm lại bản sao bằng KiCad 10.0.6. BOM, tọa độ, kết quả kiểm hình học và sáu cảnh báo khớp bản lưu. Chưa sửa thêm sơ đồ, PCB hay BOM sau lần giãn MOSFET.

### 1. Cân nhắc mua linh kiện

- [ ] So [khảo sát tại Việt Nam](mua-hang-vn.md) với [BOM](bom.csv) và [dự toán cũ](du-toan-P10.xlsx). So sánh hai phương án theo đúng mã, số lượng tối thiểu, hàng dự phòng, phí giao và thuế. Tách chi phí mua mẫu với chi phí đủ một bo. Ghi riêng giá tạm tính và hàng chưa xác minh. Kỳ sau mới mua và đặt bo.
- [ ] Giữ INA228 **R005 (5 mΩ)** làm mốc. Kiểm nguồn module, công suất shunt, pinout J3, liên kết VBUS–VIN± và kích thước. Bản Adafruit 15 mΩ không đáp ứng dải kiểm 13,75 A. Kiểm thêm khoảng cách hai hàng ESP32-S3 22,86 mm, cọc KF và đế F1.
- [ ] Phương án A đề xuất MBR1060 thay STPS10L60D, cần đối chiếu chân và tính lại nhiệt trước khi đổi. Phương án B đang tính 180 Ω 5% trong khi BOM yêu cầu 1%. Có thể kiểm giá [Yageo RC1206FR-07180RL](https://www.digikey.com/en/products/detail/yageo/RC1206FR-07180RL/731544) cùng đơn DigiKey. F1 và D50 đã có trên PCB, vẫn giữ HOLD khi lập danh sách mua.

### 2. Rà lại báo cáo cuối kỳ

**Cập nhật 20/12.** Xem [bàn giao báo cáo](../../../report/final/HANDOFF.md) và [task 10](../../progress/undone/10-bao-cao-ket-qua.md).

- [x] [Kết quả quét 4 × 4](../../../pvreconfig-sim/HANDOFF.md) đã có ở mục 4.5.2, trang 26. PDF hiện có 65 trang.
- [x] Chương 5 ghi P10 có 578 đoạn, 121 via, khe Q–Q 4,75 mm và Q–D 11,50 mm. Phụ lục C–D đối chiếu PA1 và PA2, bảng D.2 so [PA1](../pa1/du-toan-PA1.xlsx) 1.310.620 đ với [PA2](du-toan-P10.xlsx) 2.008.640 đ gồm hai module. Xem [mức dòng tĩnh và ca thử PA1](../pa1/mua-hang-vn.md#dòng-và-nhiệt).
- [ ] Khi thay hình P10, đối chiếu với tọa độ bản 17/12. Hai ảnh chú thích cũ thuộc mốc 16/12.

### Những việc để GĐ2

Từ review độc lập, chỉ giữ [hai ca thử nhiệt](README.md#giãn-cách-mosfet-ngày-1712) cho GĐ2. Thử riêng mã 233 và 194, so sánh lúc quét với lúc giữ mã. INA228 ở J51 chỉ đo dòng tổng, không cho biết dòng qua từng diode bypass. Các điều kiện kiểm mẫu và duyệt gia công của dự án vẫn nằm ở bảng bên dưới.

## Bản giãn cách ngày 17/12

[PCB hiện tại](../../../kicad/PV_Reconfig_4x4.kicad_pcb) có SHA-256 `D791F95679F2884589C7E6A9E18B93E621E94C800436D0D15B9F714173DE72AE`. Giữ hai dãy diode thẳng như cũ. Chỉ dời 18 MOSFET, chỉnh các đường liên quan và nhãn vị trí. Không thêm linh kiện. [Khe thân nhỏ nhất](audit.txt) D–D 3,60 mm, Q–Q 4,75 mm, Q–D 11,50 mm. Đã kiểm 578 đoạn và 121 via, 512/512 mặt nạ GPIO, ERC sạch, DRC còn đúng 6 cảnh báo cũ.

> [!WARNING]
> **Nhiệt diode và MOSFET** chưa được đo trên bo thật. Giữ nguyên hai dãy diode và BOM. Khi thử mẫu, [so sánh nhiệt lúc quét và khi giữ mã](README.md#giãn-cách-mosfet-ngày-1712).

Dùng [bản in mới](pdf/layout-P10.pdf), [tọa độ](assembly-map.csv), [ảnh 3D](P10-3D-top.png) và [đồng hai lớp](pdf/copper-P10.pdf). Bản báo cáo hiện tại ghi 578 đoạn. Số liệu 530 đoạn thuộc mốc 16/12.

## Mốc 16/12 dùng cho báo cáo

> Phần dưới ghi lịch sử bản 16/12. Các liên kết tới tệp kiểm tra trong thư mục P10 trỏ tới bản mới nhất.

[R7, R8, R9 và phương án 292 × 252 mm](../../archives/README.md) đã chuyển vào `docs/archives/`. Giữ `kicad/` làm nguồn thiết kế P10 và `pvreconfig-sim/` làm nguồn mô phỏng.

Đọc [bàn giao báo cáo](../../../report/final/HANDOFF.md) cùng mục này. Mốc P10 dùng để viết bài nằm trong commit `b04ba66`. Kiểm tra `git status --short --branch` trước khi đổi máy hoặc nhánh.

**Tránh ghi đè từ cửa sổ KiCad cũ.** Tệp khóa của PCB và sơ đồ có từ trước lần sửa trên đĩa. Nếu cửa sổ đó còn mở, lưu riêng thay đổi chưa lưu nếu có, rồi mở lại project từ đĩa. Bản đã kiểm có chín vùng `VOM_U11`…`VOM_U33`. SHA-256 của [PCB](../../../kicad/PV_Reconfig_4x4.kicad_pcb) tại mốc này là `E99D0587784E5DF52F2067CDB5827AEB1EA8E5AB3ED0813A79FFA1CCBDE0B36C`. Nếu thiết kế đã thay đổi, chạy lại [bộ kiểm](README.md#kiểm-lại-từ-thư-mục-gốc) rồi xuất lại hình liên quan trước khi chép số.

| Nội dung đưa vào bài | Kết quả và nguồn |
|---|---|
| Quy mô và linh kiện | 4 × 4, 16 tấm, 9 khóa, 512 trạng thái. [BOM](bom.csv) và [tọa độ](assembly-map.csv) có 142 vị trí. 130 vị trí có model, gồm 18 STP55NF06L, 9 VOM1271T, 16 STPS10L60D và 9 LED. 12 vị trí còn lại là 4 lỗ M3, 7 điểm đo và NT1. |
| Hình học | [Kiểm sau đổ đồng](audit.txt) ghi 349 pad điện, 530 đoạn, 121 via. Bus 6 mm, nhánh vào drain từ 2,5 mm, 12 nút trung gian mỗi nút 6 via 1,0/0,5 mm. Chín cầu source B.Cu rộng 3,2 mm, kiểm 1.368 điểm trong các vùng source. Gate chỉ đi F.Cu, không via. Khe F.Fab nhỏ nhất Q–Q và D–D đều 3,60 mm, Q–D là 12,20 mm. |
| Điều khiển | [Netlist P10](verify.py) và [bảng khóa](../phase3/switches.csv) dùng S11 đến S33 theo hàng, bit 8 đến 0, GPIO 4, 5, 6, 7, 10, 11, 12, 13, 14. SP = 0, BL = 341, HC = 170, TCT = 511. GPIO qua 180 Ω tới VOM, LED riêng qua 1 kΩ. Mỗi gate có 10 Ω và 1 nF. |
| Đo và nguồn | USB riêng cho ESP32-S3, I²C trực tiếp. GPIO8 = SDA, GPIO9 = SCL, GPIO15 dự kiến = ALERT tại J1.8, thay dòng NC trong bảng Phase 3 cũ. NT1 nối GND_LOGIC với PV_NEG, cách J3.2 3,90 mm. Sau F1, D50 mắc song song giữa PV_PROT_POS và PV_NEG. Hai chân J51 cùng trên đường dương qua shunt ngoài, J50 là đầu ra tới Suoer. |
| Phạm vi kiểm | KiCad 10.0.6, báo cáo lúc 22:00 ngày 16/12. [ERC](erc.rpt) có 0 lỗi và 0 cảnh báo. [DRC](check.rpt) có 0 lỗi, 0 hở, 0 sai khác sơ đồ và **6 cảnh báo**. Xem các mục bỏ qua ở cuối từng tệp. Kiểm 512/512 mặt nạ chỉ xác nhận ánh xạ GPIO với netlist. Chưa có kết quả firmware, đóng cắt hay tăng công suất trên bo thật. |

## Đã kiểm trên máy ngày 16/12

- [x] Giữ khe 4,90 mm theo sơ đồ. Thêm [chín vùng cấm đồng](README.md#vùng-cấm-đồng-tại-vom1271t) 5,00 × 4,90 mm trên cả hai lớp, chuyển chín via source, chỉnh vùng đổ và đưa N33 vòng qua U33. Giữ luật logic–PV 1,50 mm ngoài vùng cấm. NT1 vẫn nối hai mass.
- [x] Sửa chữ MOSFET, điện trở, TP1 và khung tên. Kiểm cả chín trang kênh trong [PDF mới](pdf/schematic-P10.pdf).
- [x] Đổ đồng lại, kiểm [ERC](erc.rpt), [DRC](check.rpt), [netlist](verify.py) và [hình học](audit.txt). Có 530 đoạn và 121 via. Không có đa giác đồng đổ lấn vào chín vùng cấm. Dựng thử từ script cho cùng các đoạn mạch và via.
- [x] Truy từng đoạn trong sáu cảnh báo. Một đoạn PV_NEG 0,60 × 1,45 mm đi từ via tới NT1.1. Năm đoạn PV_PROT_POS rộng 0,30 mm dài tổng cộng 23,76 mm đi từ F1.2 tới J3.6. Không tắt cảnh báo hay nới luật 6 mm.
- [x] Cập nhật [lớp đồng](pdf/copper-P10.pdf), 3D và [báo cáo](../../../report/final/report.pdf), gồm bảng 5.2 và D.2. BOM, tọa độ và vị trí lắp không đổi.

## Cần xác nhận trước khi duyệt

| Hạng mục | Kết quả hiện tại và bằng chứng còn thiếu |
|---|---|
| Khe VOM | Nhóm cần xác nhận cách hiểu 4,90 mm là dải cấm đồng cục bộ giữa hai hàng pad. Không có kết luận cách ly toàn hệ thống. |
| D50 | **HOLD**. [Vishay 1.5KE43A](https://www.vishay.com/docs/88301/15ke.pdf) có điện áp làm việc ngược 36,8 V, thấp hơn [kịch bản lạnh 38,85 V](../4x4-phan-tich-phase-1.md) 2,05 V. Áp kẹp tối đa 59,3 V tại 25,3 A chưa bảo đảm giới hạn 50 V của bộ sạc. Cần dữ liệu Voc lạnh, xung PWM và giới hạn đầu vào đúng mẫu. |
| F1 và đế | **HOLD**. Dòng ngắn mạch PV ước khoảng 11 A có thể không làm đứt cầu chì 15 A. Chưa có mã, đặc tuyến thời gian–dòng, [điện áp và khả năng cắt DC](https://www.littelfuse.com/assetdocs/littelfuse-fuseology?assetguid=c81c1a21-b903-44b6-b46d-180c48f7c3c5) theo dòng sự cố và đường hồi thực. Không nối tắt F1. |
| NT1 và J3.6 | Xác minh [đường hồi về BAT−](../4x4-nguon-do.md) khi chạy bằng USB riêng, nạp và đo. Loại trừ dòng tải đi qua nhánh NT1 và nhánh VBUS. Giữ sáu cảnh báo đến khi có kết quả. |
| INA228 | J3.1–6 dự kiến là 3V3, GND, SCL, SDA, ALERT, VBUS. Đối chiếu với mẫu, điện trở kéo lên và điểm lấy VBUS trước shunt. Xác nhận J51.1 đến VIN+, J51.2 đến VIN−. [Datasheet IC](https://www.ti.com/lit/ds/symlink/ina228.pdf) không xác nhận thứ tự chân module. R005 dự kiến 5 mΩ, 68,75 mV và 0,945 W ở 13,75 A. Cần xác nhận công suất và nhiệt của shunt thực. |
| Cơ khí | Đặt mẫu lên [bản in 100%](pdf/layout-P10.pdf), đo vạch 50 mm. Kiểm cọc, tab, đế F1, socket, USB, anten, lối dây và [TP4–TP7 mặt sau](pdf/back-P10.pdf). Mô hình cọc và F1 chỉ minh họa. ESP32-S3 và INA228 mới thể hiện socket. |

## Báo giá và dự toán

Cấu hình tham khảo để hỏi giá là 5 bo rời (số lượng chưa chốt), FR-4 dày 1,6 mm, 150 × 150 mm, hai lớp đồng 70 µm mỗi lớp, bốn góc R3. Yêu cầu xưởng xác nhận độ dày đồng thành phẩm, lớp phủ, kiểm điện, giá cả lô, thời gian, thuế và vận chuyển. Không dùng giá mẫu 100 × 100 mm hay giá sản xuất đại trà. Chưa gửi file hoặc đặt hàng.

Cập nhật [dự toán](du-toan-P10.xlsx) khi có tồn kho, đơn giá thực và báo giá đúng cấu hình. Tách công hàn, thuế, vận chuyển và số bo sử dụng. Chuyển số liệu sang chương 05 và phụ lục D. Kiểm lại [bộ kiểm P10](README.md#kiểm-lại-từ-thư-mục-gốc) sau mỗi lần sửa.

## Kiểm chứng phần cứng

Theo dõi [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) và [task 05](../../progress/undone/05-thiet-ke-pcb.md). Thử một khóa trước khi thử cả chín kênh. Ghi dòng GPIO, VGS, thời gian đóng cắt, đáp ứng lúc boot/reset/Wi-Fi, xung PWM và nhiệt ở MOSFET, diode, shunt và đầu nối. Dùng [hai lớp đồng P10](pdf/copper-P10.pdf) khi rà các ca tải.

## Hình và số liệu đã thay đổi

- Dùng [ảnh mặt trên](P10-3D-top.png), [góc nghiêng](P10-3D.png), [GLB](P10-3D.glb) và [bản đồ linh kiện](P10-vi-tri-linh-kien.png). Tệp `doi-chieu-D-Q.pdf` ghi nhận thời điểm trước khi bổ sung model và sửa đồng. Không dùng ảnh đó để mô tả khe U33 hiện tại.
- Mốc 525 đoạn, khe 1,60 mm, via cách pad 2 khoảng 3,70 mm và N33 đi qua tâm U33 đều thuộc bản trước. [Thay đổi bố trí](README.md#vùng-cấm-đồng-tại-vom1271t) gồm cả 3V3, SW_CTRL_33 và via GND gần U33. Đã chuyển hàng điểm kiểm source cuối từ 10 sang 9,25 mm vì 10 mm nằm trong dải cấm mới.
- Dự toán một bo khi mua mới là **1.688.640 đ** linh kiện trên bo, cộng **320.000 đ** cho hai module, tổng **2.008.640 đ**. Lắp 9 VOM1271T, mua 10 theo bậc giá. Chi phí F1 và D50 chỉ là dự trù. Chưa gồm PCB, công hàn, thuế và vận chuyển.
