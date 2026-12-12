# Hướng dẫn đo tấm PV TEKI 6 V / 15 W

Soạn 01/12/2026, viết lại 07/12/2026 theo [kế hoạch đo](ke-hoach-do.md). Những điểm đổi so với bản cũ: mỗi điểm đo kèm Voc, Isc riêng; đồng hồ V kẹp tại cực tấm; thang tải ghép từ bộ điện trở đang có; số tham khảo lấy từ số đo thật. Phiếu ghi: [`bieu-mau/phieu-tam.md`](bieu-mau/phieu-tam.md) (từng tấm), [`bieu-mau/phieu-chung.md`](bieu-mau/phieu-chung.md) (mục C–F).

| Mục | Việc | Cần nắng | Thời gian |
|---|---|---|---|
| [A](#a-kiểm-tra-không-cần-nắng) | Đếm cell, kiểm tra diode bypass, ngoại quan | Không | 15 phút |
| [B](#b-đường-iv) | Đường I–V (quan trọng nhất) | Có | 3–7 phút mỗi lượt |
| [C](#c-voc-isc-của-cả-9-tấm) | Voc, Isc của cả 9 tấm | Có | 10 phút |
| [D](#d-tỉ-lệ-che) | Tỉ lệ che của vật che | Có | 10 phút |
| [E](#e-sụt-áp-trên-dây-nối) | Sụt áp trên dây nối từ dàn tới bộ sạc | Có | 5 phút |
| [F](#f-áp-pin-khi-sạc-thật) | Áp pin khi sạc thật | Có | rải rác cả buổi |

## 1. Dụng cụ

- **2 đồng hồ vạn năng:** một cái đo V, một cái đo A ở thang 10 A. Chỉ có 1 cái thì xem mục B6.
- **Bộ điện trở công suất.** Suy ra từ các lượt trước, hiện có 4,7; 5; 6,8; 10; 15 Ω (cần kiểm lại). Ghép thành thang tải ở mục B2. Có thêm điện trở 1–2,2 Ω thì đo đoạn gần Isc tốt hơn.
- **Dây nối tắt:** một đoạn dây ngắn (≥ 1 mm²) có kẹp cá sấu ở hai đầu, dùng để đo Isc.
- Dây kẹp cá sấu ngắn, tiết diện ≥ 1 mm². Dây từ cực tấm tới tải càng ngắn càng tốt.
- **Nhiệt kế:** súng hồng ngoại (đặt hệ số phát xạ 0,95), hoặc đầu dò K của đồng hồ dán vào mặt sau tấm bằng băng keo nhôm. Thêm một nhiệt kế để đo không khí trong bóng râm.
- Điện thoại: chụp màn hình đồng hồ ở mỗi lần đọc (ảnh có sẵn giờ chụp), đo góc nghiêng tấm.
- Một cây bút hoặc que thẳng, để canh hướng tấm (mục 3).
- Máy đo bức xạ mặt trời, nếu có.
- Gạch hoặc tấm kim loại để kê điện trở; khăn ướt và khăn khô để lau kính; băng dính giấy để ghi số tấm; phiếu ghi in sẵn.

## 2. An toàn

- Một tấm chỉ khoảng 8 V, 2,5 A nên không nguy hiểm về điện. **Khi đo các mục A–E không nối nhiều tấm nối tiếp.**
- **Điện trở rất nóng** (tới khoảng 8 W): đặt trên gạch hoặc tấm kim loại, không đặt trên giấy hay cỏ khô. Mỗi điểm giữ tải không quá 10 s rồi ngắt. Không cầm vào điện trở vừa dùng.
- Khi đo dòng, que đỏ cắm ở **lỗ 10 A, không dùng lỗ mA** (sẽ đứt cầu chì). Đo xong thì trả que về lỗ V trước khi đo áp chỗ khác.
- **Tuyệt đối không chạm đồng hồ đang ở chế độ đo dòng vào hai cực bình ắc quy.** Làm vậy là ngắn mạch bình: dòng hàng trăm ampe, nổ cầu chì hoặc cháy đồng hồ. Chạm thẳng hai cực tấm PV thì được, vì dòng của tấm không vượt quá Isc.
- Mặt sau tấm phơi nắng có thể tới 65 °C: cầm vào khung nhôm, đeo găng nếu cần.

## 3. Thao tác cơ bản

### Dùng đồng hồ vạn năng

- **Đo áp (V):** que đen ở lỗ COM, que đỏ ở lỗ VΩ. Vặn sang V DC (ký hiệu V có gạch thẳng ⎓), thang 20 V nếu đồng hồ không tự chọn thang. Đồng hồ **mắc song song**: que đỏ vào cực (+), que đen vào cực (−).
- **Đo dòng (A):** que đen ở COM, que đỏ ở lỗ **10 A**. Vặn sang A DC thang 10 A. Đồng hồ **mắc nối tiếp**: dòng phải chạy qua đồng hồ.
- Màn hình hiện số âm nghĩa là que đang bị đảo: đổi que lại, không ghi số âm.
- Thang 10 A của nhiều đồng hồ chỉ cho đo liên tục 10–15 s, nên mỗi lần đo dòng giữ không quá 10 s.

### Xác định cực của tấm

Dây đỏ thường là (+), dây đen là (−). Kiểm tra bằng cách đo Voc: que đỏ vào dây đỏ, que đen vào dây đen, ra số dương là đúng.

### Đo nhiệt độ mặt sau tấm

- **Súng hồng ngoại:** chĩa vuông góc vào lớp nền mặt sau (thường màu trắng), cách 10–20 cm. Đo 3 điểm ở vùng giữa tấm, tránh mép, lấy trung bình.
- Không chĩa vào khung nhôm, nhãn kim loại hay hộp nối: các bề mặt này có hệ số phát xạ thấp nên súng đọc thấp hơn thật nhiều.
- **Đầu dò K:** dán vào giữa mặt sau bằng băng keo nhôm, đợi 2–3 phút cho số ổn định rồi mới đọc lần đầu.
- **Không khí:** đo trong bóng râm, cách mặt đất khoảng 1 m.

### Quay tấm vuông góc với mặt trời

- Dựng cây bút vuông góc với mặt kính. Xoay và nghiêng tấm tới khi bóng cây bút ngắn nhất, gần như chỉ còn một chấm ở chân bút.
- Đo góc nghiêng bằng điện thoại đặt trên khung tấm, ghi vào phiếu.
- Kê tấm cho chắc để khi cắm dây tấm không bị xê dịch.

### Lệch góc để giảm nắng

**Quy ước góc (09/12/2026):** "lệch" là góc giữa tia nắng và pháp tuyến mặt tấm; tư thế vuông góc mặt trời là **lệch 0°** (trên phiếu ghi "lệch 0°", không ghi "90°"). Ô "Góc nghiêng" trên phiếu là chuyện khác: góc tấm so với mặt đất (nằm phẳng 0°, dựng đứng 90°), đo bằng điện thoại. Giữa trưa tháng 12 ở TP.HCM, tấm vuông góc nắng nghiêng khoảng 34° so với mặt đất.

Dùng để đo nắng vừa và nắng yếu ngay giữa trưa ([kế hoạch, mục 4](ke-hoach-do.md#4-ô-điều-kiện)). Từ tư thế vuông góc, nghiêng tấm đi tới khi bóng cây bút (dựng vuông góc với kính) dài bằng:

| Lệch | Bóng bút so với chiều dài bút | Nắng còn lại |
|---|---|---|
| 45° | bằng chiều dài bút | khoảng 70 % |
| 65° | khoảng 2 lần | khoảng 40 % |

Không cần chính xác. Isc đo ở mỗi điểm mới là số dùng để tính.

### Chụp ảnh

- Mỗi lần đọc thì chụp một ảnh thấy rõ màn hình đồng hồ; ở mục B chụp chung cả 2 đồng hồ trong một ảnh.
- Đặt mảnh giấy ghi mã lượt và mã tải trong khung ảnh để sau này không lẫn.
- Đặt tên ảnh theo dạng `<mã lượt>_<stt>.jpg`, ví dụ `20261210-1_03.jpg`.

### Quy tắc chung khi đo ngoài nắng

- Trời nào cũng đo được. Ghi trời vào phiếu; có mây trôi qua thì đo thêm Isc sau mỗi điểm (mục B4).
- Lau sạch mặt kính trước buổi đo: bụi hoặc vết chim làm giảm dòng.
- Không để người, dây đo hay vật gì đổ bóng lên tấm, kể cả một góc nhỏ. Bóng che một cell là sai cả đường I–V.
- Đánh số tấm 1–9 bằng băng dính ở mặt sau, và ghi số tấm ở mọi lượt.

## A. Kiểm tra không cần nắng

Làm trong nhà, chỗ tối hoặc úp tấm xuống. Cần 1 đồng hồ.

### A1. Chụp nhãn

Đã có: [`anh/pv-nhan.jpg`](anh/pv-nhan.jpg) (Pmax 15 W, Voc 7,20 V, Isc 2,70 A, Vmp 6 V, Imp 2,50 A). Chụp thêm nhãn bình ắc quy (dòng sạc tối đa) và nhãn mặt sau ST-S1230 nếu chưa có.

### A2. Đếm số cell nối tiếp

- Mô hình đang giả định 12 cell. Số cell quyết định Voc giảm bao nhiêu khi tấm nóng.
- Mỗi cell là một ô xanh đậm hoặc đen, nối với nhau bằng dải kim loại dẹt màu bạc. Tấm nhỏ thường dùng cell cắt thành dải: **mỗi mảnh tách rời tính là 1 cell.**
- **Đã xác định từ ảnh mặt trước** [`anh/pv-mat-truoc.jpg`](anh/pv-mat-truoc.jpg) (08/12/2026): **12 cell nối tiếp**, 6 hàng × 2 nửa; 9 tấm cùng loại.
  - Dòng đi xuống cột trái, qua thanh nối ở đáy rồi lên cột phải. Hai thanh ở đỉnh là hai cực.
  - Hai cột đặt ngược chiều nhau (vạch chữ Y ở mép trên mỗi dải cột trái, ở mép dưới mỗi dải cột phải), khớp với cách nối này.
  - Trên tấm thật chỉ cần nhìn lại cho chắc.
- Với 12 cell, Voc lúc mát 8,55 V ứng với khoảng 0,71 V mỗi cell: cao so với cell thường (khoảng 0,6–0,68 V) nhưng khớp với cell hiệu suất cao (TOPCon, khoảng 0,72 V). Vậy Voc cao hơn nhãn nhiều khả năng do loại cell, không phải do tấm có thêm cell.
- Ảnh có một vệt nghi nứt ở đầu phải hàng trên cùng (cột phải), cắt ngang dải theo chiều dài. Soi kỹ chỗ này khi kiểm tra ngoại quan (A5) và ghi tấm nào có vệt đó.

### A3. Mở hộp nối

- Hộp nối ở mặt sau tấm, nắp thường cài bằng lẫy nhựa hoặc vít nhỏ. Bị đổ keo kín hoặc phải cạy mạnh thì **bỏ qua**, không làm hỏng tấm.
- Mở được thì chụp bên trong: có mấy diode, nối vào đâu, mã in trên thân diode.

### A4. Kiểm tra diode bypass

04/12/2026 nhóm đã báo tấm **không có diode bypass**, và đã chốt tự lắp 9 diode Schottky. Sau khi lắp, kiểm tra lại từng tấm:

1. Úp tấm xuống hoặc che kín cho tối hẳn (còn sáng thì tấm phát điện, số đọc sai).
2. Đồng hồ ở chế độ đo diode. Que **đỏ chạm cực −**, que **đen chạm cực +**: Schottky khoảng 0,15–0,35 V. Hiện OL nghĩa là diode chưa nối đúng.
3. Đổi chiều que: phải hiện OL.

### A5. Kiểm tra ngoại quan 9 tấm

Xem từng tấm: kính nứt, cell vỡ hoặc có vết nứt hình mạng nhện, vết cháy nâu, hộp nối lỏng, dây bị dập. Có thì chụp lại và ghi số tấm.

### A6. (Tuỳ chọn) Cực âm chung của ST-S1230

Bộ sạc chưa nối pin và tấm. Đo thông mạch giữa PV− và BAT−: có tiếng bíp (hoặc dưới khoảng 1 Ω) nghĩa là bộ sạc nối chung cực âm. Không bíp thì đo thêm PV+ với BAT+. Thông tin này cần khi thiết kế PCB.

## B. Đường I–V

### B1. Nguyên lý

- Mỗi tải R cho tấm làm việc tại đúng một điểm (V, I) trên đường I–V của nó. Đo nhiều tải từ ngắn mạch tới hở mạch là dựng lại được đường cong.
- Số đo 04/12 và 07/12 cho thấy, lúc nắng mạnh và tấm nóng, MPP nằm ở khoảng 3–4 Ω (5,0–5,5 V). Nhưng sim cần cả đoạn từ 3 V tới gần Voc: trong 4x4 không che mỗi tấm làm việc ở khoảng 3,25 V, trong 3x3 không che ở khoảng 4,3 V, còn khi có tấm bị che thì các tấm còn lại phải lên 6,8–7 V. Vì vậy **lượt nào cũng phải có điểm V dưới 4 V và điểm V trên 7 V** (lệch 65°: trên 6,5 V), không chỉ đo dày quanh MPP.
- Nắng yếu thì dòng nhỏ, mà V không vượt quá R × Isc, nên cùng một tải cho áp thấp hơn hẳn. Ví dụ lệch 65° (Isc khoảng 0,9 A) thì T3–T7 đều cho dưới 4,2 V. Do đó khối lệch góc dùng bộ tải dịch về phía điện trở lớn (mục B2).
- **Mỗi điểm đo bộ 4 số:** Voc, Isc, rồi V và I khi có tải, liên tiếp trong khoảng 30 s. Voc và Isc là thước đo nhiệt độ và nắng ngay tại điểm đó, nên nắng có đổi giữa các điểm cũng không làm hỏng số.

### B2. Thang tải

Ghép từ bộ điện trở 4,7; 5; 6,8; 10; 15 Ω (mỗi giá trị một cái là đủ). `//` là song song, `+` là nối tiếp.

| Mã | R (Ω) | Cách ghép | Vùng trên đường I–V (nắng mạnh, tấm nóng) |
|---|---|---|---|
| T1 | 1,79 | 6,8 // 5 // 4,7 | khoảng 3 V, chỗ làm việc của 4x4 |
| T2 | 2,42 | 5 // 4,7 | gần Isc |
| T3 | 2,78 | 6,8 // 4,7 | đầu gối |
| T4 | 3,20 | 10 // 4,7 | quanh MPP |
| T5 | 3,75 | 15 // 5 | quanh MPP |
| T6 | 4,05 | 10 // 6,8 | quanh MPP |
| T7 | 4,7 | 4,7 | sau MPP |
| T8 | 6,8 | 6,8 | khoảng 6,7 V, chỗ làm việc khi 3x3 có tấm bị che |
| T9 | 10 | 10 | đoạn áp |
| T10 | 15 | 15 | gần Voc |
| T11 | 25 | 15 + 10 | gần Voc |

- **Mỗi giá trị chỉ có một cục, nên không ghép sẵn được 11 bộ:** mỗi điểm đo phải kẹp lại tải. Gắn sẵn kẹp cá sấu vào hai đầu từng cục cho nhanh. Song song (`//`) là kẹp cả mấy cục vào cùng hai điểm; nối tiếp (`+`) là nối một đầu cục này với một đầu cục kia, rồi kẹp hai đầu còn lại vào mạch.
- Các số lẻ (1,79; 2,42; 4,05 Ω…) chỉ là điện trở tương đương của các cách ghép trên, không phải điện trở mới. T3, T4, T5 đã dùng ở lượt 04/12 và 07/12; T1 (3 cục song song) và T11 (nối tiếp) chưa ghép lần nào.
- Công suất không đáng ngại: ở T1 mỗi cục chịu khoảng 1,4–2 W, ít hơn lần 04/12 (cục 4,7 Ω chịu khoảng 4,7 W ở 3,2 Ω).
- **Ghi chú để hỏi sau (09/12/2026):** có nên in bảng cách ghép này lên phiếu tấm (trang 2) để khỏi phải mở hướng dẫn lúc đo không.
- **Tải theo từng loại khối, đo theo thứ tự từ trái sang phải:**

  | Khối | Bắt buộc | Nếu kịp |
  |---|---|---|
  | Vuông góc, mát hoặc ấm (rút gọn) | T1, T5, T9, T8, T3, T7 | T4, T2, T10 |
  | Vuông góc, nóng hoặc rất nóng (đầy đủ) | T1, T5, T9, T8, T3, T10, T2, T7, T4 | T6, T11 |
  | Lệch 45° (rút gọn) | T2, T7, T11, T9, T5, T8 | T10, T3 |
  | Lệch 65° (rút gọn) | T4, T8, T11, T10, T9, T7 | |

- **Ba tải đầu mỗi dòng trải đều đường cong:** một điểm áp thấp, một điểm quanh MPP, một điểm áp cao. Nhờ vậy lượt bị ngắt giữa chừng (mây, hết giờ) vẫn dùng được; các tải sau lấp vào giữa.
- **Kiểm tra ngay khi đo:** tải thứ nhất phải cho V dưới 4 V, tải thứ ba phải cho V trên 7 V (lệch 65°: trên 6,5 V). Không đạt thì thêm tải nhỏ hơn hoặc lớn hơn, ghi vào dòng trống cuối bảng.
- Có bộ điện trở khác thì vẫn dùng được: ghi đúng R và cách ghép vào phiếu, giữ quy tắc có điểm dưới 4 V và trên 7 V.

### B3. Cách nối

```
 Tấm (+) ──► [Đồng hồ A: lỗ 10 A → COM] ──► kẹp K ──┬──► Tải R ──────► Tấm (−)
                                                      └──► Dây nối tắt ──► Tấm (−)
 (K chỉ kẹp vào một nhánh mỗi lúc)

 Đồng hồ V: que đỏ ở cực (+), que đen ở cực (−), kẹp NGAY TẠI CỰC TẤM, để nguyên cả lượt
```

- Đồng hồ A luôn nằm trong mạch. Kẹp K (kẹp cá sấu ở đầu que COM) quyết định trạng thái:

  | K | Trạng thái | Đọc |
  |---|---|---|
  | Để hở | Hở mạch | Voc trên đồng hồ V |
  | Kẹp vào dây nối tắt | Ngắn mạch | Isc trên đồng hồ A (đồng hồ V hiện khoảng 0,1–0,3 V, vẫn coi là ngắn mạch) |
  | Kẹp vào tải | Có tải | V và I cùng lúc |

- Đầu còn lại của tải và của dây nối tắt nối cố định vào cực (−) của tấm.
- **Đồng hồ V kẹp tại cực tấm, không kẹp ở hai đầu tải.** Dây và đồng hồ A gây sụt áp khoảng 0,1–0,3 V; kẹp ở cực tấm thì số đọc đúng là áp của tấm.

### B4. Thứ tự một lượt

1. **Đầu lượt:** điền đầu phiếu (mã lượt, số tấm, giờ, hướng, góc nghiêng, trời, nhiệt độ không khí). Đo nhiệt độ mặt sau (3 điểm, lấy trung bình): **T đầu**.
2. **Với mỗi tải** theo thứ tự ở mục B2:
   1. K để hở: đọc **Voc**.
   2. K kẹp vào dây nối tắt: đọc **Isc** trong vòng 10 s.
   3. K kẹp vào tải: đợi 1–2 s, đọc **V và I cùng lúc** (chụp chung 2 đồng hồ), rồi mở K ngay.
   4. Ghi giờ (đến phút). Có người thứ hai thì đo luôn nhiệt độ mặt sau tại điểm này.
   5. Có mây trôi qua: kẹp K vào dây nối tắt lần nữa, đọc **Isc sau**.
3. **Điểm kiểm tra dây** (mỗi tấm một lần, ở tải T1 của lượt nóng vuông góc vì dòng lớn nhất, sụt áp dễ đọc): trong lúc có tải, chuyển que đồng hồ V sang hai đầu tải, đọc **V tại tải**, rồi trả que về cực tấm. Dây không đổi giữa các lượt nên không cần đo lại.
4. **Cuối lượt:** đo nhiệt độ mặt sau: **T cuối**. Ghi giờ kết thúc.

**Lượt mát** phải nhanh vì tấm nóng lên rất nhanh ngoài nắng: chuẩn bị sẵn dây và tải, đưa tấm ra nắng là đo ngay lượt rút gọn, bỏ qua điểm kiểm tra dây.

### B5. Số tham khảo và kiểm tra nhanh

Số đo khi tấm nóng (mặt sau khoảng 55–60 °C), Isc khoảng 2 A, V kẹp ở đầu tải (lượt 04/12 và 07/12):

| Mã | R (Ω) | V (V) | I (A) | P (W) |
|---|---|---|---|---|
| T3 | 2,78 | 4,4 | 1,55 | 6,9 |
| T4 | 3,20 | 4,7–4,9 | 1,47–1,52 | 6,9–7,4 |
| T5 | 3,75 | 5,2–5,5 | 1,36–1,42 | 7,1–7,7 |
| T7 | 4,7 | 5,8 | 1,22 | 7,1 |
| T8 | 6,8 | 6,7 | 0,96 | 6,4 |
| T9 | 10 | 7,1 | 0,69 | 4,9 |
| T10 | 15 | 7,4 | 0,47 | 3,5 |

Voc khoảng 8,0–8,1 V lúc nóng, khoảng 8,5 V lúc mát. Kẹp V ở cực tấm thì V cao hơn bảng một chút (khoảng I × 0,1 Ω).

Chưa có số đo ở T1, T2, T11. Ước tính lúc nóng, nắng mạnh: T1 khoảng 3,1 V, T2 khoảng 3,9 V, T11 khoảng 7,7 V. Lệch góc thì dòng giảm theo Isc nên V ở cùng tải thấp hơn bảng: V không vượt quá R × Isc.

Kiểm tra tại chỗ:

- **Voc trong một lượt** lệch nhau không quá khoảng 0,05 V khi tấm đã nóng ổn định. Ở lượt mát Voc giảm dần là bình thường (tấm đang nóng lên).
- **Isc trong một lượt** lệch nhau quá 5 % là nắng đã đổi: vẫn ghi số, ghi chú trời.
- **V/I ≈ R + 0,05–0,2 Ω** khi V kẹp ở cực tấm. V/I nhỏ hơn R nhiều thì ghép tải sai, thường là còn sót điện trở song song từ điểm trước.
- **P lớn nhất rơi vào T4–T6.** Tấm nóng mà P lớn nhất rơi ở T3 trở xuống hoặc T7 trở lên thì xem lại.

### B6. Chỉ có 1 đồng hồ

- Với mỗi tải: đo Voc, rồi đo V khi có tải. Ngắt tải, chuyển đồng hồ sang đo dòng (đổi que sang lỗ 10 A, vặn sang A), đo Isc, rồi mắc nối tiếp đo I khi có tải. Trả que về lỗ V.
- Không tính I = V/R: điện trở nhỏ đo bằng đồng hồ sai nhiều (riêng que đo đã khoảng 0,1–0,2 Ω), và R còn đổi khi nóng lên.
- Cách này chậm và dễ cắm nhầm lỗ. Ghi chú `1 đồng hồ` vào phiếu; mượn thêm đồng hồ nếu được.

### B7. Lỗi hay gặp

| Hiện tượng | Nguyên nhân thường gặp |
|---|---|
| Đồng hồ A hiện 0 | Que đỏ đang ở lỗ mA (cầu chì đứt), hoặc vặn nhầm sang AC |
| Số âm | Đảo que |
| Isc trong lượt lệch quá 5 % | Mây, hoặc tấm bị xê dịch khỏi hướng |
| V/I nhỏ hơn R nhiều | Còn sót điện trở song song từ điểm trước |
| Điểm có tải đọc ra I gần bằng Isc | K kẹp nhầm vào dây nối tắt (như điểm 4 lượt 04/12) |
| Số nhảy liên tục | Kẹp cá sấu lỏng, tiếp xúc kém |

## C. Voc, Isc của cả 9 tấm

Mục đích: biết các tấm lệch nhau bao nhiêu. Mô phỏng đang coi 9 tấm giống hệt nhau. Isc lệch thì các tấm nối tiếp bị kéo dòng theo tấm yếu nhất; Voc lệch thì các nhánh song song lệch áp.

1. Xếp 9 tấm cạnh nhau, cùng góc nghiêng, cùng hướng, không tấm nào đổ bóng lên tấm khác. Phơi nắng ít nhất 15 phút để nhiệt độ các tấm như nhau.
2. Đo theo thứ tự **1, 2, 3, 4, 5, 1, 6, 7, 8, 9, 1**: tấm 1 là tấm chuẩn, đo ở đầu, giữa và cuối để biết nắng có đổi không.
3. Với mỗi tấm: đo nhiệt độ mặt sau (1 điểm ở giữa), đọc Voc, rồi Isc trong vòng 10 s.
4. Chỉ có 1 đồng hồ: đo cả lượt Voc trước, đổi que, rồi đo cả lượt Isc, theo cùng thứ tự.
5. Cả lượt xong trong khoảng 10 phút. Isc của tấm 1 ba lần lệch nhau quá 3 % thì nắng đã đổi; vẫn giữ số, khi xử lý sẽ chia theo tấm 1.

## D. Tỉ lệ che

Mô hình giả định tấm bị che chỉ nhận 30 % nắng. Thí nghiệm dùng vật che gì (lưới che nắng, mica mờ, bìa…) thì đo bằng chính vật đó. 04/12 đã có Isc trong bóng râm 0,81 A, khoảng 37 % so với Isc ngoài nắng lúc đó.

Isc tỉ lệ thuận với lượng nắng tới tấm, nên tỉ lệ Isc khi che chia cho Isc khi nắng chính là phần nắng lọt qua vật che. Dùng một tấm đã phơi nắng, quay vuông góc, đồng hồ ở chế độ A thang 10 A:

1. Đo **Isc khi nắng** lần 1.
2. Che **kín cả tấm**: giữ vật che cách mặt kính vài cm, rộng hơn tấm ít nhất 10 cm mỗi phía. Che thiếu một góc là sai kết quả.
3. Đợi 2–3 s rồi đo **Isc khi che**.
4. Bỏ vật che, đo **Isc khi nắng** lần 2.
5. Tỉ lệ = Isc khi che / trung bình hai lần Isc khi nắng.

### Bóng thật: Isc, Voc và I–V (bóng tường, bóng nhà)

Làm ngay sau lượt nóng để tấm còn nóng. Phần bắt buộc chỉ là Isc và Voc (bước 1, 2, 5); I–V (bước 3, 4) là phần thêm, nhưng là đường cong của tấm bị che thật mà sim cần nhất.

1. Ngoài nắng, tấm chính diện: đo Isc, Voc; ghi giờ và nhiệt độ mặt sau (đầu).
2. Đưa trọn tấm vào bóng, cách mép bóng ít nhất 0,5 m, giữ tư thế chính diện. Đo Isc, Voc ngay.
3. Chọn bộ tải theo Isc trong bóng ([B2](#b2-thang-tải)): Isc 0,3–0,7 A thì đo 41,5 Ω, T7, T10, T11, T9, T8; Isc 0,7–1,2 A thì đo T4, T8, T11, T10, T9, T7. Mỗi điểm đo bộ 4 số như [B4](#b4-thứ-tự-một-lượt), V kẹp ở cực tấm.
4. Cả phần I–V xong trong 4 phút vì tấm nguội dần trong bóng. Ghi nhiệt độ mặt sau lúc đầu và lúc cuối (khối D2 của phiếu tấm).
5. Ra chỗ nắng ngay cạnh, đo Isc, Voc lần cuối. Tỉ lệ nắng = Isc trong bóng / trung bình hai lần Isc ngoài nắng.
6. Chụp một ảnh cho thấy bóng phủ lên tấm. Ghi loại bóng (tường hay nhà) vào phiếu chung mục D.

Bóng cây không đo I–V: bóng lốm đốm nên là che một phần, Isc bị cell tối nhất kéo xuống và nhảy theo gió. Nếu đo, đọc Isc 5 lần cách nhau khoảng 5 s và ghi cây thưa hay rậm.

### Che từng cell bằng bìa đục

Tấm có 12 cell nối tiếp và chưa có diode bypass, nên một cell bị che kéo dòng cả tấm xuống. Sim đang quy che một phần về nắng tương đương theo tỉ lệ diện tích, lạc quan hơn thực tế; phép đo này kiểm chỗ đó. Tấm đã phơi nóng, vuông góc.

1. Không che: đo Isc, Voc (nắng lần 1).
2. **Che kín 1 cell** bằng bìa đục: mép bìa trùng mép cell, không để ánh sáng lọt vào cell bị che, không che cell bên cạnh. Chụp ảnh. Đo Isc, Voc, rồi hai điểm tải sao cho V ở khoảng 4 V và 5 V (chọn tải theo Isc đo được, như bước 3 của phần bóng thật).
3. **Che một nửa diện tích của cùng cell đó** (mép bìa cắt thẳng, ghi bìa che nửa theo chiều nào). Đo như bước 2.
4. Bỏ bìa, đo Isc, Voc (nắng lần 2).
5. Ghi vào phiếu chung mục D: vật che ghi "bìa che 1 cell" hoặc "bìa che nửa cell"; các điểm tải ghi ở khối D2 của phiếu tấm, ô ghi chú nêu kiểu che.

Isc khi che 1 cell kín rất thấp là kết quả đúng, không phải đo sai. Tỉ lệ Isc che / Isc nắng so với phần diện tích bị che cho biết dòng của tấm có bị cell yếu nhất giới hạn hay không.

Chưa che "1 hàng" hay "nửa tấm" bằng vật đục: số che một phần ngày 10/12 (Isc 0,08 A, diện tích che lúc đó không ghi) gợi ý che đục một phần đã làm dòng gần bằng 0, nên các kiểu che lớn hơn nhiều khả năng không cho thêm thông tin.

## E. Sụt áp trên dây nối

Đường dây từ dàn tới PCB và bộ sạc làm giảm áp; kết luận mô phỏng nhạy với áp ở mức 0,3–0,5 V. Dùng **đúng loại dây, đầu nối và cầu đấu sẽ dùng trong thí nghiệm**. Ghi loại dây, tiết diện (chữ in trên vỏ) và chiều dài một chiều.

```
 Tấm (+) ── dây (đi) ──► [Đồng hồ A] ──► tải T1 hoặc T2 ──┐
                                                          │
 Tấm (−) ◄─ dây (về) ─────────────────────────────────────┘

 V1: đo tại 2 cực tấm          V2: đo tại 2 đầu dây ở phía xa (chỗ nối đồng hồ A và tải)
```

1. Đo V1, ngay sau đó đo V2, ghi I.
2. Đo lại V1. Hai lần V1 lệch nhiều thì nắng đã đổi: đo lại.
3. Điện trở dây cả đi lẫn về: R_dây = (V1 trung bình − V2) / I.

Số tham khảo: dây đồng 1 mm² khoảng 0,018 Ω/m, tức 10 m (đi và về) khoảng 0,18 Ω; dây 0,5 mm² gấp đôi.

## F. Áp pin khi sạc thật

Mô phỏng giả định áp pin trong lúc sạc đi từ 12,5 V lên 14,3 V. Cần số thật.

- Nối một cột 3 tấm nối tiếp (Voc khoảng 24–26 V) hoặc cả dàn.
- **Thứ tự nối bộ sạc PWM: nối pin vào bộ sạc trước, rồi mới nối tấm. Khi tháo thì tháo tấm trước, rồi mới tháo pin.** Kiểm tra lại trong hướng dẫn của ST-S1230.
- Ghi chế độ pin đang đặt (ví dụ B01) và pin có đang nối tải không.

Các bước:

1. Trước khi nối: đo áp pin khi nghỉ (không sạc, không tải ít nhất 1 giờ).
2. Nối theo thứ tự ở trên, ghi giờ bắt đầu sạc.
3. Cứ 30 phút ghi một lần: áp tại **cọc bình**, áp PV tại cực bộ sạc, nhiệt độ mặt sau một tấm, đèn hoặc màn hình bộ sạc, trời.
4. Ghi giờ bộ sạc chuyển sang giữ áp (float).
5. Xong thì tháo tấm trước, đợi vài phút, đo áp pin lần cuối, rồi mới tháo pin.

Lưu ý:

- Bộ sạc PWM đóng ngắt liên tục, đồng hồ chỉ hiện giá trị trung bình. Cứ ghi số đồng hồ hiện.
- Dòng sạc: chỉ đo khi dưới khoảng 3 A (một cột 3 tấm), mắc đồng hồ A nối tiếp trên dây PV, đọc nhanh rồi tháo. Cả dàn có thể tới 5–6 A, **không đo bằng đồng hồ vạn năng**.
- Nhắc lại: không chạm đồng hồ đang ở chế độ A vào hai cực pin.

## Gửi số liệu

- Ghi vào [phiếu tấm](bieu-mau/phieu-tam.md) và [phiếu chung](bieu-mau/phieu-chung.md), hoặc gửi qua chat theo mẫu tin nhắn ở mục 4 của phiếu tấm. Gửi kèm ảnh.
- Số được nhập vào `tam-<k>/<ngày>/` (mục C–F: `chung/<ngày>/`) theo quy ước ở [README](README.md).
