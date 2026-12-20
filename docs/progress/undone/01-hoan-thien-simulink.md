# Kiểm tra mô hình MATLAB và Simulink

**20/12/2026.** [Mục 4.3](../../../report/final/report.pdf#page=23) kiểm tra mô hình với khóa 0,1 mΩ. Dàn đối chứng TEKI 3 × 3 có 82 trường hợp, PA1 dùng tấm 9 V giả định có 78 và PA2 có 92. Với khóa 20 mΩ ở 13 V theo NOCT, [chín kịch bản](../../../report/final/report.pdf#page=25) cho mức tăng trung bình so với TCT của từng dàn là 8,33% ở PA1 và 3,52% ở PA2. [Mã nguồn và dữ liệu](../../../pvreconfig-sim/HANDOFF.md) có cả đường P–V và quá độ của hai dàn.

**Ưu tiên:** trung bình · **Phụ trách:** mô phỏng · **Chờ:** —
**Kết quả lần chạy đầu:** [done/10](../done/10-chay-simulink.md)

> **19/12/2026.** [Quét MATLAB 4 × 4](../../info/ket-qua-mo-phong-4x4.md) hoàn tất 17/17 đợt ở cả NOCT và 25 °C. Đã đối chiếu hai tệp MAT với CSV. Ở 13 V, mức tăng trung bình so với TCT trên 65 506 kiểu che là 8,38 % và 10,06 %. Chín ca Simulink ở mức che 300 W/m² cho 3,52 % và 4,38 % tương ứng.

> **17/12/2026.** Đã có: Simulink 4 × 4 với bộ số đo ở ba mức che ([sl_run_4x4_do.m](../../../pvreconfig-sim/simulink/sl_run_4x4_do.m), `results/sl_gain_4x4_do*.csv`, 16/12); bốn hình báo cáo gồm ảnh model `pv4x4`, demo che chéo, góc 2 × 2 và quá độ ([sl_hinh_bao_cao.m](../../../pvreconfig-sim/simulink/sl_hinh_bao_cao.m), log `results/sl_hinh_*_log.txt`); sửa lỗi vẽ vạch khóa trong `sl_demo_4x4.m`.

## Việc cần làm

- [x] Tìm nguyên nhân DES `mot-tam` chia hàng 4-4-1 lệch P@13 V 1,5 % (79,15 so với 80,36 W), 30/10/2026: do model DES có R công tắc đóng 1 mΩ (`cfg.R_closed`) còn tham chiếu coi lý tưởng. Mỗi tấm đi qua 2 công tắc; ở 13 V tấm sáng sát Voc nên vài mV đổi dòng nhiều. Tính lại tham chiếu với 1 mΩ: 79,19 W (Simulink 79,15), hang-1 chia theo hàng 63,33 W (trùng). Không phải lỗi.
- [ ] Thêm R công tắc vào mô hình DES tham chiếu (`pv_des_subsets`). Với R_on thật khoảng 20 mΩ, chia lệch tầng 4-4-1 tụt Pmax 113,8 → 107,9 W (thấp hơn TCT), nên chọn cách chia phải tính R_on.
- [x] Chạy lại phần tham chiếu trên MATLAB (30/10/2026, `matlab -batch "run_all"`): trùng số cũ.
- [x] Chụp ảnh model cho báo cáo (17/12/2026): ảnh toàn dàn `pv4x4` ở `report/final/graphics/sl-model-pv4x4.png`. Subsystem `PV` và hộp tham số Solar Cell chưa chụp, không bắt buộc.
- [ ] (Tùy chọn) Độ nhạy theo điện trở công tắc thật: chạy lại mức 1 và DES với `cfg.R_closed = 0.02` (MOSFET back-to-back) để biết tổn hao do dòng ngang trên thanh N1, N2 / S1–S4.

## Cập nhật 14/12/2026: Simulink 4 × 4 và demo

- [x] **Model 4 × 4:** `pv4x4` (tĩnh) và `pv4x4_tr` (quá độ), 9 khóa S11..S33, mã 9 bit S11 (bit 8) .. S33 (bit 0) như PCB. Dàn 3 × 3 và 4 × 4 dựng chung bằng `sl_build_grid`; tên khóa 3 × 3 đổi từ S1..S4 thành S11 S12 S21 S22 (cùng thứ tự, CSV giữ cột S1..S4).
- [x] **Nhiệt độ riêng từng tấm** (biến T là ma trận N × N), để chạy được ca NOCT (tấm che nguội hơn) như mô hình tham chiếu.
- [x] **Áp quét theo Voc** của bộ số tấm ở 25 °C (`cfg.vmax(N)`), thay 24 V / 8 V cố định (Voc đo cao hơn nhãn, dàn 3 × 3 khoảng 26 V).
- [x] **Khóa đóng 20 mΩ** (`cfg.Rsw`, biến `Rsw` của model), khi so với tham chiếu dùng 0,1 mΩ (`cfg.Rsw_check`). Model DES giữ 1 mΩ.
- [x] **Diode bypass STPS10L60D** ở cả tham chiếu và Simulink: mô hình mũ Is = 5,34e-4 A, n = 2,17, khớp đường VF max 25 °C trong 0,5–6 A (lệch ≤ 11 mV), không đổi theo nhiệt độ tấm. Diode cũ giữ ở tùy chọn `bypass = 'cu'`; test 4x4 và script tái lập số Phase 1 ghim `'cu'`, 4 bộ test 4x4 vẫn đạt.
- [x] **Dải áp pin:** `cfg.Vbat_range` = 12,5 / 13 / 13,7 / 14,3 V; `sl_check_grid` và `sl_demo_4x4` tính P ở cả dải.
- [x] **Kiểm:** PV-01..03 với bộ số đo lệch 0,00 %; `sl_check_grid(3)` và `sl_check_grid(4)` so Simulink với `pv_grid_iv` (SP, TCT, BL, HC và mã tốt nhất theo tham chiếu, 25 °C và NOCT). Kết quả ở `results/sl_check_3x3.csv`, `sl_check_4x4.csv`.
- [x] **Demo:** `sl_demo_4x4` (khoảng 1 phút): duyệt 512 mã bằng tham chiếu, chạy Simulink cho TCT và mã chọn, vẽ bóng, khóa đóng, P–V với dải áp pin; tuỳ chọn quá độ và mở model. Hướng dẫn ở `pvreconfig-sim/README.md`, mục Demo.
- [ ] Chưa chạy lại `sl_run_compare`, `sl_transient_tests`, `sl_des_check` và cả `run_all` với bộ số đo và diode mới; số trong `results/` vẫn là bản theo nhãn. Chờ số đo nắng yếu (task 03) rồi chạy một lượt, sao lưu `results/` trước.
- [x] Đã gia hạn MATLAB ngày 16/12/2026 đến 15/01/2027 theo [bàn giao báo cáo](../../../report/final/HANDOFF.md).

## Tiêu chí xong

`sl_des_check` báo "ĐẠT", hoặc ghi rõ nguyên nhân lệch và vì sao chấp nhận được.
