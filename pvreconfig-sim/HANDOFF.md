# Bàn giao: quét toàn bộ kiểu che 4 × 4 với bộ số đo

**17/12/2026.** Phiên sau đọc kết quả lần quét này, điền vào báo cáo cuối kỳ chỗ `\dien` duy nhất còn lại ở ch.04, rồi đồng bộ các chương liên quan. Nhóm đã chốt: giai đoạn 1 không đo thêm, mô phỏng chạy theo số lý thuyết hiện có.

## Lần chạy

| Hạng mục | Giá trị |
|---|---|
| Lệnh | `matlab -batch "cd('D:/Documents/261/4041/pvreconfig-sim'); parpool('Threads', 6); run('grid/run_exhaustive_4x4_full.m')" -logfile results/exhaustive_4x4_full_do_log.txt`, khởi chạy tách session bằng `Start-Process`, đặt BelowNormal cho tiến trình `MATLAB` |
| Bắt đầu | 17/12/2026 khoảng 01:40 |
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

## Điền vào báo cáo

Đọc trước **mục "Quy tắc trình bày" ở đầu [report/final/HANDOFF.md](../report/final/HANDOFF.md)**: báo cáo standalone, không ghi tên file, CSV hay script; số liệu vào bảng; đề mục kiểu báo cáo; ít ngoặc đơn.

1. **Ch.04, tiểu mục "Toàn bộ kiểu che" của mục Kết quả dàn 4 × 4.** Thay `\dien{...}` bằng bảng mới cùng cột với `tab:4x4-quet`, nhãn đề xuất `tab:4x4-quet-do`, ghi "bộ số đo". Thêm 2–3 gạch đầu dòng so với bộ nhãn và với 9 ca chuẩn. Nếu muốn gộp, có thể đổi `tab:4x4-quet` thành bảng hai nhóm dòng bộ nhãn và bộ số đo.
2. **Ch.04 `tab:nhom-kq`**: thêm dòng "Quét toàn bộ kiểu che 4 × 4, bộ số đo, STPS10L60D, 17–18/12".
3. **Ch.04 `tab:tra-loi`**: thêm dòng "4 × 4, toàn bộ kiểu che, bộ số đo".
4. **Ch.06**: `tab:cach-quet` dòng "Quét tập rút gọn" và `tab:tham-so-fw` dòng "Tập ứng viên C" đang dùng 86 mã của bộ nhãn; đổi theo cột `need` của dòng 13 V NOCT bộ số đo, tính lại thời gian một lần quét bằng số mã nhân 25 ms và ngưỡng `T_q` từ 5 % thời gian quét.
5. **Ch.08 và tóm tắt ch.00**: chỉ sửa nếu số mới làm đổi kết luận; nếu không, thêm một gạch đầu dòng ở ch.08.
6. Dựng PDF 3 lượt bằng MiKTeX theo cuối `report/final/HANDOFF.md`, kiểm không còn `\dien`, tham chiếu thiếu hay `Overfull`, rồi xem lại trang có bảng mới.
7. Cập nhật `report/final/HANDOFF.md`, `docs/progress/undone/10-bao-cao-ket-qua.md`, `01-hoan-thien-simulink.md`, `11-phan-hoa-cau-hinh.md`, `docs/progress/README.md`. Commit khi user đồng ý.

## Nếu không chờ được

Có thể điền ngay phần NOCT khi `exhaustive_4x4_summary_full_noct_do.csv` xuất hiện, để 25 °C là một dòng `\dien` riêng. Không bịa số và không dùng số bộ nhãn thay cho bộ số đo.
