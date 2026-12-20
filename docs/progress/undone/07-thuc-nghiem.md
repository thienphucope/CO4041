# Thực nghiệm dàn PV và đối chiếu mô phỏng (mốc M6)

**Ưu tiên:** trung bình (sau PCB + firmware) · **Phụ trách:** cả nhóm · Kế hoạch: tuần 9–11

**20/12/2026 · Kế hoạch GĐ2.** [Mục 7.2](../../../report/final/report.pdf#page=53) nêu ca thử riêng cho cả hai bo. [Mục 7.3](../../../report/final/report.pdf#page=55) áp dụng cho cả PA1 và PA2. Chưa có kết quả trên dàn thật.

## So sánh điện năng trên từng dàn

1. [ ] Khi đã kiểm tra bảo vệ và đường hồi, đối chiếu kênh PV và [kênh bình cách ly](13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất) với máy đo tham chiếu. Kiểm điểm 0, chỉ nạp, chỉ xả và vừa cấp tải vừa có PV. Nếu thiếu kênh bình, chỉ kết luận về phía PV.
2. [ ] Chạy xen kẽ A/B rồi B/A. A giữ TCT, mã 15 cho PA1 hoặc 511 cho PA2. B chạy thuật toán trên cùng bo. Giữ lịch che, thời lượng và tải như nhau, ghi bức xạ, nhiệt độ và mức nạp ban đầu. Tách các lượt bị giới hạn sạc hoặc biến động lớn.
3. [ ] Đối chiếu Wh nạp, Wh xả và Wh ròng tại cọc bình từ đầu đến cuối lượt. Tính chênh lệch B trừ A, ghi sai số, số lần lặp và thời gian có mẫu hợp lệ. Không trừ chi phí quét lần thứ hai. [Ví dụ 22 Wh](../../../report/final/report.pdf#page=57) chỉ minh họa cách tính.
4. [ ] So mức tăng của từng dàn cùng chi phí triển khai. Phân biệt phần tăng do đổi mã với phần chênh do khác số lượng và loại tấm.

## Ca thử theo phương án

- [PA1](../../pcb/pa1/README.md) cần số đo tấm 9 V, kiểm 16 mã, đo dòng và nhiệt từng nhánh 4 mm khi chuyển và khi giữ mã. Ở 12,5 V theo NOCT, thử [cặp bóng và mã](../../pcb/pa1/mua-hang-vn.md#dòng-và-nhiệt) 92 và 11 cho S21, 124 và 9 cho D22, 56 và 0 cho tổng nhiệt diode.
- [PA2](../../pcb/p10/README.md) cần kiểm 512 mã và thử nhiệt riêng mã 233 và 194. Các ca 4 × 4 bên dưới chỉ áp dụng cho PA2.

## Việc cần làm

Theo [bản sau P6](../../pcb/4x4-phase-6.md#phương-án-sau-p6), ghi phiên bản PCB, phương án kích ST, diode, module, shunt, nguồn độc lập và cấu hình đo trên phiếu thử. Các ca và mã từ P6 dưới đây là mốc đối chứng. Bổ sung ca cực trị và mã tốt nhất sau khi quét lại. Chỉ so với dữ liệu mô phỏng có cùng điều kiện và linh kiện.

- [ ] Hoàn tất [kiểm tra nguồn, PWM](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer), bảo vệ, dòng sạc cho phép, [thử một kênh](../../pcb/4x4-ca-thu.md) và hiệu chuẩn INA228 trước khi thử cả dàn.
- [ ] [Kiểm nhiệt](../../pcb/4x4-phan-tich-phase-1.md#nhiệt-đồng-thời) riêng ca D22 và ca 8 diode. [Lấy mẫu đồng thời](../../pcb/4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm), lưu CSV cùng timestamp và tách dòng bình khỏi dòng PV.
- [ ] Lắp dàn 4 × 4 với PCB, ST-S1230, ắc quy và tải. Dùng [quy ước MATLAB](../../pcb/4x4-plan.md#quy-ước-matlab) cho hàng, cột và mã khóa.
- [ ] Tái tạo [9 ca chuẩn](../../../pvreconfig-sim/grid/pv_grid_cases.m). Ưu tiên sáng đều và che chéo P11, P22, P33, P44 còn 30% mức sáng. Ghi mức che thực tế.
- [ ] Kiểm đủ 512 mã bằng phần mềm. Trên dàn thử SP, TCT, BL, HC và tập mã chọn theo thời gian chuyển, đo ổn định và mức che. Với ca chéo 13 V, đối chiếu thêm mã 200 và 206 từ [mô phỏng](../../pcb/4x4-ca-thu.md). So công suất phía PV với TCT 511 cùng điều kiện, ghi thời gian và năng lượng quét.
- [ ] Chạy thuật toán quét với bóng di chuyển (ARR-05 thực nghiệm) và so điện năng với cấu hình cố định.
- [ ] Đối chiếu với mô phỏng: cùng thông số tấm đã đo, cùng ca che. Vẽ đồ thị mô phỏng so với thực nghiệm.
- [ ] Ghi nhật ký đo (ngày, giờ, nhiệt độ tấm, bức xạ nếu có).
