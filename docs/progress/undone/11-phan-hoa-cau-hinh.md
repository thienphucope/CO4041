# Các cấu hình có phân hoá không: thử 4 × 4 và quét hết kiểu che 3 × 3

**Ưu tiên:** cao (trả lời góp ý của thầy) · **Phụ trách:** mô phỏng · **Ngày:** 31/10/2026 · **Chờ:** báo lại thầy

## Góp ý của thầy (buổi báo cáo tiến độ 31/10/2026)

Tóm tắt theo lời kể lại, không phải nguyên văn:

- Với dàn 3 × 3 và bộ sạc PWM, các cấu hình cho công suất "tầm tầm nhau", chưa có cấu hình nào nổi lên để chọn.
- Thầy đề xuất thử dàn **4 × 4** xem có phân hoá hơn không.

## Đã chạy (31/10/2026, mô hình tham chiếu, thông số tấm giả thiết)

| Việc | Code | Kết quả |
|---|---|---|
| Bộ giải tổng quát dàn R × C, công tắc nối chéo (R−1) × (C−1); kiểm chứng với 3 × 3: lệch dòng 0 A | `pvreconfig-sim/grid/pv_grid_iv.m` | — |
| 3 × 3 và 4 × 4 (512 trạng thái), 9 ca che chuẩn + 40 ca ngẫu nhiên, 25 °C và tấm nóng | `grid/run_grid_all.m` (khoảng 4 phút) | `results/grid_*.csv`, `results/grid_log.txt` |
| 3 × 3: quét hết 2⁹ = 512 kiểu che (nắng 1000 / che 300 W/m²) × 16 trạng thái, áp pin 12,5–14,3 V và Pmax, 2 nhiệt độ | `reference/run_exhaustive.m`, `exhaustive_summary.m` (khoảng 11 phút) | `results/exhaustive_3x3*.mat`, `exhaustive_summary*.csv`, `exhaustive_log.txt` |

Số 3 × 3 chạy bằng code mới trùng slide (ví dụ ca 1 tấm SP 91,1 W, ca chéo +25 %).

## Kết quả 1: 4 × 4 không phân hoá hơn, ở 13 V còn kém hơn

Ca che chuẩn, P ở 13 V, 25 °C (W), "tốt nhất" quét đủ 512 trạng thái:

| Ca | 3 × 3: SP → tốt nhất | 4 × 4: SP → tốt nhất |
|---|---|---|
| 1 tấm | 91,1 → 91,1 (SP) | 140,3 → 140,3 (SP) |
| 2 tấm | 77,4 → 80,4 (+3,9 %) | 140,0 → 140,0 (SP) |
| Chéo | 63,8 → 79,7 (+25 %) | 139,4 → 139,4 (SP) |
| Ngẫu nhiên | 43,0 → 61,2 (+42 %) | 88,1 → 99,0 (+12 %) |

40 ca ngẫu nhiên (mỗi tấm bị che với xác suất 1/3), tốt nhất trong SP/TCT/BL/HC so với SP:

| | 3 × 3 | 4 × 4 |
|---|---|---|
| 13 V, 25 °C, trung bình | +11 % | +10 % |
| 13 V, tấm nóng, trung bình | **+43 %** | +15 % |
| Số ca chênh > 5 % (25 °C) | 38/40 | 27/40 |
| Pmax (MPPT), 25 °C, trung bình | +18 % | +19 % |

**Vì sao: dư áp.** Bộ sạc PWM ghim áp dàn ở khoảng 13 V. Khi 1 tấm trong cột bị che, diode bypass dẫn (sụt khoảng 0,5 V) và các tấm sáng còn lại phải gánh 13,5 V:

| Cột | Mỗi tấm sáng phải gánh | So với Voc |
|---|---|---|
| 3 tấm (3 × 3) | 13,5 / 2 = 6,76 V | Mát 7,2 V: vừa đủ; nóng 6,3 V: không đủ |
| 4 tấm (4 × 4) | 13,5 / 3 = 4,5 V | Dư xa, vẫn chạy đủ dòng |

- 4 × 4 dư áp nhiều nên SP tự bypass bóng: che chéo 4 tấm chỉ mất 0,8 % (139,4 so với 140,6 W). Bóng gần như không làm mất công suất, nên đổi cấu hình không có gì để gỡ.
- Bóng dồn vào một cột thì P vẫn tụt (cả cột trái 115,5 W, góc 2 × 2 97,6 W), nhưng các cấu hình gần như bằng nhau.
- Cái giá của dư áp: PWM chỉ lấy 59 % Pmax (140,6 / 240 W), so với 78 % ở 3 × 3. 16 tấm chỉ hơn 9 tấm 34 % công suất vào pin.
- Đây là hệ quả của **áp bị ghim (PWM)**. Với MPPT (Pmax) thì 4 × 4 vẫn phân hoá ngang 3 × 3.
- 3 nối tiếp là ít nhất mà vẫn sạc được pin 12 V, nên cũng là chỗ dư áp ít nhất và các cấu hình khác nhau nhiều nhất.

