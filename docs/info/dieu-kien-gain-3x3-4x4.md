# Điều kiện để tái cấu hình tăng công suất dàn PV 3 × 3 và 4 × 4

## Cơ sở lựa chọn số tấm nối tiếp

Với tấm TEKI 6 V 15 W đã khảo sát, ở điện áp sạc 13 V và nhiệt độ tính theo NOCT, chọn cấu hình theo bóng che chỉ tăng công suất trung bình 0,37% so với nối chéo toàn phần (TCT) trên dàn 3 × 3. Khi điện áp lên 14,0 V và 14,3 V, TCT đạt công suất cao nhất hoặc đồng hạng trong cả 512 mẫu sáng và che. Kết quả này phụ thuộc vào đặc tuyến tấm và nhiệt độ. Cũng với dàn 3 × 3 đó, nếu giữ mọi tấm ở 25 °C thì mức tăng trung bình tại 13 V đạt 3,55%.

Hai phương án có thể giúp chuỗi duy trì dòng khi một tấm bị che. Nếu giữ loại tấm đã đo, có thể tăng số tấm nối tiếp từ ba lên bốn để giảm điện áp mà mỗi tấm sáng phải chịu. Nếu giữ dàn 3 × 3, có thể chọn tấm có điện áp tại điểm công suất cực đại cao hơn và kiểm tra dòng của tấm khi nóng.

### Điều kiện tăng công suất tại điện áp sạc

Trong khoảng khóa của bộ sạc PWM dẫn, coi điện áp dàn $V$ xấp xỉ điện áp ắc quy. Giữ nguyên bức xạ và nhiệt độ từng tấm, gọi $I_s(V)$ là dòng tổng của dàn ở mã khóa $s$. Dàn 3 × 3 có bốn khóa ngang và 16 mã, dàn 4 × 4 có chín khóa ngang và 512 mã. Cả hai tập mã đều chứa cấu hình TCT.

$$
P_s(V)=V I_s(V), \qquad
\Delta P(V)=V\left[\max_s I_s(V)-I_{\mathrm{TCT}}(V)\right].
$$

Với $V>0$, tái cấu hình tăng công suất khi và chỉ khi có ít nhất một mã cho dòng tổng lớn hơn TCT tại cùng điện áp. Nếu TCT đã tối ưu hoặc đồng hạng, $\Delta P=0$. Khi $P_{\mathrm{TCT}}>0$, mức tăng tương đối là

$$
g(V)=100\,\frac{\Delta P(V)}{P_{\mathrm{TCT}}(V)}\ \%.
$$

Đây là mức tăng tĩnh tốt nhất tại điểm làm việc của bộ sạc. So sánh đỉnh của hai đường P–V có thể cho kết luận khác vì các đỉnh có thể nằm ở hai điện áp khác nhau.

### Phân bố điện áp khi diode bypass dẫn

Xét một cột gồm $N$ tấm nối tiếp, các khóa ngang đều mở (SP). Giả sử có một diode bypass dẫn, các tấm sáng còn lại có cùng đặc tuyến, bức xạ và nhiệt độ. Bỏ qua sụt áp trên dây, khóa và bộ sạc. Điện áp mỗi tấm sáng khi đó xấp xỉ

$$
V_{\text{sáng}}=\frac{V_{\text{pin}}+V_{bp}}{N-1}.
$$

Trong biểu thức trên, $V_{\text{pin}}$ là điện áp ắc quy và $V_{bp}$ là sụt áp thuận của diode. Dấu cộng xuất hiện vì các tấm sáng phải bù cả sụt áp diode. Lấy $V_{bp}=0{,}52$ V để ước tính các điểm cần kiểm tra.

| Điện áp ắc quy | Cột 3 tấm còn 2 tấm sáng | Cột 4 tấm còn 3 tấm sáng |
|---:|---:|---:|
| 12,5 V | 6,51 V | 4,34 V |
| 13,0 V | 6,76 V | 4,51 V |
| 13,7 V | 7,11 V | 4,74 V |
| 14,3 V | 7,41 V | 4,94 V |

