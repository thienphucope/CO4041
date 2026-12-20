# Trả lời góp ý 31/10/2026: 4 × 4 và phân hoá cấu hình 3 × 3

*Cập nhật: 17/11/2026 (phản hồi của thầy 08/11, quét 4 × 4 MPPT).* Chi tiết số liệu và code: [`../progress/undone/11-phan-hoa-cau-hinh.md`](../progress/undone/11-phan-hoa-cau-hinh.md).

## Góp ý của thầy (buổi báo cáo tiến độ 31/10/2026)

Tóm tắt theo lời kể lại, không phải nguyên văn:

- Dàn 3 × 3 với bộ sạc PWM cho các cấu hình "tầm tầm nhau", chưa thấy cấu hình nào nổi lên.
- Thầy đề xuất thử dàn **4 × 4**.
- Điều kiện đặt ra là **thành phố** (bóng nhà, cây).

## Thông số dùng trong mô phỏng

- **Tấm TEKI mono 6 V / 15 W** (thông số người bán, chưa đo trên tấm thật): Vmp 6 V, Imp 2,5 A, **Voc 7,2 V**, Isc 2,7 A. Mô hình đã dùng đúng Voc 7,2 V; Isc sửa từ 2,75 thành 2,7 A ngày 04/11 (chênh 1,8 %, không chạy lại kết quả cũ). Xem [qa2](qa2.md).
- **Bộ sạc Suoer ST-S1230 là PWM:** áp dàn bị ghim theo áp pin (12,5–14,4 V), nên so công suất tại áp pin chứ không tại Pmax.
- **Nhiệt độ tấm** theo mô hình NOCT: T_tấm = T_trời + G/800 × (45 − 20).
- **Che bóng 2 mức:** tấm nắng nhận G, tấm bị che nhận 30 % G (gần với che kín bởi nhà cao tầng, chỉ còn ánh sáng tán xạ).

## Vì sao áp dư quyết định phân hoá

Bộ sạc PWM ghim dàn ở khoảng 13–13,5 V.

- **Không bị che:** mỗi tấm trong cột 3 tấm chỉ chịu khoảng 4,5 V, thấp hơn Vmp (6 V) nên còn dư áp; PWM chỉ lấy được khoảng 78 % Pmax.
- **1 tấm trong cột bị che:** diode bypass dẫn (khoảng −0,5 V), 2 tấm sáng phải gánh khoảng 6,8 V/tấm, sát Voc.
  - Voc lúc đó > 6,8 V (tấm mát): cột vẫn đẩy được dòng, cấu hình tốt nhất tuỳ vị trí bóng → **có phân hoá**.
  - Voc ≤ 6,8 V (tấm nóng, Voc giảm khoảng −0,35 %/°C): cột có tấm bị che coi như mất; TCT nối chéo các nút nên san được dòng giữa các cột → **TCT luôn thắng**.
- **Cột 4 tấm (4 × 4):** 3 tấm sáng chỉ gánh khoảng 4,5 V/tấm, dư xa kể cả khi nóng → SP tự vượt qua bóng, các cấu hình gần bằng nhau.

Phân hoá chỉ xuất hiện khi dư áp **vừa sát**: dư nhiều quá (4 × 4) hay thiếu (3 × 3 khi nóng) đều làm các cấu hình không còn khác nhau theo kiểu che.

## Kết quả 1: 4 × 4 các cấu hình còn sát nhau hơn 3 × 3

40 ca che ngẫu nhiên, 13 V, cấu hình tốt nhất trong SP/TCT/BL/HC so với SP:

| | 3 × 3 | 4 × 4 |
|---|---|---|
| 25 °C, trung bình | +11 % | +10 % |
| Tấm nóng, trung bình | **+43 %** | +15 % |
| Pmax (MPPT), 25 °C | +18 % | +19 % |

- Che chéo 4 tấm ở 4 × 4 chỉ mất 0,8 % so với không che.
- PWM chỉ lấy 59 % Pmax ở 4 × 4 (78 % ở 3 × 3): 16 tấm chỉ hơn 9 tấm 34 % công suất vào pin.
- Muốn 4 × 4 phân hoá thì cần tấm Voc thấp hơn, ước lượng khoảng 5,2–5,5 V (**chưa mô phỏng**).

## Kết quả 2: 3 × 3, quét hết 512 kiểu che × 16 trạng thái công tắc

9 ca che chuẩn cũ trông "tầm tầm" vì 4/9 ca là ca đối xứng (đều, cả hàng, cả cột, bóng dài), mọi cấu hình chắc chắn bằng nhau.

"Cần" = số trạng thái tối thiểu để kiểu che nào cũng đạt trong 0,5 % tốt nhất; "lợi" = đổi cấu hình theo bóng so với giữ TCT cố định.

