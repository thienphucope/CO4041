# Tấm 1, 13/12/2026 (nhập tạm)

Số thô: [`luot.csv`](luot.csv), [`diem.csv`](diem.csv). **Nhập tạm từ tin nhắn của nhóm, không có phiếu giấy.** Chưa có giờ, người đo, T không khí. Hai lượt `một phần`, không dùng để khớp mô hình.

## Điều kiện (nhóm báo)

- Trời mây nhiều, gió mạnh nên tán xạ cao, nắng và nhiệt độ tấm trôi giữa các lần đo.
- TH1 ghi "trạng thái bình thường 25 °C", TH2 ghi "43 °C". **Chưa rõ là nhiệt độ gì** (mặt sau, không khí hay tấm), nên chưa điền vào các hàng T mặt sau.
- Góc hiểu là lệch so với pháp tuyến, 0° là vuông góc. Điểm ghi "90°" của TH1 nhóm báo bỏ.
- Mục đích: quét Voc–Isc theo góc (khối D1), xem Voc, Isc tụt thế nào khi nghiêng tấm.

## Lượt `20261213-1` (TH1, 25 °C)

| Lệch | Voc (V) | Isc (A) | r = Isc / Isc ở 0° | Voc − Voc ở 0° (V) |
|---|---|---|---|---|
| 0° | 8,55 | 2,60 | 1 | 0 |
| 45° | 8,43 | 2,46 | 0,95 | −0,12 |
| 60° | 8,50 | 2,32 | 0,89 | −0,05 |
| ~~90°~~ (bỏ) | 8,33 | 2,17 | 0,83 | −0,22 |

## Lượt `20261213-2` (TH2, 43 °C)

| Lệch | Voc (V) | Isc (A) | r | Voc − Voc ở 0° (V) |
|---|---|---|---|---|
| 0° | 8,33 | 2,30 | 1 | 0 |
| 45° | 8,08 | 2,22 | 0,97 | −0,25 |
| 60° | 8,01 | 2,26 | 0,98 | −0,32 |

## Nhận xét

- **Dải nắng rất hẹp:** r chỉ xuống tới 0,89 (TH1) và 0,97 (TH2). Trời nhiều mây nên tán xạ chiếm phần lớn, nghiêng tấm gần như không đổi được Isc.
- **Voc không theo Isc:** TH1 có Voc ở 60° cao hơn ở 45° dù Isc thấp hơn. TH2 Voc tụt 0,25–0,32 V trong khi Isc đổi dưới 4 %, nhiều khả năng do nhiệt độ trôi (gió, mây trôi).
- **Chưa dùng được để tìm n hay hệ số nhiệt.** Muốn tìm n cần Isc đổi ít nhất 2–3 lần ở cùng nhiệt độ tấm.
- Voc 8,55 V ở 0° (TH1) bằng Voc max đã ghi trước đây (mát, nắng mạnh).

## Cần xác nhận / đo lại

- 25 °C và 43 °C là nhiệt độ gì, đo lúc nào; ngày, giờ, thứ tự đo thật; có phải tấm 1.
- Đo lại khi trời quang, gió nhẹ, 10:30–13:30, nghiêng tới bóng bút dài gấp khoảng 2 lần cây bút (xem [03](../../../docs/progress/undone/03-xac-nhan-thong-so.md), mục "Đo tiếp trên tấm 1").
