# Hướng dẫn đo tấm PV TEKI 6 V / 15 W

Soạn 01/12/2026, bổ sung chi tiết từng mục 02/12. Liên quan: [`progress/undone/03`](../progress/undone/03-xac-nhan-thong-so.md), [`qa3.md`](qa3.md).

## Vì sao cần đo

- Tấm mua về đo được **Voc 8,1–8,3 V kể cả lúc nóng**. Người bán ghi 7,2 V, và mọi mô phỏng trước 01/12 đều dùng 7,2 V.
- Sim lại 01/12 với Voc đo được: dàn 3 × 3 **có phân hoá cả lúc tấm nóng**. Ở pin 13 V, đổi cấu hình hơn giữ TCT cố định khoảng +7 %, trong khi bản cũ là 0 %.
- Kết quả này dựa trên **Vmp giả định**, chưa đo. Phân hoá chỉ có khi Vmp lúc nóng đạt khoảng 6,3 V trở lên, nên cần đo đường I–V để chốt.
- Số đo dùng để sửa thông số tấm trong mô phỏng (`pvreconfig-sim/pv_module_params.m`), rồi chạy lại toàn bộ.

## Cần đo gì

| Mục | Việc | Cần nắng | Thời gian | Mức |
|---|---|---|---|---|
| A | Chụp nhãn, đếm cell, kiểm tra diode bypass | Không | 15 phút | Bắt buộc |
| B | Đường I–V của 2 tấm, lúc nóng và lúc mát | Có | khoảng 20 phút mỗi lần | **Bắt buộc, quan trọng nhất** |
| C | Voc, Isc của cả 9 tấm | Có | 15 phút | Bắt buộc |
| D | Tỉ lệ che của vật che dùng khi thí nghiệm | Có | 10 phút | Nên có |
| E | Sụt áp trên dây nối 5 m | Có | 5 phút | Nên có |
| F | Áp pin khi sạc thật bằng ST-S1230 | Có | rải rác trong buổi | Nên có |

## Lịch gợi ý cho một buổi đo

| Giờ | Việc |
|---|---|
| Trước 10:30 | Mục A (trong nhà). Lau sạch mặt kính 9 tấm, dán số tấm, chuẩn bị điện trở và dây kẹp. |
| 10:30 | Đặt cả 9 tấm ra nắng, cùng góc nghiêng, quay vuông góc với mặt trời. |
| 11:00 | Mục C (9 tấm, xong trong 10 phút). |
| 11:15–11:55 | Mục B lần nóng: tấm 1 rồi tấm 2. |
| 11:55 | Đưa tấm 1 và 2 vào bóng râm cho nguội. |
| 12:00–12:25 | Mục D và E, dùng tấm 3. |
| 12:30–13:00 | Mục B lần mát: đưa tấm 1 ra đo, rồi mới đưa tấm 2 ra. Tấm chưa đo vẫn để trong râm. |
| Buổi khác | Mục F, kéo dài từ lúc bắt đầu sạc tới khi bộ sạc chuyển sang float. |

Trời có mây thì dời sang hôm khác, không cố đo.

## Dụng cụ

- **2 đồng hồ vạn năng:** một cái đo V, một cái đo A ở thang 10 A. Chỉ có 1 cái thì xem ghi chú ở mục B.
- **Tải**, chọn một trong ba:
  - Tải điện tử DC, nếu phòng lab có (tốt nhất).
  - Biến trở sứ khoảng 10 Ω, ≥ 100 W. Dòng định mức phải ≥ 3 A: biến trở 10 Ω 100 W chịu được √(100/10) ≈ 3,2 A.
  - Bộ điện trở công suất vỏ nhôm 25–50 W: 1; 1,5; 2,2; 2,7; 3,3; 4,7; 10 Ω. Có thêm 0,47 Ω và 1,2 Ω thì tốt, dùng để ghép ra các giá trị gần điểm công suất cực đại.
- **Nhiệt kế:** súng hồng ngoại (đặt hệ số phát xạ 0,95), hoặc đầu dò K của đồng hồ dán vào mặt sau tấm bằng băng keo nhôm.
- Nhiệt kế thứ hai (hoặc chính súng hồng ngoại) để đo nhiệt độ không khí trong bóng râm.
- Dây kẹp cá sấu ngắn, tiết diện ≥ 1 mm².
- Điện thoại để chụp màn hình đồng hồ ở mỗi lần đọc. Ảnh có sẵn giờ chụp, sau này dùng để kiểm tra lại số. Điện thoại cũng dùng làm thước đo góc nghiêng (app đo góc hoặc la bàn có thước thủy).
- Máy đo bức xạ mặt trời (solar power meter), nếu có.
- Tấm bìa hoặc vải tối để che kín tấm (dùng ở mục A).
- Gạch hoặc tấm kim loại để kê điện trở; khăn ướt và khăn khô để lau mặt kính.
- Giấy, bút, băng dính giấy để ghi số tấm.