| Tấm (13 V) | Cần | Trạng thái áp đảo nhất | Lợi so với TCT cố định |
|---|---|---|---|
| 25 °C | **16** | SP 16 % | **+9,8 %** (271/512 kiểu lợi > 5 %, max +34 %) |
| 61 °C | **1 (TCT)** | TCT | 0 % |

Khi tấm mát, mỗi cấu hình có vùng thắng riêng (hơn cả 3 cấu hình kia > 0,5 %), 25 °C, 13 V:

| Cấu hình | Số kiểu thắng | Hơn TCT | Kiểu bóng điển hình |
|---|---|---|---|
| SP | 138 | TB +17 %, max +27 % | bóng dồn 1–2 cột, còn cột sạch |
| BL | 49 | TB +14 %, max +34 % | bóng chéo/rải, cột nào cũng che 1–2 tấm |
| HC | 49 | như BL | ảnh gương của BL |

Khi tấm nóng, SP, BL, HC không thắng kiểu che nào.

## Kết quả 3: theo khung giờ TP.HCM

Nhiệt độ TP.HCM: thấp nhất khoảng 24–26 °C (khoảng 6 h), cao nhất khoảng 32–35 °C (khoảng 14 h). Trong thành phố, bóng nhà và cây đổ chủ yếu sáng/chiều khi mặt trời thấp; trưa hầu như không bị che.

| Khung giờ (giả thiết) | Nắng | Trời | Tấm | Cần (12,5 / 13 V) | Lợi (PWM) |
|---|---|---|---|---|---|
| 7–9 h, 15–17 h (bóng cây, nhà gần) | 400 W/m² | 28 °C | 40 °C | 1 / 1 | 0 % |
| 9–11 h, 13–15 h (bóng nhà rất cao) | 750 W/m² | 32 °C | 55 °C | 1 / 1 | 0 % |
| 11–13 h (hầu như không che) | 1000 W/m² | 33 °C | 64 °C | 1 / 1 | 0 % |

Quét nhiệt độ tấm ở 1000 W/m² để tìm ngưỡng:

| Tấm | 12,5 V: cần / lợi | 13 V: cần / lợi |
|---|---|---|
| 35 °C | 16 / +9,6 % | 12 / +1,1 % |
| 40 °C | 12 / +5,9 % | 1 / 0 |
| 45 °C | 10 / +0,7 % | 1 / 0 |
| ≥ 50 °C | 1 / 0 | 1 / 0 |

- Ngưỡng mất phân hoá khoảng 35 °C (13 V) hoặc 40–45 °C (pin thấp 12,5 V).
- **Nắng yếu làm tệ hơn:** Voc còn giảm theo log bức xạ (khoảng −0,35 V/tấm từ 1000 xuống 400 W/m²), nên sáng/chiều 40 °C, 400 W/m² không phân hoá dù 40 °C, 1000 W/m² thì có (ở 12,5 V).
- Chiều nóng hơn sáng khoảng 5 °C (tấm khoảng 41–47 °C so với 37–42 °C).
- Tấm đặt sát mái tôn có thể nóng thêm 5–10 °C so với mô hình NOCT.

## Kết quả 4: bộ sạc MPPT và DES (để so sánh)

So với TCT cố định, 512 kiểu che:

| | PWM (13 V), TP.HCM | MPPT (Pmax) |
|---|---|---|
| 4 công tắc (16 trạng thái) | 0 % | +1–2 % TB; cần 10–12 trạng thái; khoảng 90 kiểu lợi 5–13 % |
| DES 3025 cách chia (Ref 3) | khoảng +33 % | +21–28 % |

- MPPT tự nó cho thêm khoảng 20–30 % công suất so với PWM (cùng TCT).
- Với MPPT, cấu hình tốt nhất trải trên 10–12 trạng thái ở mọi khung giờ (TCT tốt nhất chỉ khoảng 31 % kiểu che), nhưng TCT vẫn gần tối ưu.
- DES (TCT + đổi tấm giữa các hàng, Ref 3) vượt TCT ở mọi nhiệt độ, vì rải được tấm bị che sang các hàng. Đổi lại cần 54 công tắc và đo từng tấm, ngoài phạm vi PCB 4 công tắc hiện tại.
- Ref 3 (Ngo & Nguyen 2018) mô phỏng ở **25 °C cố định**, so theo **Pmax**, bức xạ nhiều mức, và so với cách xếp TCT ban đầu chưa tối ưu, nên mức +29 % của bài không mâu thuẫn với kết quả trên.
- 512 kiểu che tính đều trọng số, nghiêng về che nặng (4–5 tấm), nên các mức lợi trung bình nghiêng về lạc quan.

