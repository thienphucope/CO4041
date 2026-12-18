# Bàn giao: quét toàn bộ kiểu che 4 × 4 với bộ số đo

**17/12/2026.** Phiên sau đọc kết quả lần quét này, điền vào báo cáo cuối kỳ chỗ `\dien` duy nhất còn lại ở ch.04, rồi đồng bộ các chương liên quan. Nhóm đã chốt: giai đoạn 1 không đo thêm, mô phỏng chạy theo số lý thuyết hiện có.

**18/12/2026 · NOCT xong, 25 °C đang chạy.** NOCT xong 07:43, số ở mục [Kết quả NOCT](#kết-quả-noct-18122026). 25 °C bắt đầu ngay sau đó, đợt 2/17 xong 09:41, khoảng 1 giờ mỗi đợt, MATLAB ước xong khoảng 0 h ngày 19/12. Chưa đưa số nào vào báo cáo.

## Lần chạy

| Hạng mục | Giá trị |
|---|---|
| Lệnh | `matlab -batch "cd('D:/Documents/261/4041/pvreconfig-sim'); parpool('Threads', 6); run('grid/run_exhaustive_4x4_full.m')" -logfile results/exhaustive_4x4_full_do_log.txt`, khởi chạy tách session bằng `Start-Process`, đặt BelowNormal cho tiến trình `MATLAB` |
| Bắt đầu | 17/12/2026 khoảng 01:25 |
| Thông số | Bộ số đo `'do'`, mặc định của `pv_module_params`; diode STPS10L60D; tấm che 300 W/m²; `kmax` 16; đợt 1000 kiểu che |
| Pool | **6 worker dạng luồng** (`parpool('Threads', 6)` tạo trước, script dùng lại pool có sẵn). Dùng chung bộ nhớ: cả MATLAB khoảng 1,6 GB, so với khoảng 5,4 GB khi chạy 5 worker dạng tiến trình. Chạy đủ 6 lõi. |
| Thứ tự | NOCT trước, rồi 25 °C; mỗi chế độ 17 đợt, khoảng 13 giờ theo lần chạy bộ nhãn 18/11 |
| Chỉ tiêu lưu | P tại 13, 26, 28,8 V và Pmax. Không có 12,5 hay 14,3 V vì `Vbat` trong `run_exhaustive_4x4.m` cố định `[13 26 28.8]` |
| Không ghi đè | Tên file có hậu tố `_do`; bản bộ nhãn `exhaustive_4x4_full*.mat` giữ nguyên, đang ở chế độ chỉ đọc |
| Sao lưu trước khi chạy | `D:\Documents\261\backup_sim\truoc_quet_du_4x4_do_20261217`, chỉ đọc |

**Các lần khởi chạy trước.**
- 00:30: dừng ngay sau khi parpool kết nối 5 worker dạng tiến trình, chưa lưu đợt nào, không có crash dump hay lỗi trong Event Log; máy còn khoảng 0,4 GB RAM trống. Log `results/exhaustive_4x4_full_do_log_run1.txt`.
- 01:18: 5 worker dạng tiến trình, nhóm dừng sau vài phút để đổi sang pool luồng cho nhanh và nhẹ RAM hơn. Log `results/exhaustive_4x4_full_do_log_run2.txt`.

**Muốn nhanh hơn.** Profile "Threads" giới hạn 6 worker, bằng số lõi P; không đổi được bằng lệnh. Nếu user mở MATLAB desktop: Home → Parallel → Create and Manage Clusters → chọn `Threads` → Edit → `NumWorkers` = 14 → Done. Sau đó dừng lần chạy hiện tại và chạy lại lệnh trên với `parpool('Threads', 14)`; các đợt đã có trong cache không tính lại.

## Kiểm tiến độ

- Đọc cuối `results/exhaustive_4x4_full_do_log.txt`. Mỗi đợt xong in `Đợt k/17` kèm ước lượng thời gian còn lại.
- Cache từng đợt ở `results/cache/exhaustive_4x4_full_noct_do/` và `results/cache/exhaustive_4x4_full_do/`, đã gitignore.
- Kiểm tiến trình: `Get-Process MATLAB`. Không tự `Stop-Process` MATLAB; nếu cần dừng, nhờ user chạy `! taskkill /F /IM MATLAB.exe`.
- **Bị ngắt thì chạy lại đúng lệnh ở bảng trên**; các đợt đã có trong cache được nạp lại, không tính lại. Đổi tên log cũ trước để không mất. Pool luồng chạy được vì vòng `parfor` chỉ dùng `pv_grid_iv`, `interp1` và hàm ẩn danh.

Khởi chạy tách session ở mức ưu tiên thấp, không dùng `run_in_background` của Bash vì harness có thể dừng MATLAB khi thiếu RAM.

## Kết quả sẽ có

`run_exhaustive_4x4` tự gọi `exhaustive_4x4_summary` sau mỗi chế độ nhiệt, nên khi xong có:

| Chế độ | MAT | CSV tổng hợp |
|---|---|---|
| NOCT | `results/exhaustive_4x4_full_noct_do.mat` | `results/exhaustive_4x4_summary_full_noct_do.csv` |
| 25 °C | `results/exhaustive_4x4_full_do.mat` | `results/exhaustive_4x4_summary_full_do.csv` |

Bản tóm tắt dạng chữ, gồm các trạng thái thắng nhiều nhất và 10 kiểu che lợi nhất, nằm trong log. Muốn tính lại CSV: `S = exhaustive_4x4_summary(load('results/exhaustive_4x4_full_noct_do.mat'))`.

**Cách đọc CSV.** Mỗi dòng là một chỉ tiêu `13 V`, `26 V`, `28.8 V`, `Pmax`. Cột dùng cho báo cáo, cùng cách đã dùng cho bảng bộ nhãn `tab:4x4-quet`:

| Cột báo cáo | Cột CSV |
|---|---|
| Lợi TB so với TCT | `switch_vs_TCT_mean_pct` |
| Kiểu lợi > 5 % | `switch_vs_TCT_n_over5`, phần trăm chia cho `n_patterns` |
| Lợi lớn nhất | `switch_vs_TCT_max_pct` |
| Số trạng thái cần | `need` |
| TCT đạt trong 0,5 % | `tct_within_0p5` |

Mốc để so là bộ nhãn: 13 V NOCT 8,203 %, 17 523 kiểu, max 49,49 %, cần 86; 13 V 25 °C 10,16 %, cần 201; Pmax NOCT 0,952 %; Pmax 25 °C 1,71 %. Kỳ vọng định tính: bộ số đo có `Rsh ≈ 9,8 Ω` làm tấm che yếu, nên mức lợi có thể khác bộ nhãn; 9 ca chuẩn với bộ số đo cho 3,52 % ở NOCT, G_sh 300.

## Kết quả NOCT (18/12/2026)

Ngoài trời 30 °C, NOCT 45 °C, tấm che 300 W/m², bộ số đo, diode STPS10L60D. 65 506 kiểu che gốc, 16 558 đại diện sau gộp đối xứng, bỏ 29 kiểu tầm thường. Chạy 109 143 s, khoảng 30 giờ. Tóm tắt dạng chữ ở dòng 29–95 của `results/exhaustive_4x4_full_do_log.txt`.

Sao lưu: `D:\Documents\261\backup_sim\exhaustive_4x4_full_noct_do_20261218\` gồm MAT và CSV, chỉ đọc. File MAT trong `results/` cũng đã đặt chỉ đọc.

**Bảng chính, so với TCT cố định.** TCT cũng là cấu hình cố định tốt nhất ở cả bốn chỉ tiêu.

| Chỉ tiêu | Lợi TB | Kiểu lợi > 5 % | Lợi lớn nhất | Trạng thái cần | TCT trong 0,5 % tốt nhất |
|---|---|---|---|---|---|
| 13 V | +8,38 % | 43 555 (66,5 %) | +27,0 % | 240 | 3 065 (4,7 %) |
| Pmax | +3,95 % | 22 846 (34,9 %) | +21,7 % | 252 | 24 464 (37,3 %) |
| 26 V | 0 | 0 | 0 | 1 | 100 % |
| 28,8 V | 0 | 0 | 0 | 1 | 100 % |

Ở 28,8 V, cột lợi trung bình trong CSV là `NaN` vì có 1 608 kiểu che mà mọi trạng thái cho cùng công suất. Ở mọi kiểu che, TCT vẫn trong 0,5 % tốt nhất.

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
- Số trạng thái cần để phủ mọi kiểu che trong 0,5 % là 240 ở 13 V, cao hơn nhiều so với 86 của bộ nhãn. Ch.06 đã chốt quét đủ 512 mã, xem mục 4 bên dưới.

## Điền vào báo cáo

Đọc trước **mục "Quy tắc trình bày" ở đầu [report/final/HANDOFF.md](../report/final/HANDOFF.md)**: báo cáo standalone, không ghi tên file, CSV hay script; số liệu vào bảng; đề mục kiểu báo cáo; ít ngoặc đơn.

1. **Ch.04, tiểu mục "Toàn bộ kiểu che" của mục Kết quả dàn 4 × 4.** Thay `\dien{...}` bằng bảng mới cùng cột với `tab:4x4-quet`, nhãn đề xuất `tab:4x4-quet-do`, ghi "bộ số đo". Thêm 2–3 gạch đầu dòng so với bộ nhãn và với 9 ca chuẩn. Nếu muốn gộp, có thể đổi `tab:4x4-quet` thành bảng hai nhóm dòng bộ nhãn và bộ số đo.
2. **Ch.04 `tab:nhom-kq`**: thêm dòng "Quét toàn bộ kiểu che 4 × 4, bộ số đo, STPS10L60D, 17–18/12".
3. **Ch.04 `tab:tra-loi`**: thêm dòng "4 × 4, toàn bộ kiểu che, bộ số đo".
4. **Ch.06**: từ 18/12, mục quy tắc chọn mã ghi nhóm quét đủ 512 mã, tập mã có thể thu gọn theo phân bố mã tối ưu khi quét toàn bộ kiểu che. Không thay bằng số `need` 240, vì con số này phủ 100 % kiểu che trong 0,5 % nên gần một nửa 512 mã. Muốn thu gọn thì tính đường "số mã quét" theo "mất bao nhiêu % so với tốt nhất" từ MAT NOCT, có trọng số đối xứng, rồi bàn với nhóm. Bản xem trước 11/17 đợt cho 20 mã mất khoảng 0,33 %.
5. **Ch.08 và tóm tắt ch.00**: chỉ sửa nếu số mới làm đổi kết luận; nếu không, thêm một gạch đầu dòng ở ch.08.
6. Dựng PDF 3 lượt bằng MiKTeX theo cuối `report/final/HANDOFF.md`, kiểm không còn `\dien`, tham chiếu thiếu hay `Overfull`, rồi xem lại trang có bảng mới.
7. Cập nhật `report/final/HANDOFF.md`, `docs/progress/undone/10-bao-cao-ket-qua.md`, `01-hoan-thien-simulink.md`, `11-phan-hoa-cau-hinh.md`, `docs/progress/README.md`. Commit khi user đồng ý.

## Nếu không chờ được

Có thể điền ngay phần NOCT khi `exhaustive_4x4_summary_full_noct_do.csv` xuất hiện, để 25 °C là một dòng `\dien` riêng. Không bịa số và không dùng số bộ nhãn thay cho bộ số đo.