## Kết quả 2: quét hết 512 kiểu che 3 × 3 thì có phân hoá rõ

9 ca chuẩn nghiêng về "giống nhau": 4/9 ca (đều, cả hàng, cả cột, bóng dài) chắc chắn mọi cấu hình bằng nhau. Khi mỗi cột che đều từ trên xuống, hoặc ba cột che giống hệt nhau, các nút cùng mức cùng điện áp nên công tắc nối chéo không có dòng. Trong 512 kiểu che có 14 kiểu như vậy; bỏ đối xứng (lật trái–phải, trên–dưới) còn 168 kiểu khác nhau thật sự.

Ở 13 V, 512 kiểu che:

| | 25 °C | Tấm nóng 61 °C |
|---|---|---|
| Kiểu che mọi cấu hình chênh < 1 % | 59 | 32 |
| Tốt nhất hơn SP: trung bình / cao nhất | +12 % / +79 % | **+33 % / +150 %** |
| TCT tốt nhất (trong 0,5 %) | 203 | **512 (mọi kiểu)** |
| SP tốt nhất (trong 0,5 %) | 113 | 14 (chỉ kiểu đối xứng) |
| Cấu hình trung gian (1–3 công tắc) hơn cả SP lẫn TCT | **219**, trung bình +9 %, cao nhất +26 % | 0 |
| Đổi cấu hình theo bóng, so với giữ TCT cố định | **+9,8 %** | 0 % |

Theo áp pin, 25 °C, đổi cấu hình hơn giữ cấu hình cố định tốt nhất:

| Áp pin | 12,5 V | 13 V | 13,5 V | ≥ 14 V |
|---|---|---|---|---|
| Cấu hình cố định tốt nhất | SP | TCT | TCT | TCT |
| Lợi khi đổi cấu hình | +11,7 % | +9,8 % | +1,6 % | 0 % |

Khi tấm nóng, TCT cố định là tốt nhất ở mọi áp pin 12,5–14,3 V. Với MPPT (Pmax), TCT cố định tốt nhất, đổi cấu hình chỉ thêm +1,5 % (25 °C) và +0,8 % (nóng).

**Đọc kết quả:**

1. Các cấu hình có khác nhau rõ; 9 ca cũ trông giống nhau vì nhiều ca đối xứng.
2. **Tấm nóng (ngoài trời thực tế):** TCT nổi lên tuyệt đối, thắng mọi kiểu che, hơn SP trung bình 33 %. Nhưng vì luôn thắng nên đấu cứng TCT là đủ, không cần đổi.
3. **Tấm mát, áp pin thấp** (sáng sớm, trời lạnh, đầu chu kỳ sạc): không cấu hình nào thắng hết; 43 % kiểu che cần cấu hình trung gian. Đây là chỗ mạch chuyển cấu hình có giá trị: hơn giữ TCT cố định khoảng 10 %.
4. Cấu hình tốt nhất phụ thuộc vào **nhiệt độ tấm và áp pin**, không chỉ bóng che.

## Kết quả 3 (04/11/2026): theo khung giờ TP.HCM và nhiệt độ tấm, thông số TEKI

Thông số người bán TEKI xác nhận Voc 7,2 V (khớp giả thiết). Code `reference/run_timeslots.m` (khoảng 40 phút), kết quả `results/timeslots.csv`, `timeslots.mat`, `timeslots_log.txt`. NOCT 45 °C, tấm bị che nhận 30 % nắng. "Cần" = số trạng thái tối thiểu để mọi kiểu che đạt trong 0,5 % tốt nhất; "lợi" = đổi cấu hình so với giữ TCT cố định.

| Kịch bản | Tấm | 12,5 V: cần / lợi | 13 V: cần / lợi | Pmax (MPPT): cần / lợi |
|---|---|---|---|---|
| 7–9 h, 15–17 h (400 W/m², trời 28 °C) | 40 °C | 1 / 0 | 1 / 0 | 12 / +1,8 % |
| 9–11 h, 13–15 h (750 W/m², trời 32 °C) | 55 °C | 1 / 0 | 1 / 0 | 10 / +1,1 % |
| 11–13 h (1000 W/m², trời 33 °C) | 64 °C | 1 / 0 | 1 / 0 | 10 / +0,8 % |
| 1000 W/m², tấm 35 °C | 35 °C | 16 / +9,6 % | 12 / +1,1 % | 10 / +1,5 % |
| 1000 W/m², tấm 40 °C | 40 °C | 12 / +5,9 % | 1 / 0 | 10 / +1,6 % |
| 1000 W/m², tấm 45 °C | 45 °C | 10 / +0,7 % | 1 / 0 | 10 / +1,6 % |
| 1000 W/m², tấm 50–55 °C | 50–55 °C | 1 / 0 | 1 / 0 | 10 / +1,6 % |

**Đọc kết quả:**

