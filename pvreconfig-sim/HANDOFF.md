# Bàn giao mô phỏng PA1, PA2 và dàn đối chứng

[Báo cáo 65 trang](../report/final/report.pdf) · [Hướng dẫn chạy](GUIDE.md) · [Tiến độ](../docs/progress/README.md)

## Dữ liệu dùng trong báo cáo ngày 20/12/2026

| Mục | Đối chứng hoặc PA1 | PA2 |
|---|---|---|
| [4.3 · Kiểm tra mô hình](../report/final/report.pdf#page=23) | [82 ca TEKI 3 × 3](results/sl_check_3x3.csv) và [78 ca PA1 9 V giả định](results/sl_pa1_9v.csv) | [92 ca TEKI 4 × 4](results/sl_check_4x4.csv) |
| [4.5.1 · Chín kịch bản](../report/final/report.pdf#page=25) | [PA1 tăng trung bình 8,33%](results/sl_pa1_9v.csv) | [PA2 tăng trung bình 3,52%](results/sl_gain_4x4_do_tonghop.csv) |
| [4.5.2 · Phân phối ở 13 V theo NOCT](../report/final/report.pdf#page=26) | [512 mẫu, trung bình 8,27%](results/pa1_gain_distribution.csv) | [65.506 mẫu, trung bình 8,38%](results/exhaustive_4x4_summary_full_noct_do.csv) |
| [5.2.1 · Dòng và áp](../report/final/report.pdf#page=30) | [Cực trị tĩnh PA1](results/stress_3x3_9v.csv) | [Khóa và bus PA2](results/stress_4x4.csv), [diode](results/candidate_4x4_diode.csv) |

Mỗi dàn dùng TCT của mình làm mốc. Bảng 5.2 ở trang 31 tổng hợp dòng có dự phòng của hai bo. Mô hình PA1 cần cập nhật sau khi có số đo tấm 9 V khi nóng.

**Dọn thư mục ngày 20/12.** MATLAB đã đối chiếu từng phần của ma trận công suất, mã che, bức xạ và điện áp trong 68 tệp tạm với bốn tệp MAT tổng hợp. Cả bốn bộ đều khớp 17/17 đợt. Đã dọn cache, ba nhật ký chạy dở và thư mục dò lỗi R2026b. Các lượt kiểm tra sau dùng trực tiếp MAT và CSV đã lưu. Nếu chạy quét toàn bộ từ đầu, chương trình sẽ tính lại và tạo cache mới.

## PA1 và phạm vi đối chiếu ngày 20/12/2026

- Từ thư mục này chạy `addpath grid; stress_3x3_9v();` để dựng [cực trị dòng, áp và tổn hao](results/stress_3x3_9v.csv). [Hàm tính](grid/stress_3x3_9v.m) dùng tấm 9 V, 20 W giả định, 512 mẫu che, 16 mã, 2 chế độ nhiệt và 6 mức áp, tổng 98.304 điểm. Đã kiểm cân bằng dòng và công suất. [PA1](../docs/pcb/pa1/mua-hang-vn.md) dùng mức bus 9,17 A gồm dự phòng. Phép tính này không chạy Simulink.
- [Đối chiếu hai mô hình](simulink/sl_check_grid.m) dùng bộ TEKI 6 V với khóa lý tưởng bên MATLAB và 0,1 mΩ bên Simulink. Duyệt đủ mã bên MATLAB, chọn SP, TCT, BL, HC và mã tốt nhất ở đỉnh P–V hoặc 13 V để tính lại bên Simulink. So đỉnh và các mức 12,5 / 13 / 13,7 / 14,3 V. Mẫu số là giá trị lớn hơn giữa công suất tham chiếu tại điểm xét và 5% công suất cực đại tham chiếu.
- [82 trường hợp 3×3](results/sl_check_3x3.csv) lệch tối đa 0,452%. [92 trường hợp 4×4](results/sl_check_4x4.csv) lệch tối đa 0,0008%. Bộ [72 ca chung](results/compare_pwm_arrays.csv) là MATLAB tĩnh. [PA1 với tấm 9 V giả định](results/sl_pa1_9v.csv) có 78 trường hợp kiểm tra ở 0,1 mΩ, lệch tối đa 0,001513%. Chưa có đặc tuyến đo của tấm 9 V.
- Từ thư mục này, chạy lần lượt trong MATLAB với các mô hình đã đóng. Dùng `setup_path`, `sl_report_pa1`, `pa1_gain_distribution` và `sl_report_comparison`. [Chương trình PA1](simulink/sl_report_pa1.m) chỉ thay tham số tấm trong bộ nhớ. Hai mô hình 3×3 trên đĩa vẫn dùng TEKI. Cột `chosen` là mã chọn ở 13 V. Cột `level` chỉ thay đổi bức xạ của sáu ca che theo vùng. Lặp lại Sáng đều, Bóng dài và Ngẫu nhiên của mức 300 khi tính trung bình ở mức 50 và 500.
- Lọc NOCT, 20 mΩ, mức 300 để lấy chín ca đánh giá. Mức tăng trung bình là 8,33% ở PA1 và 3,52% ở [PA2](results/sl_gain_4x4_do_tonghop.csv). Các cột BL và HC của PA2 lấy từ [lần chạy 20 mΩ](results/sl_pa2_standard.csv). [P–V PA1](results/sl_pa1_diagonal.csv) và [P–V PA2](results/sl_pa2_diagonal.csv) dùng bóng chéo. [Dòng PA1](results/sl_diagonal_3x3_tr.csv) và [dòng PA2](results/sl_diagonal_4x4_tr.csv) ứng với TCT sang SP lúc 10 ms. [Phân phối PA1](results/pa1_gain_distribution.csv) dùng đủ 512 mẫu của mô hình MATLAB lý tưởng.

**19/12/2026 · Hoàn tất cả hai chế độ nhiệt.** [Nhật ký](results/exhaustive_4x4_full_do_log.txt) ghi đợt 17/17 của NOCT kết thúc lúc 07:43 ngày 18/12 và của 25 °C lúc 04:16 ngày 19/12. Đã đưa [bảng kết quả và đối chiếu chín kịch bản Simulink](../docs/info/ket-qua-mo-phong-4x4.md) vào docs. [Mục 4.5.2 của báo cáo ngày 20/12](../report/final/report.pdf#page=26) đã có phân phối mức tăng ở 13 V.

Nhóm chốt GĐ1 không đo thêm. Lượt quét dùng mô hình tham chiếu MATLAB với bộ số đo tấm 1 và khóa lý tưởng.

## Lần chạy

| Hạng mục | Giá trị |
|---|---|
| Lệnh | `matlab -batch "cd('D:/Documents/261/4041/pvreconfig-sim'); parpool('Threads', 6); run('grid/run_exhaustive_4x4_full.m')" -logfile results/exhaustive_4x4_full_do_log.txt`, khởi chạy tách session bằng `Start-Process`, đặt BelowNormal cho tiến trình `MATLAB` |
| Bắt đầu | 17/12/2026 khoảng 01:25 |
| Thông số | Bộ số đo `'do'`, mặc định của `pv_module_params`; diode STPS10L60D; tấm che 300 W/m²; `kmax` 16; đợt 1000 kiểu che |
| Pool | **6 worker dạng luồng** (`parpool('Threads', 6)` tạo trước, script dùng lại pool có sẵn). Dùng chung bộ nhớ: cả MATLAB khoảng 1,6 GB, so với khoảng 5,4 GB khi chạy 5 worker dạng tiến trình. Chạy đủ 6 lõi. |
| Thứ tự | NOCT trước (109 143 s), rồi 25 °C (73 973 s). Mỗi chế độ chạy 17 đợt. |
| Chỉ tiêu lưu | P tại 13, 26, 28,8 V và Pmax. Không có 12,5 hay 14,3 V vì `Vbat` trong `run_exhaustive_4x4.m` cố định `[13 26 28.8]` |
| Không ghi đè | Tên file có hậu tố `_do`; bản bộ nhãn `exhaustive_4x4_full*.mat` giữ nguyên, đang ở chế độ chỉ đọc |
| Sao lưu trước khi chạy | `D:\Documents\261\backup_sim\truoc_quet_du_4x4_do_20261217`, chỉ đọc |

Hai lần đầu dùng 5 tiến trình đã dừng trước khi lưu đợt đầu tiên. Lần chạy hoàn tất dùng 6 luồng.

## Kiểm tra lần chạy đã lưu

Mỗi chế độ nhiệt có 17 đợt và đã qua kiểm tra đối xứng. Hai tệp MAT đều có ma trận công suất kích thước 16 558 × 512 × 4. Đã tính lại mức tăng trung bình, cực đại, số kiểu tăng trên 5 % và số kiểu TCT đạt ít nhất 99,5 % tối ưu từ MAT, khớp tám dòng CSV.

- Bộ đo có hậu tố `_do`. Giữ cả hai MAT theo nhãn để đối chiếu kết quả cũ. Các tệp cache từng đợt đã được dọn.
- Nếu cần chạy lại, bảo toàn log và các kết quả hiện có trước. Xem [hướng dẫn](GUIDE.md#5-quét-toàn-bộ-kiểu-che).

## Tệp kết quả

`run_exhaustive_4x4` tự gọi `exhaustive_4x4_summary` sau mỗi chế độ nhiệt để ghi bảng CSV.

| Chế độ | MAT | CSV tổng hợp |
|---|---|---|
| NOCT | `results/exhaustive_4x4_full_noct_do.mat` | `results/exhaustive_4x4_summary_full_noct_do.csv` |
| 25 °C | `results/exhaustive_4x4_full_do.mat` | `results/exhaustive_4x4_summary_full_do.csv` |

Bản tóm tắt dạng chữ, gồm các trạng thái thắng nhiều nhất và 10 kiểu che lợi nhất, nằm trong log. Muốn tính lại CSV: `S = exhaustive_4x4_summary(load('results/exhaustive_4x4_full_noct_do.mat'))`.

**Cách đọc CSV.** Mỗi dòng ứng với một chỉ tiêu trong bốn chỉ tiêu `13 V`, `26 V`, `28.8 V` và `Pmax`.

| Cột báo cáo | Cột CSV |
|---|---|
| Lợi TB so với TCT | `switch_vs_TCT_mean_pct` |
| Kiểu lợi > 5 % | `switch_vs_TCT_n_over5`, phần trăm chia cho `n_patterns` |
| Lợi lớn nhất | `switch_vs_TCT_max_pct` |
| Số mã trong tập phủ tìm bằng thuật toán tham lam | `need` |
| TCT đạt trong 0,5 % | `tct_within_0p5` |

Đọc cột `switch_vs_TCT_mean_pct` khi so với TCT. Cột `switch_vs_fixed_mean_pct` so với mã cố định có công suất trung bình lớn nhất. Hai mốc khác nhau ở 13 V, 25 °C.

## Kết quả 25 °C (19/12/2026)

[CSV 25 °C](results/exhaustive_4x4_summary_full_do.csv) · [MAT 25 °C](results/exhaustive_4x4_full_do.mat) · Thời gian quét 73 973 s. Cùng 65 506 kiểu che gốc và mức che 300 W/m² như NOCT.

| Chỉ tiêu | Tăng TB so với TCT | Kiểu tăng > 5 % | Tăng lớn nhất | Số mã phủ | TCT trong 0,5 % tốt nhất |
|---|---:|---:|---:|---:|---:|
| 13 V | 10,061 % | 52 931 (80,8 %) | 25,12 % | 287 | 562 (0,9 %) |
| Pmax | 5,115 % | 28 676 (43,8 %) | 23,28 % | 258 | 18 582 (28,4 %) |
| 26 V | 0,028 % | 0 | 0,85 % | 4 | 65 018 (99,3 %) |
| 28,8 V | Không xác định | 0 | 0,00 % | 1 | 65 506 (100 %) |

Ở 13 V, SP là mã cố định có công suất trung bình cao nhất. Chọn mã theo bóng che tăng trung bình 8,898 % so với SP và 10,061 % so với TCT. Ở 28,8 V, có 152 kiểu mà mọi mã đều cho 0 W sau khi quy công suất âm về 0. Tỉ lệ 0/0 làm trung bình thành `NaN`.

## Kết quả NOCT (18/12/2026)

Ngoài trời 30 °C, NOCT 45 °C, tấm che 300 W/m², bộ số đo, diode STPS10L60D. 65 506 kiểu che gốc, 16 558 đại diện sau gộp đối xứng, bỏ 29 kiểu tầm thường. Chạy 109 143 s, khoảng 30 giờ. Tóm tắt dạng chữ ở dòng 29–95 của `results/exhaustive_4x4_full_do_log.txt`.

Sao lưu: `D:\Documents\261\backup_sim\exhaustive_4x4_full_noct_do_20261218\` gồm MAT và CSV, chỉ đọc. File MAT trong `results/` cũng đã đặt chỉ đọc.

**Bảng chính, so với TCT cố định.** TCT cũng là cấu hình cố định tốt nhất ở cả bốn chỉ tiêu.

| Chỉ tiêu | Lợi TB | Kiểu lợi > 5 % | Lợi lớn nhất | Số mã phủ | TCT trong 0,5 % tốt nhất |
|---|---|---|---|---|---|
| 13 V | +8,38 % | 43 555 (66,5 %) | +27,0 % | 240 | 3 065 (4,7 %) |
| Pmax | +3,95 % | 22 846 (34,9 %) | +21,7 % | 252 | 24 464 (37,3 %) |
| 26 V | 0 | 0 | 0 | 1 | 100 % |
| 28,8 V | Không xác định | 0 | 0 | 1 | 100 % |

Ở 28,8 V, có 1 608 kiểu che mà mọi mã đều cho 0 W sau khi quy công suất âm về 0. Tỉ lệ 0/0 làm trung bình thành `NaN`. Mức tăng lớn nhất ở các kiểu có tỉ lệ xác định là 0 %.

**So với bộ nhãn, cùng NOCT.** Bộ nhãn chạy ngày 18/11.

| Chỉ tiêu | Bộ số đo | Bộ nhãn |
|---|---|---|
| 13 V, lợi TB | +8,38 % | +8,20 % |
| 13 V, kiểu lợi > 5 % | 66,5 % | 26,8 % |
| 13 V, lợi lớn nhất | +27,0 % | +49,5 % |
| 13 V, trạng thái cần | 240 | 86 |
| 13 V, TCT trong 0,5 % | 4,7 % | 49,7 % |
| Pmax, lợi TB | +3,95 % | +0,95 % |
| Pmax, kiểu lợi > 5 % | 34,9 % | 5,1 % |
| Pmax, lợi lớn nhất | +21,7 % | +18,5 % |
| Pmax, trạng thái cần | 252 | 72 |
| Pmax, TCT trong 0,5 % | 37,3 % | 74,2 % |

**Pmax theo số tấm bị che k.** Log chỉ in bảng này cho Pmax.

| k | Số kiểu gốc | TCT trong 0,5 % | Lợi TB | Kiểu > 5 % | Lợi lớn nhất |
|---|---|---|---|---|---|
| 1 | 16 | 100 % | 0 | 0 | 0 |
| 2 | 120 | 80 % | +1,21 % | 24 | +6,1 % |
| 3 | 560 | 65 % | +1,26 % | 0 | +4,8 % |
| 4 | 1 812 | 73 % | +1,31 % | 156 | +11,5 % |
| 5 | 4 368 | 68 % | +2,17 % | 924 | +20,7 % |
| 6 | 8 008 | 52 % | +3,82 % | 2 772 | +21,7 % |
| 7 | 11 440 | 36 % | +4,06 % | 3 524 | +18,9 % |
| 8 | 12 858 | 26 % | +3,52 % | 3 078 | +16,2 % |
| 9 | 11 440 | 33 % | +4,30 % | 4 860 | +14,3 % |
| 10 | 8 008 | 28 % | +4,75 % | 3 680 | +11,6 % |
| 11 | 4 368 | 35 % | +5,54 % | 2 448 | +13,0 % |
| 12 | 1 812 | 16 % | +5,89 % | 1 328 | +15,5 % |
| 13 | 560 | 9 % | +2,95 % | 52 | +6,0 % |
| 14 | 120 | 100 % | 0 | 0 | 0 |
| 15 | 16 | 100 % | 0 | 0 | 0 |

**Trạng thái thắng nhiều nhất ở 13 V.** Đếm theo kiểu che gốc. Có 464 trạng thái từng thắng.

| Trạng thái | Số khóa đóng | Số kiểu che |
|---|---|---|
| `000000111` | 3 | 2 462 |
| `000111111` | 6 | 2 058 |
| `111000000` | 3 | 1 798 |
| `111111000` | 6 | 1 708 |
| `111000111` | 6 | 1 680 |
| SP | 0 | 1 416 |

TCT chỉ thắng 166 kiểu che ở 13 V. Ở Pmax, TCT thắng nhiều nhất với 2 470 kiểu.

**Kiểu che lợi nhất ở Pmax.** Có 6 tấm bị che, nằm trong hai hàng kề nhau, mỗi hàng 3 tấm: TCT cho 54,9 W, trạng thái tốt nhất cho 66,8 W, tức +21,7 %.

**Đọc số.**
- Ở 13 V, lợi trung bình gần bằng bộ nhãn, nhưng trải đều hơn: 2/3 số kiểu che lợi trên 5 %, so với khoảng 1/4 ở bộ nhãn. Lợi lớn nhất thấp hơn, 27 % so với 49 %.
- Ở Pmax, lợi trung bình gấp khoảng 4 lần bộ nhãn. Với bộ số đo, tấm bị che yếu hơn, nên MPPT trên TCT không còn bù được như với bộ nhãn.
- 9 ca chuẩn Simulink, cùng bộ số đo, NOCT, G_sh 300, cho +3,52 % ở 13 V. Quét toàn bộ ra +8,38 % vì trung bình chia đều theo kiểu che gốc: k = 6–10 chiếm khoảng 79 % số kiểu, tức nghiêng về che nặng.
- Đây là mức trần: chọn trạng thái tốt nhất trong 512 cho từng kiểu che, chưa trừ thời gian quét và chưa xét tần suất che thật.
- Ở 13 V, thuật toán tham lam tìm được tập phủ gồm 240 mã theo NOCT và 287 mã ở 25 °C. Mỗi kiểu che có ít nhất một mã đạt 99,5 % mức tốt nhất. Chưa chứng minh số mã này nhỏ nhất.

## Phạm vi số liệu trong báo cáo

Nhóm lưu riêng [72 trường hợp so sánh tĩnh](results/compare_pwm_arrays.csv) cho dàn đối chứng, PA1 và PA2. [Kế hoạch thử nghiệm](../docs/progress/undone/07-thuc-nghiem.md) so Wh ròng trên cùng lịch che. Ví dụ ở trang 57 dùng dữ liệu giả định.

Đã đưa [phân phối ở 13 V](../docs/info/ket-qua-mo-phong-4x4.md#phân-phối-mức-tăng-ở-13-v) vào hình 4.3 và bảng 4.6 trên trang 26. Kết luận trang 52 ghi mức tăng trên 5 % ở 66,5 % số kiểu che theo NOCT. Báo cáo giữ riêng chín ca Simulink và tập quét toàn bộ MATLAB. Các chỉ tiêu Pmax, 26 V, 28,8 V và ước tính bù chi phí quét lưu trong docs. Xem [bàn giao báo cáo](../report/final/HANDOFF.md).
