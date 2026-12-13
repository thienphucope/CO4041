# Ca thử cho khóa, diode và gain dàn 4 × 4

13/12/2026 · [Phase 1](4x4-plan.md) · [Linh kiện dự kiến](4x4-linh-kien-thu.md) · [Quy ước mã MATLAB](4x4-plan.md#quy-ước-matlab)

**Ưu tiên thử một kênh gồm hai CSD18533KCS và một VOM1271T.** Dòng lớn nhất qua khóa và áp lớn nhất trước khi đóng xuất hiện ở hai ca khác nhau. Với diode STPS10L60D, cần xét cả tình huống giữ lâu một mã kém hiệu quả.

## Thử khóa theo hai chiều

Ở mỗi dòng, chỉ đóng một khóa, giữ nguyên tám khóa khác, bức xạ và áp bus. Mã ghi thập phân, S11 là bit 8 và S33 là bit 0. Dấu dương tính từ trái sang phải. Cột nhiệt độ chỉ đường cong của diode.

| Mục tiêu | Tấm, kiểu che | Bus | Diode, R cặp | Khóa và mã | U trước đóng | I sau đóng | P dẫn cả cặp |
|---|---|---:|---|---|---:|---:|---:|
| Dòng thuận lớn | NOCT, `split-22` | 12,5 V | 25 °C, 18 mΩ | S22, 297 → 313 | +14,33 V | +5,496 A | 0,544 W |
| Dòng ngược lớn | NOCT, `inv-22` | 12,5 V | 125 °C, 24 mΩ | S22, 108 → 124 | −13,86 V | −5,496 A | 0,725 W |
| Áp mở lớn | 25 °C, `inv-21` | 14,3 V | 25 °C, 18 mΩ | S21, 25 → 57 | −16,12 V | −3,288 A | 0,195 W |

- Với `split-22`, che tối hai khối 2 × 2 trên trái và dưới phải. Với `inv-22`, đổi sáng và tối. Với `inv-21`, chỉ chiếu sáng P11, P21 và ba cột bên phải của hai hàng dưới. Các ô sáng dùng 1000 W/m², ô tối dùng 0 W/m².
- Hai cột U và I là hai điểm xác lập khác thời điểm. Khi thử một kênh, dùng chúng làm mốc đối chiếu hai đầu quá trình chuyển. Cần đo dạng sóng từng MOSFET để [kiểm SOA, Miller và thời gian đóng cắt](4x4-linh-kien-thu.md). Không nhân U trước với I sau để suy ra công suất xung. Chưa mô phỏng VOM1271T hay PWM theo thời gian.
- [Bảng 9 khóa](../../pvreconfig-sim/results/candidate_4x4_switch.csv) lưu một ca đạt cực trị theo từng tiêu chí. Quét mới chỉ xét lúc PWM dẫn. Vẫn giữ mốc 17,10 V của lượt [kiểm tra có hở mạch](4x4-stress.md).

## Kiểm nhiệt diode

Trong [bảng diode](../../pvreconfig-sim/results/candidate_4x4_diode.csv), `all` xét mọi mã, `best` lấy một mã đạt công suất dàn cao nhất mỗi ca, `TCT` luôn dùng mã 511. Khi có nhiều nghiệm bằng nhau, MATLAB lấy nghiệm đầu tiên.

- Ở NOCT, 12,5 V, mã 233, `split-22`, D22 đạt **5,416 A và 2,82 W** trên đường 25 °C. Trên đường 125 °C, mã 428, `inv-22`, D23 đạt **5,417 A và 2,39 W**. Công suất tính theo VF × IF tại điểm làm việc. Chưa giải cân bằng nhiệt.
- Trong tập `best`, dòng lớn nhất quan sát được khoảng **2,71 A**. Khi quét hoặc khi firmware dừng ở mã khác, dòng có thể cao hơn. Chưa dùng 2,71 A để giảm định mức. Cần biết thời gian lưu mã và khả năng tản nhiệt thực.

## Đo gain khi có đủ dàn

Dùng [đường đo nóng tấm 1 ngày 09/12](../../panel-characteristics/tam-1/2026-12-09/diem.csv) cho cả 16 tấm, tạm coi dòng tỉ lệ bức xạ. Tại 13 V, thử che chéo P11, P22, P33, P44 còn 30% mức sáng các tấm khác. So với TCT 511 trong cùng điều kiện. Thử thêm sáng đều để kiểm tra sai lệch đo vì gain mô phỏng khi đó bằng 0.

| Diode, R cặp | Mã tốt nhất khi che chéo | TCT | Mã tốt nhất | Gain che chéo | Gain trung bình 9 ca |
|---|---:|---:|---:|---:|---:|
| 25 °C, 18 mΩ | 200 | 76,27 W | 86,02 W | 12,79% | 3,53% |
| 125 °C, 24 mΩ | 206 | 76,26 W | 86,30 W | 13,17% | 3,83% |

[Bảng gain](../../pvreconfig-sim/results/candidate_4x4_gain.csv) so từng ca với TCT cùng bộ linh kiện. Trung bình cộng các phần trăm với trọng số bằng nhau. Chưa trừ năng lượng quét và tổn hao dây, shunt, bộ sạc. Đây là dự báo theo một tấm và 9 mẫu che, chưa đại diện sản lượng ngoài trời.

## Cách tái lập

Từ `pvreconfig-sim` trong MATLAB chạy

```matlab
addpath('grid');
test_stress_4x4();
[pairs, diodes, gain] = run_candidate_4x4();
test_candidate_4x4();
```

[Chương trình quét](../../pvreconfig-sim/grid/run_candidate_4x4.m) dùng [cùng bộ đầu vào](../../pvreconfig-sim/grid/stress_inputs_4x4.m) với [lượt trước](4x4-stress.md). Hai mô hình một diode dùng 53 ca mỗi mô hình, đường nóng dùng 9 ca. Với 512 mã, ba mức bus 12,5 / 13 / 14,3 V và hai bộ thông số, tổng cộng 353.280 điểm xác lập. Loại điểm công suất dàn âm dưới −1 µW khi lấy cực trị.

- R cặp 18 mΩ lấy theo [TI, RDS(on) tối đa tại VGS 4,5 V và 25 °C](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf#page=3). Mức 24 mΩ làm tròn từ 0,715 W / (5,5 A)² của [ước tính nhiệt](4x4-linh-kien-thu.md).
- [Hàm diode](../../pvreconfig-sim/grid/stps10l60_iv.m) thay bypass cũ bằng hai đường VF tối đa đọc xấp xỉ từ [ST DS1593 Rev 5, hình 7](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=4). Nội suy log(IF) theo VF từ 0,1 đến 10 A, kéo về 0 dưới 0,1 A, bỏ qua rò ngược. Mọi nghiệm cuối đều dưới 10 A.
- Hai bộ thông số cùng thay đổi R và VF. Không thể quy toàn bộ chênh lệch gain cho riêng MOSFET hoặc diode. Nhiệt độ mối nối diode được chọn độc lập với nhiệt độ tấm và MOSFET.
