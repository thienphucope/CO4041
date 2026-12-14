# Phiếu kiểm thử mẫu 4 × 4 dùng STP55NF06L và module INA228

**Chưa thử trên phần cứng.** Phiếu này dùng cùng [thiết kế Phase 6](../4x4-phase-6.md) và [sổ theo dõi P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp). Ghi số hiệu TP theo bo thực tế. Các số hiệu P6 nằm trong hồ sơ cũ ở cuối trang.

**Nhận dạng mẫu** · Ngày ___ · Mã bo và firmware ___ · Diode ___ · Kích VOM ___ · Module, shunt và điểm VBUS ___ · Nguồn USB ___ · Sơ đồ đấu và dụng cụ ___ · Nhiệt độ môi trường ___ · Giới hạn đã duyệt ___

Chỉ thử từng khối với nguồn giới hạn dòng trên đồ gá đã duyệt. Chưa ghép dàn hoặc bình thật. Giữ F1 hở nếu chưa chọn được cầu chì. Không nối tắt. Dừng khi vượt giới hạn, có đường mass ngoài dự kiến, mất điều khiển, reset hoặc xuất hiện dòng bất thường. SP vẫn có điện áp dàn.

| Mục | Phép kiểm trên mẫu đúng phiên bản | Số đo, tệp gốc, sai số và kết luận |
|---|---|---|
| P1-A | Đối chiếu tem, giới hạn sạc, thông số bình và số đo từng tấm. Phân biệt Voc đo được với Voc lạnh dự tính. | ___ |
| P1-B | Rà đường về BAT− ở từng cách nối USB, cáp nạp và máy đo. Ghi điện áp nguồn khi tải thấp và khi Wi-Fi cùng chín kênh hoạt động. | ___ |
| P1-C | Kiểm chân module, nguồn, địa chỉ, pull-up, mức SDA/SCL, mất nguồn và phục hồi. | ___ |
| P1-D | Kiểm SP khi reset. So dòng LED, VGS hai gate so với source chung, VDS, dòng khóa và thời gian ổn định theo cả hai chiều. | ___ |
| P1-E | Kiểm điểm không, dải shunt, trôi nhiệt. So công suất đọc với trung bình tích điện áp và dòng đồng bộ ở nhiều duty PWM. | ___ |
| P1-F | Đối chiếu xung ở khóa và đầu ra với giới hạn linh kiện. Ghi căn cứ chọn F1, TVS và bảo vệ bình. | ___ |
| P1-G | Ghi dòng và thời gian giữ mã, nhiệt diode, cặp ST, cọc, shunt và đồng. Tách nhiệt độ vỏ đo được khỏi Tj suy ra. | ___ |

Khi đủ điều kiện thử cả dàn, dùng [quy trình so với TCT](../../progress/undone/07-thuc-nghiem.md). Lưu cả thời gian và năng lượng quét.

---

<details>
<summary>Phiếu P6 cũ dùng USB Suoer, shunt R005 và các TP của bo 368 × 228 mm</summary>

**Chưa thử trên phần cứng.** Theo dõi kết quả tại [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp). Bản P6 đang chờ duyệt. Chỉ thử từng khối trên mẫu và đồ gá đã được duyệt với nguồn giới hạn dòng. F1, TVS, phần bảo vệ bình và tản chưa chốt. Không nối tắt F1, không dùng bình hoặc dàn thật để thử lần đầu.

Ghi cho từng lần thử ngày giờ, mã bo và firmware, linh kiện đã lắp, dụng cụ và độ bất định, sơ đồ đấu, giới hạn áp/dòng/nhiệt đã duyệt, nhiệt độ môi trường, tệp dữ liệu thô và kết luận. Dừng khi chạm giới hạn, mất cách ly, có xung vượt định mức, dòng bất thường, reset hoặc mất điều khiển. Cắt nguồn thử theo quy trình của đồ gá và kiểm tra hết điện trước khi sửa dây. SP vẫn nối dàn ra tải khi đường ra đã lắp đủ.

## 1. Khi chưa cấp điện

