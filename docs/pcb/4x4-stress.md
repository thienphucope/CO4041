# Ứng suất tĩnh của 9 khóa PV 4 × 4

Ngày 13/12/2026 · [Phase 1](4x4-plan.md) · [Bảng ứng suất](../../pvreconfig-sim/results/stress_4x4.csv) · [Bảng công suất và gain](../../pvreconfig-sim/results/gain_4x4_ron.csv)

**Cần sửa hai giả định trước khi chọn linh kiện.** Một khóa biên có thể chịu dòng lớn hơn Isc của một tấm. Một diode bypass cũng có thể gánh dòng từ nhiều cột. Trong các ca thử, S11 đạt 4,05 A, khóa giữa đạt 5,50 A và D22 đạt 5,42 A. Các số này là kết quả mô phỏng xác lập trên tập ca đã chạy. Vẫn cần dự phòng cho sai khác giữa các tấm, xung chuyển mạch, nhiệt và các kiểu che chưa thử.

## Phạm vi

- Quét đủ 512 mã theo [quy ước MATLAB](4x4-plan.md#quy-ước-matlab). Khi PWM dẫn, áp dàn được đặt lần lượt ở 12,5 V, 13 V và 14,3 V. Tính lại phân bố dòng với điện trở **cả cặp** MOSFET bằng 0, 4 và 40 mΩ. Hai mức hữu hạn là giá trị thử độ nhạy.
- `voc855_25C` và `voc855_noct` dùng mô hình một diode của repo. Dùng Voc 8,55 V làm giả định tại 25 °C, Vmp 7,125 V theo tỉ lệ 6/7,2 của nhãn, Isc 2,7 A và Imp 2,5 A. Lượt 13/12 chưa xác định nhiệt độ tấm. Kịch bản NOCT dùng nhiệt độ môi trường 30 °C, NOCT 45 °C, tấm nắng 61,25 °C. Hai kịch bản này khảo sát độ nhạy, chưa khớp đường đo TEKI.
- Mỗi kịch bản một diode dùng 53 ca gồm [9 ca chuẩn](../../pvreconfig-sim/grid/pv_grid_cases.m), 16 ca tối một tấm, 8 ca tối một hàng hoặc một cột, 18 ca che hai vùng đối diện và hai ca bàn cờ, đường chéo. Các ca bổ sung dùng 0 hoặc 1000 W/m². Với khóa lý tưởng, giải thêm ngắn mạch (V = 0) và hở mạch (I = 0, giải cả điện áp bus).
- `hot_09dec` dùng [10 điểm đo tấm 1](../../panel-characteristics/tam-1/2026-12-09/diem.csv), quy dòng về Isc 2,05 A theo trung bình Isc trước/sau từng điểm. Nội suy tuyến tính, thêm hai đầu Isc và Voc trung bình, kéo dài độ dốc đầu/cuối ngoài khoảng dữ liệu. Tạm coi dòng tỉ lệ bức xạ, nhiệt độ 54 °C cho diode bypass. Chỉ xét 9 ca chuẩn tại ba điểm PWM. Đặc tuyến ở nắng yếu, dòng ngược và diode thực chưa được đo. Không dùng hai nghiệm A/B đã loại.
- Tổng cộng 638 464 điểm giải. Điện trở dây, shunt, cầu chì và tổn hao bộ sạc chưa đưa vào. Bỏ điểm có dòng dàn âm dưới −0,1 µA khi lấy cực trị. Chưa mô phỏng toàn bộ 65 536 kiểu che, quá độ hoặc chế độ lỗi.

## Ứng suất tại ba điểm PWM

Trị tuyệt đối lớn nhất của từng khóa lý tưởng trên 53 ca. Cột dòng và áp có thể đến từ các ca khác nhau. Hàng 1 sát PV+, hàng 3 sát PV−.

| Khóa | I đóng 25 °C (A) | I đóng NOCT (A) | U mở 25 °C (V) | U mở NOCT (V) |
|---|---:|---:|---:|---:|
| S11 | 4,050 | 3,326 | 9,124 | 8,395 |
| S12 | 5,400 | 5,498 | 9,124 | 8,395 |
| S13 | 4,050 | 3,220 | 9,124 | 8,395 |
| S21 | 4,027 | 3,169 | 16,543 | 16,358 |
| S22 | 5,400 | 5,498 | 16,543 | 16,358 |
| S23 | 4,027 | 3,169 | 16,543 | 16,358 |
| S31 | 4,050 | 3,220 | 9,124 | 8,395 |
| S32 | 5,400 | 5,498 | 9,124 | 8,395 |
| S33 | 4,050 | 3,326 | 9,124 | 8,395 |

Áp trên một khóa mở đạt **17,10 V** khi hở mạch ở 25 °C. Đây là chênh áp hai nút, khác với áp toàn dàn 34,2 V khi nắng đều. Giữ mục tiêu MOSFET ≥ 60 V đến khi kiểm tra xung. Dòng toàn dàn đạt 10,894 A tại PWM và 10,996 A khi ngắn mạch trong mô hình NOCT. Ở 11 A, R005 sụt 55 mV và tỏa 0,605 W.

### Ba ca đã kiểm tra lại bằng bộ giải gốc

Đều tại 12,5 V, khóa lý tưởng. Mỗi nhóm bốn chữ số là một hàng tấm từ PV+ xuống PV−, 1 là nắng và 0 là tối. Trong mã khóa, 1 là đóng.

| Ca | Nắng theo hàng | Mã khóa | Kết quả |
|---|---|---|---|
| `inv-11`, 25 °C | `1000/0111/0111/0111` | 448, `111000000` | S11 có dòng −4,050 A, hướng phải sang trái. Nhánh P11 gồm cả bypass mang 4,015 A, P21 mang −0,035 A. Hiệu dòng cho thấy vì sao giới hạn cũ 2,7 A bị vượt. |
| `split-22`, NOCT | `0011/0011/1100/1100` | 59, `000111011` | S22 mang 5,498 A. Hai cột trái cùng đưa dòng sang phải. |
| `split-22`, NOCT | `0011/0011/1100/1100` | 224, `011100000` | D22 mang 5,416 A ở khoảng 0,608 V thuận, tương đương 3,29 W theo mô hình diode chung. |

**Ảnh hưởng đến BOM** — [Diodes Incorporated SB540](https://www.diodes.com/part/view/SB540) công bố dòng chỉnh lưu trung bình 5 A ở nhiệt độ chân 90 °C. Cần rà thời gian duy trì trạng thái, dòng trung bình, nhiệt và cách lắp. Tạm hoãn chốt SB540, xét thêm diode có dòng liên tục cao hơn. Với cặp 40 mΩ, dòng bypass lớn nhất trong ca NOCT vẫn khoảng 5,412 A. Kiểm tra cả các trạng thái đi qua khi quét, kể cả trạng thái ít được chọn.

## Điện trở MOSFET tác động đến gain như thế nào

Tại 13 V, lấy trung bình đều trên **9 ca chuẩn**. Mỗi ca chọn công suất đầu ra lớn nhất trong 512 trạng thái rồi so với TCT ở cùng điện trở. Đây là mức lợi lý tưởng nếu chọn đúng trạng thái, chưa trừ thời gian quét.

| Kịch bản | 0 mΩ | 4 mΩ | 40 mΩ |
|---|---:|---:|---:|
| Voc 8,55 V, 25 °C | 4,600 % | 4,600 % | 4,586 % |
| Voc 8,55 V, NOCT | 7,554 % | 7,546 % | 7,456 % |
| Đường đo nóng 09/12 | 3,237 % | 3,238 % | 3,245 % |

Mức lợi tương đối có thể tăng khi TCT mất nhiều công suất hơn cấu hình tốt nhất. Ví dụ che chéo với đường đo nóng, công suất tốt nhất vẫn 85,68 W, trong khi TCT giảm từ 76,28 xuống 76,25 W khi tăng từ 0 lên 40 mΩ. Tập 9 ca này khác tập kiểu che của [ước tính 6–8 % trước đây](../progress/undone/11-phan-hoa-cau-hinh.md). Không dùng hai tỷ lệ để kết luận mức cải thiện ngoài trời.

Nhiệt vẫn quan trọng dù gain ít thay đổi. Trong 53 ca NOCT với 40 mΩ/cặp, tổng tổn hao dẫn ở trạng thái xác lập trên các khóa đạt 1,811 W ở ca `checker`, mã 365, 12,5 V. Tính riêng một cặp ở 5,5 A và 40 mΩ cho 1,21 W. Tính lại với RDS(on) tại VGS và nhiệt độ thực trước khi chốt MOSFET.

## Ước tính nhiệt sơ bộ cho STP55NF06L

Theo [ST, bảng 2 và 3](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf), lấy R25 = 20 mΩ mỗi MOSFET tại VGS = 5 V và RθJA = 62,5 °C/W. Dùng hệ số tuyến tính giả định α = 0,006/°C ở đầu trên khoảng trong log. Ta là nhiệt độ không khí sát linh kiện, khác nhiệt độ mặt tấm. Tính riêng từng MOSFET khi dòng giữ liên tục theo công thức sau.

`P₁ = I² R25 [1 + α (Ta − 25)] / [1 − α I² R25 RθJA]`, `Tj = Ta + P₁ RθJA`, `P_cặp = 2 P₁`.

| Dòng khóa | P_cặp ở Ta 40 °C | Tj ở Ta 40 °C | P_cặp ở Ta 55 °C | Tj ở Ta 55 °C |
|---|---:|---:|---:|---:|
| 4,05 A | 0,82 W | 65,5 °C | 0,88 W | 82,6 °C |
| 5,50 A | 1,71 W | 93,3 °C | 1,85 W | 112,7 °C |
| 6,60 A | 2,82 W | 128,1 °C | 3,05 W | 150,4 °C |

6,60 A là ca giả định tăng dòng 20 % để xem độ nhạy. Ở 5,5 A và Ta 40 °C, trở cả cặp ước tính khi nóng khoảng 56 mΩ. Vì vậy ca Ron cố định 40 mΩ ở trên chưa phản ánh đủ tổn hao khi nóng. Mô hình nhiệt chưa xét hai MOSFET làm nóng nhau, nhiệt từ diode, chuyển mạch, phân bố lại dòng khi Ron thay đổi hay điều kiện thoát nhiệt thực. Chưa đủ căn cứ bỏ tản nhiệt. Khi chọn linh kiện, so với MOSFET có RDS(on) thấp hơn tại điện áp gate thực và kiểm tra SOA lúc đóng chậm.

## Tái lập và kiểm tra

Chạy trong thư mục `pvreconfig-sim` bằng MATLAB có `pagemldivide` (đã thử trên R2026b). Số trong file này tính với bộ nhãn Voc 8,55 V và diode bypass cũ; từ 14/12/2026 `stress_inputs_4x4` ghim rõ hai lựa chọn đó (`'nhan'`, `bypass = 'cu'`) vì mặc định của `pv_module_params` đã đổi sang số đo và STPS10L60D.

```matlab
addpath('grid')
test_stress_4x4()
[stress, gains] = run_stress_4x4();
```

[Bộ giải](../../pvreconfig-sim/grid/pv_stress_4x4.m) tính KCL tại nút, gộp nút khi khóa lý tưởng và thêm điện dẫn khi có Ron. Dòng khóa là tổng dòng tấm dưới trừ dòng tấm trên từ cột 1 đến vị trí khóa. Mỗi nghiệm được kiểm tra dòng qua nhánh mở, định luật Ohm và cân bằng công suất. [Kiểm thử](../../pvreconfig-sim/grid/test_stress_4x4.m) đối chiếu 60 tổ hợp ca và mã với `pv_grid_iv`, kiểm từng bit, đảo trái/phải, nắng đều, hở/ngắn mạch và ba ca trên. Sai lệch lớn nhất trong đối chiếu 60 tổ hợp dưới 2 × 10⁻⁹ A hoặc V. Đây là kiểm tra tính nhất quán giữa hai bộ giải dùng cùng mô hình linh kiện.

[Script quét](../../pvreconfig-sim/grid/run_stress_4x4.m) ghi một ca đại diện cho mỗi cực trị trong CSV. Khi nhiều mã cùng công suất, mã thắng có thể thay đổi theo sai số làm tròn.
