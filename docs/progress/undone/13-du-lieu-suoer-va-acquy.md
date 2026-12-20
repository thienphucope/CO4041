# Lấy dữ liệu từ bộ sạc Suoer và ắc quy

**20/12/2026.** [Mục 7.3 trong báo cáo](../../../report/final/report.pdf#page=55) đã trình bày đề xuất này cho cả hai phương án. Đoạn dùng chung mass và trừ hai giá trị VBUS bên dưới mô tả bản cũ ngày 18/12. Chưa xác minh phần cứng, chưa sửa bo và chưa thử truyền dữ liệu.

**Ưu tiên:** thấp, làm ở GĐ2 · **Phụ trách:** chưa phân công · **Ngày ghi:** 18/12/2026

**Đề xuất để cân nhắc, chưa chốt phần cứng.** Ưu tiên đo ngoài Suoer ST-S1230. Câu hỏi chính của thí nghiệm là **khi có bóng che, thuật toán tái cấu hình giúp tăng bao nhiêu Wh đi vào cọc bình so với giữ TCT, kể cả thời gian quét?** Đo thêm dòng xả để biết bình có phải bù tải trong lúc quét hay không. Wh đi qua cọc bình chưa cho biết số Wh lấy lại được sau tổn hao trong bình.

Yêu cầu gốc là “mở mạch sản phẩm để gắn đầu đo, lấy thông tin đưa lên IoT” ([ghi nhớ cuộc họp](../../info/qa2.md)). Nhóm đã mở máy. Qua [mặt trước](../../info/images/suoer-front.jpg) và [mặt sau](../../info/images/suoer-rear.jpg), chưa nhận diện được cổng xuất dữ liệu khi vận hành. Ảnh không loại trừ khả năng có tín hiệu trên W1. Chưa đo trực tiếp các pad.

| Thứ tự đề xuất | Kết quả cần kiểm | Điều kiện |
|---|---|---|
| 1. Trước khi có bo | Nhận bản tin giả, vẽ đồ thị, gửi bù sau khi mất mạng, không đếm trùng | ESP32-S3 hoặc bộ phát bản tin thử, MQTT và ThingsBoard |
| 2. Khi có bo mẫu | V, A, W, Wh phía PV, mã lệnh, thời điểm quét, chênh lệch W và % so với TCT | Kiểm [PA1](../../pcb/pa1/README.md) hoặc [PA2](../../pcb/p10/README.md), INA228 PV và firmware |
| 3. Khi có khối đo bình | Áp tại cọc, chiều dòng, Ah và Wh hai chiều, Wh ròng mỗi lượt, nhiệt độ hai vỏ | Thêm INA228 và shunt, nguồn DC–DC cách ly, ISO1640 và hai đầu DS18B20. Đối chiếu từng kênh |
| 4. Sau hiệu chuẩn | SoC, giai đoạn sạc và thời gian còn lại dưới dạng ước lượng | Dung lượng thực, mốc đầy, lịch sử dòng và dữ liệu đối chứng. Tách LOAD nếu cần hiệu suất bộ sạc |

SoH, dự báo sản lượng và đọc dữ liệu nội bộ qua W1 là hướng nghiên cứu thêm. Phần thử đầu tiên không phụ thuộc vào W1.

Tra nhanh [những gì lấy được khi đo ngoài](#những-gì-lấy-được), [khối đo đề xuất](#khối-đo-đề-xuất), [thử nghiệm TCT](#so-sánh-với-tct), [sáu tính năng demo](#sáu-tính-năng-demo) và [việc cần làm](#việc-cần-làm). GĐ1 dừng ở thiết kế và mô phỏng. Những giá trị minh họa dưới đây chưa phải kết quả thử bo.

[Task 03](03-xac-nhan-thong-so.md#mở-bộ-sạc-suoer-để-đo-gì-30102026) lưu câu hỏi ban đầu về đầu đo bên trong. Phương án dưới đây ước lượng giai đoạn sạc từ số đo ngoài, còn chờ đối chứng trên máy thật.

## Thông tin tìm trên mạng

- Đợt khảo sát ban đầu tìm được trang người bán. [Đối chiếu catalogue Suoer của nhóm](../../pcb/4x4-phan-tich-phase-1.md#điều-kiện-ghép-suoer-và-bình) bổ sung thông số dòng ST-S. Chưa có sơ đồ mạch hoặc tài liệu giao tiếp xác nhận đúng phiên bản đang cầm.
- Nhà sản xuất là Foshan Suoer Electronic Industry (佛山硕尔电子实业), theo trang Alibaba [3].
- Không trang nào nhắc tới RS485, UART, Bluetooth hay Wi-Fi. Trang [2] ghi kiểu điều khiển từ xa duy nhất là remote hồng ngoại.
- Link datasheet trên [1] trỏ tới `avethailandgroup.com`, nhưng tên miền này không phân giải được (18/12/2026).

Thông số giữa các trang không khớp nhau:

| Thông số | [1] hub360 | [2] tronic.lk | [3] Alibaba (theo kết quả tìm kiếm) |
|---|---|---|---|
| V_PV tối đa | 50 V | Voc 36 V | 24 V |
| P_PV tối đa | — | 300 W | 450 W |
| Áp sạc | Float 13,7 V | 14,2 / 14,5 / 15,2 V | 14,6 V (B03) |
| Cắt tải / nối lại | 10,7 V / 12,6 V | — | — |
| USB | — | 2 × 5 V 1 A | 5 V 2 A |
| Tự tiêu thụ | ≤ 10 mA | — | — |
| Bù nhiệt | −3 mV/°C/cell | — | — |
| Kích thước | 188 × 90 × 48 mm, 350 g | — | 125 × 86 × 34 mm |

Trang Alibaba trả về nội dung rỗng khi đọc trực tiếp, nên cột [3] lấy theo tóm tắt kết quả tìm kiếm. Hệ số bù nhiệt −3 mV/°C/cell khớp với hệ số nạp của cell axit-chì trong [5]. Đọc nhãn trên vỏ để chốt V_PV tối đa, vì dàn 4 × 4 có Voc 4S tới 34,2 V ([log PCB](../../pcb/4x4-project-log.md), mục 4).

## Bo mạch bên trong

Ảnh: [mặt trước](../../info/images/suoer-front.jpg) · [mặt sau](../../info/images/suoer-rear.jpg). Bảng dưới đây nhận diện qua ảnh, chưa đo.

| Vị trí | Ký hiệu đọc được | Có lẽ là | Lấy được gì |
|---|---|---|---|
| R28, R29 | Hai điện trở R001 cạnh dãy cọc vít, gần K2 và K3 | Có thể là shunt 1 mΩ, chưa xác định mỗi con thuộc nhánh nào | Ở 2,5 A chênh áp chỉ 2,5 mV. Muốn dùng phải truy đường đồng, đo vi sai và hiệu chuẩn hai chiều |
| U8, cạnh hai shunt | IC 8 chân, mã mờ | Có thể khuếch đại hoặc so sánh dòng | Chưa biết đầu ra tuyến tính hay chỉ báo vượt ngưỡng. Chưa đủ căn cứ nối vào ADC |
| U1 | ICF LM358S | Op-amp đo hoặc đệm | Chưa rõ chức năng |
| Gần cọc PV | Opto CT 817C, varistor VSR1 | Cách ly hoặc dò áp | Chưa rõ |
| MCU | Không đọc được mã | Có thể bị LCD che | Chưa thể suy chân từ ảnh |
| LCD | Hai hàng 7 và 6 mối hàn, nhiều đường mảnh chạy riêng ở mặt sau | Có thể là LCD đoạn điều khiển trực tiếp | Chưa thấy bus nối tiếp rõ ràng. Dùng ảnh màn hình kèm mốc thời gian để đối chứng trước khi cân nhắc giải mã |
| W1, mặt sau | Cụm 5 pad trong khung trắng giữa hai hàng chân LCD, một pad vuông | Có thể dùng để kiểm tra hoặc nạp tại xưởng | Không thấy nhãn TX/RX, chưa biết chân nguồn, mass, mức logic hay giao thức |
| Mặt sau, phía cọc vít | Dải xám che phần lớn vùng công suất | Có thể che MOSFET và đường đồng | Chưa xác định được gate/source. Ưu tiên quan sát PWM ở cọc ngoài |
| U4, cuộn 330, D4 SS34 | — | Mạch hạ áp 5 V cho USB | Không có |
| Q8, U7 | SOT-223 (BCP5x), SOT-23 | Nguồn nuôi MCU | Không có |
| K1–K3 | — | Ba nút bấm | — |

Chữ in trên bo cạnh cổng USB là "ST-S102…" (ký tự cuối bị khuất), không phải ST-S1230. Có lẽ hãng dùng chung bo cho nhiều model. Mặt sau còn một pad ghi `JVCC`.

**Có đáng dò bên trong?** Chỉ ưu tiên W1 nếu cần thông tin độc quyền như mã lỗi hoặc trạng thái do chính firmware báo. JVCC ở sát mép bo, không có bằng chứng đây là chân dữ liệu. Hai cổng USB-A cũng chưa có bằng chứng xuất dữ liệu vận hành. R28/R29 và U8 đáng khảo sát khi cần đối chiếu dòng nội bộ, nhưng vẫn phải đo tại bình để biết tổng dòng qua mọi nhánh.

Nếu khảo sát W1, nhận diện mốc điện khi đã ngắt các nguồn và kiểm hết điện áp dư. Sau đó chỉ quan sát thụ động bằng đầu đo cách ly phù hợp, kiểm mức áp trước khi chọn thiết bị thu. So lúc khởi động, đổi màn hình và thay đổi dòng sạc. Chỉ tiếp tục nếu có khung tín hiệu lặp lại, tương quan với số đo độc lập. Nếu chỉ có xung lúc bật máy hoặc chưa xác định được mốc điện, dừng ở đó. Không cấp nguồn, phát lệnh hay nối trực tiếp USB–UART vào W1 theo suy đoán.

## Những gì lấy được

**Với kênh PV trên PA1 hoặc PA2**, nhóm có thể theo dõi đầu ra dàn PV và các lệnh tái cấu hình. **Thêm khối đo bình** mới biết bao nhiêu điện thực sự đi vào hoặc ra khỏi ắc quy. **Thêm kênh LOAD** nếu cần tách phần điện cấp tải. Cả ba mức đều có thể triển khai từ bên ngoài Suoer.

### Đo trực tiếp và ghi từ ESP32

| Đại lượng | Cách lấy | Giới hạn khi diễn giải |
|---|---|---|
| Điện áp (V), dòng điện (A) của dàn PV | INA228 qua J51, J3.6 đo áp sau F1 và trước shunt | Đo tổng dàn. Không xác định được dòng riêng từng diode hay từng tấm |
| Mã cấu hình, thời điểm quét, lý do đổi hoặc giữ mã | ESP32-S3 ghi tên dàn, mã và thời điểm từng cửa sổ. SP = 0, TCT = 15 trên PA1 hoặc 511 trên PA2 | Mã lệnh chưa xác nhận từng MOSFET đã đóng đúng |
| Điện áp bình, dòng hai chiều | Đo trực tiếp tại hai cọc và qua shunt sát cực âm | Dòng dương đi vào bình, âm đi ra. Dòng ròng không cho biết riêng dòng Suoer cấp tải |
| Nhiệt độ | Hai DS18B20 [13] gắn cách điện, tiếp xúc nhiệt với vỏ bình và vỏ Suoer | Ghi vị trí gắn. Đây là nhiệt độ bề mặt. Cảm biến trong INA228 chỉ đo nhiệt độ IC |
| Điện áp và dòng tại LOAD (tùy chọn) | Đo vi sai LOAD+ với LOAD−, đo dòng trên nhánh tải | Không mặc định LOAD− là BAT−. Có áp chưa chắc có dòng. Nếu tải mắc trực tiếp vào bình, đo tại nhánh đó |

### Tính từ số đo và nhật ký

| Chỉ số IoT | Cách tính và điều kiện |
|---|---|
| Công suất PV, công suất nạp/xả và công suất tải (W) | Dùng các cặp V, I của từng nhánh trong cùng cửa sổ. Chỉ báo W tải khi có kênh đo tải |
| Sản lượng PV (Wh), điện lượng (Ah) và điện năng nạp/xả (Wh) | Tích phân theo thời gian thực. Lưu riêng từng chiều, tổng ròng, tổng ngày và từng lượt thử theo [công thức firmware](#cách-tính-trong-firmware) |
| Thời gian nạp, xả và nghỉ | Cộng thời lượng hợp lệ theo chiều dòng bình. Tách thời gian mất mẫu, không cộng vào thời gian nghỉ |
| Số lần quét và đổi cấu hình | Đếm lượt quét theo mã lượt. Đếm riêng lần đổi mã vận hành sau khi quét, tránh tính mỗi mã thử là một lần đổi cấu hình cuối cùng |
| Công suất tăng (W, %), điện năng tăng (Wh, %) | So với TCT theo [hai phép thử riêng](#so-sánh-với-tct). Tính cả thời gian quét khi so Wh |
| Hiệu suất Suoer (%) | Chỉ tính khi đo đủ các đường năng lượng vào và ra trong cùng khoảng thời gian. Nếu thiếu dữ liệu tải, hiển thị riêng Wh PV và Wh tại bình |
| Cảnh báo do ESP32 tạo | So sánh dòng, áp, nhiệt độ với ngưỡng đã xác minh. Ghi riêng lỗi cảm biến và mất dữ liệu |

### Ước lượng và giới hạn

| Có thể suy ra | Cần gì để tin cậy |
|---|---|
| Bình đang nạp, xả hoặc nghỉ. PV đang cấp công suất cho Suoer | Hiệu chỉnh điểm 0 và chiều dòng. Xét từng nhánh độc lập vì bình có thể xả bù dù PV đang phát điện |
| Có điện tại LOAD, tải đang tiêu thụ | Xác nhận bằng áp và dòng ngay tại nhánh tải. Chưa biết lý do mất điện chỉ từ hai số đo này |
| Tần số PWM (Hz), tỉ lệ dẫn (%) và giai đoạn Bulk, Absorption, Float | Nhận diện chu kỳ và cạnh xung trên dạng sóng ngoài, kiểm với áp bình và dòng nạp. Khi không thấy chu kỳ rõ thì để trống tần số |
| SoC, thời gian dùng còn lại, thời gian tới khi đầy | Cần mốc SoC, dung lượng thực và lịch sử dòng. Dự báo thời gian chỉ có ý nghĩa khi tải hoặc nắng tương đối ổn định |
| Điện trở trong và SoH | Theo dõi ΔV/ΔI ở cùng điều kiện. Muốn đánh giá SoH theo dung lượng cần [thử riêng](#ước-lượng-soh) |

**Giới hạn của phép đo ngoài.** Chỉ đo tại các cọc thì chưa thể biết chính xác mã lỗi nội bộ, trạng thái firmware, SoC do Suoer tự tính nếu có hay nguyên nhân cụ thể gây ngắt sạc hoặc tải. Các cảm biến ngoài cũng không đo được nhiệt độ chip và MOSFET trong máy hay điện áp từng cell trong bình. Có thể chụp màn hình LCD để đối chiếu các thông tin máy hiển thị. Cảnh báo của nhóm và nhãn giai đoạn ước lượng cần ghi rõ nguồn trên dashboard.

### Nhận diện trạng thái từ bên ngoài

Tách **chiều dòng bình** khỏi **giai đoạn sạc ước lượng**. Ví dụ Suoer vẫn cấp công suất khi có nắng nhưng tải lấy nhiều hơn, bình đang xả bù. Chọn vùng dòng gần 0 theo sai số đo sau hiệu chuẩn, dùng ngưỡng vào/ra khác nhau và yêu cầu trạng thái kéo dài qua nhiều cửa sổ để tránh nhảy nhãn.

| Biểu hiện qua nhiều cửa sổ | Nhãn đề xuất | Cần loại trừ |
|---|---|---|
| Dòng bình lớn hơn vùng nhiễu, nhỏ hơn vùng âm hoặc ở trong vùng gần 0 | `charging`, `discharging` hoặc `idle` tương ứng | Lệch điểm 0, đảo chiều shunt, bỏ sót nhánh tải |
| PV có công suất, dòng nạp rõ, áp bình tăng dưới mức điều áp, khóa dẫn phần lớn thời gian | `bulk_est` | Thiếu nắng cũng có thể khiến khóa dẫn liên tục |
| Áp giữ gần mức hấp thụ, dòng nạp giảm dần và có điều tiết PWM | `absorption_est` | [Ảnh mặt máy](../../info/images/charger.jpg) ghi B01 14,3 V. Cần đo xem máy có giữ mức này hay không |
| Sau giai đoạn trên, áp ổn định ở mức duy trì thấp hơn, dòng nạp nhỏ | `float_est` | 13,7 V chỉ là mốc người bán [1]. Mây che hoặc tải đổi cũng có thể làm dòng giảm |
| Công suất PV gần 0 | `pv_low` | Có thể tối, bị che, đầy bình hoặc hở mạch. Không kết luận ban đêm chỉ từ một mẫu |
| Thiếu mẫu, đang chuyển mã hoặc dấu hiệu mâu thuẫn | `unknown` | Không giữ nhãn cũ như thể vừa đo |

**Đo PWM.** Đối chiếu dạng sóng V(PV−) − V(BAT−) bằng đầu đo vi sai cách ly phù hợp với dòng PV và áp PV cùng thời điểm, theo [task 03](03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động). Khi dẫn có thể thấy dòng PV tăng và áp PV gần áp bình. Khi ngắt có thể thấy dòng về gần 0 và áp PV tiến tới Voc. Nếu phân biệt được hai mức, tính `duty = tổng thời gian dẫn / thời gian quan sát` qua nhiều chu kỳ. Không gán duty từ dòng trung bình. Chỉ dùng INA228 để ước lượng duty nếu tốc độ chuyển đổi, đọc và sai lệch pha đã được kiểm chứng. Có thể thử chế độ chuyển đổi ngắn, tắt lấy trung bình trong lúc khảo sát.

Đã cân nhắc opto PC817 giữa hai cực âm để nhận biết cạnh xung. Nhánh này có thể dẫn dòng vòng qua khóa, chịu phân cực ngược và làm lệch thời điểm cạnh. Chưa chọn linh kiện hay trị số, chưa đưa vào phương án cơ bản.

**Đo công suất.** Tính trung bình của tích V và I cùng thời điểm trên cửa sổ bao trọn nhiều chu kỳ PWM. Nhân hai giá trị trung bình có thể sai lớn. INA228 chuyển đổi lần lượt, cần đối chiếu với thiết bị đo đồng bộ ở nhiều duty trước khi dùng để xếp hạng. [Chương 06](../../../report/final/chapters/06-dieu-khien-firmware.tex) dự kiến chờ 10 ms và đo 20 chu kỳ. Tần số 1 kHz trong ví dụ chưa phải số đo của máy. Giữ cả năng lượng trong lúc chuyển mã khi tính tổng lượt thử.

## SoC và SoH

**SoC** (State of Charge) cho biết bình đang còn bao nhiêu điện, lên xuống mỗi ngày. **SoH** (State of Health) cho biết bình đã lão hóa tới đâu so với lúc mới, giảm chậm theo tháng, theo năm.

### Ước lượng SoC

1. **Đếm Ah** từ dòng pin hai chiều. Năng lượng lấy ra luôn ít hơn năng lượng nạp vào [4], nên cần hiệu suất nạp. Chưa có nguồn cho con số này với ắc quy XUPAI; tự đo bằng Ah xả chia Ah nạp qua một chu kỳ đầy tới đầy.
2. **Đồng bộ về 100%** khi điện áp đạt điều kiện đầy và dòng nạp giảm dưới ngưỡng cuối sạc đủ lâu [15]. Hiệu chuẩn cả ba điều kiện cho bình thực. Dòng nhỏ lúc thiếu nắng hay một nhãn `float_est` đơn lẻ chưa đủ.
3. **Hiệu chỉnh bằng áp hở mạch (OCV)** khi bình nghỉ. Theo [4], bình phải nghỉ ít nhất 4 giờ, hãng khuyên 24 giờ. Bảng BCI trong [4], đo ở 26 °C sau 24 giờ nghỉ, cho ắc quy khởi động có antimon:

   | SoC | 100 % | 75 % | 50 % | 25 % | 0 % |
   |---|---|---|---|---|---|
   | OCV 12 V | 12,65 V | 12,45 V | 12,24 V | 12,06 V | 11,89 V |

   XUPAI 6-DZF-20 là loại khác (bình xe điện), nên dùng đường cong của hãng nếu tìm được. [4] cũng lưu ý OCV cao hơn thực tế ngay sau khi sạc (điện tích bề mặt) và với bình hợp kim canxi.
4. Tải tĩnh chạy suốt đêm thì bình hiếm khi được nghỉ. Muốn hiệu chỉnh OCV, cần một khoảng tắt tải theo giờ. [4] khuyên hiệu chỉnh định kỳ để số đếm khớp với bình thật.

### Cách tính trong firmware

Dùng V, A, W và khoảng thời gian thực `dt_h` tính theo giờ. Tích phân tại ESP32 từ các mẫu đã kiểm tra, trước khi gom bản tin. Với dòng đã hiệu chỉnh điểm 0 và quy ước nạp dương, xả âm, tính từng bước như sau.

```text
p_bat_w       = v_bat_v × i_bat_a
dAh_in        = max( i_bat_a, 0) × dt_h
dAh_out       = max(-i_bat_a, 0) × dt_h
dWh_in        = max( p_bat_w, 0) × dt_h
dWh_out       = max(-p_bat_w, 0) × dt_h
Wh_net        = tổng Wh_in − tổng Wh_out
SoC_mới (%)   = SoC_cũ (%) + 100 × (η_Ah × dAh_in − dAh_out) / C_thực_Ah
```

`η_Ah` là hiệu suất theo điện lượng, không dùng hiệu suất Wh thay vào. Giới hạn giá trị hiển thị trong 0–100%, lưu lần đồng bộ và báo mất đồng bộ khi mất mẫu dài. Nếu chưa có mốc ban đầu thì chỉ hiển thị Ah kể từ khi đo. INA228 có CURRENT và CHARGE có dấu, còn POWER và ENERGY không dấu [8, mục 7.6]. Một số đếm ENERGY duy nhất không tách được Wh nạp và xả. Nếu dùng INA226, ESP32 tự tích phân. Kiểm cả tràn bộ đếm và reset.

**Thời gian còn lại.** Khi xả ổn định, ước lượng `t_h = C_thực_Ah × (SoC_% − SoC_dừng_%) / (100 × I_xả_trung_bình_A)` cho SoC cao hơn ngưỡng dừng. Ví dụ lý tưởng 20 Ah, còn 75%, tải 2 A, giả sử dùng tới 0% thì được 7,5 giờ. Nếu giữ dự phòng 25% thì còn 5 giờ theo cùng mô hình. Đây là ví dụ tính, không phải khuyến nghị xả sâu. Dùng dung lượng ứng với tốc độ xả, nhiệt độ và ngưỡng cắt thực. Với tải công suất cố định, dòng thay đổi theo áp, nên cập nhật dự báo theo cửa sổ trượt. Ẩn dự báo khi đang nạp, dòng gần 0 hoặc chưa biết SoC.

**Thời gian tới khi đầy.** Khi dòng nạp tương đối ổn định và SoC đã đồng bộ, có thể thử `t_h ≈ C_thực_Ah × (100 − SoC_%) / (100 × η_Ah × I_nạp_trung_bình_A)`. Đây là phép ngoại suy theo dòng hiện tại. Khi vào giai đoạn hấp thụ, dòng thường giảm nên dự báo có thể ngắn hơn thực tế. Ẩn dự báo khi nắng biến động, dòng nhỏ hoặc chưa có dữ liệu đối chứng cho giai đoạn cuối. Ghi sai lệch so với thời điểm xác nhận đầy trước khi đưa lên demo.

### Ước lượng SoH

- **Dung lượng là chỉ số sức khỏe chính** [7]. SoH = dung lượng đo được / dung lượng danh định. Ví dụ bình 20 Ah còn xả được 16 Ah thì SoH ≈ 80 %.
- **Cách đo.** Chỉ thử khi có quy trình của hãng cho đúng bình. So sánh Ah xả ở cùng điều kiện đầy ban đầu, dòng, nhiệt độ và điện áp kết thúc như phép định mức 20 Ah. Không mặc định điểm cắt LOAD của Suoer trùng điểm dừng thử dung lượng. Nếu điều kiện khác, ghi “Ah dùng được trong ca thử”. Hạn chế xả sâu. Theo [7], hai lần đo trên cùng một bình có thể lệch tới ±15 %.
- **Mốc thay bình:** DOE-HDBK-1084-95 dẫn ANSI/IEEE Std 450 khuyên thay khi dung lượng dưới 80 % định mức [10]. Đây là tiêu chuẩn cho ắc quy tĩnh, bản cũ; chưa kiểm bản IEEE 450-2020.
- **Điện trở trong không dùng làm SoH chính.** Theo [6], điện trở trong của ắc quy axit-chì hiện đại gần như không đổi suốt phần lớn tuổi thọ và không phản ánh dung lượng. Nó chỉ tăng rõ khi bình đã gần hỏng. Vẫn có thể theo dõi xu hướng từ lúc bình mới, đo ở cùng SoC và nhiệt độ, bằng ΔV/ΔI tại các bước dòng có sẵn (lúc khóa sạc chuyển trạng thái, lúc bật tắt tải).
- Trong GĐ2 chỉ làm được phương pháp và số mốc, chưa chứng minh được xu hướng lão hóa.

## Vấn đề khi đặt INA pin trên dây BAT−

Bản ngày 18/12 từng đề xuất lấy PV− làm mốc cho cả hai module và trừ hai số đo VBUS. [Mục 7.3 hiện tại](../../../report/final/chapters/08-iot-suoer.tex) đã thay cách này vì hai lý do sau.

1. **Áp pin bị lệch.** Hai số đo VBUS không lấy cùng lúc, nên lệch khi Suoer băm xung. OCV và điện trở trong lại cần áp pin chính xác tới vài chục mV.
2. **Điện áp đầu vào có thể âm so với PV−.** Nếu hai cực dương cùng thế, bỏ qua sụt áp dây thì `V(BAT−) − V(PV−) ≈ V_PV − V_bình`. Khi thiếu sáng hoặc ban đêm, hiệu này có thể âm. Biên độ thực chưa đo. INA226 có giới hạn tuyệt đối áp chung −0,3…40 V [9]. INA228 có dải làm việc áp chung −0,3…85 V và VBUS 0…85 V [8]. Không dựa vào khả năng đo dòng hai chiều để suy ra IC chịu được điện áp âm vài volt so với GND. [Log PCB, mục 5](../../pcb/4x4-project-log.md) mới xét trường hợp ban ngày khi khóa ngắt (PV− thấp hơn BAT−).

**Đề xuất để thử cả ngày lẫn đêm.** Đặt INA phía bình trong miền riêng, đo trực tiếp tại cọc bình và cách ly cả nguồn lẫn I²C với phía PV. Tham khảo [các khối cách ly đã xét ở P6](../../pcb/4x4-nguon-do.md). Cần kiểm liên kết VBUS trên module thực trước khi đấu.

### Khối đo đề xuất

Sơ đồ chức năng để cân nhắc, chưa phải sơ đồ đấu chân. Cả PA1 và PA2 nối GND_LOGIC với PV− tại NT1. [Kết quả đo khi mất nguồn](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) cho thấy GND USB Suoer thông BAT−, PV− không thông BAT−. Kết quả này phù hợp với cấu trúc chung dương, chưa chứng minh khóa đang hoạt động ra sao.

```text
Đường công suất
PV 3×3 hoặc 4×4 → PA1 hoặc PA2 → shunt PV → cọc PV của Suoer
                                          cọc BAT ↔ khối đo bình ↔ XUPAI 12 V 20 Ah
                                         cọc LOAD → đo tải tùy chọn → tải

Đường dữ liệu
INA228 PV ─── I²C ─────── ESP32-S3 ─── Wi-Fi → MQTT → ThingsBoard
INA bình ──── ISO1640 ───────┤
2 đầu đo nhiệt vỏ ── 1-Wire ─┘

Miền PV   · USB 5 V độc lập → ESP32-S3 và đo PV, GND_LOGIC = PV−
Miền bình · nguồn qua DC-DC cách ly → INA bình và phía bình của ISO1640
```

| Phần bổ sung | Số lượng | Cách chọn và kiểm tra |
|---|---:|---|
| INA228 hoặc INA226 và shunt hai chiều | 1 bộ | Ưu tiên INA228 nếu muốn cùng họ với PV. INA226 đủ cho phương án đo bình nếu thỏa dải đo. Chọn shunt theo dòng lớn nhất cả hai chiều, sụt áp I×R, nhiệt I²R, dải ADC và dòng chịu được của đầu nối. Chưa chốt R005 cho bình |
| ISO1640 [11] | 1 | Cách ly SDA/SCL, kiểm nguồn và điện trở kéo lên từng phía. Nếu chung bus, đặt địa chỉ khác INA PV (dự kiến 0x40), ví dụ 0x41 nếu module hỗ trợ. Có thể dùng bus riêng |
| Bộ DC-DC cách ly | 1 | Kiểm điện áp, dòng, nhiễu và cách ly khi nối cả máy nạp. Nếu dùng ALERT thì cách ly thêm đường này hoặc đọc bằng I²C |
| DS18B20 [13] | 2 | Ghi ID từng đầu 1-Wire theo vị trí. Đầu đo và vỏ kim loại phải cách điện với cả hai thiết bị, tránh tạo cầu nối mass qua dây cảm biến |
| Kênh đo tải | Tùy chọn | Chọn riêng theo điểm đặt tải, dải dòng và điện thế LOAD−. Không nối tắt chức năng cắt tải của Suoer |

**Đặt shunt.** Lấy cực âm thực của bình làm mốc cho khối đo cách ly, VBUS đo về cực dương thực qua đường đo được bảo vệ. Đặt shunt giữa cực âm bình và đường về hệ thống. Mọi dòng công suất vào/ra bình, kể cả tải nối trực tiếp nếu có, phải đi qua shunt [12]. Giữ nguyên cặp LOAD của sạc. Kiểm liên kết sẵn có giữa VBUS và IN± trên module trước khi chọn đo phía âm. Nếu module nối cứng hai điểm này, chọn loại có VBUS độc lập hoặc thiết kế lại vị trí đo. Không đấu BAT+ vào đường shunt âm qua cầu nối của module. Kiểm áp IN± so với mốc cục bộ cả khi xả và khi có xung.

**Giữ hai miền mass tách biệt.** Không dùng USB Suoer để cấp ESP32-S3 trên hai bo. Kiểm đường về qua USB máy tính, nguồn bàn, thiết bị đo, dây cảm biến và các chân phụ. Nối PV− với BAT− có thể tạo đường vòng qua khóa sạc. Khi chưa kiểm xong, thử bằng nguồn giới hạn dòng và thiết bị đo cách ly thích hợp.

**Trước khi ghép đủ dàn**, đối chiếu [điều kiện ghép Suoer và bình](../../pcb/4x4-phan-tich-phase-1.md#điều-kiện-ghép-suoer-và-bình). Catalogue nhóm tra gợi ý 100–150 Ah, trong khi [XUPAI SUPER-30 6-DZF-20](https://xupai.vn/san-pham/ac-quy-super-30-6-dzf-20/) là 12 V 20 Ah. Mức 30 A ghi trên sạc không xác định dòng nạp cho phép của bình. Cần xác minh giới hạn dòng, áp, nhiệt, cách giới hạn dòng độc lập và bảo vệ dây gần cực dương. Cảnh báo trên IoT không thay thế bảo vệ phần cứng. Cả hai bo đều chưa được duyệt ghép dàn.

## So sánh với TCT

**Trong một lượt quét**, đo TCT ở đầu và cuối, nội suy công suất tham chiếu tại thời điểm đo mã ứng viên theo [thuật toán chương 06](../../../report/final/chapters/06-dieu-khien-firmware.tex). Lưu mã cũ, mã thử, mã chọn, thời gian, công suất, ngưỡng quyết định và lý do giữ/đổi. Tính `gain_p_pct = 100 × (P_chọn − P_TCT_ref) / P_TCT_ref`. Nếu tham chiếu quá nhỏ so với nhiễu, ánh sáng thay đổi mạnh hoặc thiếu cửa sổ hợp lệ, đánh dấu chưa so sánh được. Không dùng mức tăng tức thời để suy ra Wh của cả ngày.

**Giữa hai chế độ**, so A giữ TCT với B chạy thuật toán trên cùng một dàn. Dùng mã 15 cho PA1 và 511 cho PA2. Xen kẽ A/B rồi B/A, lặp lại với cùng kiểu che, thời lượng, tải, SoC ban đầu, nhiệt độ và điều kiện chiếu sáng tương đương. Ghi bức xạ hoặc tín hiệu tấm tham chiếu nếu có. Ghi rõ khi bộ sạc đang hạn chế dòng do bình gần đầy. Nếu nắng hay tải thay đổi nhiều, tách riêng ca đó. Tính từ đầu tới cuối, kể cả lúc quét, chờ ổn định và quay về SP. Nếu đã tích phân toàn lượt thì không trừ tổn thất quét lần nữa.

| Ví dụ giả định, mỗi lượt 2 giờ | A · TCT cố định | B · Thuật toán |
|---|---:|---:|
| Công suất PV trung bình | 80 W | 95 W |
| Điện năng PV | 160 Wh | 190 Wh |
| Wh nạp qua cọc bình | 140 Wh | 165 Wh |
| Wh xả qua cọc bình | 5 Wh | 8 Wh |
| Wh ròng tại bình | 135 Wh | 157 Wh |

Trong ví dụ, Wh nạp tăng 25 Wh, tức `100 × (165 − 140) / 140 = 17,86%`. Sau khi tính phần xả bù, mức tăng ròng là 22 Wh, tương ứng 16,30%. Nếu mốc A bằng 0, âm hoặc quá nhỏ, báo chênh lệch Wh và không báo phần trăm. Lưu số lượt lặp, độ phân tán, sai số đo và phần thời gian mất mẫu.

**Hiệu suất Suoer** cần mốc đo ngay cọc vào, ra của sạc và cùng khoảng thời gian. Khi chỉ có PV cấp điện, bình chỉ nạp, không dùng USB và mọi tải đi qua LOAD, có thể ước lượng `η = (Wh_ra_BAT + Wh_ra_LOAD) / Wh_vào_PV`. Nếu bỏ qua LOAD hoặc dùng số đo ở xa cọc, ghi rõ nhánh và sụt áp chưa tính. Khi bình cũng cấp tải, báo riêng từng dòng năng lượng và tách cửa sổ theo chiều dòng. Không gọi tỉ số Wh nạp bình / Wh PV là hiệu suất sạc trong mọi chế độ.

## Dữ liệu IoT

Đề xuất ESP32-S3 gửi qua Wi-Fi bằng MQTT tới ThingsBoard [14]. Tách tốc độ lấy mẫu điện, nhịp gửi số liệu và nhịp quyết định quét. Có thể gửi bản tổng hợp mỗi **5 giây**, gửi thêm sự kiện sau lượt quét, đổi mã, đổi trạng thái hoặc có cảnh báo. Mốc kiểm tra công suất **15 phút** trong chương 06 là dự kiến cho thuật toán, không phải chu kỳ ghi dữ liệu. Ghi từng cửa sổ thử mã vào log cục bộ để tránh Wi-Fi làm chậm phép đo.

### Tín hiệu và nhịp ghi

| Đại lượng | Nguồn và nhịp ghi dự kiến | Cách đối chiếu |
|---|---|---|
| PV và bình, mỗi bên V, A và W | Hai INA228, cửa sổ chung 20 chu kỳ khi nhận diện được PWM. Ví dụ 20 ms ở 1 kHz | Đo áp tại đúng điểm lấy mẫu, kiểm dòng 0 và hai chiều ở bình. Đối chiếu công suất với máy đo đồng bộ ở nhiều mức PWM |
| Điện năng PV, nạp, xả và ròng (Wh) | ESP32-S3 cộng theo thời gian thực của từng khoảng hợp lệ, kể cả lúc quét | Đối chiếu máy đo Wh từ đầu đến cuối lượt, kiểm tỷ lệ thời gian có mẫu |
| Nhiệt độ vỏ Suoer và vỏ bình (°C) | DS18B20 mỗi giây, phân biệt bằng mã đầu đo | So với nhiệt kế cùng vị trí |
| Mã lệnh, thời gian quét (ms), chênh lệch W và % | Ghi từng mã thử, gửi sự kiện sau quét hoặc khi đổi mã | So GPIO với bảng mã, tính lại mốc TCT từ hai cửa sổ trước và sau |

Chưa đo tần số PWM và tốc độ đọc thực tế của hai kênh. Khi không thấy PWM, vẫn theo dõi dòng bình và để trống tần số. Gửi bản tổng hợp mỗi 5 giây, tách sự kiện khỏi bản tin định kỳ. Chỉ gửi trường có nguồn hợp lệ. Khi chưa lắp cảm biến bình, không hiển thị dòng bình bằng 0.

### Bản tin thử

Ví dụ giả định dưới đây dùng PA2 ở cuối lượt B, toàn bộ lượt nằm trong cùng ngày. Gửi tới `v1/devices/me/telemetry`. Trường `ts` là Unix mili giây. Điện áp và dòng là giá trị trung bình cửa sổ, công suất tính riêng từ các cặp mẫu. Các bộ đếm `day` tính từ đầu ngày theo múi giờ thí nghiệm.

```json
{
  "ts": 1797562800000,
  "values": {
    "array_id": "PA2", "run_id": "demo-B-01", "seq": 42, "window_ms": 5000,
    "pv_v": 15.2, "pv_a": 6.8, "pv_w": 103.4, "pv_wh_day": 425, "pv_wh_run": 190,
    "bat_v": 13.5, "bat_a": 4.2, "bat_w": 56.7,
    "bat_ah_in_day": 15.0, "bat_ah_out_day": 2.0,
    "bat_wh_in_day": 202.5, "bat_wh_out_day": 24.5,
    "bat_wh_in_run": 165, "bat_wh_out_run": 8, "bat_wh_net_run": 157,
    "bat_case_c": 32, "suoer_case_c": 41,
    "bat_state": "charging", "charge_stage_est": "bulk_est",
    "soc_est_pct": 78, "soc_synced": true,
    "mode": "auto", "code_cmd": 233, "ref_code": 511,
    "scan_id": 7, "sample_valid": true, "coverage_pct": 100
  }
}
```

Để thử PA1, đặt `array_id` là `PA1`, chọn `code_cmd` trong 0–15 và đặt `ref_code` là 15. Kiểm tra mã theo [bảng PA1](../../pcb/pa1/states.csv) hoặc [bảng PA2](../../pcb/phase3/states.csv). Hậu tố `run` chỉ số cộng dồn trong lượt, lấy số cuối theo thời điểm đo. Không cộng các bản tin liên tiếp với nhau. Ví dụ trên minh họa bộ đếm của lượt B trong bảng Wh.

Chỉ gửi `soc_est_pct` sau khi đồng bộ mốc nạp, và `charge_stage_est` sau khi kiểm chứng cách nhận diện. Trường tùy chọn gồm `pwm_hz`, `duty_pct`, `load_v`, `load_a`, `load_w`, `remaining_h_est` và `soh_capacity_pct`. Chỉ gửi khi có cơ sở đo. Gửi kèm cờ hợp lệ và thời điểm cập nhật để dashboard ẩn giá trị cũ. Không thay mẫu thiếu bằng 0. Sự kiện quét lưu `scan_id`, `code_before`, `code_cmd`, `p_tct_start_w`, `p_tct_end_w`, `p_tct_ref_w`, `p_selected_w`, `gain_p_pct`, `scan_ms` và `reason`. Tính tổng từng lượt theo `run_id` riêng với bộ đếm ngày.

### Sáu tính năng demo

| Tính năng | Hiển thị khi demo | Dữ liệu và phần cứng cần có |
|---|---|---|
| 1. Dòng năng lượng theo thời gian thực | Mũi tên từ PV tới Suoer, hai chiều giữa Suoer và bình, nhánh tải riêng | INA PV và khối đo bình cách ly. Chỉ hiện W và mũi tên tải khi đo nhánh tải, nếu chưa có thì ghi “chưa đo” |
| 2. Giám sát ắc quy | V, A, W, nhiệt độ vỏ, SoC và lịch sử nạp/xả | Khối đo bình, DS18B20 trên bình và mốc đồng bộ SoC |
| 3. Theo dõi quá trình sạc | Dạng sóng, tần số, tỉ lệ dẫn, giai đoạn ước lượng và nhiệt độ vỏ Suoer | Đo PV và bình, kiểm chứng PWM bằng đầu đo cách ly, DS18B20 trên vỏ sạc |
| 4. Dự báo thời gian sử dụng | Số giờ còn lại ở tải hiện tại, thời gian tới khi đầy nếu đủ dữ liệu | Dòng bình, SoC, ngưỡng dừng và dữ liệu hiệu chuẩn. Dùng hai trường riêng `remaining_h_est` và `time_to_full_h_est` |
| 5. Hiệu quả từng lần tái cấu hình | Mã trước và sau, công suất tham chiếu TCT, chênh lệch W và % | INA228 phía PV và nhật ký quét ESP32-S3. Có thể làm trước khi có khối đo bình |
| 6. Điện năng thu thêm nhờ thuật toán | Wh nạp, Wh xả bù và Wh ròng của hai chế độ, kể cả thời gian quét | INA PV, khối đo bình, các cặp thử TCT và thuật toán có điều kiện tương đương |

**Thứ tự đề xuất cho GĐ2** là thử bản tin giả rồi làm tính năng 5 với PA1 hoặc PA2, sau đó thêm khối đo bình để chạy tính năng 6. Đây là hai phép so sánh chính của đề tài. Các tính năng còn lại có thể bổ sung dần sau khi kiểm chứng từng kênh đo.

### Bố cục dashboard

| Khu vực | Nội dung |
|---|---|
| Dàn PV | V, A, W, Wh hôm nay, đồ thị công suất PV và công suất bình có dấu trong 24 giờ |
| Ắc quy | V, A, W, chiều dòng, Ah và Wh hai chiều, nhiệt độ vỏ, đồ thị SoC, thời gian còn lại nếu đủ điều kiện |
| Suoer và tải | Giai đoạn sạc ước lượng, PWM, nhiệt độ vỏ, trạng thái LOAD khi có kênh đo, thời điểm mẫu cuối |
| Tái cấu hình | Mã lệnh dạng số và 4 hoặc 9 bit, bản đồ khóa theo từng bo, mã TCT tham chiếu, mức tăng W và %, thời gian quét, Wh nạp và Wh ròng theo cặp A/B |
| Nhật ký | Thay đổi cấu hình, mất mẫu, lỗi cảm biến, mất đồng bộ SoC, quá dòng, áp bất thường và nhiệt độ cao theo giới hạn đã xác minh |

Khi mất mạng, tiếp tục ghi và tích phân cục bộ, gửi bù theo thời gian gốc khi kết nối lại. Chống đếm trùng bằng mã lượt và số thứ tự, lưu mốc khởi động lại. Dùng đồng hồ đơn điệu để tính khoảng tích phân, đồng bộ giờ để ghép sự kiện. Cảnh báo cần có thời gian bắt đầu, kết thúc và nguồn dữ liệu. Không dùng ngưỡng người bán làm ngưỡng bảo vệ.

## Việc cần làm

- [ ] Đọc nhãn trên vỏ Suoer: V_PV tối đa (36 V hay 50 V), P_PV tối đa, dòng định mức.
- [ ] Đo V(BAT−) − V(PV−) lúc chiều tối và ban đêm để xác nhận áp chung âm. Dùng đầu đo cách ly như [task 03 bước 2](03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động).
- [x] Ghi đề xuất đo ngoài và sơ đồ chức năng cho PA1 và PA2 trong mục 7.3.
- [ ] Kiểm trên mẫu và chốt vị trí shunt cùng khối đo cách ly tham chiếu cực âm bình.
- [ ] Ghi tần số PWM và dạng sóng khóa sạc (đã có trong task 03 bước 2) để chọn tốc độ lấy mẫu.
- [ ] Tìm đường cong OCV–SoC và dung lượng danh định (kèm tốc độ xả) của XUPAI 6-DZF-20.
- [ ] Đo mốc khi bình còn mới: OCV sau 24 giờ nghỉ, điện trở trong, nhiệt độ.
- [ ] Chốt dòng nạp cho phép, bảo vệ và chế độ sạc đúng bình. Kiểm shunt, VBUS, địa chỉ I²C, cách ly nguồn, cáp nạp và đường về qua cảm biến.
- [ ] Hiệu chuẩn điểm 0, dòng hai chiều và điện áp bằng thiết bị tham chiếu. Thử ca không tải, chỉ xả, chỉ nạp, vừa có PV vừa cấp tải và chuyển ngày/đêm. Đối chiếu Wh trong cùng cửa sổ.
- [ ] Đối chiếu nhãn giai đoạn sạc với log và LCD. Chỉ công bố duty, SoC và thời gian còn lại sau khi kiểm điều kiện hợp lệ.
- [ ] Chạy thử MQTT với bản tin giả, mất mạng, gửi bù, reset, chuyển ngày và thiếu cảm biến. Kiểm không đếm Wh hai lần.
- [ ] Chạy cặp A/B và B/A, xuất log và so sánh Wh nạp, Wh ròng, công suất, thời gian quét, sai số và độ phủ dữ liệu.
- [ ] Nếu nhóm chốt phần cứng, cập nhật sơ đồ đấu nối, BOM, cấu hình firmware và chi phí theo linh kiện đã xác minh.
- [ ] Tùy chọn, chỉ khảo sát W1 nếu cần thông tin còn thiếu sau khi đo ngoài.

## Nguồn

Truy cập ngày 18/12/2026.

1. hub360 — [Suoer ST-S1230 PWM Solar Charge Controller](https://hub360.cc/shop/2389-suoer-st-s1230-pwm-solar-charge-controller-13672) (trang người bán).
2. tronic.lk — [ST-S1230 Solar Charge Controller 30A Auto 12V-24V](https://tronic.lk/product/st-s1230-solar-charge-controller-30a-auto-12v-24v-built) (trang người bán).
3. Alibaba — [Suoer LCD Display PWM Manual Solar Charger Controller 30A 12V 24V](https://suoerpower.en.alibaba.com/product/62268650622-812314010/Suoer_LCD_Display_PWM_Manual_Solar_Charger_Controller_30A_12V_24V.html) (trang hãng trên Alibaba, nội dung lấy qua kết quả tìm kiếm).
4. Battery University — [BU-903: How to Measure State-of-charge](https://batteryuniversity.com/article/bu-903-how-to-measure-state-of-charge).
5. Battery University — [BU-403: Charging Lead Acid](https://batteryuniversity.com/article/bu-403-charging-lead-acid).
6. Battery University — [BU-902: How to Measure Internal Resistance](https://batteryuniversity.com/article/bu-902-how-to-measure-internal-resistance).
7. Battery University — [BU-904: How to Measure Capacity](https://batteryuniversity.com/article/bu-904-how-to-measure-capacity).
8. Texas Instruments — [INA228 datasheet (Rev. A)](https://www.ti.com/lit/ds/symlink/ina228.pdf), mục 6.1 và 6.3.
9. Texas Instruments — [INA226 datasheet (Rev. C)](https://www.ti.com/lit/ds/symlink/ina226.pdf), mục 5.1.
10. DOE-HDBK-1084-95 — [Lead-Acid Storage Batteries, Testing](https://nuclearpowertraining.tpub.com/hdbk1084/css/Testing-48.htm) (bản chép lại trên tpub.com).
11. Texas Instruments — [ISO1640, cách ly I²C hai chiều](https://www.ti.com/product/ISO1640).
12. Victron Energy — [SmartShunt, vị trí shunt và các nhánh tải](https://www.victronenergy.com/media/pg/SmartShunt/en/installation.html). Tham khảo nguyên tắc bố trí, không dùng sơ đồ chân SmartShunt thay cho module INA.
13. Analog Devices — [DS18B20, cảm biến nhiệt độ 1-Wire](https://www.analog.com/en/products/ds18b20.html).
14. ThingsBoard — [MQTT telemetry, topic và định dạng dữ liệu có thời gian](https://thingsboard.io/docs/reference/mqtt-api/telemetry/).
15. Victron Energy — [SmartShunt, đồng bộ SoC theo áp, dòng cuối sạc và thời gian](https://www.victronenergy.com/media/pg/SmartShunt/en/operation.html). Chưa áp dụng ngưỡng mặc định cho XUPAI.

Không tìm thấy teardown của Suoer. Các bài dò ngược bộ sạc hãng khác (Renogy, Outback, EPEver) đều có sẵn cổng RS232/RS485 nên không áp dụng được cho ST-S1230.