- [ ] Đối chiếu [PDF 1:1](layout-review.pdf), [BOM](../phase5/bom.csv) và [sơ đồ](../phase5/schematic.pdf). Kiểm cực từng cọc, K/A diode, G/D/S, chân 1 IC, hướng USB và chỉ một hàng J3. Đo kiểm tab, đệm, vít, hai chân neo và các tản lân cận sau siết. Kiểm dây, đầu USB, khoảng anten và hộp.
- [ ] Tách nguồn, cáp, tải và máy đo. Kiểm chập từng rail với mass của nó, hai mass với nhau và từng SRC với các SRC khác. Đối chiếu từng nút với [netlist](../phase3/netlist.csv), xét cả diode thân. Xác nhận F1 trống làm hở đường từ sau shunt tới TP9. Đo R005 bốn dây khi đồ gá cho phép.
- [ ] Dùng đầu đo vi sai hoặc kênh cách ly phù hợp. Không tạo cầu giữa GND_USB, PV_MINUS và các source nổi qua USB máy tính hoặc mass oscilloscope. Không tháo dây tiếp địa thiết bị.

## 2. Nguồn và I²C

| Điểm đo | Tham chiếu | Kiểm |
|---|---|---|
| TP1 / TP2 | TP3 GND_USB | 5V_USB / 3V3_USB lúc boot, reset, Wi-Fi và tải chín kênh |
| TP4 / TP5 | TP6 PV_MINUS | V_RAW / 3V3_PV lúc khởi động, thay đổi tải và phục hồi |
| TP7 / TP8 | Đo vi sai TP7 trừ TP8 | SENSE_P / SENSE_N, dương khi dàn phát |
| TP9 | TP6 | PV_OUT_PLUS sau F1. Với F1 trống, điểm này không đại diện điện áp dàn |