Một tấm bị che vẫn có thể phát dòng mà diode chưa dẫn. Khi đóng khóa ngang, dòng có thể đi qua các cột khác. Phép chia điện áp trên chỉ giải thích trường hợp SP đã nêu. Mô phỏng toàn dàn giải cân bằng dòng tại các nút và dùng đặc tuyến phi tuyến của diode STPS10L60D.

### Tiêu chí chọn tấm cho dàn 3 × 3

Nếu cần duy trì ít nhất dòng tại điểm công suất cực đại $I_{mp}$ của tấm sáng khi nóng, có thể dùng điều kiện sàng lọc sau trên đoạn I–V có dòng giảm theo điện áp.

$$
V_{mp,\text{nóng}}\ \geq\ \frac{V_{\text{pin}}+V_{bp}}{2}.
$$

Ở 13 V, mốc kiểm tra là 6,76 V. Để bao phủ tới 14,3 V, mốc tăng lên 7,41 V trước khi tính thêm sụt áp thực tế. Với tấm có đặc tuyến đã biết, phép kiểm tra trực tiếp hơn là xác định dòng tại hai điện áp này ở nhiệt độ làm việc. Điện áp hở mạch $V_{oc}$ chỉ cho biết điểm dòng bằng không.

Với tấm TEKI đã đo, ở 54 °C và điện áp dàn 13 V, mô hình cho công suất mỗi tấm sáng bằng 71,0% công suất cực đại của một tấm tại 6,76 V và 95,7% tại 4,51 V. Hai tỉ lệ này mô tả điểm làm việc của một tấm. Mức tăng do đổi cấu hình phải tính trên toàn dàn so với TCT.

Trong mô hình nhiệt NOCT, nhiệt độ môi trường là 30 °C và NOCT danh định là 45 °C. Hai mức bức xạ quy ước 1.000 và 300 W/m² lần lượt cho nhiệt độ tấm sáng 61,25 °C và tấm che 39,375 °C. Ở nhiệt độ tấm sáng này, bảng sau so sánh các điểm làm việc khi một diode dẫn tại điện áp dàn 13 V.

| Đại lượng | 3 × 3, TEKI đã đo | 4 × 4, TEKI đã đo | 3 × 3, giả định 9 V 20 W |
|---|---:|---:|---:|
| Số tấm sáng còn lại trong cột | 2 | 3 | 2 |
| Điện áp mỗi tấm sáng | 6,76 V | 4,51 V | 6,76 V |
| $V_{mp}$ nóng | 5,06 V | 5,06 V | 7,62 V |
| $V_{mp}$ nóng trừ điện áp mỗi tấm sáng | −1,70 V | +0,55 V | +0,86 V |

Ở 6,76 V và 7,41 V, dòng mô phỏng của tấm TEKI chỉ còn lần lượt 0,71 A và 0,34 A. Với giả định tấm 9 V 20 W, dòng tương ứng đạt 2,37 A và 2,27 A. Ở đầu trên của dải sạc, điện áp 7,41 V chỉ thấp hơn $V_{mp}$ nóng của tấm giả định 0,21 V. Do đó cần kiểm tra ảnh hưởng của sụt áp đường dẫn và nhiệt độ cao hơn trước khi chọn tấm.

## Đối chiếu kết quả mô phỏng

### Ảnh hưởng của đặc tuyến tấm trên cùng dàn 3 × 3

MATLAB quét đủ 16 mã cho từng mẫu trong 512 mẫu sáng và che, kể cả sáng đều. Các khóa đóng được coi là lý tưởng. Bảng trình bày kết quả tại 13 V theo NOCT. Mỗi mẫu có cùng trọng số. Cột cuối là trung bình của các tỉ lệ tăng tính riêng cho từng mẫu.

| Bộ tham số | $V_{mp}$ nóng | Công suất khi sáng đều | Số mẫu tăng trên 5% | Tăng trung bình so với TCT |
|---|---:|---:|---:|---:|
| TEKI 6 V 15 W, khớp số đo | 5,06 V | 63,18 W | 12/512 | 0,37% |
| Thử độ nhạy 8 V 16 W | 6,68 V | 89,77 W | 210/512 | 7,91% |
| Hames 9 V 10 W, thông số nhà bán | 7,64 V | 50,44 W | 136/512 | 8,81% |
| Hames 9 V 15 W, thông số nhà bán | 7,70 V | 78,08 W | 221/512 | 8,93% |
| Giả định 9 V 20 W | 7,62 V | 94,67 W | 111/512 | 8,27% |