## Kết luận (04/11/2026, chưa kiểm chứng bằng model khác)

> **Trạng thái:** chưa báo thầy. Cần kiểm chứng bằng các model khác trước (mục "Kiểm chứng trước khi hỏi thầy").

1. **4 × 4 không giúp:** với bộ sạc ghim áp theo pin, cột 4 tấm dư áp nhiều, bị che vẫn đủ áp, nên các cấu hình còn sát nhau hơn 3 × 3.
2. **3 × 3: phân hoá phụ thuộc nhiệt độ tấm**, vì nhiệt độ quyết định Voc so với áp pin:
   - Tấm mát (khoảng ≤ 35 °C): có phân hoá rõ, mỗi kiểu nối (SP/BL/HC/TCT và trạng thái trung gian) có vùng bóng riêng, đổi cấu hình có lợi.
   - Tấm nóng (khoảng ≥ 40 °C): Voc giảm, các tấm còn lại không đủ áp khi có tấm bị che, TCT tốt nhất ở mọi kiểu che.
3. **Giá trị của mạch đổi cấu hình tuỳ khí hậu nơi lắp.** Thầy đặt điều kiện "thành phố", không chỉ định TP.HCM:
   - Nơi lạnh hoặc có mùa lạnh (Đà Lạt, Hà Nội mùa đông): đổi cấu hình có lợi trong thời gian tấm mát.
   - Nơi nóng quanh năm (TP.HCM): TCT cố định là đủ.
   - Lưu ý: nắng yếu cũng làm Voc giảm, nên lợi ở nơi lạnh chỉ có khi nắng còn đủ mạnh. **Chưa mô phỏng theo khí hậu cụ thể của nơi nào**, nên chưa có số lợi cả năm.
4. **Voc tấm cũng quyết định:** tấm Voc cao hơn 7,2 V một chút (ước lượng khoảng 7,4–7,8 V, **chưa mô phỏng**) thì 3 × 3 có thể phân hoá cả khi tấm nóng. Pin thấp (12,5 V) cũng kéo ngưỡng nhiệt độ lên khoảng 40–45 °C khi nắng mạnh.
5. **MPPT không đổi kết luận chính:** cấu hình tốt nhất có đổi theo bóng ở mọi nhiệt độ, nhưng TCT đã gần tốt nhất nên đổi qua lại giữa các kiểu nối lợi ít. Vì vậy không nói "nút thắt là bộ sạc PWM": PWM làm mất phân hoá khi tấm nóng, nhưng giới hạn lợi ích là do chỉ đổi qua lại 4 kiểu nối.

Mạch 4 công tắc vẫn đúng mức cơ bản ghi ở [qa2](qa2.md): "chuyển cấu hình rồi đo và so sánh hiệu suất".

## Kiểm chứng trước khi hỏi thầy

Các kết luận trên đều từ **một mô hình** (mô hình tham chiếu một diode, `pvreconfig-sim/reference/`). Cần kiểm chứng:

- [ ] **Model Simulink** (`pv3x3`, S1–S4): chạy lại một nhóm kiểu che ở 25 °C và khoảng 40–60 °C, so với mô hình tham chiếu. Trọng tâm: ngưỡng nhiệt độ mất phân hoá (khoảng 35–40 °C ở 13 V) có giữ nguyên không.
- [ ] **Model PV khác:** khối PV có sẵn của MATLAB/Simscape, hoặc mô hình hai diode. Kiểm tra hệ số nhiệt của Voc (đang khoảng −0,35 %/°C) và độ giảm Voc theo bức xạ (khoảng −0,35 V/tấm từ 1000 xuống 400 W/m²), vì hai hệ số này quyết định ngưỡng.
- [ ] **Diode bypass:** độ sụt áp (đang khoảng 0,5 V) ảnh hưởng trực tiếp tới mức "vừa sát"; thử Schottky khác.
- [ ] **Quét Voc** 7,2–8,4 V để xác nhận khoảng 7,4–7,8 V.
- [ ] **Theo khí hậu nơi lạnh** (vd Hà Nội mùa đông, Đà Lạt): nhiệt độ và bức xạ theo giờ để có số lợi theo mùa.
- [ ] **Đo tấm thật:** Voc, Isc, nhiệt độ mặt sau ngoài nắng.

## Nói với thầy (bản ngắn, chốt 04/11/2026; chỉ nói sau khi kiểm chứng)