## An toàn

- Một tấm chỉ khoảng 8 V, 2,7 A nên không nguy hiểm về điện. **Khi đo mục A–E không nối nối tiếp nhiều tấm.**
- **Điện trở rất nóng** (tới khoảng 16 W): đặt trên gạch hoặc tấm kim loại, không đặt trên giấy hay cỏ khô. Mỗi điểm đo giữ không quá 10 s rồi ngắt. Không cầm vào điện trở vừa dùng.
- Khi đo dòng, que đỏ cắm ở **lỗ 10 A, không dùng lỗ mA** (sẽ đứt cầu chì). Đo xong thì trả que về lỗ V trước khi đo áp chỗ khác.
- **Tuyệt đối không chạm đồng hồ đang ở chế độ đo dòng vào hai cực bình ắc quy.** Làm vậy là ngắn mạch bình: dòng hàng trăm ampe, nổ cầu chì hoặc cháy đồng hồ. Chạm thẳng hai cực tấm PV thì được, vì dòng của tấm không vượt quá Isc (khoảng 2,7 A).
- Mặt sau tấm phơi nắng có thể tới 65 °C: cầm vào khung nhôm, đeo găng nếu cần.

## Cách làm chung

### Dùng đồng hồ vạn năng

- **Đo áp (V):** que đen ở lỗ COM, que đỏ ở lỗ VΩ. Vặn sang V DC (ký hiệu V có gạch thẳng ⎓), thang 20 V nếu đồng hồ không tự chọn thang. Đồng hồ **mắc song song**: kẹp que đỏ vào cực (+), que đen vào cực (−).
- **Đo dòng (A):** que đen ở COM, que đỏ ở lỗ **10 A**. Vặn sang A DC thang 10 A. Đồng hồ **mắc nối tiếp**: dòng phải chạy qua đồng hồ, tức là phải tách mạch ra rồi đặt đồng hồ vào chỗ tách.
- Màn hình hiện số âm nghĩa là que đang bị đảo: đổi que lại, không ghi số âm.
- Thang 10 A của nhiều đồng hồ chỉ cho đo liên tục 10–15 s. Đó là lý do mỗi lần đo dòng giữ không quá 10 s.

### Xác định cực của tấm

Dây đỏ thường là (+), dây đen là (−). Kiểm tra lại bằng cách đo Voc: que đỏ vào dây đỏ, que đen vào dây đen, số dương thì đúng.

### Đo nhiệt độ mặt sau tấm

- **Súng hồng ngoại:** đặt hệ số phát xạ 0,95. Chĩa vuông góc vào lớp nền mặt sau (thường màu trắng), cách 10–20 cm. Đo 3 điểm ở vùng giữa tấm, tránh mép, rồi lấy trung bình.
- Không chĩa vào khung nhôm, nhãn kim loại hay hộp nối: các bề mặt này có hệ số phát xạ thấp, súng đọc ra thấp hơn thật nhiều.
- **Đầu dò K:** dán vào giữa mặt sau bằng băng keo nhôm. Đợi 2–3 phút cho số ổn định rồi mới đọc lần đầu.
- **Nhiệt độ không khí:** đo trong bóng râm, cách mặt đất khoảng 1 m. Không để nhiệt kế phơi nắng.

### Quay tấm vuông góc với mặt trời

- Dựng một cây bút vuông góc với mặt kính tấm. Xoay và nghiêng tấm tới khi bóng cây bút ngắn nhất (gần như chỉ còn một chấm ở chân bút).
- Lúc đó bóng khung nhôm cũng gần như biến mất trên mặt tấm.
- Đo góc nghiêng bằng điện thoại đặt trên khung tấm, ghi vào bảng.
- Kê tấm cho chắc để khi cắm dây đo tấm không bị xê dịch.

### Bức xạ

