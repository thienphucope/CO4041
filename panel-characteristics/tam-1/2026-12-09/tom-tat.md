# Tấm 1, 09/12/2026

Số thô: [`luot.csv`](luot.csv), [`diem.csv`](diem.csv). Chép từ ảnh phiếu giấy (khối L1 của phiếu tấm).

## Lượt `20261209-1`: nóng, nắng mạnh, vuông góc

- 11:47 tới khoảng 13:02 (hàng 5 đo lúc 13:02, xác nhận 12/12, không theo thứ tự bảng), trời mây mỏng, mặt sau 50 °C lúc đầu, 50–58 °C theo từng điểm.
- **Ghi trên khối L1 (mát) nhưng là lượt nóng**, nên xếp vào ô nóng × mạnh (khối L7). Khối L1 mát của tấm 1 vẫn chưa có.
- 10 điểm, 1,79–15 Ω. Không đo T2; thêm 5 Ω và 2,17 Ω (dòng viết ngoài bảng).
- Trạng thái `đạt`: V kẹp ở cực tấm, tấm chính diện (nhóm xác nhận 09/12). Phiếu không ghi nhiệt độ mặt sau cuối lượt, lấy theo điểm cuối (52 °C). Phiếu ghi góc 90° là góc với tia nắng, không phải góc so với mặt đất.
- Isc trước và sau mỗi điểm lệch không quá 2 %. V/I lớn hơn R khoảng 0,04–0,22 Ω, riêng T10 lớn hơn 0,52 Ω (`nghi ngờ`, có thể do làm tròn I = 0,48 A và sai số điện trở 15 Ω).

## Các điểm đo

Isc tb là trung bình Isc trước và sau điểm. "I quy" là I quy về Isc = 2,05 A (nhân với 2,05 / Isc tb) để so các điểm đo lúc nắng khác nhau.

| STT | Giờ | Tải | R (Ω) | Voc (V) | Isc tb (A) | V (V) | I (A) | P (W) | V/I − R (Ω) | I/Isc | I quy (A) | P quy (W) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11:48 | T10 | 15 | 8,1 | 2,05 | 7,45 | 0,48 | 3,58 | +0,52 | 0,23 | 0,48 | 3,58 |
| 2 | 11:52 | T9 | 10 | 8,05 | 1,98 | 7,05 | 0,69 | 4,86 | +0,22 | 0,35 | 0,71 | 5,04 |
| 3 | 11:57 | T8 | 6,8 | 8,02 | 2,10 | 6,60 | 0,95 | 6,27 | +0,15 | 0,45 | 0,93 | 6,12 |
| 4 | 12:00 | thêm | 5 | 7,99 | 2,10 | 6,07 | 1,17 | 7,10 | +0,19 | 0,56 | 1,14 | 6,93 |
| 5 | 13:02 | T7 | 4,7 | 8,08 | 2,22 | 5,98 | 1,26 | 7,53 | +0,05 | 0,57 | 1,17 | 6,97 |
| 6 | 12:03 | T5 | 3,75 | 7,93 | 2,09 | 5,41 | 1,39 | 7,52 | +0,14 | 0,67 | 1,37 | 7,39 |
| 7 | 12:08 | T4 | 3,20 | 7,9 | 2,05 | 4,92 | 1,52 | 7,48 | +0,04 | 0,74 | 1,52 | 7,50 |
| 8 | 12:11 | T3 | 2,78 | 8,18 | 2,05 | 4,68 | 1,63 | 7,63 | +0,09 | 0,80 | 1,63 | 7,63 |
| 9 | 12:25 | thêm | 2,17 | 8,02 | 2,03 | 3,9 | 1,7 | 6,63 | +0,12 | 0,84 | 1,72 | 6,71 |
| 10 | 12:48 | T1 | 1,79 | 8,22 | 2,27 | 3,67 | 1,93 | 7,08 | +0,11 | 0,85 | 1,74 | 6,40 |

**Chỗ đọc chưa chắc** (ghi ở hàng Ghi chú trong `diem.csv`): giờ T1 (12:48; trước đọc 12:41 hay 12:14), I ở T4 (1,52 hay 1,58), V ở dòng 5 Ω (6,07 viết dưới bảng) và dòng 2,17 Ω (3,9).

## Nhận xét

- **Pmax khoảng 7,5–7,6 W** (quy về Isc 2,05 A). Đỉnh rất bằng: từ 4,7 V tới 5,4 V, P chỉ lệch nhau khoảng 3 %. FF khoảng 0,46. Điểm đo có P lớn nhất là 4,68 V / 1,63 A, nhưng mô hình 1 diode khớp cả lượt đặt **Vmp khoảng 5,2 V, Imp khoảng 1,45 A** (điểm 4,68 V lệch mô hình −43 tới −57 mA). Khớp thử ra hai nghiệm A, B: xem [03, mục khớp thử](../../../docs/progress/undone/03-xac-nhan-thong-so.md#khớp-thử-mô-hình-1-diode-09122026).
- **Ở 6,6 V tấm cho 0,93 A** (quy về Isc 2,05 A), tức khoảng 45 % Isc. Đây là vùng 6,76 V mà cột SP có tấm bị che trong 3x3 cần.
- **Đường cong mềm ngay từ áp thấp**, giống lượt 04/12 và 07/12: ở 3,67 V dòng chỉ bằng 0,85 Isc. Hai điểm T1 (Isc trước 2,28, sau 2,26 A, nhóm xác nhận) và 2,17 Ω (Isc 2,04 A) đo cách nhau 23 phút, nắng khác nhau, nhưng cùng cho I/Isc khoảng 0,84–0,85, nên đây là dáng thật của tấm, không phải lỗi đo. Từ 0 tới 4,7 V dòng giảm gần như tuyến tính, khoảng 0,04 Isc mỗi V, như một điện trở song song cỡ 12 Ω. Nguyên nhân có thể là Rsh thấp hoặc một cell yếu hoặc nứt; cần khớp mô hình mới phân biệt được.
- Voc 7,9–8,2 V ở 50–58 °C, khớp các lượt nóng trước.
- Lượt này đủ cho đường cong tấm không che lúc nóng. Thiếu nhỏ: điểm thấp nhất 3,67 V, trong khi 4x4 không che chạy ở 3,25 V/tấm; đoạn 3,25–3,67 V nội suy giữa điểm này và Isc (gần thẳng). Điểm 1,52 Ω (4,7 // 5 // 6,8 // 10 Ω) không ghép được nên bỏ.