> Thưa thầy, em đã thử 4×4 thì thấy các cấu hình còn sát nhau hơn 3×3, vì bộ sạc ghim áp theo pin mà cột 4 tấm dư áp nhiều, bị che vẫn đủ áp. Với 3×3, em quét hết các kiểu che thì thấy phân hoá phụ thuộc nhiệt độ tấm. Khi tấm mát thì có phân hoá rõ, đổi cấu hình có lợi, nên ở nơi lạnh hoặc mùa lạnh thì mạch đổi cấu hình có giá trị. Khi tấm nóng, như ở TP.HCM gần như quanh năm, thì Voc giảm, các tấm còn lại không đủ áp khi có tấm bị che, nên TCT luôn tốt nhất. Nếu dùng tấm có Voc cao hơn một chút thì 3×3 vẫn có thể phân hoá khi tấm nóng. Em xin ý kiến thầy nên đi hướng nào ạ.

## Nói với thầy (bản đầy đủ, có số liệu)

> Thưa thầy, em đã mô phỏng dàn 4×4. Với bộ sạc PWM hiện tại, các cấu hình 4×4 còn sát nhau hơn 3×3. Lý do là bộ sạc ghim áp dàn theo áp pin (khoảng 13 V), mà cột 4 tấm thì dư áp nhiều. Khi một tấm bị che, các tấm còn lại vẫn đủ áp nên cấu hình SP tự vượt qua bóng, đổi cấu hình không gỡ thêm được bao nhiêu. Trên 40 ca che ngẫu nhiên khi tấm nóng, cấu hình tốt nhất chỉ hơn SP 15 % ở 4×4, so với 43 % ở 3×3.
>
> Với 3×3, em quét hết 512 kiểu che với 16 trạng thái công tắc, dùng thông số tấm TEKI (Voc 7,2 V):
> - **Khi tấm mát (khoảng 25–35 °C):** có phân hoá rõ. Cả 16 trạng thái đều có lúc là tốt nhất, và đổi cấu hình theo bóng hơn giữ TCT cố định khoảng 10 %.
> - **Khi tấm nóng (từ khoảng 40 °C trở lên, tức gần như cả ngày có nắng ở TP.HCM):** Voc giảm, các tấm còn lại không đủ áp khi có tấm bị che. TCT nhờ nối chéo các nút nên san được dòng giữa các cột và là tốt nhất ở mọi kiểu che, đổi cấu hình không lợi thêm.
>
> Như vậy 3×3 chỉ phân hoá khi tấm mát, hoặc khi dùng tấm có Voc cao hơn một chút (em ước lượng khoảng 7,4–7,8 V). Nếu dùng bộ sạc MPPT thì cấu hình tốt nhất vẫn đổi theo bóng ở mọi nhiệt độ, nhưng TCT đã gần tốt nhất nên phần lợi nhỏ (khoảng 1–2 %).
>
> Em xin ý kiến thầy nên giữ hướng nào: giữ PWM và báo kết quả này, đổi loại tấm, hay chuyển sang MPPT ạ?

## Câu hỏi cần thầy trả lời

- [ ] Giữ PWM và báo kết quả như trên, đổi loại tấm (Voc cao hơn), hay chuyển sang bộ sạc MPPT?
- [ ] Có cân nhắc DES (54 công tắc) trong GĐ1 không? (đang mở ở [undone/04](../progress/undone/04-chot-bl-hc-va-des.md))
- [x] Ghi ý kiến thầy vào đây sau buổi gặp: xem mục "Phản hồi của thầy".

## Phản hồi của thầy

Nguyên văn (nhận 08/11/2026):

> Cho thầy xem bảng em làm với 4x4 nhé, cái PWM em đổi sang hệ 24V xem thế nào.

Đã bàn ngày 08/11: xét **Pmax (MPPT)** trước để biết 4 × 4 có phân hoá hay không. Áp bộ sạc (PWM 24 V) tính sau.

### Kết quả sơ bộ 08/11: 4 × 4, tối đa 4 tấm bị che

- **Phạm vi:**
  - 2516 kiểu che có 1–4 tấm che (300 W/m²). Bỏ 8 kiểu tầm thường (che kín cả hàng hoặc cả cột, mọi trạng thái bằng nhau), còn 2508 kiểu.
  - Gộp các kiểu che tương đương khi lật trên–dưới, trái–phải, còn 652 đại diện.
  - Mỗi kiểu thử đủ 512 trạng thái (9 công tắc).
  - Khoảng 20 phút mỗi mức nhiệt độ (12 worker).
- Tự kiểm tra: lật kiểu che kèm lật công tắc cho cùng Pmax (đạt).

Pmax (MPPT), so với giữ TCT cố định:

| | 25 °C | Tấm nóng (NOCT) |
|---|---|---|
| TCT nằm trong 0,5 % tốt nhất | 78 % kiểu che | 84 % |
| Lợi khi đổi cấu hình, trung bình | +0,9 % | +0,5 % |
| Số kiểu lợi > 5 % | 84 (3 %) | 48 (2 %) |
| Lợi lớn nhất | +13,3 % | +11,8 % |
| Số trạng thái cần để phủ mọi kiểu che | 14 | 10 |

