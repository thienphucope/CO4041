# Kết quả mô phỏng tái cấu hình dàn PV 4 × 4

**Cập nhật ngày 19/12/2026.** Ở 13 V, khi chọn mã tốt nhất cho từng kiểu che, công suất dàn tăng trung bình **8,38 % theo NOCT** và **10,06 % ở 25 °C** so với giữ TCT. Đây là mức tăng công suất tĩnh trong mô hình. Để biết ắc quy nhận thêm bao nhiêu Wh, còn phải tính thời gian quét, biến động bóng che và tổn hao khi sạc.

[Đối chiếu với năm nghiên cứu và so sánh quét 2, 4, 512 mã trên cùng dữ liệu](doi-chieu-gain-pv.md)

## Quét toàn bộ kiểu che bằng MATLAB

Dàn có 16 tấm và 9 khóa ngang. Với mỗi kiểu che, mô hình xét 512 mã, từ SP (0) đến TCT (511). Các tấm dùng cùng bộ tham số khớp từ [số đo tấm 1 ngày 09/12](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) và diode bypass STPS10L60D. [Mô hình tham chiếu](../../pvreconfig-sim/grid/pv_grid_iv.m) coi khóa đóng là lý tưởng.

- Mỗi tấm nhận 1 000 W/m² khi sáng hoặc 300 W/m² khi bị che. Ở chế độ NOCT, nhiệt độ không khí là 30 °C và NOCT danh định là 45 °C. Ở chế độ 25 °C, mọi tấm có cùng nhiệt độ.
- Trong 65 536 mẫu nhị phân, [chương trình quét](../../pvreconfig-sim/grid/run_exhaustive_4x4.m) bỏ mẫu sáng đều và 29 mẫu mà mọi mã luôn cho cùng công suất do đối xứng hàng hoặc cột. Còn **65 506 kiểu che**. Sau khi gộp các phép lật, chương trình tính trực tiếp 16 558 kiểu đại diện.
- Với mỗi kiểu che, mức tăng bằng `100 × (P tốt nhất / P TCT − 1)`. [Chương trình tổng hợp](../../pvreconfig-sim/grid/exhaustive_4x4_summary.m) tính trung bình các tỉ lệ, mỗi kiểu gốc có trọng số như nhau. Ở 13 V, hai công suất được lấy tại cùng điện áp. Với Pmax, mỗi mã được xét tại đỉnh đường P–V riêng.

| Nhiệt độ | Chỉ tiêu | Tăng TB so với TCT | Tăng lớn nhất | Số kiểu tăng trên 5 % | Số kiểu TCT đạt ≥ 99,5 % tối ưu | Số mã phủ |
|---|---|---:|---:|---:|---:|---:|
| NOCT | 13 V | 8,381 % | 27,02 % | 43 555 (66,5 %) | 3 065 | 240 |
| 25 °C | 13 V | 10,061 % | 25,12 % | 52 931 (80,8 %) | 562 | 287 |
| NOCT | Pmax | 3,951 % | 21,66 % | 22 846 (34,9 %) | 24 464 | 252 |
| 25 °C | Pmax | 5,115 % | 23,28 % | 28 676 (43,8 %) | 18 582 | 258 |
| NOCT | 26 V | 0,000 % | 0,00 % | 0 | 65 506 | 1 |
| 25 °C | 26 V | 0,028 % | 0,85 % | 0 | 65 018 | 4 |
| NOCT | 28,8 V | Không xác định | 0,00 % | 0 | 65 506 | 1 |
| 25 °C | 28,8 V | Không xác định | 0,00 % | 0 | 65 506 | 1 |

**Cách đọc bảng**

- Tại 13 V và 25 °C, SP có công suất trung bình cao nhất trong các mã cố định. Mức tăng so với SP là 8,898 %. Bảng giữ cùng mốc TCT ở cả hai chế độ nhiệt để so sánh.
- Số mã phủ là kích thước tập mã mà thuật toán tham lam tìm được để mỗi kiểu che có ít nhất một mã đạt 99,5 % công suất tốt nhất. Chưa có chứng minh tập này nhỏ nhất. [Thiết kế điều khiển](../../report/final/chapters/06-dieu-khien-firmware.tex) vẫn quét 512 mã.
- Ở 28,8 V, sau khi quy công suất âm về 0, mọi mã đều cho 0 W ở 1 608 kiểu NOCT và 152 kiểu tại 25 °C. Phép chia 0/0 làm trung bình trong CSV thành `NaN`. Các kiểu có tỉ lệ xác định đều tăng 0 %.

