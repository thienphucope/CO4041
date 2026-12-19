# Bàn giao: quét toàn bộ kiểu che 4 × 4 với bộ số đo

**19/12/2026 · Hoàn tất cả hai chế độ nhiệt.** [Nhật ký](results/exhaustive_4x4_full_do_log.txt) ghi đợt 17/17 của NOCT kết thúc lúc 07:43 ngày 18/12 và của 25 °C lúc 04:16 ngày 19/12. Đã đưa [bảng kết quả và đối chiếu chín kịch bản Simulink](../docs/info/ket-qua-mo-phong-4x4.md) vào docs. [Mục 4.6 của báo cáo](../report/final/report.pdf#page=27) đã có phân phối mức tăng ở 13 V.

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

**Các lần khởi chạy trước.**
- 00:30: dừng ngay sau khi parpool kết nối 5 worker dạng tiến trình, chưa lưu đợt nào, không có crash dump hay lỗi trong Event Log; máy còn khoảng 0,4 GB RAM trống. Log `results/exhaustive_4x4_full_do_log_run1.txt`.
- 01:18: 5 worker dạng tiến trình, nhóm dừng sau vài phút để đổi sang pool luồng cho nhanh và nhẹ RAM hơn. Log `results/exhaustive_4x4_full_do_log_run2.txt`.

## Kiểm tra lần chạy đã lưu

Mỗi chế độ nhiệt có 17 đợt và đã qua kiểm tra đối xứng. Hai tệp MAT đều có ma trận công suất kích thước 16 558 × 512 × 4. Đã tính lại mức tăng trung bình, cực đại, số kiểu tăng trên 5 % và số kiểu TCT đạt ít nhất 99,5 % tối ưu từ MAT, khớp tám dòng CSV.

- Cache từng đợt ở `results/cache/exhaustive_4x4_full_noct_do/` và `results/cache/exhaustive_4x4_full_do/`, đã gitignore.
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

## Điền vào báo cáo

Đã đưa [phân phối ở 13 V](../docs/info/ket-qua-mo-phong-4x4.md#phân-phối-mức-tăng-ở-13-v) vào hình 4.5 và bảng 4.3 trên trang 27. Kết luận trang 46 ghi mức tăng trên 5 % ở 66,5 % số kiểu che theo NOCT. Báo cáo giữ riêng chín ca Simulink và tập quét toàn bộ MATLAB. Các chỉ tiêu Pmax, 26 V, 28,8 V và ước tính bù chi phí quét lưu trong docs. Xem [bàn giao báo cáo](../report/final/HANDOFF.md).