- Có máy đo bức xạ: đặt cảm biến **cùng mặt phẳng với tấm** (cùng góc nghiêng, sát cạnh tấm). Đọc ngay trước và ngay sau mỗi bộ số.
- Không có máy đo: dùng Isc làm thước đo nắng, vì Isc tỉ lệ thuận với bức xạ. Đó là lý do mỗi bộ số đều đo Isc ở đầu và ở cuối.

### Chụp ảnh

- Mỗi lần đọc thì chụp một ảnh thấy rõ màn hình đồng hồ. Ở mục B, chụp chung cả 2 đồng hồ trong một ảnh.
- Đặt mảnh giấy ghi số tấm và giá trị R trong khung ảnh, để sau này không lẫn.
- Đặt tên ảnh theo dạng `tam<số>_<yyyymmdd>_<hhmm>_<điểm>.jpg`, vd `tam1_20261203_1205_R2.7.jpg`.

## Quy tắc chung khi đo ngoài nắng

- Chỉ đo khi trời quang, không có mây trôi qua mặt trời. Đang đo mà nắng đổi thì bỏ cả bộ số đó và đo lại.
- Lau sạch mặt kính trước buổi đo (khăn ướt rồi khăn khô). Bụi hoặc vết chim làm giảm dòng.
- Quay tấm **vuông góc với mặt trời**. Ghi lại góc nghiêng.
- Không để người, dây đo hay vật gì đổ bóng lên tấm, kể cả một góc nhỏ. Bóng che một cell cũng làm sai cả đường I–V.
- **Đo ngay ở đầu dây ngắn đi ra từ tấm, không đo qua dây nối 5 m.** Dây 5 m có thể sụt gần 1 V ở 2,5 A.
- Mỗi bộ số làm xong trong 1–2 phút. Đo nhiệt độ mặt sau trước và sau mỗi bộ.
- Đánh số tấm 1–9 bằng băng dính ở mặt sau, và ghi số tấm trong mọi bảng.

**Số dự kiến để tự kiểm tra:** Voc 8,1–8,3 V lúc nóng. Isc khoảng 2,4–2,8 A khi nắng gắt buổi trưa. Nếu trưa nắng gắt mà Isc dưới 2 A thì kiểm tra lại cách nối và thang đo.

## A. Kiểm tra không cần nắng

Làm trong nhà, chỗ tối hoặc úp tấm xuống. Cần 1 đồng hồ.

### A1. Chụp nhãn

- Chụp thẳng, đủ sáng, đọc rõ chữ: nhãn mặt sau tấm (Pmax, Voc, Isc, Vmp, Imp nếu có).
- Chưa có ảnh thì chụp thêm nhãn bình ắc quy (xem dòng sạc tối đa) và nhãn mặt sau ST-S1230.
- Chép các số trên nhãn vào bảng A ở cuối mục.

### A2. Đếm số cell nối tiếp

- Mô hình đang giả định 12 cell. Số cell quyết định Voc giảm bao nhiêu khi tấm nóng.
- Nhìn mặt trước: mỗi cell là một ô màu xanh đậm hoặc đen, các cell nối với nhau bằng dải kim loại dẹt màu bạc.
- Tấm nhỏ thường dùng cell bị cắt thành dải. **Mỗi mảnh tách rời tính là 1 cell.**
- Ghi số hàng × số cột và tổng số cell. Chụp mặt trước thẳng góc, đủ rõ để đếm lại từ ảnh.
- Nếu đếm ra khác 12 thì báo lại. Với 12 cell, Voc 8,2 V lúc nóng tương ứng khoảng 0,68 V mỗi cell, cao hơn mức thường gặp, nên có thể tấm có nhiều cell hơn.

### A3. Mở hộp nối

- Hộp nối ở mặt sau tấm. Nắp thường cài bằng lẫy nhựa hoặc vít nhỏ.
- Bị đổ keo kín hoặc phải cạy mạnh thì **bỏ qua bước này**, không làm hỏng tấm.
- Mở được thì chụp bên trong: có mấy diode, nối vào đâu, mã in trên thân diode. Mã kiểu SB…, SR…, 1N58xx, 10SQ… thường là Schottky; 1N400x là diode silic thường.

### A4. Kiểm tra diode bypass bằng đồng hồ