## Phân phối mức tăng ở 13 V

[Mục 4.6 của báo cáo](../../report/final/chapters/04-mo-phong-matlab.tex) dùng phân phối dưới đây. Với mỗi kiểu đại diện, lấy công suất cao nhất trong 512 mã ở 13 V, chia cho công suất mã 511 rồi trừ 1 và nhân 100. Dùng giá trị chưa làm tròn để xếp khoảng. Mỗi đại diện đóng góp số kiểu gốc bằng trọng số `w` trong tệp MAT.

| Mức tăng g so với TCT | Số kiểu NOCT | Tỉ lệ NOCT | Số kiểu 25 °C | Tỉ lệ 25 °C |
|---|---:|---:|---:|---:|
| 0 ≤ g ≤ 5 % | 21 951 | 33,51 % | 12 575 | 19,20 % |
| 5 % < g ≤ 10 % | 19 888 | 30,36 % | 21 562 | 32,92 % |
| 10 % < g ≤ 15 % | 13 175 | 20,11 % | 20 044 | 30,60 % |
| 15 % < g ≤ 20 % | 9 076 | 13,86 % | 9 459 | 14,44 % |
| g > 20 % | 1 416 | 2,16 % | 1 866 | 2,85 % |
| Tổng | 65 506 | 100 % | 65 506 | 100 % |

Trung vị đạt **6,68 % theo NOCT** và **9,59 % ở 25 °C**. Khoảng đầu gồm cả 1 905 kiểu NOCT và 452 kiểu ở 25 °C có mức tăng bằng 0. Tỉ lệ phần trăm trong hình và bảng được làm tròn độc lập từ số kiểu gốc.

Đoạn MATLAB sau đọc hai tệp MAT từ thư mục `pvreconfig-sim/` và in số kiểu theo khoảng, trung vị và tỉ lệ tăng trên 5 %.

```matlab
for name = ["exhaustive_4x4_full_noct_do.mat", "exhaustive_4x4_full_do.mat"]
    R = load(fullfile("results", name), "P", "w", "Vbat");
    P = double(R.P(:,:,R.Vbat == 13));
    g = 100 * (max(P,[],2) ./ P(:,512) - 1);
    all_g = repelem(g, double(R.w(:)));
    all_g = all_g(:);
    assert(numel(all_g) == 65506 && all(isfinite(all_g) & all_g >= 0))
    % Dùng khoảng đóng bên phải để các giá trị đúng ngưỡng nằm ở nhóm thấp hơn.
    group = 1 + sum(all_g > [5 10 15 20], 2);
    disp(accumarray(group, 1, [5 1])')
    disp([median(all_g), 100 * mean(all_g > 5)])
end
```

## Đối chiếu với chín kịch bản Simulink

[Chương trình chạy ngày 16/12](../../pvreconfig-sim/simulink/sl_run_4x4_do.m) dùng mô hình tham chiếu để chọn mã trong 512 trạng thái, sau đó kiểm tra mã đã chọn và TCT bằng Simulink với khóa đóng 20 mΩ. Bảng dưới lấy trung bình mức tăng ở 13 V so với TCT từ [kết quả Simulink](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv). Sáu kịch bản thay đổi bức xạ vùng che theo ba mức trong bảng. Ba kịch bản Sáng đều, Bóng dài và Ngẫu nhiên giữ phân bố riêng.

| Nhiệt độ | 50 W/m² | 300 W/m² | 500 W/m² |
|---|---:|---:|---:|
| NOCT | 7,25 % | 3,52 % | 1,64 % |
| 25 °C | 8,40 % | 4,38 % | 2,21 % |

Ở NOCT và 300 W/m², cùng che bốn tấm, công suất tăng **0 %** khi che cột trái, **2,43 %** khi che góc 2 × 2 và **14,21 %** khi che đường chéo.

Trung bình 3,52 % của chín kịch bản và 8,38 % của lượt quét toàn bộ trả lời hai câu hỏi khác nhau. Chín kịch bản minh họa ảnh hưởng của vị trí bóng che. Trong lượt quét nhị phân, **79,0 %** số kiểu có 6–10 tấm bị che. Tần suất các kiểu che ngoài trời chưa được đo, nên chưa thể dùng các trung bình này để dự báo sản lượng ngày.

## Ước tính riêng về chi phí quét

