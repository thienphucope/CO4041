# Số liệu đo tấm PV, 07/12/2026

Số thô: [`luot.csv`](luot.csv), [`diem.csv`](diem.csv). Theo nhóm, đây là số đo thêm do một bạn trong nhóm thực hiện. Mỗi điểm có tải đều có Voc, Isc đo riêng ngay trước đó.

## Thông tin còn thiếu

| Lượt | Số tấm | Giờ | Nhiệt độ mặt sau | Chỗ kẹp V |
|---|---|---|---|---|
| `20261207-1` | ? | ? | ? | Hai đầu tải, dây khoảng 50 cm (nhóm xác nhận) |
| `20261207-2` | ? | ? | ? | ? |
| `20261207-3` | ? | ? | ? | ? |

Nhóm cho biết 2 tấm đo được đều như nhau, nhưng chưa ghi lượt nào là tấm nào. Vì thiếu nhiệt độ, 3 lượt chưa xếp được vào ô điều kiện ([kế hoạch, mục 10](../../ke-hoach-do.md#10-tiến-độ-lấp-ô)); chỉ dùng để xem dáng đường cong.

## Các điểm đo

| Lượt | Điểm | R (Ω) | Voc (V) | Isc (A) | V (V) | I (A) | P (W) | V/I (Ω) | I/Isc |
|---|---|---|---|---|---|---|---|---|---|
| `20261207-1` | 1 | 3,8 | 8,09 | 2,05 | 5,48 | 1,41 | 7,73 | 3,89 | 0,69 |
| | 2 | 3,2 | 8,11 | 2,01 | 4,89 | 1,52 | 7,43 | 3,22 | 0,76 |
| `20261207-2` | 1 | 3,2 | 8,07 | 1,86 | 4,89 | 1,48 | 7,24 | 3,30 | 0,80 |
| | 2 | 3,8 | 8,09 | 1,9 | 5,33 | 1,37 | 7,30 | 3,89 | 0,72 |
| | 3 | 2,78 (4,7 // 6,8) | 8,08 | 1,82 | 4,44 | 1,55 | 6,88 | 2,86 | 0,85 |
| `20261207-3` | 1 | 3,8 | 8,09 | 1,8 | 5,24 | 1,36 | 7,13 | 3,85 | 0,76 |
| | 2 | 3,2 | 8,09 | 1,8 | 4,82 | 1,48 | 7,13 | 3,26 | 0,82 |

R là số nhóm báo, chưa ghi cách ghép (trừ điểm 2,78 Ω). "3,8 Ω" nhiều khả năng là 15 // 5 = 3,75 Ω như lượt 04/12, chưa xác nhận.

## Nhận xét

- **Vmp khoảng 5,0–5,5 V, Pmax khoảng 7,1–7,7 W**, tính tại chỗ kẹp V:
  - Lượt 1: P ở 3,8 Ω lớn hơn ở 3,2 Ω, nên Vmp từ khoảng 5,3 V trở lên.
  - Lượt 2: khớp parabol P(V) qua 3 điểm ra Vmp khoảng 5,2 V, Pmax khoảng 7,3 W.
  - Lượt 3: P ở 3,2 Ω và 3,8 Ω bằng nhau, nên Vmp khoảng 5,0 V.
- **FF từ 0,47–0,49 trở lên.** Tính bằng P lớn nhất của lượt chia cho Voc × Isc của chính điểm đó. Đây chỉ là chặn dưới vì mỗi lượt có 2–3 điểm.
- **Đường cong mềm**, giống lượt 04/12. Ở V khoảng 0,55–0,6 Voc, dòng chỉ đạt 0,76–0,85 Isc; tấm khoẻ thường khoảng 0,95. Khi V giảm, dòng tăng đều về phía Isc, chưa thấy bậc.
- **Isc giảm dần từ lượt 1 tới lượt 3** (2,05 → 1,8 A): nắng yếu dần, hoặc các lượt đo trên các tấm khác nhau.
- Ở các lượt 2 và 3, V/I lớn hơn R danh định khoảng 0,05–0,1 Ω. Nếu các lượt này kẹp V ở cực tấm thì điện trở dây và đồng hồ A chỉ khoảng 0,1 Ω.
- So với nhãn: xem [README](../../README.md#kết-quả-đến-nay).