1. Úp tấm xuống bàn hoặc che kín cho tối hẳn. Còn ánh sáng thì tấm phát điện và số đọc bị sai.
2. Vặn đồng hồ sang chế độ đo diode (ký hiệu tam giác có vạch). Que đen ở COM, que đỏ ở VΩ.
3. Que **đỏ chạm cực −**, que **đen chạm cực +** của tấm. Ghi số đọc.
   - Khoảng 0,15–0,6 V nghĩa là **có diode bypass**. Schottky khoảng 0,15–0,35 V, diode silic thường khoảng 0,5–0,6 V.
   - Hiện **OL** nghĩa là **không có diode bypass**: báo lại ngay, vì mô hình giả định mỗi tấm đều có.
4. Đổi chiều que (đỏ vào +, đen vào −). Phải hiện OL, vì các cell nối tiếp chặn dòng nhỏ của đồng hồ theo chiều này.
5. Nếu bước A3 thấy có diode mà bước 3 vẫn hiện OL: diode đó có thể là diode chống ngược nối tiếp, không phải bypass. Chụp rõ cách nối trong hộp và báo lại.

Lặp lại A4 cho cả 9 tấm (mỗi tấm khoảng 30 s) để chắc tấm nào cũng giống nhau.

### A5. Kiểm tra ngoại quan 9 tấm

Xem từng tấm: kính nứt, cell vỡ hoặc có vết nứt hình mạng nhện, vết cháy nâu, hộp nối lỏng, dây bị dập. Có thì chụp lại và ghi số tấm.

### A6. (Tuỳ chọn) Cực âm chung của ST-S1230

- Bộ sạc **chưa nối pin và chưa nối tấm**.
- Vặn đồng hồ sang chế độ đo thông mạch (biểu tượng loa). Chạm hai que vào cực PV− và BAT−.
- Có tiếng bíp (hoặc dưới khoảng 1 Ω ở chế độ đo Ω) nghĩa là hai cực này thông nhau, tức bộ sạc nối chung cực âm. Không bíp thì đo thêm PV+ với BAT+.
- Thông tin này cần khi thiết kế PCB.

### Bảng ghi A

| Tấm | Số cell (hàng × cột) | Diode (đỏ −, đen +) (V) | Chiều ngược | Ngoại quan |
|---|---|---|---|---|
| 1 | | | OL? | |
| … | | | | |
| 9 | | | | |

Nhãn tấm: Pmax ___ W, Voc ___ V, Isc ___ A, Vmp ___ V, Imp ___ A.

## B. Đường I–V (quan trọng nhất)

### Nguyên lý

- Cho tấm lần lượt chạy qua các tải từ ngắn mạch tới hở mạch. Với mỗi tải, tấm làm việc tại đúng một điểm (V, I) trên đường I–V của nó, là giao điểm giữa đường I–V và đường thẳng I = V/R của tải.
- Đo khoảng 8–10 điểm rồi nối lại là ra đường cong. Điểm có V × I lớn nhất gần với điểm công suất cực đại (Vmp, Imp).
- Điểm công suất cực đại ứng với R ≈ Vmp / Imp, khoảng 2,4–3 Ω. Vì vậy **vùng 2,2–4,7 Ω (khoảng 6–7,5 V) là quan trọng nhất** và cần đo dày.

### Đo tấm nào, mấy lần

Đo **2 tấm** (vd tấm 1 và tấm 2). Mỗi tấm đo **2 lần**:

- **Lần nóng:** 11:00–13:00, tấm đã phơi nắng ít nhất 30 phút. Mặt sau thường khoảng 55–65 °C.
- **Lần mát:** để tấm trong bóng râm ít nhất 20–30 phút, tới khi mặt sau chỉ còn hơn nhiệt độ không khí khoảng 5 °C. Đưa ra nắng, quay vuông góc và **bắt đầu đo ngay**, xong trong 1–2 phút đầu (mặt sau ≤ 40 °C). Tấm nóng lên khá nhanh ngoài nắng nên phải chuẩn bị sẵn dây và điện trở trước khi đưa tấm ra.
- Hai lần cùng mức nắng mà khác nhiệt độ, nên tính được hệ số nhiệt của tấm. Vì vậy nên đo lần mát gần trưa giống lần nóng (xem lịch ở trên), và Isc hai lần nên lệch nhau không quá khoảng 3 %.

Làm 2 người thì nhanh hơn nhiều: một người thay điện trở, một người đọc số và chụp ảnh.

### Cách nối (2 đồng hồ)

```
 Tấm (+) ──► [Đồng hồ A: lỗ 10 A → COM] ──► Điện trở R ──► Tấm (−)

 Đồng hồ V: que đỏ ở cực (+), que đen ở cực (−), kẹp ngay tại cực tấm
```