Phần này chỉ dùng để đánh giá thiết kế. Báo cáo trình bày phân phối công suất tĩnh. Chưa đo điện tiêu thụ thực tế của bo.

Theo [thiết kế điều khiển](../../report/final/chapters/06-dieu-khien-firmware.tex), sau lần quét khởi động, bộ điều khiển **kiểm tra công suất mỗi 15 phút và chỉ quét lại khi công suất giảm**. Khi công suất ổn định hoặc tăng, bộ điều khiển giữ mã. Nắng chiều giảm dần hoặc nhiễu đo vẫn có thể kích hoạt quét dù không có bóng che mới.

Bảng dưới giả sử bóng che đứng yên, dàn luôn làm việc ở 13 V và cả bốn lần kiểm tra trong một giờ đều dẫn đến quét. Mỗi lượt gồm 512 mã cùng hai lần đo TCT. Với PWM giả định 1 kHz, mỗi mã mất 30 ms nên một lượt mất 15,42 s. Một lượt trong một giờ chiếm 0,43 % thời gian, bốn lượt chiếm 1,71 %. Dàn vẫn có thể phát điện trong lúc quét.

Với từng kiểu che, đặt `P_q = (tổng công suất 512 mã + 2 × P_TCT) / 514`. Phần công suất trung bình tăng thêm trong một chu kỳ là `[(900 − 15,42) × P_tốt_nhất + 15,42 × P_q] / 900 − P_TCT`. Công thức giả sử mỗi mã phát ở công suất tĩnh trong suốt 30 ms và bộ điều khiển chọn đúng mã tốt nhất. Lấy trung bình theo từng kiểu che gốc cho kết quả sau.

| Đại lượng ở 13 V | NOCT | 25 °C |
|---|---:|---:|
| TCT cố định | 51,21 W | 52,00 W |
| Mã tốt nhất | 55,53 W | 57,22 W |
| Trong lúc quét | 49,64 W | 52,23 W |
| Tăng trước khi tính thời gian quét | 4,32 W | 5,21 W |
| Tăng sau khi tính thời gian quét | 4,22 W | 5,13 W |
| Nếu dàn ngừng phát suốt 15,42 s, mức tăng còn lại | 3,37 W | 4,23 W |
| Nếu dàn vẫn phát khi quét và mạch tiêu thụ thêm 1 W liên tục | 3,22 W | 4,13 W |
| Tỉ lệ kiểu che còn lợi trong giả định 1 W | 87,3 % | 96,9 % |

Mức 1 W là giả định để thử độ nhạy so với TCT đấu cứng. Các phép tính chưa xét tổn hao thực của khóa, thời gian quá độ, sai số chọn mã, quá trình sạc hoặc phân bố bóng che theo thời gian. Chưa thể kết luận về Wh nạp ròng. Chênh lệch tính từ số chưa làm tròn nên có thể lệch 0,01 W khi trừ hai ô trong bảng.

## Dữ liệu gốc và kiểm tra

[Nhật ký MATLAB](../../pvreconfig-sim/results/exhaustive_4x4_full_do_log.txt) ghi cả hai lượt đều qua kiểm tra đối xứng và hoàn tất 17/17 đợt. Thời điểm dưới đây là lúc kết thúc đợt cuối.

| Chế độ | Hoàn tất | Thời gian quét | Bảng tổng hợp | Ma trận công suất |
|---|---|---:|---|---|
| NOCT | 18/12/2026 07:43 | 109 143 s | [CSV NOCT](../../pvreconfig-sim/results/exhaustive_4x4_summary_full_noct_do.csv) | [MAT NOCT](../../pvreconfig-sim/results/exhaustive_4x4_full_noct_do.mat) |
| 25 °C | 19/12/2026 04:16 | 73 973 s | [CSV 25 °C](../../pvreconfig-sim/results/exhaustive_4x4_summary_full_do.csv) | [MAT 25 °C](../../pvreconfig-sim/results/exhaustive_4x4_full_do.mat) |

Đã tính lại từ hai ma trận công suất các giá trị trung bình, cực đại, số kiểu tăng trên 5 % và số kiểu TCT đạt ngưỡng 99,5 %. Kết quả khớp cả tám dòng CSV. Số mã phủ lấy từ cột `need`. Xem thêm [bàn giao mô phỏng](../../pvreconfig-sim/HANDOFF.md) và [tiến độ báo cáo](../progress/undone/10-bao-cao-ket-qua.md).
