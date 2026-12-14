# Rà linh kiện cho một khóa và một nhánh bypass

**14/12/2026** · Mẫu dự kiến dùng hai STP55NF06L và một VOM1271T cho một khóa. Mã diode và phương án đệm còn mở. Xem [BOM hiện tại](4x4-phase-2.md) và [tính nhiệt không tản rời](4x4-phan-tich-phase-1.md).

## So sánh trước khi đổi linh kiện

**13/12/2026, Phase 1.** Nhóm chưa mua MOSFET, driver và diode bypass. Đề xuất thử một kênh với **hai CSD18533KCS, một VOM1271T** và đánh giá **STPS10L60D** cho nhánh bypass. Đây là danh sách để kiểm chứng trước khi chốt BOM. Đã [tra giá một kênh và so TLP3906](4x4-kich-gate.md#giữ-vom-hay-đổi-driver), còn rà nguồn hàng diode.

## So sánh ba MOSFET 60 V, TO-220

Dùng 5,5 A từ [kết quả ứng suất](4x4-stress.md). Mỗi khóa có hai MOSFET nối tiếp chung source. Các hãng đo Qg và RDS(on) ở các dòng và áp thử khác nhau. Bảng dùng RDS(on) tối đa ở mức gate thấp được công bố, Qg điển hình tới 4,5 V và RθJA của từng datasheet.

| MOSFET | RDS(on) một con tại 25 °C | Qg một con | RθJA (°C/W) | P cặp ở Tj 25 °C | P cặp khi Ta 55 °C | Tj ước tính khi Ta 55 °C |
|---|---:|---:|---:|---:|---:|---:|
| [TI CSD18533KCS](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf#page=3) | 9 mΩ ở 4,5 V | 14 nC | 62 | 0,545 W | 0,715 W | 77 °C |
| [ST STP55NF06L](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf#page=4) | 20 mΩ ở 5 V | 27 nC | 62,5 | 1,210 W | 1,847 W | 113 °C |
| [Infineon IRLB3036PbF](https://www.infineon.com/assets/row/public/documents/24/49/infineon-irlb3036pbf-datasheet-en.pdf#page=2) | 2,8 mΩ ở 4,5 V | 91 nC | 62 | 0,169 W | 0,206 W | 61 °C |

Hai cột cuối dùng [phép tính nhiệt của Phase 1](4x4-stress.md#ước-tính-nhiệt-sơ-bộ-cho-stp55nf06l), giả định chung α = 0,006/°C để so độ nhạy. Cần thay bằng đường cong và điều kiện tản nhiệt thật khi chốt mã. Chưa tính nhiệt do chuyển trạng thái hoặc các linh kiện lân cận.

**Lý do thử TI trước** — Tổn hao dẫn dự kiến thấp hơn STP55NF06L và điện tích cổng thấp nhất trong ba mã. IRLB3036PbF ít nóng hơn nhưng VOM1271T sẽ cần nạp điện tích lớn hơn. [IRLB3034 trong schematic](https://www.infineon.com/part/IRLB3034) chỉ có 40 V và hãng đã xếp cuối vòng đời, không ưu tiên cho lần mua mới.

## Kích gate và kiểm tra chuyển trạng thái

Theo [Vishay VOM1271, trang 2](https://www.vishay.com/docs/83469/vom1271.pdf#page=2), ở IF = 10 mA và 25 °C, VOC tối thiểu/điển hình là **7,8/8,4 V**, ISC tối thiểu/điển hình **6/15 µA**. Dùng bộ số này thay các giá trị khác trong log cũ. Thời gian 53 µs bật và 65 µs tắt của hãng ứng với tải 200 pF và IF = 20 mA.

- **Đề xuất mới** — [Thử DMN2056U đóng LED VOM từ 5 V qua 270 Ω](4x4-kich-gate.md). Điện trở kéo xuống 2,2 kΩ chỉ dùng ở gate transistor đệm phía USB. Giữ phía ra VOM thả nổi theo source chung của từng cặp.
- **Mốc kích trực tiếp** — Với nguồn lý tưởng 3,3 V, điện trở 180 Ω và VF LED 1,2–1,6 V, dòng ước tính 9,4–11,7 mA/kênh. Khi TCT đóng cả chín khóa, tổng khoảng 85–105 mA. Đo IF và mức cao GPIO thực khi bật đồng thời, kiểm tra cả lúc Wi-Fi phát. Kiểm trạng thái mặc định khi reset.
- Để so sánh, lấy `2 × Qg điển hình / 15 µA` cho TI, ST và Infineon lần lượt khoảng 1,87, 3,60 và 12,13 ms. Với TI, dùng 17 nC mỗi con và 6 µA cho 5,67 ms. Các tỷ số này chỉ là thang thời gian đến 4,5 V. Dòng VOM thay đổi theo VGS, hai MOSFET có VDS khác nhau, nên chưa xác định được thời gian bật tối đa hoặc khoảng chờ firmware.
- VOM1271 có mạch xả tích hợp. Điện trở G–S 1 MΩ sẽ hút 5 µA tại 5 V. Tránh mặc định lắp điện trở kéo xuống này khi nguồn kích chỉ có vài µA. Chừa Rg riêng từng gate để thử 0/100 Ω, tụ Cgs ban đầu để trống. Hai tụ 4,7 nF nếu lắp sẽ cần thêm 42,3 nC để đến 4,5 V, lớn hơn 28 nC tổng Qg điển hình của cặp TI tại điểm thử.
- Với TI, Crss điển hình 7 pF tại VDS = 30 V. Nếu sườn thử là 20 V/µs thì `Crss × dV/dt` khoảng 140 µA. Đây là dòng ghép tức thời, phụ thuộc VDS. Kiểm VGS của khóa tắt khi các khóa kế bên chuyển và khi Suoer băm PWM. Chỉ quyết định Cgs sau khi xem biên độ xung và thời gian đóng.
- Ghi đồng thời VGS, VDS từng con và dòng khóa trong một lần chuyển. So đường đi của cặp VDS và ID theo thời gian với [vùng hoạt động an toàn (SOA)](https://www.infineon.com/assets/row/public/documents/24/42/infineon-applicationnote-linear-mode-operation-safe-operation-diagram-mosfets-applicationnotes-en.pdf) ở nhiệt độ ban đầu phù hợp. Tính năng lượng từ tích phân VDS × ID. Không dùng năng lượng avalanche hoặc công suất định mức để kết luận SOA. Mức áp và dòng cực đại trong báo cáo tĩnh có thể thuộc hai ca khác nhau.

## Diode bypass

[SB540](https://www.diodes.com/part/view/SB540) có dòng trung bình 5 A với nhiệt độ chân 90 °C. Trong ca D22 mô hình tĩnh đạt 5,42 A. Dòng thực, thời gian duy trì và điều kiện tản nhiệt còn cần kiểm tra.

[STPS10L60D](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=2) dùng TO-220AC, 60 V, IF(AV) = 10 A tại Tc = 135 °C với hệ số dẫn 0,5. Định mức này phụ thuộc điều kiện nhiệt. Ước tính khi giữ dòng 5,42 A liên tục theo phương trình hãng, `P = 0,42 × IF(AV) + 0,014 × IF(RMS)² ≈ 2,69 W`. [Quét lại mạng với đường I–V của ST](4x4-ca-thu.md) cho dòng tới 5,42 A và công suất tới 2,82 W trên hai đường đặc tuyến đã thử.

Theo ước tính 2,69 W, nếu chọn mục tiêu thiết kế Tj ≤ 125 °C khi Ta = 55 °C, tổng nhiệt trở từ mối nối ra môi trường cần ≤ 26 °C/W. Trừ 1,6 °C/W từ mối nối ra vỏ còn khoảng 24,4 °C/W cho phần còn lại. Nếu dùng 2,82 W làm mốc dự phòng, hai giới hạn giảm còn 24,8 và 23,2 °C/W. Phải rà tản nhiệt và chỗ đặt 16 diode trước khi thay footprint dạng trụ. Kiểm tra cách điện giữa các tab ở các nút khác nhau. Nếu không đủ diện tích, đánh giá lại vị trí lắp diode hoặc phương án thoát nhiệt trước khi mua cả bộ.
