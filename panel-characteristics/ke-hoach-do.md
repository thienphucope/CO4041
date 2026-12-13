# Kế hoạch đo tấm PV theo điều kiện

Lập 07/12/2026. Cách làm từng bước xem [`huong-dan-do.md`](huong-dan-do.md); phiếu ghi xem [`bieu-mau/phieu-tam.md`](bieu-mau/phieu-tam.md) (từng tấm) và [`bieu-mau/phieu-chung.md`](bieu-mau/phieu-chung.md) (mục C–F).

## 1. Mục tiêu

Số đo dùng cho ba việc:

1. **Khớp mô hình 1 diode cho tấm thật** (Iph, I0, n, Rs, Rsh và hệ số nhiệt) trên cả dải nắng và nhiệt độ, thay cho thông số nhãn trong `pvreconfig-sim/common/pv_module_params.m`.
2. **Chạy lại so sánh 3x3 và 4x4** với hai cận: mô hình theo nhãn và mô hình khớp số đo. Đổi cấu hình có lợi hay không phụ thuộc trực tiếp vào Vmp và độ mềm của đường cong khi tấm nóng.
3. **Kiểm định mức linh kiện PCB:** Voc của dàn khi tấm lạnh nhất (TVS, MOSFET) và dòng lớn nhất.

## 2. Đã biết và còn thiếu (07/12/2026)