- Đồng hồ A: que đỏ (lỗ 10 A) nối về phía cực (+) của tấm, que đen (COM) nối về phía điện trở. Đồng hồ sẽ hiện số dương.
- Đồng hồ V phải kẹp **ngay tại cực tấm** (đầu dây ngắn của tấm), không kẹp ở hai đầu điện trở. Đồng hồ A và dây nối cũng gây sụt áp (khoảng 0,1–0,3 V ở 2,5 A); kẹp ở cực tấm thì số V đọc được đúng là áp của tấm.
- Một đầu điện trở nối cố định vào cực (−). Đầu còn lại nối với que đen của đồng hồ A bằng kẹp cá sấu: mở kẹp này là ngắt mạch, kẹp vào là có tải.

### Thứ tự đo một bộ

1. Đo nhiệt độ mặt sau ở giữa tấm, 3 điểm rồi lấy trung bình. Ghi là T_trước. Ghi nhiệt độ không khí, và bức xạ G nếu có máy đo.
2. **Voc:** để hở mạch (chưa nối tải), đọc đồng hồ V.
3. **Isc:** nối đồng hồ A (thang 10 A) thẳng vào 2 cực tấm, không qua điện trở. Đọc trong vòng 10 s. Đọc cả V nếu được: V lúc này khoảng 0,1–0,5 V do điện trở của đồng hồ và que, vẫn coi là ngắn mạch.
4. **Các điểm có tải:** lắp lần lượt từng điện trở từ nhỏ tới lớn, 1 → 1,5 → 2,2 → 2,7 → 3,3 → 4,7 → 10 Ω. Với mỗi điện trở: kẹp vào, đợi 1–2 s cho số ổn định, đọc V và I cùng lúc (chụp chung 2 đồng hồ trong một ảnh), rồi ngắt.
5. **Isc lần 2.** Nếu lệch quá 3 % so với bước 3 thì nắng đã đổi: bỏ bộ này và đo lại.
6. Đo nhiệt độ mặt sau lần nữa, ghi là T_sau. Đo lại G nếu có máy đo.

Nếu còn thời gian và nắng vẫn ổn thì ghép điện trở nối tiếp để đo thêm quanh điểm có P lớn nhất. Ví dụ P lớn nhất ở 2,7 Ω thì đo thêm 1,5 + 1 = 2,5 Ω và 2,2 + 1 = 3,2 Ω. Đo thêm xong thì đo lại Isc một lần nữa.

### Dùng biến trở hoặc tải điện tử

- **Biến trở:** bắt đầu ở mức nhỏ nhất, vặn dần lên. Mỗi lần dừng thì đọc V và I. Lấy khoảng 10–12 điểm: cách nhau khoảng 1 V từ 0 tới 5,5 V, rồi cách nhau khoảng 0,25 V từ 5,5 tới 7,5 V, rồi vài điểm tới gần Voc.
- **Tải điện tử:** dùng chế độ giữ áp (CV) nếu có, đặt lần lượt 1; 2; 3; 4; 5; 5,5; 6; 6,25; 6,5; 6,75; 7; 7,25; 7,5; 7,75 V. Đọc V bằng đồng hồ ngoài kẹp ở cực tấm, I trên màn hình tải hoặc bằng đồng hồ A.
- Chỉ có chế độ giữ dòng (CC): đặt I tăng dần từ khoảng 0,2 A. Gần Isc thì tăng từng 0,05 A; đặt I lớn hơn Isc thì áp tụt về 0 và tải có thể báo lỗi.

### Chỉ có 1 đồng hồ

- Với mỗi điện trở: đo V khi đang có tải, ngắt tải, chuyển đồng hồ sang đo dòng (đổi que sang lỗ 10 A, vặn sang A), mắc nối tiếp, đo I, ngắt. Rồi trả que về lỗ V.
- Không tính I = V/R, vì điện trở nhỏ đo bằng đồng hồ sai nhiều (riêng que đo đã khoảng 0,1–0,2 Ω), và R còn thay đổi khi nóng lên.
- Cách này chậm và dễ cắm nhầm lỗ, nên kiểm tra Isc ở đầu và cuối thật kỹ. Hỏi mượn thêm đồng hồ nếu được.

### Kiểm tra nhanh tại chỗ