Theo số tấm che (25 °C):
- 1 tấm: TCT luôn đạt.
- 2–3 tấm: lợi tối đa khoảng 4–5 %.
- Mọi kiểu lợi > 5 % đều là ca 4 tấm che.

Từng cấu hình đặt tên (25 °C; tấm nóng tương tự):

| | SP | TCT | BL | HC |
|---|---|---|---|---|
| Pmax trung bình | 159 W | 176 W | 164 W | 162 W |
| Nằm trong 0,5 % tốt nhất | 16 % | 78 % | 4 % | 2 % |

- **BL, HC ở 4 × 4** suy rộng từ 3 × 3 theo kiểu bàn cờ:
  - BL = `101010101` (5 công tắc đóng), HC = `010101010` (4 công tắc đóng).
  - Hai cấu hình này không còn là ảnh gương của nhau như ở 3 × 3.
  - HC trong tài liệu (dạng tổ ong) có thể đặt dây nối khác, cần đối chiếu nếu bám đúng bài báo.
- **Vì sao TCT thua:**
  - Công tắc đóng ép các nút cùng hàng phải cùng áp. Vì vậy TCT san được lệch giữa các tấm trong một hàng, nhưng không san được lệch giữa các hàng.
  - Diode bypass chỉ có tác dụng khi cả hàng cùng bị bypass.
  - Bóng dồn vào một hàng mà không kín hàng thì hàng đó thành nút thắt.
  - Ca lợi nhất: 3 tấm che ở một hàng cộng 1 tấm ở hàng khác, mỗi cột đúng 1 tấm che. SP được 174,5 W, TCT 154,1 W (+13 %).
- **So với 3 × 3 MPPT** (trung bình +1–2 %, khoảng 18 % kiểu che lợi > 5 %): 4 × 4 phân hoá ít hơn.
  - Lý do: mỗi hàng có 4 tấm song song, nên 1 tấm che chỉ làm hàng còn khoảng 83 % dòng (3 × 3 là khoảng 77 %).
  - Lưu ý hai bộ không cùng phạm vi: 3 × 3 đã quét đủ 0–9 tấm che.

### PWM hệ 24 V (sơ bộ)

- Pin 24 V là 2 ắc quy 12 V nối tiếp, áp sạc khoảng 25–28,8 V, PWM ghim dàn khoảng 26 V.
- **3 × 3 không dùng được:** Voc của cột 3 tấm là 21,6 V, thấp hơn 25 V.
- **4 × 4** (cùng lần quét 08/11, ≤ 4 tấm che):
  - 26 V, 25 °C: TCT luôn tốt nhất, không phân hoá. Khi 1 tấm bị che, 3 tấm sáng phải gánh khoảng 8,8 V/tấm (> Voc), nên không bypass được tấm che.
  - 26 V, tấm nóng: mọi trạng thái 0 W. Voc khi nóng khoảng 6,3 V, 4 tấm chỉ khoảng 25 V < 26 V.
  - 28,8 V (pha hấp thụ): 0 W ở cả hai nhiệt độ, vì 4 × 7,2 V = 28,8 V.
- Ước lượng tay (**chưa mô phỏng**): hệ 24 V cần khoảng 5 tấm/cột mới "vừa sát" như 3 × 3 ở 13 V.

### Cách trình bày phân bố cho thầy (đề xuất, chưa chốt)

Không chỉ ghi "số lần là cấu hình tối ưu":
- Nhiều trạng thái hoà nhau (chênh < 0,1 %), nên trạng thái nào được tính là "tối ưu" tuỳ cách chọn khi hoà.
- Ví dụ: nếu hoà thì chọn trạng thái ít công tắc nhất, TCT chỉ "tối ưu" 36 lần. Nhưng TCT nằm trong 0,5 % tốt nhất ở 1952 / 2508 kiểu che.

Đề xuất 2 bảng:

1. Mỗi cấu hình "đủ tốt" (nằm trong 0,5 % tốt nhất) ở bao nhiêu % kiểu che.
2. Phân bố lợi khi đổi cấu hình so với giữ TCT: số kiểu che theo các khoảng 0–0,5 / 0,5–2 / 2–5 / 5–10 / > 10 %, tách theo số tấm che.

Kèm 1–2 hình kiểu bóng làm TCT thua.

### Việc tiếp theo: quét đủ 2^16 kiểu che

- [x] **License MATLAB** (17/11/2026): trial cũ hết hạn 11/11 (Licensing Error 9, mã −9.2). Đã kích hoạt trial mới, hết hạn 16/12/2026, login name `Admin`. Cách làm ghi ở [cai-dat-matlab](guides/cai-dat-matlab.md).
  - Đã kiểm tra: MATLAB, Simulink (chạy model nhỏ), Simscape, Simscape Electrical (`ee_lib`), Parallel (`parpool`) đều chạy được.