- [ ] Theo [bài thử nguồn](../4x4-nguon-do.md#kiểm-chứng-trên-bàn), thử **riêng bộ DC-DC** tại 4,5 / 5 / 5,5 V, giữ tải 180 Ω, thử 3V3_PV ở 0 / 5 / 10 / 20 mA. Ghi đỉnh, gợn, thời gian ổn định, dòng và nhiệt. Trên DevKit dùng đúng nguồn USB danh định. Kiểm VINP ≥ 4,5 V và cả hai rail 3,3 V trong 3,0–3,6 V kể cả gợn khi đã ổn định. Đo lại LDO, cáp và dòng đỉnh khi Wi-Fi phát và chín kênh hoạt động.
- [ ] GPIO8 SDA, GPIO9 SCL, 100 kHz. Kiểm bus rảnh, ACK địa chỉ 7 bit 0x40, ID và CNVRF. Ghi mức thấp, thời gian lên hai phía ISO1640 và ảnh hưởng khi mất từng nguồn. Khi lỗi phải ngừng quét, loại mẫu cũ, khởi tạo lại và chờ chuyển đổi mới. Đo chênh áp hai mass khi có PWM theo [task 03](../../progress/undone/03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động).

## 3. Một khóa rồi chín khóa

Thử một kênh ở năng lượng thấp trước. Dùng [bài thử gate](../4x4-kich-gate.md) và [các ca mô phỏng hai chiều](../4x4-ca-thu.md). Sau khi đạt, kiểm riêng từng mã theo chuỗi 0 → mã → 0. Đo VGS của A và B so với SRC cùng hàng trong bảng. Đối chiếu thông mạch có điều khiển giữa hai nút, thử cả hai chiều và xác nhận tám kênh còn lại tắt.

| Khóa | Mã | GPIO | Nút trái ↔ phải | TP gate A / gate B / SRC |
|---|---:|---:|---|---|
| S11 | 256 | 4 | N1_1 ↔ N1_2 | 10 / 11 / 12 |
| S12 | 128 | 5 | N1_2 ↔ N1_3 | 13 / 14 / 15 |
| S13 | 64 | 6 | N1_3 ↔ N1_4 | 16 / 17 / 18 |
| S21 | 32 | 7 | N2_1 ↔ N2_2 | 19 / 20 / 21 |
| S22 | 16 | 10 | N2_2 ↔ N2_3 | 22 / 23 / 24 |
| S23 | 8 | 11 | N2_3 ↔ N2_4 | 25 / 26 / 27 |
| S31 | 4 | 12 | N3_1 ↔ N3_2 | 28 / 29 / 30 |
| S32 | 2 | 13 | N3_2 ↔ N3_3 | 31 / 32 / 33 |
| S33 | 1 | 14 | N3_3 ↔ N3_4 | 34 / 35 / 36 |

- [ ] Ghi lệnh, IF, VGS, VDS và ID đồng bộ khi bật, tắt, boot, reset và mất nguồn. Xem xung Miller ở khóa lân cận, năng lượng chuyển, SOA theo nhiệt vỏ, độ trễ và thời gian xác lập nóng/lạnh. Chỉ dùng giả định 9 mΩ nếu VGS dẫn đạt ít nhất 4,5 V theo [phân tích gate](../4x4-kich-gate.md). Không ấn định thời gian chờ trước khi có số đo.
- [ ] Đối chiếu SP 0, TCT 511, BL 341 và HC 170 với [bảng mã](../phase3/states.csv). Lưu dạng sóng và trạng thái thực từng kênh. 512 mã đã kiểm bằng phần mềm, chưa quét tải thật.

## 4. Hiệu chuẩn và so công suất

- [ ] Theo [TI INA228 mục 8.1.2](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=31), R005 = 5 mΩ, ADCRANGE = 0, CURRENT_LSB = 62,5 µA, SHUNT_CAL = 4096 (0x1000), POWER_LSB = 200 µW. Đọc lại thanh ghi sau reset. Đo offset không dòng và kiểm áp VBUS độc lập so với TP6.
- [ ] Trên đồ gá dòng chuẩn đã duyệt, nâng từng mức trong khả năng của tải và bảo vệ. Các mốc 0 / 1 / 5 / 10 A tương ứng 0 / 5 / 25 / 50 mV và 0 / 16 000 / 80 000 / 160 000 bước CURRENT. 13 V × 5 A cho 325 000 bước POWER. Lặp khi nóng, lưu sai số gốc, hệ số hiệu chỉnh và sai số còn lại.
- [ ] Đối chiếu [công suất dưới PWM](../4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm) với trung bình V(t) × I(t) lấy mẫu đồng thời ở phía dàn trước shunt. Bù lệch thời gian hai đầu đo. Chờ khóa ổn định, lấy đủ chu kỳ, thử 20 rồi 40 chu kỳ hoặc đủ cụm. Đổi duty, pha và AVG, chỉ dùng mẫu mới sau CNVRF. Ghi dòng bình riêng. Mục tiêu đề xuất của Phase 1 là sai lệch ≤ 1% khi công suất đủ lớn. Nếu chưa đạt, dùng chuẩn đồng bộ để so.

## 5. So TCT sau khi duyệt cả dàn

- [ ] Chỉ thực hiện sau khi xác nhận tấm, giới hạn sạc và bình, bảo vệ DC, xung ngắt, nhiệt và các điều kiện P1-A đến P1-G trên mẫu phù hợp. Ghi nhiệt cục bộ ở tản, D22, nhóm tám diode, MOSFET, R005, via, cọc và F1 khi TCT, quét và giữ mã. Đánh giá Tj và ảnh hưởng khi đặt trong hộp.
- [ ] Theo [task 07](../../progress/undone/07-thuc-nghiem.md), lặp ở sáng đều và che chéo. Ghi ma trận che, nhiệt tấm, điện áp bình, duty, thời điểm và mã. Đo TCT → mã chọn → TCT cùng điều kiện. Nội suy hai lần TCT theo thời gian tại lần đo giữa. Loại lượt nếu điều kiện đổi vượt ngân sách sai số.
- [ ] Báo ΔP = P_chọn − P_TCT (W) và gain = 100 × ΔP / P_TCT (%) khi mẫu số đủ lớn. Tính riêng chênh lệch năng lượng trong cùng khoảng quan sát gồm cả thời gian quét và chờ, ΔE = ∫(P_thực − P_TCT tham chiếu) dt (J). Tránh trừ thời gian quét hai lần. Giữ TCT khi lợi ích không vượt độ bất định và độ trôi. Lưu dạng sóng, dữ liệu gốc, điều kiện, sai số và quyết định cho từng lượt.

</details>