- **V / I ≈ R + 0,1–0,3 Ω** (phần cộng thêm là đồng hồ A và dây). Nếu V/I nhỏ hơn R nhiều thì đồng hồ V đang kẹp sai chỗ hoặc đọc nhầm.
- Từ 1 tới 2,2 Ω, I gần như không đổi (giảm dưới khoảng 5 %) còn V tăng dần. Từ khoảng 3,3 Ω trở lên I mới giảm nhanh. Nếu I đã giảm rõ ở 1–1,5 Ω thì kiểm tra xem tấm có bị bóng che hoặc bụi không.
- P = V × I lớn nhất khoảng 11–15 W lúc trưa nắng gắt. Tấm nóng thì P thấp hơn 15 W là bình thường.
- (Không bắt buộc) Hệ số nhiệt của Voc ≈ (Voc_nóng − Voc_mát) / (T_nóng − T_mát), đơn vị V/°C. Chia cho số cell thường ra khoảng −2 tới −2,3 mV/°C mỗi cell. Ra khác xa thì kiểm tra lại cách đo nhiệt độ.

### Lỗi hay gặp

| Hiện tượng | Nguyên nhân thường gặp |
|---|---|
| Đồng hồ A hiện 0 | Que đỏ đang ở lỗ mA (cầu chì đứt), hoặc vặn nhầm sang AC |
| Số âm | Đảo que |
| Isc hai lần lệch > 3 % | Mây, hoặc tấm bị xê dịch so với hướng mặt trời |
| V ở các điểm có tải thấp hơn hẳn dự kiến | Kẹp đồng hồ V ở đầu điện trở hoặc qua dây dài, thay vì tại cực tấm |
| Số nhảy liên tục | Kẹp cá sấu lỏng, tiếp xúc kém |

### Bảng ghi (mỗi bộ một bảng)

| Tấm | Ngày | Giờ bắt đầu | Lần (nóng/mát) | Trời | Góc nghiêng | T_trước (°C) | T_sau (°C) | Nhiệt độ không khí (°C) | Bức xạ G (W/m², nếu có) |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

| Điểm | R (Ω) | V (V) | I (A) | P = V × I (W) |
|---|---|---|---|---|
| Voc | hở mạch | | 0 | 0 |
| Isc | ngắn mạch | | | |
| 1 | 1 | | | |
| 2 | 1,5 | | | |
| 3 | 2,2 | | | |
| 4 | 2,7 | | | |
| 5 | 3,3 | | | |
| 6 | 4,7 | | | |
| 7 | 10 | | | |
| Isc lần 2 | ngắn mạch | | | |
| (thêm) | | | | |

## C. Voc, Isc của cả 9 tấm

Mục đích: biết các tấm lệch nhau bao nhiêu. Mô phỏng đang coi 9 tấm giống hệt nhau. Isc lệch thì các tấm nối tiếp bị kéo dòng theo tấm yếu nhất; Voc lệch thì các nhánh song song lệch áp.

### Chuẩn bị

1. Xếp 9 tấm cạnh nhau, cùng góc nghiêng, cùng hướng, đặt cách nhau đủ xa để không tấm nào đổ bóng lên tấm khác.
2. Phơi nắng ít nhất 15 phút để nhiệt độ các tấm như nhau.

### Có 2 đồng hồ

Một cái để sẵn ở chế độ V, một cái để sẵn ở chế độ A thang 10 A. Với từng tấm, theo thứ tự 1 → 9:

1. Đo nhiệt độ mặt sau (1 điểm ở giữa là đủ).
2. Kẹp đồng hồ V vào 2 cực, đọc Voc.
3. Chạm đồng hồ A vào 2 cực, đọc Isc trong vòng 10 s.

### Chỉ có 1 đồng hồ

Đo theo lượt để đỡ phải đổi que nhiều lần:

1. Lượt 1, đồng hồ ở chế độ V: đo nhiệt độ và Voc của tấm 1 → 9.
2. Đổi que sang lỗ 10 A, vặn sang A. Lượt 2: đo Isc của tấm 1 → 9.
3. Đổi que về lỗ V.

### Kết thúc

- Đo xong cả 9 tấm trong không quá 10 phút.
- Cuối cùng đo lại Isc của tấm 1. Lệch quá 3 % so với lần đầu thì nắng đã đổi trong lúc đo: đo lại cả lượt Isc.

### Bảng ghi C

| Tấm | Giờ | T mặt sau (°C) | Voc (V) | Isc (A) | Ghi chú |
|---|---|---|---|---|---|
| 1 | | | | | |
| … | | | | | |
| 9 | | | | | |
| 1 (lần 2) | | | | | |