- [x] **Lưu theo đợt** (17/11): `run_exhaustive_4x4(th, Gsh, kmax, chunk, nw)`.
  - Mỗi đợt khoảng 1000 kiểu che, lưu vào `results/cache/<tên>/chunk_XXXX.mat` (thư mục này không đưa vào git). Bị ngắt thì chạy lại đúng lệnh, các đợt đã xong được nạp lại.
  - P lưu dạng `single`. Kết quả full ghi ra file riêng `exhaustive_4x4_full*`, không đè bản ≤ 4 tấm.
  - Test với ≤ 2 tấm che: khớp bản 08/11 (Pmax lệch tối đa 7,6·10⁻⁶ W), lần chạy thứ hai nạp cache ra kết quả y hệt.
- [ ] **Quét đủ 2^16 kiểu che: tấm nóng (NOCT) đã xong 18/11 05:20; 25 °C đang chạy** (bắt đầu 17/11/2026 01:26, tạm dừng 10:14 vì làm chậm máy, chạy lại 18/11 00:20): `grid/run_exhaustive_4x4_full.m`, tấm nóng (NOCT) trước rồi 25 °C.
  - **Kết quả NOCT (18/11, đủ 65 506 kiểu che, 16 558 đại diện):** file `results/exhaustive_4x4_full_noct.mat`, `exhaustive_4x4_summary_full_noct.csv`. Số liệu theo trọng số đều theo kiểu che gốc, nên nghiêng về che nặng (k = 7–9 chiếm đa số).
    - **Pmax (MPPT):** TCT nằm trong 0,5 % tốt nhất ở 74 % kiểu che; đổi cấu hình lợi TB +0,95 % so với TCT, 3364 kiểu lợi > 5 % (5 %), max +18,5 %; cần 72 trạng thái. Với k ≤ 4 khớp bản 08/11 (48 kiểu > 5 %, max +11,8 %). Lợi > 5 % tập trung ở k = 4–8 (k = 6–7: 13–17 % kiểu che).
    - **PWM 13 V (hệ 12 V):** công suất TB TCT 84 W, tốt nhất 91 W. Đổi cấu hình lợi TB +8 % so với TCT, 17 523 kiểu (27 %) lợi > 5 %; cần 86 trạng thái. Lợi nằm ở k = 2–10 (TB 6–13 %, max 19–49 %); k ≥ 11 hầu như bằng nhau. **Khác với kết luận "4 × 4 không giúp" ở trên:** kết luận đó dựa trên 4 cấu hình (SP/TCT/BL/HC) và 40 ca ngẫu nhiên; khi quét đủ 512 trạng thái (9 công tắc) thì 4 × 4 nóng ở 13 V có phân hoá. Chưa so với 3 × 3 cùng 512 kiểu che × cùng số trạng thái, và 9 công tắc không phải mạch 4 công tắc của PCB; cần bàn trước khi sửa kết luận.
    - **PWM 26 V và 28,8 V:** mọi kiểu che, mọi trạng thái đều 0 W (khớp bản 08/11).
  - **Tiến độ (18/11 10:10):** NOCT xong (17/17 đợt, 18 025 s, tức 5 h khi chạy 5 worker, nhanh hơn ước). 25 °C đang ở đợt 7/17 lúc 09:29, khoảng 35–37 phút/đợt, ước xong khoảng 15–16 h hôm nay. Lần quét này lưu cả Pmax lẫn P tại 13 / 26 / 28,8 V, nên có luôn số PWM 24 V.
  - (Ghi chú cũ 17/11 20:00: NOCT đã lưu `chunk_0001`–`0009`, còn 7558 kiểu che; bảng ước 30–37 h bên dưới là ước quá, thực tế 5 worker nhanh hơn dự kiến.)
  - **Ước thời gian còn lại**, theo tốc độ đợt 2–9 (8 worker, trung bình 3,47 s/kiểu che, tức khoảng 58 phút/đợt); 25 °C giả sử chạy nhanh như NOCT:

    | | 8 worker (đã đo) | 5 worker (ước, chậm hơn 1,3–1,6 lần, chưa đo) |
    |---|---|---|
    | NOCT còn lại | 7,3 h | 9,5–11,7 h |
    | 25 °C | 16,0 h | 21–26 h |
    | Tổng | khoảng 23 h | khoảng 30–37 h |

    Nếu chỉ chạy qua đêm (khoảng 8–10 h/đêm) với 5 worker thì cần khoảng 3–4 đêm. Mỗi lần ngắt chỉ mất đợt đang dở (tối đa khoảng 1–1,5 h).
  - **Lần chạy lại thử 17/11 20:01 (đã dừng, chưa tính thêm đợt nào):** `parpool(c, 5)` báo lỗi khởi động, script chuyển sang chạy tuần tự, rồi `parfor` tự mở pool mặc định **6 worker** (profile `Processes` có NumWorkers = 6). Nguyên nhân có thể là thiếu RAM: 18/11 lúc mở Chrome và VS Code chỉ còn 1,2 GB RAM trống, bộ nhớ cam kết 24,8 / 28,3 GB.
  - **Đang chạy lại từ 18/11/2026 00:20**, 5 worker, ưu tiên Below Normal. Đã đóng Chrome trước khi chạy (còn 4,7 GB trống). Pool mở đúng 5 worker, đợt 1–9 nạp lại từ cache, đang tính đợt 10/17. Nhật ký chạy dở ngày 17/11 đã lưu trong lịch sử Git tại `5f623a9:pvreconfig-sim/results/exhaustive_4x4_full_log_run1.txt`.
  - MATLAB được mở bằng WMI (`Win32_Process.Create`) nên không phụ thuộc phiên Claude Code. Lần 20:01 mở bằng `start` trong tool PowerShell, và MATLAB tắt theo khi tool bị ngắt.
  - 65 535 kiểu che, gộp đối xứng còn 16 558 đại diện (bỏ 29 kiểu tầm thường), chia 17 đợt, × 512 trạng thái, tức khoảng 8,5 triệu đường I-V.
  - Chạy tách khỏi Claude Code, ưu tiên Below Normal, log ở `results/exhaustive_4x4_full_log.txt`. Log in thời gian ước còn lại sau mỗi đợt.
  - Ước khoảng 9–12 h mỗi mức nhiệt độ; số thật xem trong log sau đợt 1.
  - **Lưu ý RAM:** lần chạy này dùng 8 worker và làm máy (13,7 GB) lên 98–99 % bộ nhớ cam kết, có nguy cơ đơ. Script đã sửa sang **5 worker** cho lần chạy sau. Muốn đổi ngay thì dừng MATLAB (`taskkill /F /IM MATLAB.exe`) rồi chạy lại; các đợt đã lưu không mất.
  - Lệnh chạy lại (cmd, trong thư mục `pvreconfig-sim`):
    ```
    start "" /belownormal /min matlab -batch "run('grid/run_exhaustive_4x4_full.m')" -logfile results/exhaustive_4x4_full_log.txt
    ```
  - Khi xong: `results/exhaustive_4x4_full_noct.mat`, `exhaustive_4x4_full.mat`, `exhaustive_4x4_summary_full_noct.csv`, `exhaustive_4x4_summary_full.csv`. Mỗi file `.mat` ước khoảng 30–55 MB; quyết định sau có đưa vào git không.
  - **Kết quả được lưu ra đĩa thế nào** (đọc lại được ở session sau):
    - Sau mỗi đợt: `results/cache/exhaustive_4x4_full_noct/chunk_0001.mat` … `chunk_0017.mat` (25 °C: `cache/exhaustive_4x4_full/`).
    - Xong mỗi mức nhiệt độ: ghi file `.mat` tổng **trước**, rồi mới in tóm tắt ra CSV và log. Nếu bước tóm tắt lỗi (vd thiếu RAM) thì số liệu vẫn còn; chạy lại riêng phần tóm tắt:
      ```
      matlab -batch "run('setup_path.m'); addpath('grid'); exhaustive_4x4_summary(load('results/exhaustive_4x4_full_noct.mat'));"
      ```
    - Log `results/exhaustive_4x4_full_log.txt`: tiến độ từng đợt (số kiểu còn lại, giờ ước) và bảng tóm tắt cuối.
  - **Khi nào mất, mất gì:**

    | Trường hợp | Mất gì | Xử lý |
    |---|---|---|
    | MATLAB bị tắt, máy khởi động lại hoặc tắt máy | Chỉ đợt đang chạy dở | Chạy lại lệnh ở trên, các đợt đã lưu được nạp lại |
    | Máy sleep | Không mất, chỉ tạm dừng | Thức dậy thì chạy tiếp; nên tắt sleep khi chạy qua đêm |
    | License hết hạn 16/12/2026 | Không liên quan, còn dư thời gian | — |

  - **Kiểm tra nhanh còn chạy không:** có tiến trình MATLAB trong Task Manager, và log có thêm dòng "Đợt …/17". Đếm số file `chunk_*.mat` trong thư mục cache để biết đã xong bao nhiêu đợt.
  - **Việc làm tiếp khi xong:** viết script dựng 2 bảng (mục dưới), cập nhật mục "Phản hồi của thầy" bằng số full, so với bản ≤ 4 tấm.
