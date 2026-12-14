# PCB PV 4 × 4 — Thay đổi linh kiện từ kế hoạch gốc đến Phase 6

**14/12/2026 · Tài liệu để hỏi nhóm và giảng viên · Chưa duyệt mua hoặc gia công**

[Cơ sở thiết kế toàn hệ thống](4x4-co-so-thiet-ke.md) · [Thiết kế sáu phase](4x4-plan.md#lộ-trình-sáu-phase) · [KiCad R7](r7/README.md)

## Lựa chọn cho bản tiếp theo

**Đã chọn bỏ tản rời, dùng lại STP55NF06L, dùng module INA228 và cấp nguồn ESP32 bằng USB 5 V độc lập.** Bảng dưới giữ đúng thứ tự sáu câu hỏi ngày 14/12. Bản KiCad P6 và bản thử 292 × 252 mm vẫn dùng linh kiện cũ. Các kết quả kiểm hai bo đó chỉ áp dụng cho thiết kế đã kiểm.

| Mục | Phản hồi | Phần cần làm tiếp |
|---|---|---|
| 1. Tản nhiệt | **Không dùng tản rời** | Bỏ 16 V5229W và lỗ neo HS11–HS44 khỏi phương án mới. Vẫn cần 16 diode bypass. Kiểm nhiệt trên đúng diện tích đồng và trong hộp dự kiến. |
| 2. Diode bypass | **Chưa chốt mã** | Giữ STPS10L60D hay chọn mã gọn hơn? So sánh tổn hao, diện tích đồng cần thiết và nhiệt độ khi nhiều diode cùng dẫn. |
| 3. MOSFET | **Dùng lại 18 × STP55NF06L** | Dùng mã đặt hàng trong [datasheet ST](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf), vỏ TO-220, chữ in P55NF06L. Kiểm footprint, đo một khóa và cập nhật mô phỏng cho cặp ST. |
| 4. Tầng đệm | **Chưa chốt** | Giữ 9 DMN2056U hay kích VOM1271T trực tiếp? So sánh tải GPIO, dòng LED VOM, trạng thái lúc reset, VGS và thời gian chuyển của cặp ST. |
| 5. Đo công suất | **Dùng module INA228** | Còn chọn module và shunt. Đối chiếu chân, kích thước, đầu nối dòng lớn, điện trở kéo lên và cách lấy tín hiệu đo. Chỉ giữ một shunt trong đường đo đã chọn. Cập nhật hiệu chuẩn theo module thực. |
| 6. Nguồn USB | **Trở lại nguồn USB 5 V độc lập theo kế hoạch gốc** | Ưu tiên pin dự phòng chạy riêng, không lấy điện từ USB Suoer. [Kiểm đường mass](4x4-plan.md#nguồn-usb-và-mass-đo) khi chạy, nạp firmware và đo trước khi bỏ cách ly nguồn và I²C. |

### Lý do lựa chọn để viết báo cáo

**Ghi ngày 14/12/2026 cho [chương 5, mục Kiến trúc và chọn linh kiện](../../report/final/chapters/05-thiet-ke-pcb.tex).** Bốn lựa chọn dưới đây là hướng thiết kế sau P6. Chi phí thấp hơn, bo nhỏ hơn và dễ lắp hơn là các mục tiêu cần đánh giá khi có BOM, layout và mẫu mới.

| Mục | Cơ sở lựa chọn | Đánh đổi cần nêu |
|---|---|---|
| 1. Bỏ tản rời | Trên P6, tám tản rộng 32 mm và bảy khe 3 mm chiếm 277 mm mỗi cạnh dài. Bỏ cụm tản và lỗ neo để có thêm chỗ bố trí, giảm số chi tiết phải lắp và tránh nguy cơ các tản mang điện chạm nhau. | Vẫn giữ 16 diode bypass. Nhiệt phải thoát qua vỏ, chân, đồng PCB và không khí. Cần đo nhiệt khi giữ mã lâu trước khi kết luận phương án đạt. |
| 3. Trở lại STP55NF06L | Tận dụng lựa chọn TO-220 60 V trong kế hoạch gốc và hướng tới giảm chi phí cho 18 MOSFET. Cần so báo giá cùng số lượng, nguồn hàng và phí giao. | [Ước tính ở 5,5 A, Tj 25 °C](4x4-linh-kien-thu.md) cho mỗi cặp ST khoảng 1,21 W so với 0,545 W cho cặp TI. Điều kiện điện áp gate trong hai datasheet khác nhau. Cần đánh giá lại nhiệt và thời gian chuyển với VOM1271T. |
| 5. Dùng module INA228 | Tránh phải hàn trực tiếp IC VSSOP-10 trên bo chính, thuận tiện thử riêng và thay thế khối đo khi làm mẫu. | Chân cắm, shunt, giới hạn dòng, vị trí lấy áp và điện trở kéo lên phụ thuộc module. Chưa thể dùng lại hệ số đo của P6 nếu chưa biết shunt thực. |
| 6. USB 5 V độc lập | Tách lựa chọn nguồn nuôi ESP32 khỏi cổng USB có mass thông với BAT− trên Suoer. Đây là cơ sở để xem xét dùng I²C trực tiếp với INA228 và giảm số linh kiện cách ly khối đo. | Cần nguồn riêng. Pin dự phòng có thể tự ngắt khi tải thấp. Cáp nạp và máy đo có thể tạo lại đường nối mass. Giữ cách ly nếu chưa xác minh được toàn bộ đường nối. |

**Hai câu hỏi còn mở và lý do chưa chốt**

- **2. Diode bypass.** Khi một tấm bị che và bị phân cực ngược đủ lớn, diode mắc song song ngược dẫn một phần hoặc gần hết dòng đi vòng qua tấm. Với các khóa ngang, nhiều nhánh có thể góp dòng qua cùng một diode. [Mô phỏng P6](4x4-ca-thu.md) cho D22 đạt 5,416 A và 2,824 W ở mã 233. Một ca khác, mã 194, cho [8 diode cùng tỏa tổng cộng 9,62 W](4x4-phan-tich-phase-1.md). Vì vậy chưa thể chọn lại 1N5822 3 A chỉ dựa trên mức 2,7 A mỗi tấm. Cần so các ứng viên trên cùng điều kiện nhiệt và diện tích đồng.
- **4. Tầng đệm DMN2056U.** Kích trực tiếp giúp bớt chín tầng đệm. Phương án P6 giảm tải GPIO và dùng 5 V để cấp dòng cho LED trong VOM1271T. Cần [thử một kênh](4x4-kich-gate.md) với cặp ST, kiểm dòng GPIO, trạng thái reset, điện áp gate và thời gian chuyển trước khi chọn. Đổi nguồn USB không tự quyết định việc giữ hay bỏ tầng đệm.

**Đoạn dự thảo về nguồn cấp và tham chiếu đo**

> Nhóm đo thông mạch trên bộ sạc Suoer ST-S1230 khi đã ngắt nguồn. Đồng hồ ở thang 200 Ω hiển thị 0 Ω giữa GND của cổng USB và BAT−, đồng thời báo không thông giữa PV− và từng điểm trên. Kết quả này phù hợp với cấu trúc chung dương. Nếu bộ sạc điều khiển PWM ở nhánh âm, việc cấp ESP32 từ USB Suoer rồi nối mass ESP32 với PV− có thể tạo đường dẫn vòng qua khóa PWM. Vì vậy, nhóm chọn nguồn USB 5 V độc lập cho ESP32 trong phương án sau P6. Mục tiêu là đơn giản hóa giao tiếp với module INA228. Trước khi bỏ cách ly nguồn và I²C, nhóm cần kiểm tra các đường nối mass khi vận hành, nạp chương trình và kết nối thiết bị đo.

Khi trích [bảng đo gốc](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer), giữ nguyên điều kiện đo. Phép đo thông mạch chưa xác nhận dạng sóng PWM, khả năng cách ly hay khả năng cấp đủ dòng của cổng USB. Suoer vẫn đảm nhiệm sạc ắc quy từ PV. Nguồn USB độc lập cấp điện cho ESP32.

### Bốn điểm cần kiểm trước khi đổi layout

1. **Diode không có tản rời.** Với mục tiêu Tj ≤ 125 °C và không khí cục bộ 55 °C của [Phase 1](4x4-phan-tich-phase-1.md), tổng nhiệt trở từ mối nối ra môi trường cần ≤ (125 − 55) / 2,824 ≈ **24,8 °C/W** nếu giữ liên tục ca D22, hoặc **17,2 °C/W** ở mức dự phòng 4,065 W. [STPS10L60D](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=2) ghi 1,6 °C/W từ mối nối tới vỏ. Con số đó chưa bao gồm đường truyền nhiệt từ vỏ ra môi trường. Tính lại theo diode được chọn và thử cả ca 8 diode trước khi kết luận.
2. **Khóa dùng STP55NF06L.** Ở 5,5 A, với 20 mΩ mỗi con, cặp ST có tổng 40 mΩ và tổn hao dẫn ước tính 1,21 W ở 25 °C. Mốc 18/24 mΩ mỗi cặp trong các lượt quét P6 dùng cho cặp TI. Cần chạy lại với điện trở theo nhiệt độ và điện áp kích của cặp ST, kiểm cả thời gian chuyển và nhiệt.
3. **Module INA228.** [TI quy định](https://www.ti.com/lit/ds/symlink/ina228.pdf) dải shunt ±163,84 mV với ADCRANGE = 0. Module R015 chỉ đo tới khoảng 10,92 A và sẽ vượt dải ở 13,75 A (206,25 mV). Với mốc dự phòng này, shunt tối đa theo dải đo lý tưởng là 11,92 mΩ trước dung sai. Cần kiểm công suất shunt, đường đồng và cọc trên module. Chưa chọn R002, R005 hay R015.

4. **Nguồn USB độc lập.** Nếu đường USB và thiết bị ngoại vi không nối ESP32 về BAT−, phương án gốc dùng chung tham chiếu PV− với module INA228 và I²C trực tiếp. Khi xác minh được điều kiện này, có thể bỏ ISO1640BDR, B0505S-1WR3, MCP1702, tải 180 Ω và linh kiện phụ riêng của chúng. Kiểm nguồn 3,3 V và điện trở kéo lên sẵn có trên module. Các VOM1271T vẫn cách ly gate của từng khóa.

**Việc khác vẫn mở.** F1, đế và TVS cần dữ liệu xung và dòng sự cố. Dự toán P6 chưa phản ánh lựa chọn mới. Cần cập nhật giá linh kiện, kích thước và báo giá xưởng sau khi chọn diode, module và xác minh phương án nguồn.

## Mốc đối chiếu và cách đọc

- **Bản gốc** nằm ở thư mục `kicad/` trên nhánh `pcb` của kasgau/CO4041, commit [0d1355c ngày 13/12/2026](https://github.com/kasgau/CO4041/tree/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad). Thư mục chỉ chứa [đề bài plan.md](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/plan.md#L13-L42) và [nhật ký Phase 1, mục 1.3–1.4](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/project_log.md#L793-L815). Dùng danh sách cuối Phase 1 làm mốc khi hai file khác nhau. Các phương án SMD Tier 2 là lựa chọn dự phòng.
- **Bản hiện tại** là [PCB P6](../../PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb) trên `main` tại `1378c84`. Xem [sơ đồ 10 trang](phase5/schematic.pdf), [BOM KiCad](phase5/bom.csv), [vị trí linh kiện](phase6/ibom-review.html) và [BOM Phase 2 gồm phụ kiện, mã thay thế, đơn giá](4x4-bom-phase-2.csv). Các mã IRLB3034, SB540, 1.5KE36A trong tài liệu về bo cũ ở repo này thuộc một mốc thiết kế khác.
- **BASE** là lựa chọn chính cho mẫu. **DNP** là vị trí mặc định bỏ trống. **HOLD** là hạng mục chưa duyệt. **ALT** là phương án thay thế trên cùng vị trí. Chỉ tính một lần khi hai phương án dùng chung pad.

Đã đối chiếu 174 vị trí trong BOM với giá trị, tên footprint và cờ lắp trên PCB. Có **135 BASE, 37 DNP và 2 HOLD**. Bo có thêm 36 điểm đo, 16 vị trí tản HOLD và 8 lỗ M3, tổng cộng **234 footprint**. DevKit cắm lên hai socket, được tính riêng trong danh sách mua. iBOM gộp 37 DNP và 2 HOLD điện thành 39 vị trí bỏ trống.

## 1. Diode, tản nhiệt và diện tích

| Hạng mục | Kế hoạch gốc | P6 và tác động |
|---|---|---|
| D11–D44 | 16 × 1N5822, 3 A, 40 V, DO-201AD dựng đứng | 16 × STPS10L60D, 10 A, 60 V, TO-220AC. Đổi thân, footprint, vị trí chân và cơ khí. Dòng danh định còn phụ thuộc nhiệt độ vỏ và điều kiện dẫn. |
| HS11–HS44 | Chưa dự trù tản riêng cho từng diode | Dành 16 chỗ V5229W, mỗi chỗ 32 × 14 mm, cao 25 mm, hai lỗ neo. Tab diode nối cathode. Cần kiểm cách điện tab, vít, khung và khoảng hở khi lắp. |
| Cọc tấm và đầu ra | 17 domino 2 chân bước 5,08 mm ở Tier 1. Tier 2 cân nhắc 3,81 mm ở đầu vào | 16 × J_P và 1 × J_OUT1 cùng dùng Phoenix Contact MKDS 1711725, bước 5,08 mm. Đổi hãng phải kiểm cả thân, đường kính chân, tiết diện dây và hướng đưa dây. |

**Vì sao đổi diode?** Bản gốc dùng mốc 2,7 A của một tấm. Khi nối ngang, dòng qua một diode có thể đến từ nhiều nhánh. Trong [ca mô phỏng](4x4-ca-thu.md) ở NOCT, 12,5 V, mã 233, bóng `split-22`, D22 đạt 5,416 A và khoảng 2,82 W. Đây là kết quả tính với đặc tuyến STPS10L60D, chưa đo trên dàn và chưa mô phỏng lại với 1N5822. Không thể lấy 2,7 A làm giới hạn cho mọi diode.

**Vì sao P6 dự trù tản?** [Ca nhiệt nhiều diode](4x4-phan-tich-phase-1.md) ở mã 194, `split-21`, cho 8 diode cùng tỏa tổng cộng 9,62 W. Đây là ca khác với cực đại D22. Cần đánh giá cả điểm nóng cục bộ và nhiệt tích tụ giữa các diode. Xem [dòng từng diode](../../pvreconfig-sim/results/candidate_4x4_diode.csv), [nhiệt đồng thời](../../pvreconfig-sim/results/candidate_4x4_heat.csv) và [cơ khí tản của P6](4x4-project-log.md#bảng-kiểm-footprint-bổ-sung-phase-6).

| Phương án | Kích thước | Diện tích | Mức kiểm chứng |
|---|---:|---:|---|
| Gốc, Tier 0 | 160 × 105 mm | 168 cm² | Ước tính diện tích, chủ yếu linh kiện xuyên lỗ |
| Gốc, Tier 1 | 125 × 95 mm | 118,75 cm² | Ước tính với diode dựng đứng và thụ động 1206 |
| Gốc, Tier 2 | 100 × 95 mm | 95 cm² | Ước tính nếu chuyển thêm linh kiện công suất sang SMD |
| P6 chính | 368 × 228 mm | 839,04 cm² | Đã đi dây và kiểm DRC. Chờ nghiệm thu cơ khí và điện |
| Bản thử so le 14/12 | 292 × 252 mm | 735,84 cm² | Bản sao riêng, cùng linh kiện. Chưa thay thế P6 |

[Ước tính gốc](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/project_log.md#L757-L789) chưa có layout để xác nhận. Riêng 8 tản xếp thẳng, mỗi chiếc rộng 32 mm với 7 khe 3 mm, đã cần 277 mm dọc một cạnh P6. Còn phải dành chỗ cho đường đồng, khối đo, anten và dây.

Bản thử xếp hai hàng lệch 17 mm, giảm bước cột khóa từ 70 xuống 48 mm và bước hàng từ 48 xuống 46 mm. Diện tích giảm **103,20 cm² (12,3%)** nhưng cạnh ngắn tăng 24 mm. Có 16 đường từ cọc tới 8 diode hàng trong tăng từ 20 lên 37 mm. KiCad báo 0 vi phạm theo cấu hình P6, 0 kết nối hở và 0 sai khác với sơ đồ. Kiểm tra DRC đang bỏ qua thiếu courtyard. Cần thử chỗ bắt vít, tản, sụt áp và nhiệt trước khi chọn. Tệp xem riêng trong workspace là `PCB-292x252-review/so-sanh.html` và `PCB-292x252-review/PV-4x4-292x252-REVIEW.zip`.

## 2. Chín khóa công suất và mạch kích

Ma trận vẫn là 4S4P, 9 khóa ngang hai chiều, mỗi khóa gồm 2 MOSFET chung source và 1 VOM1271T. Ký hiệu 11–33 ở đây chỉ 9 khóa, khác với 11–44 của 16 tấm.

| Vị trí | Kế hoạch gốc | P6 |
|---|---|---|
| QMA, QMB | 18 × STP55NF06L | 18 × TI CSD18533KCS. Cùng hạng 60 V và họ TO-220, cần kiểm đúng bản vẽ chân khi đổi mã. |
| U_S | 9 × VOM1271T, GPIO cấp dòng trực tiếp | Giữ 9 × VOM1271T. Đầu vào chuyển sang 5 V qua tầng đệm. |
| QB, RIN, RPD | Không có tầng đệm | Thêm 9 × DMN2056U-7, 9 × 470 Ω từ GPIO, 9 × 2,2 kΩ kéo xuống gate **của tầng đệm**. |
| R_S | 9 × 180 Ω ở 3,3 V | 9 × 270 Ω, 1206, 0,25 W ở 5 V. Điện trở này hạn dòng LED bên trong VOM. |
| RGA, RGB | 18 × 100 Ω, 1206 | Giữ 100 Ω, chuyển sang 0805. Phương án 0 Ω chỉ để so sánh trên mẫu. |
| CGSA, CGSB | 9 × 4,7 nF, một tụ mỗi khóa | 18 vị trí 1 nF, mỗi MOSFET một vị trí, **DNP**. Phương án 4,7 nF dùng chung pad. Cả hai thiết kế đều bỏ trở kéo xuống ngoài ở gate công suất. |
| LED, RLED | 9 LED báo và 9 × 1 kΩ | 9 LED đỏ LTST-C170KRKT và 9 × 2,2 kΩ, 0805, **DNP** theo cặp. LED chỉ cho biết lệnh điều khiển. |

**Lý do chọn mẫu TI.** [Bảng tính MOSFET](4x4-linh-kien-thu.md) dùng 20 mΩ ở 5 V và Qg điển hình 27 nC cho ST, 9 mΩ ở 4,5 V và 14 nC cho TI. Ở 5,5 A và Tj 25 °C, tổn hao dẫn ước tính mỗi cặp giảm từ 1,210 W xuống 0,545 W. Điều kiện đo của hai hãng khác nhau. Cần đo VGS và nhiệt thật để kết luận.

**Lý do thêm QB.** [Tầng đệm](4x4-kich-gate.md) giảm dòng phải lấy trực tiếp từ GPIO, đặt mục tiêu dòng LED VOM khoảng 13,3 mA. Khả năng cấp nguồn USB, trạng thái lúc reset, xung Miller, thời gian chuyển và vùng làm việc an toàn của MOSFET vẫn cần thử. Đổi cách kích ảnh hưởng cả R_S, RIN, RPD và LED báo. Cần đánh giá cả cụm trên một kênh trước khi nhân chín.

## 3. ESP32, nguồn và đo công suất

**Thay đổi quyết định là nguồn USB.** [Nhật ký gốc](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/project_log.md#L11-L19) giả định nguồn USB độc lập cách ly, GND ESP32 nối PV− tại một điểm và I²C trực tiếp. P6 lấy USB của Suoer. [Kết quả đo khi mất nguồn](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) cho thấy GND_USB thông BAT−, PV− không thông với hai điểm này. P6 vì vậy tách GND_USB và PV−, cách ly cả nguồn lẫn I²C. VOM1271T chỉ cách ly từng gate. Nếu đổi lại nguồn, cần đánh giá mọi đường nối mass kể cả cáp máy tính và thiết bị đo.

| Nhóm | Kế hoạch gốc | P6 |
|---|---|---|
| DevKit và socket | ESP32-S3 N16R8 44 chân, 2 thanh cái 22 chân | Giữ DevKit. J1 và J3 dùng 2 × PPTC221LFBN-RC. J3 có hai dãy dự phòng khoảng cách 22,86 hoặc 25,40 mm, chỉ lắp một dãy theo bo thật. |
| Đo dòng và áp | Module INA228 có sẵn shunt | U_MEAS1 dùng INA228AIDGSR hàn trực tiếp, VSSOP-10. Shunt ngoài Bourns CRE2512-FZ-R005E-3, đo Kelvin trên PV+. |
| Giao tiếp | I²C trực tiếp, 2 × 4,7 kΩ DNP | Thêm U_ISO1 ISO1640BDR và 4 × 2,2 kΩ RPU1–4, mỗi phía có hai điện trở kéo lên. |
| Nguồn phía PV | Chưa có khối cách ly riêng | Thêm PS_ISO1 B0505S-1WR3, U_LDO1 MCP1702-3302E/TO và R_LOAD1 180 Ω 1 W tạo tải tối thiểu. |
| Tụ nguồn | 1 × 100 nF | 3 × 100 nF cạnh INA và ISO, 1 × 4,7 µF và 1 × 10 µF cho DC-DC, 2 × 2,2 µF cho LDO. Tổng 7 tụ, tăng 6. |
| Lọc đầu đo | Chưa tách thành vị trí riêng trong danh sách gốc | R_F1 và R_F2 mặc định 0 Ω. C_F1 100 nF **DNP**. Tùy chọn thử 2 × 10 Ω cùng C_F1 khi đối chiếu nhiễu và sai số PWM. |

### Vì sao tài liệu nhắc ba shunt khác nhau?

| Mốc | Shunt | Sụt áp tại 10,8 A | Tổn hao tại 10,8 A |
|---|---|---:|---:|
| [Đề bài gốc](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/plan.md#L20-L26) | R002, 2 mΩ trên module | 21,6 mV | 0,233 W |
| [Nhật ký gốc, ISS-1.10](https://github.com/kasgau/CO4041/blob/0d1355ceb92aa86611bbbb5d5cd2138db1c42f79/kicad/project_log.md#L877-L881) | R015, 15 mΩ, 2 W trên module | 162 mV | 1,750 W |
| [P6 và hệ số đo](4x4-plan.md#shunt-và-hiệu-chuẩn-ina228) | R005, 5 mΩ, 3 W rời | 54 mV | 0,583 W |

Tính cùng dòng để dễ so sánh theo U = IR và P = I²R. Với ADCRANGE = 0, R015 gần hết dải ±163,84 mV ở 10,8 A. R005 cho 68,75 mV và khoảng 0,945 W tại mốc dự phòng 13,75 A. Đây là phép tính điện, chưa xác nhận công suất chịu được trên bo khi nóng.

**Ảnh hưởng firmware.** R015 trong nhật ký gốc và R005 trên P6 đều ghi `SHUNT_CAL = 0x1000`, nhưng hệ số dòng đổi từ 20,8333 lên 62,5 µA/LSB, công suất từ 66,67 lên 200 µW/LSB. Dùng hệ số cũ khi đã đổi shunt sẽ cho số đọc chỉ bằng khoảng một phần ba. Khi đổi module cần kiểm cả shunt, hiệu chuẩn, chân và miền nguồn. Xem [kế hoạch thử nguồn và I²C](4x4-nguon-do.md).

## 4. Bảo vệ, lắp ráp và dự toán

| Hạng mục | Kế hoạch gốc | Tình trạng hiện tại |
|---|---|---|
| F1 và đế | Cầu chì tổng 12–15 A, đế xuyên lỗ | **HOLD**. Dành chân cho đế FL1, đang xét MINI 997 15 A và phương án 20 A. Chưa duyệt cỡ nào. F1 để trống làm hở đầu ra, không nối tắt. |
| D_TVS1 | 1.5KE43A, DO-201AD | **HOLD**. Điện áp làm việc 36,8 V thấp hơn mốc Voc lạnh giả định 38,85 V. 1.5KE47A chỉ là ứng viên thử, chưa xác nhận điện áp kẹp phù hợp với sạc. |
| Kiểm thử và gá | Không liệt kê trong danh sách gốc | P6 có 36 điểm đo và 8 lỗ M3 Ø3,2 mm. Các vị trí này không phải 44 linh kiện cần mua. |

[Phân tích bảo vệ](4x4-phan-tich-phase-1.md#tvs-và-xung-chuyển-mạch) ghi rõ dòng ngắn mạch do riêng dàn PV cấp có thể không đủ làm đứt F1. Dòng ngược giữa các cột có thể không qua F1. Cần kiểm riêng đường sự cố phía bình và xung tại khóa. Nếu muốn dùng bo cho 3 × 3, [kế hoạch hiện tại](4x4-plan.md) chưa nghiệm thu chế độ đó. Không suy ra mức bảo vệ từ số tấm.

**Giá để hỏi lại nhà cung cấp.** [Dự toán Phase 2 ngày 13/12](4x4-phase-2.md#đọc-bom-và-dự-toán) tính khoảng 3,13 triệu đồng cho phần BASE đã có đơn giá. Trong đó 18 MOSFET là 30,15 USD, 16 diode là 26,912 USD, 17 cọc là 25,279 USD. Nếu lắp đủ tản thì cộng riêng 11,776 USD. Chưa gồm DevKit, hai cầu 0 Ω, bảo vệ, tùy chọn, cơ khí, PCB, vận chuyển và thuế. Chưa có báo giá hai phương án cùng điều kiện để kết luận số tiền tiết kiệm so với bản gốc.

## Ghi nhận sau khi hỏi

Ghi lựa chọn, lý do, mã mua, giá theo số lượng, nguồn hàng, ảnh hưởng đến footprint, firmware và kết quả thử vào [task 05](../progress/undone/05-thiet-ke-pcb.md) và [nhật ký PCB](4x4-project-log.md). Mọi mục chưa có kết quả tiếp tục theo dõi ở [P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) và [phiếu kiểm thử](phase6/kiem-thu.md). Tham khảo thêm [sáu vấn đề của P6](phase6/ra-soat-14-12.md), nhất là vị trí anten và cách điện tản.