## D. Tỉ lệ che (nên có)

Mô hình giả định tấm bị che chỉ nhận 30 % nắng. Thí nghiệm định dùng vật che gì (lưới che nắng, mica mờ, bìa…) thì đo bằng chính vật đó.

### Nguyên lý

Isc tỉ lệ thuận với lượng nắng tới mặt tấm. Nên tỉ lệ Isc khi che / Isc khi nắng chính là phần nắng còn lọt qua vật che. Lưới ghi "che 70 %" thì về lý thuyết cho lọt 30 %, nhưng cần đo để biết số thật.

### Các bước

Dùng một tấm (vd tấm 3), đã phơi nắng, quay vuông góc với mặt trời. Đồng hồ ở chế độ A thang 10 A.

1. Đo **Isc khi nắng** lần 1.
2. Che **kín cả tấm** bằng vật che. Giữ vật che cách mặt kính vài cm (không áp sát), rộng hơn tấm ít nhất 10 cm mỗi phía để nắng xiên không lọt vào mép. Che thiếu một góc là sai kết quả.
3. Đợi 2–3 s rồi đo **Isc khi che**. (Tuỳ chọn: đo thêm Voc khi che.)
4. Bỏ vật che, đo **Isc khi nắng** lần 2.
5. Tỉ lệ = Isc khi che / trung bình hai lần Isc khi nắng.

Làm lần lượt với từng loại vật che định dùng.

### Bóng thật (nếu có)

Đặt tấm nằm trọn trong bóng cây hoặc bóng nhà, đo Isc. Rồi chuyển tấm ra chỗ nắng ngay cạnh đó, đo Isc. Ghi lại loại bóng (cây thưa, cây rậm, tường nhà…).

### Bảng ghi D

| Vật che | Isc nắng lần 1 (A) | Isc che (A) | Isc nắng lần 2 (A) | Tỉ lệ | Voc che (V, tuỳ chọn) |
|---|---|---|---|---|---|
| | | | | | |

## E. Sụt áp trên dây nối 5 m (nên có)

Đường dây từ tấm tới PCB và bộ sạc làm giảm áp. Kết luận mô phỏng lại nhạy với áp ở mức 0,3–0,5 V, nên cần biết dây sụt bao nhiêu.

### Chuẩn bị

- Dùng **đúng loại dây định dùng cho thí nghiệm**, cùng các đầu nối, cầu đấu sẽ dùng thật, vì điện trở tiếp xúc ở đầu nối cũng gây sụt áp.
- Ghi loại dây, tiết diện (mm², xem chữ in trên vỏ dây) và chiều dài một chiều.

### Cách nối

```
 Tấm (+) ── dây 5 m (đi) ──► [Đồng hồ A] ──► R 1 Ω ──┐
                                                     │
 Tấm (−) ◄─ dây 5 m (về) ────────────────────────────┘

 V1: đo tại 2 cực tấm          V2: đo tại 2 đầu dây ở phía xa (chỗ nối đồng hồ A và R)
```

Dùng R 1 Ω để dòng lớn (khoảng 2,5 A), sụt áp dễ thấy.

### Các bước

1. Đo V1 (tại cực tấm).
2. Ngay sau đó đo V2 (ở đầu kia của dây). Ghi I trên đồng hồ A.
3. Đo lại V1. Hai lần V1 lệch nhiều thì nắng đã đổi: đo lại.
4. Điện trở cả đi lẫn về: R_dây = (V1 trung bình − V2) / I.
5. Giữ tải không quá 10 s mỗi lần đọc, rồi ngắt cho điện trở nguội.

**Số tham khảo:** dây đồng 1 mm² khoảng 0,018 Ω/m, tức 10 m (đi + về) khoảng 0,18 Ω, sụt khoảng 0,45 V ở 2,5 A. Dây 0,5 mm² thì gấp đôi, khoảng 0,9 V.

### Bảng ghi E

| Loại dây | Tiết diện (mm²) | Chiều dài 1 chiều (m) | I (A) | V1 lần 1 (V) | V2 (V) | V1 lần 2 (V) | R_dây (Ω) |
|---|---|---|---|---|---|---|---|
| | | 5 | | | | | |

## F. Áp pin khi sạc thật (nên có, khi đã có bộ sạc và pin)

Mô phỏng giả định áp pin trong lúc sạc đi từ 12,5 V lên 14,3 V. Cần kiểm tra số thật.

### Cách nối