- [ ] Viết script dựng 2 bảng trình bày ở trên từ file `.mat` full, tách theo số tấm che (k = 1–15) để sau chọn trọng số.
- [ ] Gửi thầy bảng 4 × 4 và kết quả PWM 24 V.
- [ ] **Đánh giá sau khi quét 25 °C xong (18/11; chưa đánh giá, chờ sim hết rồi mới tính).** Các điểm cần xem lại:
  - **4 × 4 ở 13 V có phân hoá hay không.** Số NOCT (+8 % TB so với TCT, 27 % kiểu che lợi > 5 %) khác kết luận cũ "4 × 4 không giúp" (dựa trên 4 cấu hình SP/TCT/BL/HC và 40 ca ngẫu nhiên). Cần xem thêm số 25 °C, rồi mới sửa mục "Kết luận" và "Nói với thầy".
  - **Mạch 4 công tắc của PCB (16 trạng thái) lấy được bao nhiêu** trong mức lợi trên: tính lại từ cùng file `.mat`, chỉ giữ 16 trạng thái. Hiện 9 công tắc, 512 trạng thái, không phải mạch của PCB.
  - **So với 3 × 3** cùng kiểu che và cùng số trạng thái (hiện 3 × 3 và 4 × 4 chưa cùng phạm vi).
  - **PWM 24 V:** tấm nóng 0 W ở 26 V và 28,8 V (Voc 4 tấm khoảng 25,2 V < 26 V). Số 26 V ở 25 °C chưa có; 28,8 V = 4 × 7,2 V nên 0 W. Muốn 24 V dùng được cần khoảng 5 tấm/cột hoặc tấm Voc cao hơn, chưa mô phỏng, nằm ngoài PCB hiện tại.
  - **Trọng số kiểu che:** số TB đang tính đều theo kiểu che gốc nên nghiêng về che nặng (k = 7–9); cần quyết định có đổi trọng số theo bóng thực tế không. Chỉ có 1 mức che (300 W/m²) và 2 mức nhiệt độ.
  - **Bảng 1 và bảng 2** trình bày cho thầy (đề xuất ở trên) dựng sau khi có đủ hai file `.mat`.

