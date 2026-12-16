# Thực nghiệm dàn 4 × 4 và đối chiếu mô phỏng (mốc M6)

**Ưu tiên:** trung bình (sau PCB + firmware) · **Phụ trách:** cả nhóm · Kế hoạch: tuần 9–11

> **17/12/2026 · Chuyển sang kỳ sau:** GĐ1 không có bo thật, kỳ sau mới đặt làm bo. Báo cáo ch.07 đã bỏ hai chỗ `\dien` về số lần lặp, thời lượng ca, tải thay thế và bảng công suất đo; mốc so sánh khi có số đo dàn là bảng Simulink `tab:sl-4x4-ca`.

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