1. Với PWM và Voc 7,2 V, phân hoá chỉ còn khi tấm ≤ khoảng 35 °C (13 V) hoặc ≤ khoảng 40–45 °C (pin 12,5 V). Ở TP.HCM, mọi khung giờ có nắng đều cho TCT cố định là đủ.
2. Nắng yếu (sáng/chiều) còn bất lợi thêm: Voc giảm theo log của bức xạ (khoảng −0,35 V/tấm từ 1000 xuống 400 W/m²), nên ở cùng 40 °C, 1000 W/m² còn phân hoá (12,5 V) nhưng 400 W/m² thì không.
3. Với MPPT, mọi khung giờ cần 10–12 trạng thái (TCT chỉ tốt nhất ở khoảng 31 % kiểu che), nhưng lợi trung bình so với TCT cố định chỉ +1–2 %; khoảng 90 kiểu che lợi 5–13 %.
4. Phân hoá dưới PWM phụ thuộc Voc tấm so với áp pin ở nhiệt độ và bức xạ lúc có bóng: nơi lạnh, hoặc tấm Voc cao hơn khoảng 5–8 %, hoặc MPPT.

Khi tấm mát (25 °C, 13 V), mỗi cấu hình có vùng thắng riêng (thắng hơn cả 3 cấu hình kia > 0,5 %): SP 138 kiểu (bóng dồn 1–2 cột, còn cột sạch; hơn TCT TB +17 %), BL 49 và HC 49 kiểu (bóng chéo/rải, cột nào cũng che 1–2 tấm; TB +14 %, max +34 %). Tấm nóng: SP, BL, HC không thắng kiểu nào.

## Nói với thầy

> "Em chạy thử 4 × 4 rồi ạ. Với bộ sạc PWM, 4 × 4 các cấu hình còn gần nhau hơn: dàn 4 tấm nối tiếp dư áp nhiều, diode bypass tự gánh bóng, che chéo 4 tấm chỉ mất 0,8 %, SP gần như luôn tốt nhất. Các cấu hình gần nhau là do PWM ghim áp, không phải do kích thước dàn; 3 × 3 đã là dàn ít dư áp nhất.
>
> Em cũng quét hết 512 kiểu che 3 × 3 thay vì 9 ca chọn tay (4/9 ca cũ là đối xứng nên chắc chắn bằng nhau). Khi đó có phân hoá rõ: tấm nóng thì TCT nổi lên ở mọi kiểu che, hơn SP trung bình 33 %; tấm mát và áp pin thấp thì cấu hình tốt nhất đổi theo bóng, đổi cấu hình hơn giữ TCT cố định khoảng 10 %. Vậy cấu hình tốt nhất phụ thuộc cả nhiệt độ tấm và áp pin. Em đề xuất giữ 3 × 3, không cần mua thêm 7 tấm."

## Hạn chế

- 512 kiểu che tính đều trọng số, nên nghiêng về che nặng (4–5 tấm); chỉ một mức che 300 W/m².
- Voc giả thiết 7,2 V. Voc thật cao hơn thì vùng "tấm mát" kéo dài tới nhiệt độ cao hơn → cần đo ([undone/03](03-xac-nhan-thong-so.md)).
- Nhiệt độ tấm theo mô hình NOCT giả thiết (45 °C); chưa có số đo.

## Phản hồi của thầy (08/11/2026) và quét 4 × 4 MPPT

Nguyên văn câu thầy, kết quả và việc tiếp theo ghi đủ ở [qa3, mục "Phản hồi của thầy"](../../info/qa3.md#phản-hồi-của-thầy). Tóm tắt:

- **08/11:** quét 4 × 4, ≤ 4 tấm che × 512 trạng thái. Với MPPT, TCT nằm trong 0,5 % tốt nhất ở 78 % kiểu che (25 °C) / 84 % (nóng); đổi cấu hình lợi trung bình +0,9 % / +0,5 %, max +13 %. PWM 26 V (hệ 24 V): 25 °C TCT luôn tốt nhất, tấm nóng 0 W.
- **17/11:** kích hoạt lại license MATLAB; sửa script lưu theo đợt; bắt đầu quét đủ 2^16 kiểu che (tấm nóng trước). Đang chạy, xem log `pvreconfig-sim/results/exhaustive_4x4_full_log.txt`.

## Việc cần làm

- [x] Báo lại thầy theo mục "Nói với thầy"; ghi ý kiến thầy vào file này (thầy trả lời 08/11, xem mục trên).
- [ ] Quét đủ 2^16 kiểu che 4 × 4 xong thì dựng bảng trình bày và gửi thầy (chi tiết ở qa3).
- [ ] (Tuỳ ý kiến thầy) quét 3 mức che (1000 / 600 / 300 W/m², 3⁹ = 19 683 kiểu), hoặc trọng số kiểu che theo bóng thực tế.
- [ ] Đưa bảng "Kết quả 2" vào slide / báo cáo ([undone/10](10-bao-cao-ket-qua.md)).
- [ ] Sau khi đo Voc và nhiệt độ tấm: chạy lại `run_exhaustive` để biết thực tế tấm "mát" hay "nóng" bao nhiêu thời gian.
