# Các cấu hình có phân hoá không: thử 4 × 4 và quét hết kiểu che 3 × 3

**Ưu tiên:** cao (trả lời góp ý của thầy) · **Phụ trách:** mô phỏng · **Ngày:** 31/10/2026 · **Chờ:** báo lại thầy

> **Cập nhật 18/12/2026, quét toàn bộ 2^16 kiểu che 4 × 4, bộ số đo, NOCT** — So với TCT cố định: ở 13 V, lợi TB +8,38 %, 66,5 % kiểu che lợi > 5 %, max +27,0 %, cần 240 trạng thái. Ở Pmax, lợi TB +3,95 %, 34,9 % kiểu che lợi > 5 %, max +21,7 %. Ở 26 V và 28,8 V không lợi. Bộ nhãn cùng điều kiện: 13 V +8,20 %, Pmax +0,95 %. Đây là mức trần, trung bình đều theo kiểu che gốc. 25 °C đang chạy, dự kiến xong khoảng 0 h ngày 19/12. Bảng đầy đủ ở [handoff mô phỏng](../../../pvreconfig-sim/HANDOFF.md#kết-quả-noct-18122026).

> **Cập nhật 16–17/12/2026** — Simulink 4 × 4 với bộ số đo, trung bình 9 ca ở 13 V: NOCT 7,25 / 3,52 / 1,64 % và 25 °C 8,40 / 4,38 / 2,21 % ở G_sh 50 / 300 / 500 W/m²; che chéo 14,2–17,3 %; MPPT 0 trừ G_sh 50. Báo cáo ch.04 đã trình bày đủ dòng lập luận 3 × 3 → 4 × 4. Quét toàn bộ 2^16 kiểu che với bộ số đo đang chạy từ 17/12 theo số lý thuyết, không chờ số đo nắng yếu; đọc kết quả theo [handoff mô phỏng](../../../pvreconfig-sim/HANDOFF.md). Mục "Độ nhạy theo mức che" đã có bằng Simulink ba mức G_sh.

> **Cập nhật MATLAB 13/12/2026** — [Quét 512 mã 4 × 4 với linh kiện dự kiến](../../pcb/4x4-ca-thu.md) ở 13 V theo đường nóng tấm 1 cho gain trung bình 3,53–3,83% trên 9 ca chuẩn so với TCT, che chéo 12,79–13,17%. Chưa trừ quét. Hai bộ thông số thay cả điện trở khóa và đặc tuyến diode. Tập ca khác ước tính 09/12. [Thực nghiệm](07-thuc-nghiem.md) còn chờ phần cứng.

> **Ước tính trước đây (09/12/2026, ước nhanh theo đường đo tấm thật, chưa phải sim chính thức):** với tấm thật và bộ sạc PWM, **3x3 nóng gần như không lợi** khi đổi cấu hình (+0,3–0,8 % ở 13 V), đấu cứng TCT là đủ. **4x4 nóng vẫn lợi khoảng +6–8 %** (mạng 9 công tắc), và có lợi cả khi chỉ che 1–2 tấm. Chi tiết ở mục [Ước nhanh theo đường đo tấm thật](#ước-nhanh-theo-đường-đo-tấm-thật-09122026). Các mục cũ bên dưới dùng thông số nhãn hoặc giả định, đọc kèm phần đính chính.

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

## Đính chính và cập nhật (07/12/2026)

- **Kết quả 1 ("4 × 4 không phân hoá hơn") đã lỗi thời.** Kết luận đó dựa trên 4 cấu hình (SP/TCT/BL/HC), 40 ca ngẫu nhiên và so với SP. Quét đủ 2^16 kiểu che × 512 trạng thái (qa3, 18/11; `results/exhaustive_4x4_summary_full*.csv`) ở 13 V: đổi cấu hình hơn giữ TCT cố định trung bình **+8,2 %** khi tấm nóng (27 % kiểu che lợi > 5 %, max +49 %), +10,2 % ở 25 °C. Ngay 40 ca ngẫu nhiên, nếu so với TCT thay vì SP, 4 × 4 nóng cũng lợi +5,8 % (3 × 3 nóng: 0 %).
- **Cơ chế** (mô hình Voc 7,2 V, 13 V): 3 × 3 chỉ cần 1 tấm che trong cột là các tấm sáng phải gánh 6,76 V, cao hơn Voc nóng 6,3 V; lúc nào cũng thiếu áp nên TCT luôn thắng, đấu cứng TCT là đủ. 4 × 4: 1 tấm che mỗi cột thì 4,5 V/tấm (dư), 2 tấm che thì 7 V/tấm (cột mất); lúc dư lúc thiếu nên cấu hình tốt nhất đổi theo bóng.
- Lưu ý: quét 4 × 4 dùng 9 công tắc, không phải mạch 4 công tắc; 4 × 4 cần mua thêm 7 tấm. Mục "Nói với thầy" ở trên còn câu "4 × 4 các cấu hình còn gần nhau hơn", phải sửa trước khi báo lại.
- **01/12:** chạy lại 3 × 3 với Voc 8,5 / 8,9 V (`reference/run_voc_meas.m`, `results/*_voc85*`, `*_voc89*`; bản cũ sao lưu ở `backup_sim\pv3x3_voc72_20261201\`), **giả định Vmp/Voc = 0,833**, Isc 2,7 A: 13 V tấm nóng đổi cấu hình hơn TCT +7,1 / +7,8 %; 25 °C khoảng +9,5 %. Khung giờ với 8,9 V chưa chạy.
- **07/12, số đo tấm thật** ([03](03-xac-nhan-thong-so.md)): Voc cao hơn nhãn khoảng 1 V nhưng Vmp lúc nóng chỉ 5,0–5,5 V, FF khoảng 0,5. Giả định 0,833 sai, nên kết quả 01/12 không còn đứng. Tấm thật nằm giữa mô hình nhãn và mô hình 01/12, chưa biết kết quả nghiêng về phía nào, với cả 3 × 3 lẫn 4 × 4. (09/12: đã ước, xem mục dưới.)

## Ước nhanh theo đường đo tấm thật (09/12/2026)

Ước bằng Python, chưa phải sim MATLAB: [`pvreconfig-sim/uoc-nhanh/`](../../../pvreconfig-sim/uoc-nhanh/README.md) (`uoc_3x3.py`, `uoc_4x4.py`). Dùng thẳng đường I–V lượt `20261209-1` (tấm 1, nóng 50–58 °C, vuông góc, V ở cực tấm; Vmp khoảng 5,2 V, Imp khoảng 1,45 A, FF 0,46, xem [03](03-xac-nhan-thong-so.md#khớp-thử-mô-hình-1-diode-09122026)) cho mọi tấm. PWM ghim áp dàn bằng áp pin, bypass 0,52 V, tấm che 300 W/m², kiểu che tính đều trọng số.

Nắng yếu (tấm bị che) chưa đo nên chạy 4 cách: hai cách dựng tay ("tỉ lệ nắng", "rò 12 Ω") và hai nghiệm khớp 1 diode A, B. Mức lợi tính là cấu hình tốt nhất so với giữ TCT cố định, trung bình trên mọi kiểu che.

**Hiệu chỉnh cách ước** với kết quả MATLAB cũ (dựng lại đường nhãn và giả định 01/12 bằng cùng cách ước):

| | Cách ước này | Sim MATLAB |
|---|---|---|
| 3x3, nhãn, 13 V | 0 % | 0 % |
| 3x3, giả định 01/12 (Vmp/Voc 0,833), 13 V | +5,3 % (chỉ SP, TCT) | +7,1 % (16 trạng thái) |
| 4x4, nhãn, 13 V | +7,7 %; 25 % kiểu > 5 %; max 52 % | +8,2 %; 27 % kiểu > 5 %; max 49 % |

Cách ước khớp với sim, nên dùng được để xem xu hướng.

### 3x3: tấm nóng gần như không lợi

Chỉ so SP với TCT (2/16 trạng thái, cận dưới), 512 kiểu che.

| Đường tấm, 13 V | Tấm ở 4,33 V (TCT) | Tấm ở 6,76 V (cột SP có 1 tấm che) | Lợi TB | Kiểu che lợi > 5 % | Max |
|---|---|---|---|---|---|
| Nhãn (Voc nóng 6,3 V) | 89 % Pmax | 0 % | 0 % | 0 % | 0 % |
| Giả định 01/12 (Voc nóng 7,8 V) | 70 % | 100 % | +5,3 % | 22 % | 33 % |
| Đo, tỉ lệ nắng | 95 % | 75 % | +0,8 % | 7 % | 12,5 % |
| Đo, rò 12 Ω | 95 % | 75 % | +0,4 % | 3,5 % | 6,4 % |
| Khớp A | 94 % | 74 % | +0,3 % | 0 % | 4,6 % |
| Khớp B | 95 % | 77 % | +0,4 % | 3,5 % | 6,0 % |

Theo áp pin (đường đo, tỉ lệ nắng):

| Áp pin | 12,0 V | 12,5 V | 13,0 V | 13,5 V | 14,3 V |
|---|---|---|---|---|---|
| Lợi TB | +1,7 % | +1,6 % | +0,8 % | +0,3 % | 0 % |
| Kiểu che lợi > 5 % | 16 % | 16 % | 7 % | 5 % | 0 % |
| Max | 17 % | 11 % | 12,5 % | 6 % | 0 % |

- **Cơ chế:** ở 13 V, TCT bắt mỗi tấm chạy ở 4,33 V, sát Vmp, được 94–95 % Pmax. Muốn đổi cấu hình có lợi thì cột có tấm che phải dồn 6,76 V lên mỗi tấm sáng, mà ở đó tấm thật chỉ còn 74–77 % Pmax. Thiếu áp chứ không dư áp, nên TCT thắng gần hết.
- Muốn có lợi cỡ vài % thì Vmp lúc nóng phải khoảng 6,3 V trở lên; tấm thật chỉ khoảng 5,2 V. Tấm mát hơn cũng khó bù: từ 55 °C xuống 25 °C, Vmp chỉ tăng khoảng 0,7–0,8 V (ước, chưa đo lượt mát).
- **Kết luận:** với tấm này và PWM, 3x3 đấu cứng TCT là đủ; chỉ còn khe nhỏ khi pin yếu (12–12,5 V) và bóng nặng. Kết quả +7 % ngày 01/12 không còn đứng.

### 4x4: vẫn lợi khoảng 8 %

Mạng 9 công tắc, đủ 2^16 kiểu che. Dò họ cấu hình song song–nối tiếp (92/512 trạng thái: chia cột thành nhóm cột kề, trong nhóm mỗi tầng đóng hết hoặc mở hết; bỏ trạng thái tạo mạch cầu). Với đường nhãn, họ này bắt được khoảng 94 % mức lợi của quét đủ 512 trạng thái (bảng hiệu chỉnh trên).

| Đường tấm, 13 V | TCT không che (% Pmax/tấm) | Chỉ SP so TCT | Họ song song–nối tiếp: lợi TB | Kiểu che lợi > 5 % | Max |
|---|---|---|---|---|---|
| Nhãn | 67 % | +1,7 % | +7,7 % | 25 % | 52 % |
| Đo, tỉ lệ nắng | 76 % | +1,1 % | +6,1 % | 36 % | 28 % |
| Đo, rò 12 Ω | 76 % | +2,0 % | +8,3 % | 62 % | 30 % |
| **Khớp A** | 76 % | +1,3 % | **+7,7 %** | 60 % | 27 % |
| **Khớp B** | 79 % | +1,5 % | **+8,4 %** | 70 % | 30 % |

Theo áp pin: A +8,0 % (12,5 V) / +7,0 % (14,3 V); B +8,6 % / +7,4 %; đường đo tỉ lệ nắng +6,6 % / +5,5 %.

Lợi TB theo số tấm che k (13 V):

| k | 1 | 2 | 3–4 | 5–6 | 7–8 | 9–10 | 11–13 |
|---|---|---|---|---|---|---|---|
| Nhãn | 1 % | 12 % | 6–9 % | 10–13 % | 6–8 % | 9–10 % | ≈ 0 % |
| Khớp A | 4,5 % | 7 % | 8–9 % | 8–9 % | 8–9 % | 6–7 % | 4–6 % |
| Khớp B | 5 % | 6 % | 7–10 % | 8–9 % | 9–10 % | 6–8 % | 6–10 % |
| Đo, tỉ lệ nắng | 4 % | 6 % | 7–8 % | 8 % | 6–7 % | 5–7 % | 2 % |

- **Cơ chế:** TCT 4x4 ở 13 V chỉ cho mỗi tấm 3,25 V, dưới Vmp 5,2 V. Tách cột có tấm che ra (tấm che đi qua bypass) thì 3 tấm còn lại lên khoảng 4,5 V, đúng vùng Vmp. Vì vậy **chỉ 1 tấm che đã lợi 4–5 %**.
- **Khác nhãn ở dáng phân bố:** với nhãn, cột có 2 tấm che phải gánh 7 V/tấm, vượt Voc nóng 6,3 V nên cột chết; lợi thất thường, tập trung ở k = 2–10, max tới 50 %. Với tấm thật, đường cong mềm nên cột không chết hẳn: ít ca lợi cực lớn (max khoảng 30 %) nhưng lợi đều 6–9 % ở gần mọi mức che, kể cả che ít. Đây là điểm cộng khi trình bày, vì bóng thực tế thường chỉ phủ vài tấm.
- Kết luận 4x4 không phụ thuộc nghiệm A hay B (+7,7 / +8,4 %).
- **Lưu ý:** TCT 4x4 không che chỉ khai thác 76–79 % Pmax mỗi tấm; đổi cấu hình không cứu được phần này, vì trạng thái nào cũng là 4 tấm nối tiếp. Số trên cho mạng 9 công tắc; bo ít công tắc hơn sẽ lợi ít hơn. 4x4 cần 16 tấm.

### Hạn chế của ước nhanh

- Mới có 1 tấm, 1 lượt nóng; coi mọi tấm giống nhau, không đổi nhiệt độ; tấm che 300 W/m², kiểu che tính đều trọng số; bỏ điện trở dây và công tắc.
- 3x3 chỉ so SP, TCT; 4x4 dò 92/512 trạng thái.
- Nắng yếu chưa đo. (Trước ghi chờ L9 để chọn A hay B; 10/12 cả hai nghiệm đã bị loại, xem [03](03-xac-nhan-thong-so.md#khớp-thử-mô-hình-1-diode-09122026). Buổi đo tới: quét Voc–Isc, bóng đặc, che từng cell.)

## Việc cần làm

- [x] Báo lại thầy theo mục "Nói với thầy"; ghi ý kiến thầy vào file này (thầy trả lời 08/11, xem mục trên).
- [ ] Quét đủ 2^16 kiểu che 4 × 4 xong thì dựng bảng trình bày và gửi thầy (chi tiết ở qa3).
- [ ] (Tuỳ ý kiến thầy) quét 3 mức che (1000 / 600 / 300 W/m², 3⁹ = 19 683 kiểu), hoặc trọng số kiểu che theo bóng thực tế.
- [ ] Đưa bảng "Kết quả 2" vào slide / báo cáo ([undone/10](10-bao-cao-ket-qua.md)).
- [ ] Sau khi đo Voc và nhiệt độ tấm: chạy lại `run_exhaustive` để biết thực tế tấm "mát" hay "nóng" bao nhiêu thời gian.
- [ ] Khi có mô hình khớp số đo ([03](03-xac-nhan-thong-so.md)): chạy lại quét 3 × 3 (512 kiểu che) và 4 × 4 (2^16) ở 13 V và dải 12,5–14,3 V, với hai cận (nhãn, khớp số đo). Bàn với nhóm trước khi chạy.
- [ ] Sửa mục "Nói với thầy" theo phần đính chính 07/12 trước khi báo lại thầy. Thêm kết quả ước nhanh 09/12: 3x3 nóng TCT cố định là đủ; 4x4 lợi khoảng 8 %, kể cả khi che ít.
- [ ] Khi có số đo bóng và che từng cell (12/12; thêm L9 nếu làm) và L1 (hệ số nhiệt): đưa mô hình khớp vào MATLAB, chạy quét đủ 3x3 (512 × 16) và 4x4 (2^16 × 512) ở 12,5–14,3 V với hai cận (nhãn, khớp số đo), để thay số ước nhanh 09/12. Sao lưu `results/` trước khi chạy; bàn với nhóm trước.
- [ ] **Độ nhạy theo mức che (lập 12/12/2026).** Sim đang giả định tấm che nhận 300 W/m². Khi có tỉ lệ r = Isc trong bóng / Isc ngoài nắng đo từ bóng thật ([03](03-xac-nhan-thong-so.md), mục "Cập nhật 12/12/2026"), chạy 3x3 và 4x4 ở vài mức G_sh = r × 1000 W/m² (dự kiến khoảng 5 %, 30 %, 50 % hoặc theo khoảng r đo được) với hai cận, để xem mức lợi của đổi cấu hình phụ thuộc G_sh bao nhiêu (mức che gần 0 nghĩa là tấm chết, đi qua bypass). `run_exhaustive_4x4(th, Gsh, kmax, ...)` đã có tham số `Gsh`, tên file kết quả thêm hậu tố `_G<giá trị>`. Kiểm lại cách quy che một phần (hiện theo tỉ lệ diện tích, lạc quan) bằng số che từng cell. Bàn với nhóm trước khi chạy; sao lưu `results/` trước.
  - **14/12/2026, chuẩn bị cho lượt chạy hai cận:** `pv_module_params()` mặc định là bộ số đo (tấm 1 lượt 09/12, ở 54 °C), cận nhãn là `pv_module_params([], 'nhan')`; cả hai dùng diode STPS10L60D. `run_exhaustive_4x4` và cache mức 2 thêm hậu tố `p.tag` (`_do`, `_nhan`) nên không ghi đè kết quả cũ. Bộ số đo khớp 4 số cho Rsh khoảng 10 Ω, tấm bị che yếu quá mức so với số đo che 10/12, nên chờ số đo nắng yếu rồi mới chạy. Thử nhanh một kiểu che bằng `pv_grid_states(G, T, p, Vbat)` (duyệt 512 mã, khoảng 15–30 s) hoặc `sl_demo_4x4`.
