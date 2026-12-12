# Phiếu đặc tính một tấm PV

In một bản cho mỗi tấm. Phiếu có đủ khối cho mọi ô điều kiện của [kế hoạch đo](../ke-hoach-do.md#4-ô-điều-kiện) (4 mức nhiệt độ × 3 mức nắng = 12 khối) và 2 khối dự phòng để đo lại; mỗi khối là một lượt. Cách đo xem [`../huong-dan-do.md`](../huong-dan-do.md), mục A và B. Số nhập vào `tam-<k>/<ngày>/`, mỗi lượt một cột trong `luot.csv`.

**Tấm số:** ____  **Ngày:** ____/____/______  **Người đo:** ______________  **Nơi đo:** ______________

**Đồng hồ V:** ______________  **Đồng hồ A:** ______________  **Nhiệt kế:** ☐ hồng ngoại ☐ đầu dò K

**Kẹp V ở cực tấm:** ☐ đã kẹp (bắt buộc)  **Dây từ cực tấm tới tải:** ____ m (một chiều)

---

## 1. Kiểm tra không cần nắng (mục A)

Có thể làm trong lúc chờ tấm nóng.

**Số cell nối tiếp:** 12 (6 hàng × 2 nửa, xác định từ ảnh mặt trước; 9 tấm cùng loại). Nhìn lại trên tấm thật: ☐ đúng ☐ khác: ______

**Diode bypass:** chưa lắp, sẽ lắp Schottky theo kế hoạch. Khi đã lắp: đỏ −, đen + đọc ______ V; đổi chiều que: ☐ OL ☐ khác ______

**Ngoại quan:** ☐ bình thường ☐ kính nứt ☐ cell nứt, vỡ ☐ vết cháy nâu ☐ hộp nối lỏng ☐ dây dập. Soi kỹ đầu phải hàng trên cùng: ảnh mặt trước có một vệt nghi nứt ở đó.

Ghi chú, số ảnh: ________________________________________________

---

## 2. Các lượt I–V (mục B)

### Bảng khối

Bảng và các khối bên dưới xếp theo ưu tiên, không theo số khối. Ưu tiên 1 là 4 lượt tối thiểu để khớp mô hình, xếp đúng thứ tự đo trong buổi: L1 mát (hệ số nhiệt), L7 nóng đủ tải (Rs, Rsh, n, I0), L8 và L9 lệch góc (quy luật theo nắng). Cột "Tải" ghi theo thứ tự đo; tải trong ngoặc là "nếu kịp". Đo xong khối nào thì ghi mã lượt vào cột cuối.

| Khối | Nhiệt độ mặt sau | Nắng | Hướng | Tải | Ưu tiên | Mã lượt đã đo |
|---|---|---|---|---|---|---|
| L1 | Mát (dưới 40 °C) | mạnh | vuông góc | T1, T5, T9, T8, T3, T7 (+ T4, T2, T10) | 1 | |
| L7 | Nóng (50–60 °C) | mạnh | vuông góc | T1, T5, T9, T8, T3, T10, T2, T7, T4 (+ T6, T11) | 1 | |
| L8 | Nóng (50–60 °C) | vừa | lệch 45° | T2, T7, T11, T9, T5, T8 (+ T10, T3) | 1 | |
| L9 | Nóng (50–60 °C) | yếu | lệch 65° | T4, T8, T11, T10, T9, T7 | 1 | |
| L10 | Rất nóng (từ 60 °C) | mạnh | vuông góc | T1, T5, T9, T8, T3, T10, T2, T7, T4 (+ T6, T11) | 2 | |
| L4 | Ấm (40–50 °C) | mạnh | vuông góc | T1, T5, T9, T8, T3, T7 (+ T4, T2, T10) | 2 | |
| L2 | Mát (dưới 40 °C) | vừa | lệch 45° | T2, T7, T11, T9, T5, T8 (+ T10, T3) | 3 | |
| L3 | Mát (dưới 40 °C) | yếu | lệch 65° | T4, T8, T11, T10, T9, T7 | 3 | |
| L5 | Ấm (40–50 °C) | vừa | lệch 45° | T2, T7, T11, T9, T5, T8 (+ T10, T3) | 3 | |
| L6 | Ấm (40–50 °C) | yếu | lệch 65° | T4, T8, T11, T10, T9, T7 | 3 | |
| L11 | Rất nóng (từ 60 °C) | vừa | lệch 45° | T2, T7, T11, T9, T5, T8 (+ T10, T3) | 3 | |
| L12 | Rất nóng (từ 60 °C) | yếu | lệch 65° | T4, T8, T11, T10, T9, T7 | 3 (nếu gặp) | |
| D1 | dự phòng | | | tự chọn | | |
| D2 | dự phòng | | | tự chọn | | |

### Cách tạo điều kiện và thứ tự đo

- **Mát:** để tấm trong bóng râm ít nhất 20 phút (hoặc đo trước 8:30), ra nắng là đo ngay. Mỗi lần ra nắng chỉ kịp một lượt; muốn đo khối mát khác thì cất lại vào bóng râm 20 phút.
- **Ấm:** sau khối mát, phơi thêm 3–5 phút; hoặc đo lúc 8:30–9:30.
- **Nóng:** phơi ít nhất 30 phút, trong 10:30–13:30. **Rất nóng:** như nóng, đặt trên nền nóng (sân bê tông, mái tôn), chỗ ít gió.
- **Nắng:** mạnh là vuông góc mặt trời; vừa là lệch 45° (bóng bút dài bằng bút); yếu là lệch 65° (bóng bút dài khoảng 2 lần bút). Lệch góc đổi nắng ngay mà nhiệt độ tấm gần như giữ nguyên, nên ở cùng một nhiệt độ đo liền mạnh → vừa → yếu.

Ô thật của lượt xếp theo nhiệt độ mặt sau và Isc đo được, không theo tên khối. Đo ra lệch ô cũng không sao, chỉ cần ghi đúng số; khối nào bị dùng cho ô khác thì gạch tên khối, ghi ô thật bên cạnh.

**Thứ tự tải:** đo từ trên xuống. Ba tải đầu trải đều đường cong (một điểm áp thấp, một điểm quanh MPP, một điểm áp cao), nên lượt bị ngắt giữa chừng vẫn dùng được; các tải sau lấp vào giữa. Hàng "nếu kịp" chỉ đo khi đã xong các hàng trên và nắng còn ổn định.

**Kiểm tra ngay hàng 1 và hàng 3:** hàng 1 phải cho V dưới 4 V, hàng 3 phải cho V trên 7 V (lệch 65°: trên 6,5 V). Không đạt thì thêm tải nhỏ hơn hoặc lớn hơn vào dòng trống cuối bảng, ghi cả mã và R. T11 là 15 Ω nối tiếp 10 Ω.

Mỗi điểm đo đủ 4 số **Voc → Isc → V, I** liên tiếp trong khoảng 30 s. Cột "Isc sau" chỉ điền khi có mây trôi qua; cột "T mặt sau" điền nếu có người thứ hai.

### L1. Mát, nắng mạnh (vuông góc)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Trong bóng râm từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 1,79 | | | | | | | | cần V < 4 V |
| T5 | 3,75 | | | | | | | |  |
| T9 | 10 | | | | | | | | cần V > 7 V |
| T8 | 6,8 | | | | | | | |  |
| T3 | 2,78 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
| T4 | 3,20 | | | | | | | | nếu kịp |
| T2 | 2,42 | | | | | | | | nếu kịp |
| T10 | 15 | | | | | | | | nếu kịp |
|  |  | | | | | | | |  |

### L7. Nóng, nắng mạnh (vuông góc)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

**V tại tải** (lúc đang nối T1; mỗi tấm một lần, L7 đã đo thì L10 bỏ qua): ______ V

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 1,79 | | | | | | | | cần V < 4 V |
| T5 | 3,75 | | | | | | | |  |
| T9 | 10 | | | | | | | | cần V > 7 V |
| T8 | 6,8 | | | | | | | |  |
| T3 | 2,78 | | | | | | | |  |
| T10 | 15 | | | | | | | |  |
| T2 | 2,42 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
| T4 | 3,20 | | | | | | | |  |
| T6 | 4,05 | | | | | | | | nếu kịp |
| T11 | 25 | | | | | | | | nếu kịp |

### L8. Nóng, nắng vừa (lệch 45°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T2 | 2,42 | | | | | | | | cần V < 4 V |
| T7 | 4,7 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 7 V |
| T9 | 10 | | | | | | | |  |
| T5 | 3,75 | | | | | | | |  |
| T8 | 6,8 | | | | | | | |  |
| T10 | 15 | | | | | | | | nếu kịp |
| T3 | 2,78 | | | | | | | | nếu kịp |
|  |  | | | | | | | |  |

### L9. Nóng, nắng yếu (lệch 65°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T4 | 3,20 | | | | | | | | cần V < 4 V |
| T8 | 6,8 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 6,5 V |
| T10 | 15 | | | | | | | |  |
| T9 | 10 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |

### L10. Rất nóng, nắng mạnh (vuông góc)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

**V tại tải** (lúc đang nối T1; mỗi tấm một lần, L7 đã đo thì L10 bỏ qua): ______ V

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 1,79 | | | | | | | | cần V < 4 V |
| T5 | 3,75 | | | | | | | |  |
| T9 | 10 | | | | | | | | cần V > 7 V |
| T8 | 6,8 | | | | | | | |  |
| T3 | 2,78 | | | | | | | |  |
| T10 | 15 | | | | | | | |  |
| T2 | 2,42 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
| T4 | 3,20 | | | | | | | |  |
| T6 | 4,05 | | | | | | | | nếu kịp |
| T11 | 25 | | | | | | | | nếu kịp |

### L4. Ấm, nắng mạnh (vuông góc)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 1,79 | | | | | | | | cần V < 4 V |
| T5 | 3,75 | | | | | | | |  |
| T9 | 10 | | | | | | | | cần V > 7 V |
| T8 | 6,8 | | | | | | | |  |
| T3 | 2,78 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
| T4 | 3,20 | | | | | | | | nếu kịp |
| T2 | 2,42 | | | | | | | | nếu kịp |
| T10 | 15 | | | | | | | | nếu kịp |
|  |  | | | | | | | |  |

### L2. Mát, nắng vừa (lệch 45°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Trong bóng râm từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T2 | 2,42 | | | | | | | | cần V < 4 V |
| T7 | 4,7 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 7 V |
| T9 | 10 | | | | | | | |  |
| T5 | 3,75 | | | | | | | |  |
| T8 | 6,8 | | | | | | | |  |
| T10 | 15 | | | | | | | | nếu kịp |
| T3 | 2,78 | | | | | | | | nếu kịp |
|  |  | | | | | | | |  |

### L3. Mát, nắng yếu (lệch 65°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Trong bóng râm từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T4 | 3,20 | | | | | | | | cần V < 4 V |
| T8 | 6,8 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 6,5 V |
| T10 | 15 | | | | | | | |  |
| T9 | 10 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |

### L5. Ấm, nắng vừa (lệch 45°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T2 | 2,42 | | | | | | | | cần V < 4 V |
| T7 | 4,7 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 7 V |
| T9 | 10 | | | | | | | |  |
| T5 | 3,75 | | | | | | | |  |
| T8 | 6,8 | | | | | | | |  |
| T10 | 15 | | | | | | | | nếu kịp |
| T3 | 2,78 | | | | | | | | nếu kịp |
|  |  | | | | | | | |  |

### L6. Ấm, nắng yếu (lệch 65°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T4 | 3,20 | | | | | | | | cần V < 4 V |
| T8 | 6,8 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 6,5 V |
| T10 | 15 | | | | | | | |  |
| T9 | 10 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |

### L11. Rất nóng, nắng vừa (lệch 45°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T2 | 2,42 | | | | | | | | cần V < 4 V |
| T7 | 4,7 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 7 V |
| T9 | 10 | | | | | | | |  |
| T5 | 3,75 | | | | | | | |  |
| T8 | 6,8 | | | | | | | |  |
| T10 | 15 | | | | | | | | nếu kịp |
| T3 | 2,78 | | | | | | | | nếu kịp |
|  |  | | | | | | | |  |

### L12. Rất nóng, nắng yếu (lệch 65°)

**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **Phơi nắng từ:** ____:____

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| T4 | 3,20 | | | | | | | | cần V < 4 V |
| T8 | 6,8 | | | | | | | |  |
| T11 | 25 | | | | | | | | cần V > 6,5 V |
| T10 | 15 | | | | | | | |  |
| T9 | 10 | | | | | | | |  |
| T7 | 4,7 | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |

### D1. Dự phòng

**Khối thay cho:** ____  **Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Hướng:** ☐ vuông góc ☐ lệch 45° ☐ lệch 65°  **Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |

### D2. Dự phòng

**Khối thay cho:** ____  **Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C

**Hướng:** ☐ vuông góc ☐ lệch 45° ☐ lệch 65°  **Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C

| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |
|  |  | | | | | | | |  |

---

## 3. Kiểm tra trước khi cất tấm

- ☐ 4 khối ưu tiên 1 (L1, L7, L8, L9) đã có số.
- ☐ Lượt nào cũng có mã lượt, giờ, nhiệt độ mặt sau đầu và cuối, và đủ các hàng không ghi "nếu kịp".
- ☐ Lượt nào cũng có điểm V dưới 4 V và điểm V trên 7 V (lệch 65°: trên 6,5 V).
- ☐ Lượt mát: mặt sau lúc đầu dưới 40 °C.
- ☐ Lượt vuông góc: Isc điểm đầu và điểm cuối lệch không quá 3 %.
- ☐ Lượt nóng, nắng mạnh: P = V × I lớn nhất rơi vào T4–T6; V/I lớn hơn R khoảng 0,05–0,2 Ω; đã có V tại tải.
- ☐ Lượt lệch 45°, 65°: Isc khoảng 70 % và 40 % Isc lúc vuông góc cùng nhiệt độ. Lệch nhiều cũng không sao, chỉ cần ghi đúng số.
- ☐ Chụp ảnh phiếu, gửi nhóm.

Thiếu khối ưu tiên 1 thì đo bù ngay khi tấm còn đúng điều kiện. Lỡ khối mát thì để buổi sau, đo trước 8:30.

---

## 4. Mẫu tin nhắn gửi số

Phần đầu gửi một lần; mỗi lượt chép lại khối "Khối". Mỗi tải một dòng, theo thứ tự đã đo: mã tải, rồi **Voc, Isc, V, I**; có Isc sau hoặc nhiệt độ tại điểm thì ghi thêm ở cuối dòng.

```
Tấm:      Ngày:      Người đo:      Số cell:      Diode:
Kẹp V ở cực tấm: có / không      Dây: ... m

Khối (vd L7):      Mã lượt:      Giờ:   -
Trời:      Không khí:      Mặt sau: đầu      cuối
Hướng: vuông góc / lệch 45 / lệch 65      Góc nghiêng:      Bóng râm / phơi từ:
V tại tải (chỉ L7 hoặc L10):
T1:
T5:
T9:
(các tải tiếp theo, mỗi tải một dòng)
```