Không có một ngưỡng $V_{mp}$ duy nhất bảo đảm tái cấu hình có lợi. Trong trường hợp 8 V 16 W, $V_{mp}$ nóng thấp hơn 6,76 V nhưng tấm vẫn cấp khoảng 1,99 A tại điện áp này. Ngược lại, khi sáng đều, mọi mã đều cho cùng công suất trong mô hình dù dùng tấm 9 V. Trường hợp Hames 10 W cũng cho thấy mức tăng tương đối cao vẫn có thể đi kèm công suất tuyệt đối thấp.

Với giả định 9 V 20 W, khi chỉ che tấm giữa, công suất tăng từ 92,46 W lên 93,90 W, tương ứng 1,55%. Trên cả 512 mẫu, công suất trung bình tăng từ 60,73 W lên 65,48 W. Tỉ số hai giá trị trung bình cho mức tăng 7,82%, còn trung bình các tỉ lệ tăng là 8,27%. Hai cách tính đặt trọng số khác nhau lên các mẫu có công suất TCT thấp.

### Ảnh hưởng của quy mô dàn với cùng loại tấm đã đo

Với PA1, [mô phỏng tấm 9 V giả định](../../pvreconfig-sim/results/sl_pa1_9v.csv) cho mức tăng trung bình 8,33% ở 13 V theo NOCT trên chín kịch bản với điện trở khóa 20 mΩ. Khi giảm điện trở khóa còn 0,1 mΩ để kiểm tra chéo, sai lệch lớn nhất trong 78 trường hợp là 0,0015%. Cần đo đặc tuyến tấm để xác nhận đầu vào.

Với dàn 4 × 4 dùng bộ tham số TEKI, tại 13 V theo NOCT, MATLAB cho mức tăng trung bình 8,38% trên 65.506 kiểu che sau khi loại các trường hợp hiển nhiên. Mỗi kiểu được xét đủ 512 mã. Trong chín kịch bản chuẩn, Simulink kiểm tra lại mã do MATLAB chọn và TCT với điện trở khóa đóng 20 mΩ. Mức tăng trung bình là 3,52% khi đặt vùng che ở 300 W/m² cho các ca có thay đổi mức che.

Cùng che bốn tấm trên dàn 4 × 4, mức tăng tại 13 V là 0% khi che cột trái, 2,43% khi che góc 2 × 2 và 14,21% khi che đường chéo. Vị trí bóng quyết định đường đi của dòng điện và khả năng cải thiện so với TCT. Các tập 512 mẫu của dàn 3 × 3, 65.506 kiểu của dàn 4 × 4 và chín kịch bản chuẩn có phân bố bóng khác nhau. Không thể lấy hiệu giữa các mức trung bình để quy toàn bộ chênh lệch cho việc tăng số tấm nối tiếp.

## Lựa chọn phương án và kiểm chứng

| Phương án | Cơ sở lựa chọn | Nội dung cần xác minh |
|---|---|---|
| Giữ 3 × 3, thay chín tấm, bốn khóa ngang | Ưu tiên $V_{mp}$ khoảng 9 V ở 25 °C. Các mô hình đã xét còn 7,62–7,70 V khi nóng. | Xác nhận 9 V là $V_{mp}$ của đầu ra PV trực tiếp. Đo I–V ở 55–65 °C, chú ý 6,76 V và 7,41 V. |
| Giữ loại TEKI đã đo, dùng 4 × 4, chín khóa ngang | Khi một diode dẫn, ba tấm sáng chia điện áp. Điện áp mỗi tấm từ 4,34 đến 4,94 V vẫn dưới $V_{mp}$ nóng 5,06 V trong điều kiện đã xét. | Kiểm tra độ phân tán giữa 16 tấm, tổn hao khóa và thời gian quét 512 mã. |