- Nối một cột 3 tấm nối tiếp (Voc khoảng 25 V, chưa nguy hiểm nhưng không được chập hai đầu), hoặc cả dàn.
- **Thứ tự nối của bộ sạc PWM: nối pin vào bộ sạc trước, rồi mới nối tấm. Khi tháo thì ngược lại: tháo tấm trước, rồi mới tháo pin.** Kiểm tra lại trong hướng dẫn của ST-S1230.
- Ghi lại chế độ pin đang đặt trên bộ sạc (vd B01).
- Ghi pin có đang nối tải hay không.

### Các bước

1. Trước khi nối: đo áp pin khi nghỉ (pin không sạc, không tải ít nhất 1 giờ). Số này cho biết pin đang đầy hay vơi.
2. Nối theo thứ tự ở trên, ghi giờ bắt đầu sạc.
3. Cứ 30 phút ghi một lần:
   - Áp tại **cực pin** (kẹp que ngay ở cọc bình, không đo ở cực bộ sạc).
   - Áp đầu vào PV tại cực bộ sạc.
   - Nhiệt độ mặt sau một tấm.
   - Trạng thái đèn hoặc màn hình của bộ sạc, và trời.
4. Ghi giờ bộ sạc chuyển sang giữ áp (float), xem đèn hoặc màn hình.
5. Xong thì tháo tấm trước, đợi vài phút, đo áp pin lần cuối, rồi mới tháo pin.

### Lưu ý

- Bộ sạc PWM đóng ngắt liên tục, nên đồng hồ chỉ hiện giá trị trung bình. Cứ ghi số đồng hồ hiện. Khi sạc mạnh, bộ sạc đóng gần như liên tục nên áp PV gần bằng áp pin; khi pin gần đầy, bộ sạc ngắt nhiều hơn nên áp PV trung bình tăng lên.
- Dòng sạc: chỉ đo nếu dòng dưới khoảng 3 A (1 cột 3 tấm), mắc đồng hồ A nối tiếp trên dây PV, đọc nhanh rồi tháo. Cả dàn 3 × 3 có thể tới khoảng 7–8 A, gần giới hạn thang 10 A, nên **không đo dòng bằng đồng hồ vạn năng** trong trường hợp này.
- Nhắc lại: không chạm đồng hồ đang ở chế độ A vào hai cực pin.

### Bảng ghi F

| Giờ | V pin (V) | V PV tại bộ sạc (V) | I sạc (A, nếu đo) | T tấm (°C) | Đèn/màn hình bộ sạc | Trời |
|---|---|---|---|---|---|---|
| (nghỉ, trước khi nối) | | – | – | – | – | |
| | | | | | | |

## Gửi số liệu

- Điền vào các bảng trên, hoặc nhập vào Google Sheets hay Excel theo cột dưới đây. Gửi kèm toàn bộ ảnh.
- Số liệu và ảnh lưu ở `docs/info/do-tam/`.

```
ngay,gio,tam,muc,diem,R_ohm,V,I,T_sau_C,T_khongkhi_C,G_Wm2,ghi_chu
2026-12-03,12:05,1,B,Voc,ho,8.21,0,58.5,33,,nang gat
2026-12-03,12:05,1,B,Isc,ngan,0.05,2.63,58.5,33,,
2026-12-03,12:06,1,B,3,2.2,5.62,2.55,59.0,33,,
```

Cách điền cột `diem` cho từng mục:

| Mục | `diem` | Ghi thêm ở `ghi_chu` |
|---|---|---|
| B | Voc, Isc, Isc2, 1–7, thêm1, thêm2… | lần nóng hay mát |
| C | Voc, Isc | bụi, vết nứt nếu có |
| D | nang1, che, nang2, Voc_che | tên vật che |
| E | V1a, V2, V1b | loại dây, tiết diện |
| F | Vbat, Vpv, Ibat | trạng thái bộ sạc |

Số thập phân trong file CSV dùng dấu chấm.

## Sau khi có số liệu (phần mô phỏng)

- Khớp mô hình theo các điểm I–V để lấy Vmp, Imp và hệ số nhiệt, rồi sửa `pv_module_params.m` (hàm `default_datasheet()`).
- Chạy lại: quét 512 kiểu che 3 × 3, khung giờ TP.HCM, mức 2 (ARR-05), ứng suất công tắc. Nếu số đo của 9 tấm lệch nhau nhiều thì thêm mô phỏng có tấm lệch.
- Ghi kết quả vào [`qa3.md`](qa3.md).
