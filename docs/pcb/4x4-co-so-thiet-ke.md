# Cơ sở thiết kế dàn PV tái cấu hình 4 × 4

**15/12/2026 · [Phương án R9](r9/README.md)** dùng GPIO kích trực tiếp VOM, thêm Rg và Cgs, chọn module INA228 R005. Giữ sạc Suoer và cấp USB độc lập cho ESP32. [Bảng thay đổi so với R8](4x4-so-sanh-phucphan.md) ghi rõ các mục cần thử.

**Ghi chú cho báo cáo cuối kỳ · 14/12/2026** · [Thiết kế sáu phase](4x4-plan.md#lộ-trình-sáu-phase) · [Lịch sử đổi linh kiện](4x4-doi-chieu-linh-kien.md) · [Nhật ký PCB](4x4-project-log.md)

**Câu hỏi nghiên cứu.** Dưới cùng điều kiện che bóng và điện áp làm việc của bộ sạc PWM, việc thay đổi các liên kết ngang giúp dàn PV thu thêm bao nhiêu năng lượng so với TCT cố định, sau khi tính cả chi phí quét?

Hệ thống giữ nguyên 16 tấm và các chuỗi dọc, chỉ thay đổi chín liên kết ngang. Cách này cho phép so sánh nhiều cấu hình trên cùng phần cứng. Cả thiết kế điện, cách đo và thuật toán đều phải giúp tách tác động của cấu hình khỏi biến động nắng, nhiệt độ và tải.

| Loại bằng chứng | Có thể viết trong báo cáo | Giới hạn |
|---|---|---|
| Đo trên thiết bị | Đặc tuyến một tấm, bốn cặp thông mạch trên Suoer | Chưa đại diện đủ 16 tấm hoặc trạng thái sạc có PWM |
| Mô phỏng | Ứng suất, công suất và ca che theo đúng mô hình, điện áp và bộ linh kiện đã chạy | Kết quả thay đổi theo điện trở khóa, diode, shunt và nhiệt độ |
| Kiểm tra [KiCad R7](r7/README.md) | Layout 312 × 228 mm, ERC, DRC và ánh xạ 512 mã | Chưa nghiệm thu mẫu, chưa kiểm trong hộp |
| Quyết định sau P6 | Dùng cặp STP55NF06L, module INA228, USB độc lập, không có tản rời | Chưa chốt diode, tầng đệm, biến thể module, F1 và TVS. Chưa đo nhiệt hoặc có báo giá mới |

## 1. Từ số đo tấm đến cấu trúc dàn

### Vì sao chọn 4S4P thay cho 3S3P?

[Đường đo ngày 09/12](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) cho thấy đỉnh công suất của tấm nóng khá phẳng trong khoảng 4,7–5,4 V. Với sạc PWM, điều cần xét là dòng dàn tại điện áp mà sạc áp lên dàn khi dẫn. Điểm công suất cực đại trên toàn đường I–V có thể nằm ở điện áp khác.

Xét một cột SP ở 13 V, một tấm bị bypass, diode sụt 0,52 V và các tấm sáng còn lại giống nhau. Các tấm sáng phải cùng tạo ra 13,52 V. Cột ba tấm còn hai tấm sáng, mỗi tấm cần khoảng 6,76 V. Cột bốn tấm còn ba tấm sáng, mỗi tấm cần khoảng 4,51 V. Ở 6,76 V, dòng của tấm nóng đã giảm mạnh. Cột bốn tấm có thêm khoảng điện áp để duy trì dòng dưới bóng che. Đây là ví dụ giải thích lựa chọn kiến trúc, chưa dự đoán mức tăng công suất của mọi mẫu bóng.

Dàn 4 × 4 cũng có công suất lắp đặt lớn hơn. Vì vậy không dùng số W tăng từ 9 lên 16 tấm làm lợi ích của thuật toán. Dùng 3 × 3 làm mốc nghiên cứu và so các mã với TCT **trên cùng dàn 4 × 4**. [Phạm vi và dữ liệu so sánh](4x4-plan.md#vì-sao-chọn-4--4) chưa bao gồm nghiệm thu dùng chung PCB cho hai cỡ dàn.

### Vì sao chỉ cần 9 khóa và 16 diode?

- Mỗi cột có bốn tấm nối tiếp, tạo ba tầng nút bên trong. Ở mỗi tầng có ba khoảng giữa bốn cột liền kề. Do đó có 3 × 3 = **9 liên kết điều khiển**, trong khi hai đầu dàn đã nối chung. Cách bố trí này cho phép dòng phân bố lại giữa các cột, đồng thời giới hạn phần cứng ở các kết nối ngang. Không thể hoán vị tùy ý vị trí điện của từng tấm.
- Một diode mắc song song ngược với mỗi tấm tạo đường đi vòng khi tấm bị ép phân cực ngược. Nó có thể hạn chế điện áp ngược trên hai đầu tấm nhưng chưa bảo đảm mọi cell bên trong tránh được điểm nóng. Cần xác minh diode tích hợp và cách chia nhóm cell trên tấm TEKI thực.
- Khi đóng các liên kết ngang, dòng từ nhiều nhánh có thể tập trung vào cùng diode. [Ca D22](4x4-ca-thu.md) cho 5,416 A với bộ linh kiện P6. R9 giữ 16 STPS10L60D TO-220AC. Kiểm nhiệt khi nhiều diode dẫn trong hộp.

### Vì sao kiểm 512 mã nhưng có thể quét ít hơn khi chạy?

Mỗi khóa có hai lệnh nên có 2⁹ = 512 từ điều khiển. Một số mã có thể cho cùng công suất ở một ca che. [Quy ước MATLAB](4x4-plan.md#quy-ước-matlab) cố định P11 ở góc trên trái phía PV+, đọc S11 đến S33 từ bit 8 xuống bit 0. SP = 0 giúp kiểm trạng thái mở hết, TCT = 511 kiểm đóng hết. BL = 341 và HC = 170 là hai mẫu xen kẽ của dự án, giúp phát hiện đảo hàng, cột hoặc thứ tự bit khi kết hợp thử từng bit đơn.

Quét hết trong mô phỏng tạo mốc tốt nhất trong tập mã tại mỗi ca. Trên dàn thực, thời gian chuyển, ổn định và lấy mẫu lặp lại cho từng mã. Bóng có thể đổi trước khi quét xong. So tập rút gọn với tìm kiếm đầy đủ theo năng lượng thu được và thời gian đáp ứng. Chưa chọn chu kỳ quét thực trước khi có thời gian đo của khóa và cảm biến.

## 2. Khóa hai chiều và mạch kích

**Vì sao hai MOSFET chung source?** Chênh áp giữa hai nút ngang có thể đổi dấu khi vị trí bóng thay đổi. Một MOSFET đơn khi tắt vẫn có diode thân dẫn theo một chiều. Hai MOSFET kênh N mắc ngược với source chung làm hai diode thân đối hướng. Khi bật, dòng đi qua hai kênh nối tiếp nên mô hình cần điện trở của cả cặp. [Ca thử hai chiều](4x4-ca-thu.md) giúp kiểm tính đối xứng và chuyển trạng thái.

**Vì sao giữ VOM1271T cho từng khóa?** Điện thế source của mỗi cặp thay đổi theo vị trí trong chuỗi và cấu hình. Driver quang điện tạo điện áp gate so với chính source đó, tránh phải cấp chín nguồn nổi riêng. Đổi lại, dòng nạp gate nhỏ. Thời gian chuyển phụ thuộc điện tích hai gate, điện trở, điện dung ngoài và điện áp thực. Đường hồi của mỗi cặp phải quay về source tương ứng. Việc giản lược cách ly khối đo không thay đổi yêu cầu này.

**Vì sao chọn lại STP55NF06L?** Giữ hạng 60 V, vỏ xuyên lỗ và phương án mua ban đầu để hướng tới giảm chi phí 18 con. [So sánh linh kiện](4x4-linh-kien-thu.md) cho thấy đánh đổi về tổn hao dẫn và điện tích gate. Với giả định 20 mΩ mỗi con ở 25 °C, 5,5 A qua hai con cho 5,5² × 0,040 = **1,21 W mỗi cặp**. Tính nhiệt từng con theo phần công suất của nó và nhiệt lan từ linh kiện lân cận. Phải cộng cả tổn hao chuyển mạch khi đánh giá thực tế. Giá thấp hơn và nhiệt độ cho phép vẫn cần chứng cứ.

| Chi tiết | Tác dụng và đánh đổi | Cách kiểm |
|---|---|---|
| Kích trực tiếp hoặc đệm DMN2056U | Kích trực tiếp bớt linh kiện. Đệm lấy dòng LED của VOM từ đường 5 V, giảm tải cho GPIO và cho phép kéo gate đệm về tắt khi reset. | Đo dòng từng kênh và tổng tải, xét cả trạng thái GPIO trở kháng cao. Tính lại trở hạn dòng theo nguồn của phương án đã chọn. |
| Rg riêng từng gate và Cgs tùy chọn | Rg giúp kiểm soát dao động. Cgs có thể giảm biến thiên VGS do Miller nhưng tăng điện tích cần nạp. Trở kéo xuống quá nhỏ ở gate công suất có thể lấy mất dòng quang điện. | Dùng 100 Ω của P6 làm mốc thử. Đo VGS, VDS và dòng theo thời gian trước khi chốt Rg, Cgs và thời gian chờ. Phân biệt RPD ở gate đệm với gate công suất. |
| Mặc định SP | Khi mất điều khiển, yêu cầu mọi liên kết ngang mở để trạng thái ban đầu xác định. SP vẫn có điện áp dàn. LED báo chỉ phản ánh lệnh. | Kiểm khi cấp nguồn, reset, mất nguồn và mất dữ liệu đo. Không suy ra khóa đã ngắt từ LED hay GPIO. |

[Phân tích mạch kích](4x4-kich-gate.md) cung cấp phương pháp kiểm. Các thời gian của cặp TI và điện trở LED P6 cần đánh giá lại với cặp ST và phương án điều khiển được chọn.

## 3. Nguồn, cảm biến và phép đo

### Vì sao đo ở đầu dàn?

Đại lượng tối ưu là công suất phía PV. Dòng sạc bình còn chịu tác động của bộ sạc và tải. Đặt shunt trên PV+ để không chèn sụt áp vào đường tham chiếu PV−. Lấy VBUS so với PV− và ghi rõ điểm lấy áp trước hay sau shunt. Nếu module chỉ lấy áp sau shunt, công suất đọc sẽ thấp hơn phía trước khoảng I²R của shunt trong trường hợp lý tưởng. Các phép so phải dùng cùng biên đo. Đường lấy áp Kelvin giảm sai số do điện trở mối nối mang dòng lớn. Với module cắm sẵn, cần xem cả đường đồng trên module.

Chọn module INA228 để thử và thay thế thuận tiện, tránh hàn trực tiếp VSSOP-10 trên bo chính. Shunt nhỏ giảm sụt áp và tổn hao nhưng tín hiệu đo thấp hơn. Shunt lớn có thể bão hòa ADC. [Bảng so ba shunt](4x4-doi-chieu-linh-kien.md#vì-sao-tài-liệu-nhắc-ba-shunt-khác-nhau) cho thấy R015 có thể vượt dải tại 13,75 A. Khả năng đo của ADC và dòng liên tục cho phép qua shunt, cọc và đường đồng là các giới hạn riêng.

### Vì sao dùng USB độc lập?

[Phép đo mất nguồn](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) cho thấy GND_USB của Suoer thông BAT−, còn PV− không thông với cả hai. Nếu PWM đóng ngắt phía âm, việc nối GND_USB của Suoer với PV− qua mạch đo có thể tạo đường vòng qua khóa sạc. P6 giải quyết bằng nguồn và I²C cách ly. Bản tiếp theo dùng nguồn USB độc lập để đơn giản hóa khối đo. Kết quả thông mạch không cho biết khả năng cấp dòng USB.

Chỉ dùng chung tham chiếu PV− và I²C trực tiếp khi xác minh không có đường về BAT− qua nguồn, cáp nạp hoặc thiết bị đo. Nếu không bảo đảm điều kiện này, giữ cách ly. Rà mức logic, pull-up có sẵn và trạng thái khi một bên mất nguồn. [Ghi chú cho chương 5](4x4-doi-chieu-linh-kien.md#lý-do-lựa-chọn-để-viết-báo-cáo) có đoạn dự thảo và giới hạn của phép đo.

### Vì sao so theo cửa sổ thời gian?

PWM làm điện áp và dòng thay đổi cùng lúc. Trung bình tích V(t)I(t) bằng tích hai trung bình cộng hiệp phương sai. Bỏ số hạng cuối có thể làm sai thứ tự cấu hình. So kết quả INA228 với [bản ghi V và I đồng bộ](4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm) trên cùng số chu kỳ PWM trọn vẹn. Chỉ xếp hạng sau khi có mẫu mới và đã qua thời gian ổn định.

Đo TCT → mã thử → TCT và nội suy mốc TCT tại thời điểm thử để giảm ảnh hưởng của nắng trôi. Báo cáo ΔP theo W và 100 × ΔP / P_TCT theo % khi mẫu số đủ lớn. Nếu độ chênh nằm trong bất định đo thì chưa đủ cơ sở chọn mã tốt hơn. Tính năng lượng mất trong cả lượt quét bằng tích phân của P_TCT(t) − P_quét(t). Khi ΔP dương và tương đối ổn định, thời gian bù năng lượng xấp xỉ max(0, E_mất) / ΔP. Ghi riêng điện năng của nguồn USB nếu đánh giá hiệu suất toàn hệ thống.

## 4. Biên thiết kế và bảo vệ

| Đại lượng | Căn cứ đã có | Cách sử dụng |
|---|---|---|
| Điện áp hở mạch | [Số đo tạm 13/12](../../panel-characteristics/tam-1/2026-12-13/tom-tat.md) cho 8,55 V một tấm, suy ra 34,2 V cho 4S. Nhiệt độ lúc đo chưa xác định. | 34,2 V không phải kết quả đo lạnh. [Kịch bản −10 °C và cộng 5%](4x4-phan-tich-phase-1.md#dự-phòng-điện-áp-và-dòng) cho 38,85 V để sàng lọc. Thay bằng dữ liệu tấm thật khi có. |
| Dòng điện | 2,60 A một tấm suy ra 10,4 A cho 4P. Giả định 2,7 A cho 10,8 A. Mô hình tham chiếu cho gần 11 A. | Thử độ nhạy +25% riêng cho bus, khóa và diode, lần lượt 13,75 A, 6,875 A và 6,775 A. Ba cực trị có thể thuộc ba ca khác nhau. Cập nhật sau khi đổi linh kiện. |
| Điện áp khóa | [Ứng suất tĩnh](4x4-stress.md) phụ thuộc chênh áp hai nút, có ca hở mạch đạt 17,10 V. | Tách VDS cục bộ khỏi điện áp đầu sạc. Kiểm cả xung do điện cảm dây và thời gian chuyển trước khi kết luận về dự phòng 60 V. |

**Vì sao giữ F1 và TVS ở trạng thái chờ?** Dòng ngắn mạch PV có thể gần dòng làm việc và dòng ngược giữa cột có thể không qua cầu chì tổng. Cần xác định nguồn, đường đi và năng lượng từng sự cố, kể cả phía bình. TVS phải chịu được điện áp làm việc khi lạnh và kẹp ở mức phù hợp với xung thực. TVS đầu dàn không bảo đảm giới hạn xung tại từng khóa. Chưa đủ dữ liệu để chọn mã, đặc tuyến cắt hoặc công bố bảo vệ đạt. [Phân tích bảo vệ](4x4-phan-tich-phase-1.md#tvs-và-xung-chuyển-mạch) và [P1-A/F](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) theo dõi phần còn thiếu. F1 trống làm hở đầu ra. Không nối tắt F1.

## 5. Từ sơ đồ đến bo mạch

| Lựa chọn | Lý do thiết kế | Bằng chứng cần đưa vào báo cáo |
|---|---|---|
| Sheet lặp cho chín khóa, tên theo ma trận | Giữ mạch các kênh nhất quán. Quy ước chung giúp lần từ vị trí bóng đến tấm, nút, bit và GPIO khi đo. | Một sơ đồ kênh, [bảng ánh xạ](phase3/switches.csv), kiểm từng bit và tái dựng 512 ma trận từ netlist thực. |
| Hai lớp đồng 2 oz, 1 oz dự phòng | Với cùng chiều dài và điện trở suất, R = ρL/(wt). Khi giảm độ dày còn một nửa cần tăng gấp đôi bề rộng để giữ R. Tiết diện đồng ảnh hưởng sụt áp, nhiệt và diện tích. | [Ví dụ P6](4x4-phase-4.md#dòng-sụt-áp-và-nhiệt) cho bus dài 100 mm, rộng 10 mm, dày 70 µm, 13,75 A, sụt 41,25 mV. Tính lại theo chiều dài, cổ đồng và lớp mạ thực. |
| Gate mặt trước, đường hồi source bên dưới | Thu nhỏ diện tích vòng kích, hạn chế cảm ứng từ đường dòng lớn. Từng cặp source có điện thế riêng. | Ảnh hai lớp đồng cùng tỷ lệ và số đo xung. Kiểm cả đoạn gần chân xuyên lỗ và vùng đổ đồng sau khi đi dây. |
| Cụm via và vùng đồng liên tục | Chia dòng khi chuyển lớp, giảm tập trung dòng ở một lỗ hoặc một cổ đồng. Pad, cầu chì, chân cọc và đầu nối module có thể thắt đường dòng. | Hình cắt tại điểm hẹp, thông số mạ của xưởng, sụt áp và nhiệt trên mẫu. DRC kiểm quy tắc hình học, chưa đánh giá được hết mật độ dòng. |
| Không tản rời, cọc theo mép bo | Tạo thêm không gian cho 32 dây và giảm chi tiết cơ khí. Dòng diode vẫn sinh nhiệt. Cần cân bằng diện tích đồng thoát nhiệt với kích thước bo. | Kiểm ca một diode và nhiều diode, đầu vít, lối dây, lỗ gá, anten, đầu USB, đầu đo và module thật. Hình 3D phải ghi rõ linh kiện gần đúng. |
| Điểm đo, ERC, DRC và thử từng khối | Tách lỗi logic, sai chân và lỗi vật lý. Kiểm một kênh trước để tránh lặp lỗi sang tám kênh khác. | Đối chiếu độc lập schematic, PCB và MATLAB. Ghi ngoại lệ, điều kiện đo và sai số. Chỉ sử dụng số lượng net, pad, kích thước và giá của đúng phiên bản. |

## 6. Phân bổ vào báo cáo

- **Chương 3–4** dùng đường I–V đã đo, lập luận 3S/4S, mô hình bóng, thứ tự bit và ca so TCT. Ví dụ [kết quả P6](4x4-ca-thu.md) 3,53–3,83% ở 13 V là trung bình đều 9 ca theo đường nóng, lấy mã tốt nhất trong 512 mã, chưa trừ quét. Chạy lại trước khi gán mức lợi cho bản ST.
- **Chương 5** trình bày yêu cầu điện, quyết định, phương án đã xét, giới hạn và phép kiểm cho từng khối. Tách hình P6 368 × 228 mm và bản thử so le 292 × 252 mm khỏi [layout R7](r7/layout-R7.pdf). Cả hai bản cũ đều dành chỗ cho tản. Không dùng diện tích hay dự toán cũ để công bố mức tiết kiệm của bản mới.
- **Chương 6–7** ghi trạng thái khởi động, điều kiện cho phép quét, hiệu chuẩn theo module, phép đo đồng bộ, kiểm nhiệt và so năng lượng với TCT. Lưu mã bo, BOM, cấu hình phần mềm, thời gian, điện áp bus, mẫu bóng, nhiệt độ và dữ liệu thô cho từng ca.
- **Phụ lục** đính kèm bảng pin, netlist, sơ đồ, BOM, phiếu thử và kết quả kiểm cùng phiên bản. Theo dõi phần chưa viết tại [task 10](../progress/undone/10-bao-cao-ket-qua.md).