Nếu đặt thêm mục tiêu đạt 91,37 W khi sáng đều như dàn 4 × 4 tại 13 V, mỗi nhánh trong ba nhánh song song cần cấp khoảng $91{,}37/(13\times3)=2{,}34$ A ở 4,33 V mỗi tấm. Đây là yêu cầu về công suất tuyệt đối, độc lập với mức tăng do đổi mã. Trước khi ghép dàn cần kiểm tra điện áp hở mạch của cả chuỗi khi lạnh và giới hạn của đúng phiên bản bộ sạc.

Để chọn phương án, cần đối chiếu cả hai dàn với dàn 3 × 3 dùng tấm cũ trên cùng lịch che, nhiệt độ và điện áp ắc quy. Với mỗi dàn, so điện năng ròng tại cọc bình khi tái cấu hình với khi giữ TCT trong cùng khoảng thời gian, kể cả lúc quét. Chỉ có lợi về điện năng nếu phần chênh lệch dương sau khi tính cả điện nuôi mạch chưa đi qua điểm đo.

## Ghi chú biên tập và nguồn đối chiếu

Phần này dành cho người viết báo cáo. Các đoạn trên có thể trích theo phạm vi từng chương.

- [Chương 2](../../report/final/chapters/02-co-so-ly-thuyet/05-bo-sac-pwm.tex) đã có công thức tổng quát `eq:v-sang` và bảng `tab:diem-lam-viec`. Dẫn lại với $k=1$ khi giải thích hai mốc điện áp. [Sandia PVPMC](https://pvpmc.sandia.gov/modeling-guide/3-dc-array-iv/mismatch-losses/) giải thích ràng buộc dòng và áp khi ghép các tấm khác điểm làm việc.
- [Chương 3](../../report/final/chapters/03-dac-tinh-tam-pv.tex) đã có bảng `tab:diem-pwm` tại 54 °C. Giữ riêng [số đo tấm 1](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md), [tham số khớp](../../pvreconfig-sim/common/pv_module_params.m) và [nhiệt độ mô phỏng](../../pvreconfig-sim/common/pv_thermal.m). Lúc đo chưa có bức xạ đồng thời, nên 1.000 W/m² là mức quy ước cho bộ số đo.
- [Chương 4](../../report/final/chapters/04-mo-phong-matlab.tex) và [kết luận](../../report/final/chapters/08-ket-luan.tex) đã dùng 0,37% từ 512 mẫu MATLAB của dàn đối chứng 3 × 3 dùng TEKI 6 V tại 13 V theo NOCT.
- [So sánh MATLAB trên cùng hình bóng](../../pvreconfig-sim/results/compare_pwm_arrays.csv) có 72 trường hợp. Báo cáo trình bày [chín kịch bản theo từng dàn](../../report/final/report.pdf#page=25). Để so Wh sau quét, xem [kế hoạch đo tại cọc bình](../progress/undone/07-thuc-nghiem.md).
- [Chương trình quét 3 × 3](../../pvreconfig-sim/grid/screen_3x3_9v.m) và [bảng kết quả](../../pvreconfig-sim/results/screen_3x3_9v.csv). Lọc theo `thermal=noct` và `Vbat=13`. Dùng `gain_pct` cho trung bình mức tăng so với TCT. Dòng tại hai điểm kiểm lấy từ `I_at_bypass_est` ở 13 và 14,3 V. Điểm 13,7 V trong bảng điện áp chỉ là phép tính chia áp.
- [Quét MATLAB 4 × 4](../../pvreconfig-sim/results/exhaustive_4x4_summary_full_noct_do.csv) và [chín kịch bản Simulink](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv). Xem [quy tắc chọn kịch bản](ket-qua-mo-phong-4x4.md#đối-chiếu-với-chín-kịch-bản-simulink). Dùng mã chọn tại 13 V cho phép so sánh ở 13 V.
- [Thông số tấm mới và nguồn bán](../pcb/khao-sat-tam-pv-3x3.md). Kịch bản 20 W dùng $V_{mp}=9$ V, $I_{mp}=20/9$ A, $V_{oc}=10{,}8$ V, $I_{sc}=2{,}40$ A ở 25 °C. Không gọi đây là kết quả đo TEKI 20 W. Đặc tuyến 9 V là giả định cho PA1. PA2 dùng đặc tuyến khớp từ tấm TEKI đã đo.