- **Đã biết:** Voc cao hơn nhãn khoảng 1 V; khi tấm nóng Vmp khoảng 5,0–5,5 V và FF khoảng 0,43–0,49; 2 tấm đã đo giống nhau. Xem [README](README.md#kết-quả-đến-nay).
- **Còn thiếu:**
  - Số đo khi tấm mát và khi nắng yếu.
  - Nhiệt độ tấm trong các lượt 07/12.
  - Điểm dưới 2,7 Ω (đoạn gần Isc) và trên 6,8 Ω (đoạn gần Voc) có kèm Voc, Isc.
  - Voc, Isc của 7 tấm còn lại (hiện mới có 2 tấm, 09/12/2026).
  - Điện trở của dây đo và đồng hồ A.

## 3. Nguyên tắc

1. **Mỗi điểm tự mang điều kiện đo của nó.** Nắng và nhiệt độ đổi liên tục, nên không so số giữa hai lượt với nhau. Mỗi điểm có tải được đo theo **bộ 4 số**: Voc, Isc, rồi V và I khi có tải, liên tiếp trong khoảng 30 s. Isc cho biết mức nắng, Voc cho biết nhiệt độ cell ngay lúc đó. Khi xử lý, mô hình quy mọi điểm về cùng một điều kiện, nên các lượt khác ngày vẫn gộp chung được.
2. **Không chờ trời đẹp.** Trời nào cũng đo được, miễn ghi đủ thông tin. Mỗi lượt rơi vào một ô điều kiện (mục 4); kế hoạch là lấp dần các ô còn trống.
3. **Đồng hồ V kẹp ngay tại cực tấm**, không kẹp ở hai đầu tải.
4. **Lượt nào cũng ghi số tấm, giờ, nhiệt độ mặt sau đầu và cuối lượt.** Thiếu một trong ba thì lượt chỉ dùng được một phần.

## 4. Ô điều kiện

Mỗi lượt được xếp vào một ô theo nhiệt độ mặt sau (trung bình đầu và cuối lượt) và Isc (trung bình các điểm). Số trong ô là số lượt đạt cần có, cộng cả tấm 1 và tấm 2.

| Nắng \ Nhiệt độ mặt sau | Mát < 40 °C | Ấm 40–50 °C | Nóng 50–60 °C | Rất nóng ≥ 60 °C |
|---|---|---|---|---|
| **Mạnh**: Isc ≥ 1,9 A | **2** | 1 | **3** | **3** |
| **Vừa**: Isc 1,2–1,9 A | 1 | 1 | 2 | 1 |
| **Yếu**: Isc < 1,2 A | 1 | 1 | 1 | nếu gặp |

Ô in đậm là ô ưu tiên:

- **Nóng và rất nóng, nắng mạnh:** điều kiện giữa trưa ở TP.HCM, quyết định kết luận 3x3.
- **Mát, nắng mạnh:** tách được ảnh hưởng của nhiệt độ (hệ số nhiệt của Voc, Vmp) và kiểm tra nhận định "tấm mát thì đổi cấu hình có lợi".

Ngưỡng 1,9 A ứng với khoảng 70 % Isc trên nhãn (2,7 A).

### Cách tạo từng điều kiện

| Muốn đo | Cách làm |
|---|---|
| Mát | Để tấm trong bóng râm ít nhất 20 phút, hoặc đo trước 8:30. Mang ra nắng, quay đúng hướng rồi đo ngay **lượt rút gọn**, xong trong 3 phút đầu. |
| Ấm | Như trên nhưng phơi nắng 3–5 phút rồi mới đo, hoặc đo lúc 8:30–9:30. |
| Nóng, rất nóng | Phơi ít nhất 30 phút quanh trưa. Muốn mặt sau lên trên 60 °C thì đặt tấm trên nền nóng (sân bê tông, mái tôn), chỗ ít gió. |
| Nắng mạnh | Quay tấm vuông góc với mặt trời, trong khoảng 10:30–13:30. |
| Nắng vừa | Lệch tấm khỏi hướng vuông góc khoảng 45° (còn khoảng 70 % nắng); hoặc đo lúc 8:30–9:30, 14:30–15:30, trời mây mỏng. |
| Nắng yếu | Lệch khoảng 65° (còn khoảng 40 %); hoặc đo trước 8:30, sau 15:30, trời âm u. |

Lệch góc làm nắng đổi ngay trong vài giây mà nhiệt độ tấm gần như giữ nguyên. Vì vậy tấm vừa đo xong lượt "nóng, nắng mạnh" có thể đo tiếp ngay lượt "nóng, nắng vừa" rồi "nóng, nắng yếu". Cách lệch góc xem [hướng dẫn, mục 3](huong-dan-do.md#lệch-góc-để-giảm-nắng).

## 5. Danh sách việc đo

| Mục | Nội dung | Số lượt | Ưu tiên |
|---|---|---|---|
| B | Đường I–V của tấm 1 và tấm 2, lấp các ô ở mục 4 | khoảng 17 | 1 |
| B | Điểm kiểm tra dây: ở tải T1 của lượt nóng vuông góc, đo thêm áp tại hai đầu tải | mỗi tấm một lần | 1 |
| C | Voc, Isc của cả 9 tấm trong cùng một lượt (hiện có 2 tấm: so 2 tấm trước, đủ 9 tấm thì đo lại) | 1–2 | 2 |
| A | Đếm cell, kiểm tra ngoại quan 9 tấm | 1 | 2 |
| D | Tỉ lệ che của từng vật che sẽ dùng | 1 mỗi vật che | 3 |
| E | Sụt áp trên dây nối từ dàn tới PCB, bộ sạc | 1 | 3 |
| F | Áp pin khi sạc thật bằng ST-S1230 | 1 buổi | 3 |

### Hai loại lượt I–V

| Loại | Tải | Thời gian | Dùng khi |
|---|---|---|---|
| Rút gọn (`B rút gọn`) | 6 tải bắt buộc, chọn theo hướng (vuông góc, lệch 45°, lệch 65°) | khoảng 3 phút | Lượt mát, ấm; lượt lệch góc; trời đang đổi nhanh |
| Đầy đủ (`B đầy đủ`) | 9 tải bắt buộc trong T1–T11 (1,79–25 Ω) | khoảng 6 phút | Lượt nóng, rất nóng, vuông góc |

Thang tải và thứ tự tải của từng loại khối xem [hướng dẫn, mục B2](huong-dan-do.md#b2-thang-tải). Hai quy tắc chung:

- **Tải quan trọng đo trước.** Ba tải đầu trải đều đường cong (áp thấp, quanh MPP, áp cao), nên lượt bị ngắt giữa chừng vẫn dùng được; các tải sau lấp vào giữa; hàng "nếu kịp" đo sau cùng.
- **Lượt nào cũng có điểm V dưới 4 V và điểm V trên 7 V** (lệch 65°: trên 6,5 V). Đoạn 3–7,5 V là chỗ các tấm làm việc trong 3x3 và 4x4, nên thiếu một đầu thì sim không dùng được lượt đó cho so sánh cấu hình.

## 6. Buổi đo mẫu

Buổi 09/12/2026, 10:30 tới khoảng 12:00. Hiện chỉ có 2 tấm (tấm 1, tấm 2). Mục tiêu là 4 khối ưu tiên 1 (L1, L7, L8, L9) cho cả hai tấm; các việc không cần nắng làm trong lúc chờ tấm nóng.

| Giờ | Việc | Khối |
|---|---|---|
| 10:30 | Dán số tấm. Tấm 1, 2 để trong phòng hoặc chỗ râm. Trong lúc chờ: mục A cho tấm 1, 2. | |
| 10:40 | Tấm 1 ra nắng, quay vuông góc, đo ngay lượt rút gọn (khoảng 3 phút). Rồi tấm 2. Xong để cả hai tấm phơi nắng. | L1 (×2) |
| 10:50 | Mặt sau lên 40–50 °C (phơi thêm 3–5 phút): lượt rút gọn vuông góc cho tấm 1, rồi tấm 2. | L4 (×2) |
| 11:00 | Chờ tấm nóng: mục D nếu có vật che. | |
| 11:15 | Mục C rút gọn: Voc, Isc của 2 tấm đặt cạnh nhau, đo xen kẽ 1, 2, 1, 2 (khoảng 3 phút), để so hai tấm ở cùng một lúc. | |
| 11:20 | Tấm 1 đã phơi đủ 30 phút: lượt đầy đủ vuông góc (kèm V tại tải), rồi lệch 45°, rồi lệch 65°. | L7, L8, L9 |
| 11:35 | Tấm 2: như tấm 1. | L7, L8, L9 |
| 11:50 | Còn giờ: mặt sau từ 60 °C trở lên thì đo L10 cho tấm 1; hoặc đo lại khối chưa đạt vào D1. | L10 hoặc D1 |

**Bị trễ thì cắt theo thứ tự:** bỏ L4 và mục D trước, rồi mục C, rồi L8, L9 của tấm 2. Tấm 1 phải đủ L1, L7, L8, L9. Các ô còn trống (lệch góc lúc mát và ấm, rất nóng) để buổi khác: sáng sớm, chiều muộn, trời âm u. Mục C đủ 9 tấm làm khi có đủ tấm.

## 7. Ước lượng khối lượng

- Mỗi điểm khoảng 30 s, nên lượt rút gọn khoảng 3 phút, lượt đầy đủ khoảng 6 phút (kể cả đo nhiệt độ).
- Khoảng 17 lượt B. Một buổi như mục 6 lấp được khoảng 8 lượt; phần còn lại cần thêm một buổi trưa và 1–2 lần đo ngắn sáng sớm hoặc chiều muộn.

## 8. Tiêu chí nhận số

**Điểm**

- Voc, Isc, V, I đo liên tiếp trong khoảng 30 s; không có bóng che nào trên tấm.
- Có mây trôi qua mặt trời trong lúc đo: đo thêm Isc ngay sau V, I (hàng Isc sau). Lệch quá 3 % so với Isc trước đó thì đánh dấu `bỏ`.
- V/I lệch R danh định quá 0,3 Ω thì đánh dấu `nghi ngờ` và kiểm tra cách ghép tải (ví dụ điểm 5 của lượt 04/12 còn sót điện trở song song).

**Lượt**

| Trạng thái | Điều kiện | Dùng cho |
|---|---|---|
| `đạt` | Có số tấm, giờ, nhiệt độ mặt sau đầu và cuối, chỗ kẹp V; từ 5 điểm hợp lệ trở lên, trong đó có điểm V dưới 4 V và điểm V trên 7 V (lệch 65°: trên 6,5 V) | Mọi việc, kể cả khớp hệ số nhiệt |
| `một phần` | Thiếu nhiệt độ hoặc số tấm, hoặc dưới 5 điểm, hoặc thiếu đầu áp thấp hay áp cao | Xem dáng đường cong; không dùng khớp hệ số nhiệt |
| `bỏ` | Không biết chỗ kẹp V và thiếu cả Voc, Isc của điểm | Không dùng |

Nhiệt độ đầu và cuối lượt lệch quá 5 °C thì vẫn nhận lượt, nhưng cần ghi nhiệt độ theo từng điểm (hàng T mặt sau).

## 9. Xử lý số liệu (phần mô phỏng)

1. Nhập số vào `tam-<k>/<ngày>/` (mục C–F: `chung/<ngày>/`) theo [README](README.md#định-dạng-csv); tính P, V/I, I/Isc trong `tom-tat.md`; xếp lượt vào ô ở mục 10.
2. Khớp một mô hình 1 diode chung cho mọi lượt: Iph theo Isc của từng điểm, nhiệt độ cell suy ra từ Voc rồi đối chiếu với nhiệt độ mặt sau.
3. Kiểm tra lại: mô hình phải dựng lại được các lượt không dùng để khớp, sai số P không quá 5 %.
4. Bàn với nhóm rồi mới chạy lại 3x3 và 4x4 với cả hai cận (nhãn và khớp số đo). Ghi kết quả vào [`qa3.md`](../docs/info/qa3.md).

## 10. Tiến độ lấp ô

Các lượt đã đo:

| Lượt | Ô | Trạng thái | Ghi chú |
|---|---|---|---|
| 04/12 `nóng 2` (12:42) | Rất nóng (60 °C), mạnh (Isc 2,21 A) | `một phần` | V kẹp ở đầu tải; Voc, Isc chỉ đo đầu lượt; chưa có số tấm |
| `20261207-1` | Chưa xếp được (Isc 2,0 A, chưa có nhiệt độ) | `một phần` | V kẹp ở đầu tải; 2 điểm |
| `20261207-2` | Chưa xếp được (Isc 1,9 A, chưa có nhiệt độ) | `một phần` | Chưa rõ chỗ kẹp V; 3 điểm |
| `20261207-3` | Chưa xếp được (Isc 1,8 A, chưa có nhiệt độ) | `một phần` | Chưa rõ chỗ kẹp V; 2 điểm |
| `20261209-1` | Nóng (50–58 °C), mạnh (Isc 2,0–2,3 A) | `đạt` | Tấm 1, 10 điểm, V kẹp ở cực tấm; ghi trên khối L1 của phiếu |

Số lượt `đạt` theo ô (cần / có):

| Nắng \ Nhiệt độ | Mát | Ấm | Nóng | Rất nóng |
|---|---|---|---|---|
| Mạnh | 2 / 0 | 1 / 0 | 3 / 1 | 3 / 0 |
| Vừa | 1 / 0 | 1 / 0 | 2 / 0 | 1 / 0 |
| Yếu | 1 / 0 | 1 / 0 | 1 / 0 | – |
