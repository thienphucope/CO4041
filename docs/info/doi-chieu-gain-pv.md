# Đối chiếu mức tăng công suất khi tái cấu hình dàn PV

**19/12/2026.** Mức tăng trung bình 8,38–10,06 % ở 13 V cho thấy chín khóa ngang có ích trong mô hình dàn 4 × 4. Trong các công trình dưới đây, chưa có phép thử trùng cả điện áp sạc, ma trận khóa và phân bố bóng che của nhóm. Vì vậy, chỉ nên so trực tiếp các phương án chạy trên cùng dữ liệu.

## So sánh trên cùng dàn 4 × 4

Với mỗi kiểu che, chọn công suất cao nhất trong tập mã cho phép, chia cho công suất TCT tại cùng 13 V, trừ 1 rồi nhân 100. Lấy trung bình trên 65 506 kiểu gốc. Tất cả các hàng đều dùng cùng bộ tham số tấm, mức bức xạ 1 000 và 300 W/m², khóa lý tưởng và bóng đứng yên. [Dữ liệu MATLAB và cách xử lý đối xứng](ket-qua-mo-phong-4x4.md).

| Tập mã được phép chọn theo bóng che | NOCT | 25 °C |
|---|---:|---:|
| Giữ TCT | 0 % | 0 % |
| SP hoặc TCT | 1,43 % | 4,49 % |
| SP, BL, HC hoặc TCT | 3,19 % | 5,87 % |
| Tất cả 512 mã | 8,38 % | 10,06 % |

So với chọn tốt nhất trong bốn cấu hình chuẩn, mở rộng lên 512 mã làm mức tăng so với TCT cao thêm **5,20 điểm phần trăm theo NOCT** và **4,19 điểm phần trăm ở 25 °C**. Các chênh lệch lấy từ số chưa làm tròn. Nếu lấy chính phương án bốn mã làm mẫu số cho từng kiểu che, 512 mã tăng trung bình **5,09 %** và **4,03 %** tương ứng.

Khi chỉ xét 2 508 kiểu có từ một đến bốn tấm bị che trong tập trên, phương án 512 mã tăng 8,37 % và 9,41 % so với TCT. Tuy nhiên, so với chọn tốt nhất trong bốn mã chuẩn, mức tăng thêm chỉ còn 1,73 % và 0,35 %. Vì vậy, nên so điện năng sau chi phí quét giữa hai tập mã khi thử bóng di chuyển.

### Cách kiểm lại trong MATLAB

Chạy trong thư mục `pvreconfig-sim/`. Cột của ma trận công suất bằng mã khóa cộng 1. Hai phép lật dàn giữ nguyên tập bốn mã chuẩn nên có thể dùng trọng số đối xứng cho cực đại của tập này.

```matlab
for file = ["exhaustive_4x4_full_noct_do.mat","exhaustive_4x4_full_do.mat"]
    R = load(fullfile("results",file),"P","Vbat","w","k");
    P = double(R.P(:,:,R.Vbat == 13));
    tct = P(:,512);
    p2 = max(P(:,[0 511]+1),[],2);
    p4 = max(P(:,[0 341 170 511]+1),[],2);
    p512 = max(P,[],2);
    gains = 100 * ([p2./tct p4./tct p512./tct p512./p4] - 1);
    for limit = [16 4]
        w = double(R.w(:)) .* (R.k(:) <= limit);
        disp([sum(w), (w' * gains) / sum(w)])
    end
end
```

## Các kết quả đã công bố

Hai giá trị đánh dấu * được tính lại từ công suất trong bảng của tác giả bằng cách lấy trung bình cộng các phần trăm tăng theo từng ca, cùng công thức với nhóm. Không lấy trung bình của các mức tăng cực đại giữa các bài.

| Nghiên cứu | Điều kiện đối chiếu | Kết quả |
|---|---|---|
| [Thangaraj và cộng sự, Scientific Reports, 2025, bảng 3](https://www.nature.com/articles/s41598-025-15120-7) | Thực nghiệm 4 × 4, chuyển tấm giữa các vùng, 10 kiểu che. Bảng ghi 80 V cho cả TCT và phương án đề xuất. | So với TCT, trung bình **35,39 %***, từng ca **7,14–66,67 %**. Ví dụ ở ca h, công suất tăng từ 112 W lên 120 W. |
| [Alwar và cộng sự, Energies, 2022, bảng 4–5](https://psecommunity.org/wp-content/plugins/wpor/includes/file/2302/LAPSE-2023.7815-1v1.pdf#page=11) | Dàn TCT 4 × 5, 5 kW, ghép cặp tấm, 8 kiểu che. Dùng cột công suất thực nghiệm của hai bảng. | So với TCT, trung bình **20,59 %***, từng ca **2,23–44,33 %**. Riêng ca chéo tăng từ 3 134 lên 3 631 W, tức **15,86 %**. |
| [Fang, Yang và Yan, 2022, mục 4.1 và 5](https://link.springer.com/article/10.1186/s41601-022-00254-x) | Mô phỏng dàn TCT 9 × 9, chuyển kết nối giữa chuỗi và bộ nghịch lưu. Có kịch bản hỏng tấm. | Công suất cực đại tăng trung bình **8,56 %** so với hệ TCT đấu cố định theo tổng kết của tác giả. Riêng chín trường hợp của kịch bản 5 tăng trung bình **4,74 %**. |
| [Peña và cộng sự, ISES SWC, 2015, bảng 5](https://proceedings.ises.org/conference/swc2015/papers/swc2015-0048-Pena.pdf) | Mô phỏng dàn 3 × 3, cân bằng bức xạ giữa các hàng, 1 000 mẫu ngẫu nhiên mỗi phân bố. Nhiệt độ 35 °C, độ lệch chuẩn bức xạ 150 W/m². | Khi bức xạ trung tâm của phân bố lần lượt là 1 000, 750, 500 và 250 W/m², mức tăng so với dàn tĩnh lần lượt là **1,52 %, 4,13 %, 9,63 % và 20,62 %**. |
| [Calcabrini và cộng sự, Nature Communications, 2023, bảng 1](https://doi.org/10.1038/s41467-023-43927-3) | Đo ngoài trời trong bốn tháng trên một mô-đun sáu khối chuyển nối tiếp/song song. Đối chứng là mô-đun cố định có sáu diode bypass. | Điện năng tăng **10,2 %** khi có che một phần và giảm **1,9 %** khi sáng đều. Chưa trừ điện nuôi mạch điều khiển và đo. |

Để so với nghiên cứu dùng điểm công suất cực đại, dùng kết quả **Pmax tăng 3,95 % theo NOCT và 5,12 % ở 25 °C** của nhóm. Để đánh giá bộ sạc PWM, giữ kết quả ở 13 V. Cả hai là giới hạn khi biết trước mã tốt nhất. Điện năng nạp thêm còn phụ thuộc vào thời gian che, quá trình quét và tổn hao phần cứng.