## Việc còn mở

- [ ] Đo tấm TEKI thật theo [`panel-characteristics/huong-dan-do.md`](../../panel-characteristics/huong-dan-do.md). 01/12/2026: đo được Voc 8,1–8,3 V kể cả lúc nóng (người bán ghi 7,2 V); còn thiếu Vmp, Isc và nhiệt độ mặt sau.
- [ ] Quét Voc 7,2–8,4 V ở tấm 40–45 °C, nắng 400–750 W/m² để xác nhận khoảng Voc 7,4–7,8 V.
- [ ] (Tuỳ ý kiến thầy) 4 × 4 với tấm Voc khoảng 5,2–5,5 V; che nhiều mức bức xạ; trọng số kiểu che theo bóng thực tế.

## Code và kết quả

| Việc | Code | Kết quả |
|---|---|---|
| 3 × 3 và 4 × 4, 9 ca chuẩn + 40 ca ngẫu nhiên | `pvreconfig-sim/grid/run_grid_all.m` | `results/grid_*.csv`, `grid_log.txt` |
| 512 kiểu che, 25 °C và NOCT | `pvreconfig-sim/reference/run_exhaustive.m`, `exhaustive_summary.m` | `results/exhaustive_3x3*.mat`, `exhaustive_summary*.csv` |
| Theo khung giờ và nhiệt độ tấm | `pvreconfig-sim/reference/run_timeslots.m` | `results/timeslots.csv`, `timeslots.mat`, `timeslots_log.txt` |
| 4 × 4, ≤ 4 tấm che × 512 trạng thái, 25 °C và NOCT (08/11) | `pvreconfig-sim/grid/run_exhaustive_4x4_all.m`, `run_exhaustive_4x4.m`, `exhaustive_4x4_summary.m` | `results/exhaustive_4x4.mat`, `exhaustive_4x4_noct.mat`, `exhaustive_4x4_summary.csv`, `exhaustive_4x4_summary_noct.csv`, `exhaustive_4x4_log.txt` |
| 4 × 4, đủ 2^16 kiểu che × 512 trạng thái, NOCT rồi 25 °C (đang chạy từ 17/11) | `pvreconfig-sim/grid/run_exhaustive_4x4_full.m` | `results/exhaustive_4x4_full*.mat`, `exhaustive_4x4_summary_full*.csv`, `exhaustive_4x4_full_log.txt` |
| Phân bố 16 trạng thái, vùng thắng SP/BL/HC, DES trên 512 kiểu che | script tạm (chưa đưa vào repo) | — |
