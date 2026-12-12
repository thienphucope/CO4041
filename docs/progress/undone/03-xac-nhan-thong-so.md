# Xác nhận thông số bộ sạc ST-S1230 và tấm PV

**Ưu tiên:** cao (quyết định cách đọc kết quả mô phỏng) · **Phụ trách:** cả nhóm, chủ yếu đo lường (Hoàng Ngô Thiên Phúc)

## Vì sao cần

- **Đã xác nhận 29/10/2026: ST-S1230 là PWM** (ảnh mặt trước, [`docs/info/charger.jpg`](../../info/charger.jpg)). Dàn bị kéo về điện áp pin, nên chỉ tiêu chính là **P(V_pin)**, Pmax chỉ để tham khảo.
- **Pin:** ắc quy axit-chì 12 V 20 Ah XUPAI SUPER-30 (6-DZF-20) ([`docs/info/pin.jpg`](../../info/pin.jpg)); dùng axit-chì vì không cần cân bằng cell. Đặt bộ sạc ở **B01 (14,3 V)**. Trong lúc sạc, áp pin đi từ khoảng 12,5 V lên 14,3 V.
- Mô phỏng đang cố định V_pin = 13 V. Ca `mot-tam` có SP tốt nhất ở 13 V, nhưng từ 14 V trở lên TCT đã hơn (mô hình tham chiếu), nên cấu hình tốt nhất có thể đổi khi áp pin tăng trong lúc sạc. Cần tính P trên cả dải 12,5–14,3 V; kết luận này còn rất nhạy với V_oc/V_mp thật.
- Mọi kết quả mô phỏng hiện dùng **thông số tấm giả thiết** (V_oc = 1,2·V_mp, I_sc = 1,1·I_mp).

## PWM mất công suất do áp, không phải do dòng

- PWM nối thẳng dàn vào pin nên dàn chạy ở áp pin (~13 V) thay vì V_mp = 18 V. Dòng gần như không đổi.
- Nắng đều (`deu`, `results/arr_summary.csv`): 13 V × 8,05 A = **104,7 W**, so với Pmax 18 V × 7,5 A = **135 W** → PWM lấy được 78 %. Bộ sạc MPPT sẽ tăng khoảng 29 %, nhiều hơn mọi phương án đổi cấu hình; nhưng bộ sạc đã chốt nên ngoài phạm vi.
- Dòng dàn tối đa ≈ 3 × I_sc = 8,25 A, mới dùng ~27 % định mức 30 A của bộ sạc (dư, không sao).
- Lúc sạc chính PWM không giới hạn dòng: pin 20 Ah nhận tới ~8 A ≈ 0,4C. Axit-chì thường khuyên ≤ 0,25–0,3C (5–6 A); trang bán pin không ghi, cần xem nhãn trên bình.

## Mở bộ sạc Suoer để đo gì (30/10/2026)

Ghi chép buổi họp 23/09 ([`qa2.md`](../../info/qa2.md), dòng 20): "về sau có thể mở mạch sản phẩm để gắn đầu đo (probe), lấy thông tin đưa lên IoT". Đây là việc tùy chọn, làm sau, không bắt buộc trong GĐ1.

| Thông tin | Đo ở dây ngoài được không |
|---|---|
| V, I phía PV (để chọn cấu hình) | Được: shunt trên dây + (trên bo hoặc shunt rời trên dây) |
| Áp pin, dòng sạc vào pin | Được: thêm 1 shunt trên dây pin |
| PV− và BAT− có thông nhau không | Được: đo thông mạch bằng đồng hồ, không cần mở |
| Bộ sạc đang ở giai đoạn nào (sạc mạnh, giữ áp, ngắt) | Không, phải lấy từ bên trong |
| Thời điểm bộ sạc đóng ngắt PWM | Không, phải gắn đầu đo vào cực G MOSFET bên trong |
| Số liệu MCU của bộ sạc đã đo | Không, phải tìm chân UART hoặc điểm đo trên mạch |

Thông tin có ích nhất cho đề tài là thời điểm đóng ngắt PWM: đó là thứ làm nhiễu số đo khi quét cấu hình. Biết thời điểm này thì ESP32 chỉ đo khi bộ sạc đang dẫn. GĐ1 (chọn cấu hình) chỉ cần V, I phía PV, đo ở dây là đủ.

## Voc và nhiệt độ tấm quyết định kết luận ở 13 V (30/10/2026)

Ở 13 V, cột SP có 1 tấm bị che chỉ chạy được dòng đầy khi 2 tấm sáng gánh đủ 13 V + 0,52 V sụt trên diode bypass, tức 6,76 V mỗi tấm. Voc giả thiết là 7,2 V nên chỉ dư khoảng 0,4 V:

- Tấm nóng (Voc giảm khoảng 0,34 %/°C): từ khoảng 35 °C, TCT thắng SP ở ca 1 tấm. Ngoài trời 30 °C thì tấm nắng khoảng 61 °C, tấm che khoảng 39 °C (NOCT 45 °C). Khi đó SP không thắng ca nào. Ca che cả hàng và ca chéo, SP tụt từ 63,8 W xuống 32,0 W; DES vẫn 80 W.
- Voc thật cao hơn (quét 7,2–8,1 V, `run_sensitivity`): ở 25 °C SP thắng thêm ca 2 tấm. Ở nhiệt độ ngoài trời, SP vẫn không thắng ca nào.

Số liệu: `results/*_noct.csv`, `results/sensitivity_voc.csv`; slide "nhiệt độ tấm" và "13 V khi tấm nóng".

## Bàn giao cho lượt sau (09/12/2026)

**Cập nhật 10/12/2026:**

- Từ trước tới nay chỉ đo **1 tấm (tấm 1)**, kể cả 04/12 và 07/12; tấm 2 khác loại nên đã bỏ. Các chỗ ghi "2 tấm" trong file này và trong `panel-characteristics/` chưa sửa (chờ đồng ý).
- Đã che tấm 1 bằng vật đục (số chưa nhập vào `panel-characteristics/`). Che kín: Isc < 0,01 A (thang 10 A đọc 0, có lúc lọt 0,0x–0,1x A), Voc khoảng 5 V. Che một phần: Isc 0,08 A, Voc 7,08 V. Vậy **tấm không rò** (Rsh ≥ khoảng 500 Ω), **loại cả nghiệm A (Rsh 11,7 Ω) lẫn nghiệm B (n 7,5)**. Đường cong mềm lúc nắng mạnh là do Rs lớn hoặc cell yếu, nứt. Vật đục làm Isc còn 0–5 %, khác xa mức 30 % sim đang giả định.
- **Buổi tới đo tiếp theo mục "Đo tiếp trên tấm 1 (lập 10/12/2026)"** trong "Việc cần làm".

**Đang làm:** nhóm đo tấm thật buổi 09/12/2026, 10:30 tới khoảng 12:00, theo lịch ở [kế hoạch đo, mục 6](../../../panel-characteristics/ke-hoach-do.md#6-buổi-đo-mẫu). **Hiện chỉ có 2 tấm** (tấm 1, tấm 2); 7 tấm còn lại chưa có.

**Tình trạng cuối ngày 09/12/2026:**

- Đã nhập lượt `20261209-1` (tấm 1, nóng, vuông góc, `đạt`). Trong repo và trang nhập số **chưa thấy** số của tấm 2, lượt mát L1, lượt lệch góc L8, L9: cần hỏi nhóm có đo không, nếu có thì gửi ảnh phiếu.
- Đã khớp thử 1 diode bằng Python, ra hai nghiệm A, B; xem mục "Khớp thử mô hình 1 diode" dưới đây. Chưa có script khớp trong MATLAB.
- Đã ước nhanh lợi đổi cấu hình theo đường đo ([11, mục 09/12](11-phan-hoa-cau-hinh.md#ước-nhanh-theo-đường-đo-tấm-thật-09122026)): **3x3 nóng gần như không lợi, 4x4 vẫn lợi khoảng 8 %**. Danh sách đo tiếp ưu tiên cho 4x4 ở mục "Việc cần làm".

**Đã chuẩn bị 08–09/12 (chưa commit):**

- Dời `docs/info/do-tam/` ra [`panel-characteristics/`](../../../panel-characteristics/README.md), tách thư mục theo tấm (`tam-1` … `tam-9`, `chung/`, `chua-ro-tam/`). CSV ghi theo hàng (tên trường ở cột đầu), tiêu đề tiếng Việt có dấu, utf-8-sig.
- Phiếu [`phieu-tam`](../../../panel-characteristics/bieu-mau/phieu-tam.md) (mỗi tấm một bản, PDF 8 trang) và [`phieu-chung`](../../../panel-characteristics/bieu-mau/phieu-chung.md) (mục C–F). Script sinh phiếu và PDF ở `panel-characteristics/bieu-mau/cong-cu/`: `py -I gen_phieu_tam.py ../phieu-tam.md`, `py -I md2pdf_html.py ../phieu-tam.md <html> "Phiếu tấm số ____"`, rồi in PDF bằng Edge headless (`--print-to-pdf --no-pdf-header-footer`).
- **12 cell nối tiếp** (6 hàng × 2 nửa), xác định từ ảnh mặt trước. Voc mát 8,55 V ứng với khoảng 0,71 V/cell, khớp cell hiệu suất cao kiểu TOPCon, nên Voc cao hơn nhãn nhiều khả năng do loại cell. Ảnh có một vệt nghi nứt ở đầu phải hàng trên cùng; đã dặn soi khi kiểm tra ngoại quan.
- **Bộ tải theo hướng, tải quan trọng đo trước** ([hướng dẫn B2](../../../panel-characteristics/huong-dan-do.md#b2-thang-tải)). Lượt nào cũng phải có điểm V dưới 4 V và trên 7 V (lệch 65°: trên 6,5 V), vì đoạn 3–7,5 V là chỗ tấm làm việc trong 3x3 và 4x4. Bản phiếu trước dùng chung bộ tải T3–T8 cho mọi hướng nên lệch 65° chỉ đo được đoạn phẳng; đã sửa.
- **V tại tải** đo một lần mỗi tấm, ở T1 của lượt nóng vuông góc, để suy ra điện trở dây và sửa số 04/12, 07/12 (kẹp V ở đầu tải).
- Nhóm xác nhận chỉ có bộ điện trở như lần trước (4,7; 5; 6,8; 10; 15 Ω, mỗi giá trị một cục); mọi tải T1–T11 ghép từ bộ này, mỗi điểm phải kẹp lại.

**Lưu ý khi nhận số:** nhóm có thể đã in phiếu bản cũ rồi sửa bằng bút, nên thứ tự và bộ tải có thể khác bản mới. Đọc theo cột "Mã" và "R", không suy theo thứ tự hàng. Mục C hôm nay chỉ có 2 tấm, đo xen kẽ 1, 2, 1, 2 trên 4 dòng đầu bảng mục C.

**Trang nhập số:** [Phiếu đo tấm PV](https://claude.ai/artifact/WGKDy9EdgCqxfrgHmCDExD) (artifact `ecfc688b-27e1-4358-a6ee-5de7f32aaee6`, mã nguồn `panel-characteristics/bieu-mau/cong-cu/phieu-nhap.html`). Số nhập ở đó lưu trong db của trang, đọc bằng `db_list`/`db_query`: `buoi/<yyyy-mm-dd>/tam/<k>` (thông tin tấm, mục 1), `buoi/<yyyy-mm-dd>/tam/<k>/khoi/<L1…L12, D1, D2>` (đầu khối và các hàng tải), `buoi/<yyyy-mm-dd>/chung/<C, D, E, F>`. Trang cũng xuất được `luot.csv`, `diem.csv` đúng định dạng repo.

**Việc của lượt sau, theo thứ tự:**

1. Nhập số vào `tam-1/2026-12-09/`, `tam-2/2026-12-09/` (`luot.csv`, `diem.csv`, `tom-tat.md`) và `chung/2026-12-09/` theo [README, mục định dạng CSV](../../../panel-characteristics/README.md#định-dạng-csv). Cập nhật nhật ký trong `tam-<k>/README.md`, [kế hoạch mục 10](../../../panel-characteristics/ke-hoach-do.md#10-tiến-độ-lấp-ô) và bảng "Số đo tấm thật" dưới đây.
2. Kiểm tra từng lượt: đủ tải bắt buộc, có điểm dưới 4 V và trên 7 V, V/I ≈ R + 0,05–0,2 Ω. Tính điện trở dây từ V tại tải, rồi quy số 04/12, 07/12 về cực tấm.
3. Viết script khớp mô hình 1 diode (chưa có trong `pvreconfig-sim`): Iph, I0, n, Rs, Rsh từ L7; I0 theo nhiệt độ từ L1 so với L7; n và Rsh theo nắng từ L7, L8, L9. Hệ số nhiệt Isc lấy giá trị điển hình (không có máy đo bức xạ). Kiểm tra tấm có theo dạng 1 diode không: đường cong 04/12 có dáng lạ (từ 3,75 xuống 3,2 Ω dòng gần như không tăng nhưng Isc 2,21 A), có thể do cell nứt; nếu không khớp thì dùng mô hình 2 diode hoặc dùng thẳng đường đo.
4. Bàn với nhóm trước khi sửa code sim hoặc chạy sim. Sao lưu `.mat` trong `results/` trước khi chạy; chạy cả hai cận (nhãn và khớp số đo) cho 3x3 và 4x4.

**Câu hỏi còn treo:** buổi 09/12 có đo tấm 2, L1, L8, L9 không (mới thấy L7 của tấm 1); ô "Góc nghiêng" trên phiếu nhóm đang hiểu hai kiểu (xem quy ước góc ở mục "Việc cần làm"); in bảng cách ghép tải lên trang 2 phiếu tấm ([hướng dẫn B2](../../../panel-characteristics/huong-dan-do.md#b2-thang-tải) có ghi chú); sửa phiếu chung mục C cho trường hợp 2 tấm và giải thích hai cột "Thứ tự", "Tấm"; commit các thay đổi 08–09/12.

## Số đo tấm thật (cập nhật 09/12/2026)

Chi tiết ở [`panel-characteristics/`](../../../panel-characteristics/README.md): kế hoạch đo, hướng dẫn, phiếu ghi, số liệu theo ngày (04/12, 07/12, 09/12).

| | Nhãn (25 °C, 1000 W/m²) | Đo được |
|---|---|---|
| Voc | 7,2 V | 7,9–8,2 V lúc nóng; 8,55 V lúc mát |
| Isc | 2,7 A | 1,8–2,2 A (04/12, 07/12, chưa quay vuông góc); 2,0–2,3 A (09/12, vuông góc) |
| Vmp | 6 V (quy về 60 °C khoảng 5,2 V) | 5,0–5,5 V lúc nóng (04/12, 07/12, V kẹp ở đầu tải); **09/12, V ở cực tấm: khoảng 5,2 V** theo mô hình khớp, đỉnh phẳng 4,7–5,4 V |
| Imp | 2,5 A | **khoảng 1,45 A** (09/12, mô hình khớp, quy về Isc 2,05 A), Imp/Isc khoảng 0,7 |
| Pmax | 15 W | 7,1–7,7 W; 09/12: 7,5–7,6 W |
| FF | 0,77 | 0,43–0,49; 09/12: khoảng 0,46 |

**09/12, so với nhãn quy về cùng điều kiện đo** (mặt sau khoảng 55 °C; nắng khoảng 76 % nếu tin Isc nhãn 2,7 A):

| | Nhãn quy về 55 °C, nắng 76 % (ước) | Đo 09/12 |
|---|---|---|
| Voc | khoảng 6,4 V | khoảng 8,0 V |
| Vmp | khoảng 5,2 V | khoảng 5,2 V |
| Imp | khoảng 1,9 A | khoảng 1,45 A |
| Pmax | khoảng 10 W | 7,5–7,6 W (khoảng 75 %) |

Tấm thật có Voc cao hơn nhãn khoảng 1,6 V, Vmp bằng nhãn, nhưng Imp và Pmax kém hơn vì đường cong rất mềm (FF 0,46 so với 0,77). Mức nắng 76 % suy từ Isc nhãn; FF không phụ thuộc giả định này. Lưu ý: điểm đo có P lớn nhất là 4,68 V / 1,63 A (7,63 W), nhưng điểm này lệch mô hình −43 tới −57 mA nên Vmp lấy theo mô hình. Đỉnh phẳng nên Vmp xê dịch vài trăm mV không làm Pmax đổi nhiều.

- Voc cao hơn nhãn khoảng 1 V nhưng **Vmp xấp xỉ nhãn**; đường cong mềm, Vmp/Voc chỉ khoảng 0,62–0,68. 2 tấm đã đo cho kết quả như nhau.
- **Kết luận ở 13 V phụ thuộc vào Vmp và dáng đường cong lúc nóng, không phải Voc.** Các ghi chú cũ "quan trọng nhất là Voc" chưa đúng: Voc chỉ đại diện cho Vmp khi giả định tỉ lệ Vmp/Voc.
- Kết quả chạy 01/12 với Voc 8,5/8,9 V và **giả định Vmp = 0,833 Voc** (+7 % ở 13 V khi nóng, xem [11](11-phan-hoa-cau-hinh.md)) không còn đứng. Mô hình theo nhãn (Vmp nóng khoảng 5,2 V) cho 0 %. Tấm thật nằm giữa: ở 6,76 V tấm thật vẫn cho khoảng 0,9 A (mô hình nhãn 0 A), nhưng ở áp thấp lại cho ít dòng hơn mô hình. Chỉ biết kết quả sau khi khớp mô hình theo số đo. **09/12:** ước nhanh theo đường đo cho 3x3 nóng ở 13 V chỉ còn +0,3–0,8 %, tức nghiêng hẳn về phía mô hình nhãn; 4x4 thì vẫn +6–8 % (xem [11](11-phan-hoa-cau-hinh.md#ước-nhanh-theo-đường-đo-tấm-thật-09122026)).
- Các lượt 04/12 và 07/12 đều kẹp đồng hồ V ở hai đầu tải (dây khoảng 50 cm), chưa phải áp tại cực tấm.
- Nguyên tắc từ nay: khi nhãn mâu thuẫn số đo, chạy cả hai cận (nhãn và khớp số đo) với cùng độ phủ, và nói rõ kết luận dựa vào cận nào.

### Khớp thử mô hình 1 diode (09/12/2026)

Khớp trên lượt `20261209-1` (tấm 1, nóng 52–58 °C, vuông góc, 10 điểm cộng Isc và Voc; I quy về Isc 2,05 A), bằng Python: [`pvreconfig-sim/uoc-nhanh/khop_1diode.py`](../../../pvreconfig-sim/uoc-nhanh/khop_1diode.py). Mô hình 1 diode coi tấm gồm nguồn dòng do nắng (Iph), diode (cell, hệ số lý tưởng n, dòng bão hoà I0), điện trở rò song song Rsh và điện trở nối tiếp Rs. Cell silicon bình thường có n khoảng 1–2, Rs dưới 0,3 Ω, Rsh hàng trăm Ω.

**Một lượt vuông góc cho hai nghiệm khớp ngang nhau:**

| | Cách giải thích độ mềm | Iph | I0 | n | Rs | Rsh | Sai số I (RMS / max) |
|---|---|---|---|---|---|---|---|
| **A** (giới hạn n ≤ 2) | Tấm có đường rò khoảng 12 Ω (cell nứt hoặc rò) và Rs lớn; diode bình thường | 2,239 A | 9,6·10⁻⁶ A | 2,0 | 1,04 Ω | 11,7 Ω | 31 / 47 mA |
| **B** (n tự do) | Không rò; diode tự mềm. n quá cao so với cell silicon, không hợp vật lý nhưng khớp số | 2,053 A | 0,088 A | 7,5 | ≈ 0 | rất lớn | 22 / 57 mA |

Cả hai cho Pmax 7,5–7,6 W ở khoảng 5,2 V, 1,45 A. **Lúc nắng mạnh hai nghiệm như nhau, lúc nắng yếu thì khác** (Iph nhân theo nắng, các thông số khác giữ nguyên):

| Nắng | Isc | Voc A / B | Pmax A / B | Dòng ở 6 V, A / B |
|---|---|---|---|---|
| 100 % (vuông góc) | 2,05 A | 8,1 / 8,1 V | 7,6 / 7,5 W | 1,19 / 1,19 A |
| 70 % (lệch 45°) | 1,44 A | **7,75 / 7,2 V** | 4,9 / 4,5 W | 0,77 / 0,57 A |
| 42 % (lệch 65°) | 0,86 A | **7,1 / 6,0 V** | 2,2 / 2,1 W | 0,30 / 0 A |

- **10/12: số đo che bằng vật đục loại cả A và B** (xem "Cập nhật 10/12/2026" ở mục bàn giao). Các ý dưới đây giữ để tham khảo.
- **Cách tách A và B:** đo Voc lúc tấm còn nóng, lệch 65° (lượt L9): khoảng 7,1 V là A, khoảng 6,0 V là B. Lệch 45° cũng tách được nhưng chênh ít hơn (7,75 so với 7,2 V). Đo thêm vuông góc không tách được.
- **Ảnh hưởng tới kết luận:** ước nhanh với A và B cho 3x3 nóng +0,3 / +0,4 %, 4x4 nóng +7,7 / +8,4 % ([11, mục 09/12](11-phan-hoa-cau-hinh.md#ước-nhanh-theo-đường-đo-tấm-thật-09122026)). Vậy kết luận 3x3 không lợi, 4x4 có lợi **không phụ thuộc A hay B**; L9 cần để chọn đúng mô hình cho sim chính thức.
- Nghiệm A (Rsh khoảng 12 Ω, Rs khoảng 1 Ω) hợp với nghi ngờ cell nứt ở ảnh mặt trước, nhưng chưa đủ để kết luận.
- Thông số khớp ở một nhiệt độ (54 °C). Hệ số nhiệt cần lượt mát (L1).

## Việc cần làm

- [ ] **Đo tấm thật theo [`panel-characteristics/huong-dan-do.md`](../../../panel-characteristics/huong-dan-do.md)** (soạn 01/12/2026): nhãn, số cell và diode bypass; đường I–V của 2 tấm lúc nóng và lúc mát; Voc, Isc của cả 9 tấm; tỉ lệ che; sụt áp dây; áp pin khi sạc. Đã biết Voc 8,1–8,3 V kể cả lúc nóng (người bán ghi 7,2 V); còn thiếu Vmp. 04/12/2026 báo thêm: **Voc mát 8,55 V, nóng 8,2 V** (chưa có nhiệt độ mặt sau, giờ đo, Isc kèm theo). Ảnh nhãn [`pv-nhan.jpg`](../../../panel-characteristics/anh/pv-nhan.jpg) (TK 6V-15W: Pmax 15 W, Voc 7,20 V, Isc 2,70 A, Vmp 6 V, Imp 2,50 A, Mono-si; trùng số người bán, Voc trên nhãn thấp hơn đo thật khoảng 1 V) và mặt trước [`pv-mat-truoc.jpg`](../../../panel-characteristics/anh/pv-mat-truoc.jpg) (6 hàng cell cắt dải, mỗi hàng chia 2 nửa ở giữa; nhìn đường ribbon thì có vẻ 12 cell nối tiếp, khớp `Ns = 12`, cần xác nhận). Số đo I–V đang ghi ở [`panel-characteristics/`](../../../panel-characteristics/README.md) (kế hoạch đo, phiếu ghi, số liệu theo ngày).
  - **Lượt nóng 04/12/2026** (phơi từ 10:45, 12:42 mặt sau 60 °C, Voc 8,02–8,03 V): 8 điểm hợp lệ 15 → 3,2 Ω, **Pmax khoảng 7,6 W ở 5,4–5,5 V** (3,75 Ω: 5,39 V, 1,42 A). Isc chưa đo đúng (2,21 A là đo nhầm); khớp mô hình ra Isc khoảng 1,6–1,8 A, tức tấm chỉ nhận khoảng 60 % nắng (chưa quay vuông góc mặt trời). Đường cong mềm (hệ số điền đầy khoảng 0,55–0,6). **Nếu Vmp lúc nóng chỉ khoảng 5,5 V (dưới ngưỡng khoảng 6,3 V) thì mức lợi +7 % ở 13 V có thể mất**; chưa chốt vì nắng dao động trong lượt. Cần một lượt lặp lại với tấm vuông góc mặt trời, Isc đầu và cuối lượt lệch ≤ 3 %, rồi bàn trước khi chạy lại mô phỏng.
    - Ghi chú 07/12: [`so-lieu-tho.csv`](../../../panel-characteristics/chua-ro-tam/2026-12-04/so-lieu-tho.csv) ghi Isc 2,21 A **đã xác nhận là Isc nắng thật**, đo ở đầu lượt (khác câu "đo nhầm" ở trên). Tính với số này thì FF khoảng 0,43.
  - **07/12/2026** (một bạn trong nhóm đo, [`chua-ro-tam/2026-12-07/`](../../../panel-characteristics/chua-ro-tam/2026-12-07/tom-tat.md)): 3 lượt ngắn, 7 điểm 2,78–3,8 Ω, mỗi điểm có Voc, Isc riêng. Vmp khoảng 5,0–5,5 V, Pmax 7,1–7,7 W, FF ≥ 0,47–0,49. Thiếu số tấm, giờ, nhiệt độ mặt sau; lượt 2–3 chưa rõ chỗ kẹp V.
  - [ ] Đo theo [kế hoạch đo](../../../panel-characteristics/ke-hoach-do.md) (lập 07/12): mỗi điểm đo bộ 4 số (Voc, Isc, V, I) trong khoảng 30 s; V kẹp ở cực tấm; lấp các ô nhiệt độ × nắng (khoảng 17 lượt I–V, ưu tiên nóng/rất nóng × nắng mạnh và mát × nắng mạnh; nắng yếu tạo bằng cách lệch tấm 45°/65°). Thêm mục C (Voc, Isc 9 tấm) và mục A (đếm cell).
  - [ ] Buổi đo 09/12/2026 (2 tấm, 10:30–12:00): nhập số và xử lý theo mục "Bàn giao cho lượt sau" ở trên.
    - Tấm 1, lượt `20261209-1` ([tóm tắt](../../../panel-characteristics/tam-1/2026-12-09/tom-tat.md)): nóng 50–58 °C, vuông góc, 10 điểm 1,79–15 Ω. Pmax khoảng 7,5–7,6 W, FF khoảng 0,46; mô hình khớp đặt Vmp khoảng 5,2 V, Imp khoảng 1,45 A (đỉnh phẳng 4,7–5,4 V); ở 6,6 V cho 0,93 A; ở 3,67 V dòng chỉ bằng 0,85 Isc. `đạt`, V kẹp ở cực tấm. Ghi trên khối L1 của phiếu, nên khối L1 mát của tấm 1 vẫn thiếu. Còn chờ vài số viết đè (giờ T1, I ở T4). Lượt này **đủ cho đường cong tấm không che lúc nóng**; thiếu nhỏ: điểm thấp nhất 3,67 V, trong khi 4x4 không che chạy ở 3,25 V/tấm (đang nội suy từ Isc, đoạn này gần thẳng).
  - [ ] Hỏi nhóm: buổi 09/12 có đo tấm 2, L1, L8, L9 không. Phiếu ghi "90°" nghĩa là vuông góc với tia nắng, tức lệch 0° (nhóm xác nhận).
  - [x] Số cell: 12 nối tiếp, xác định từ ảnh mặt trước (08/12/2026); nhìn lại trên tấm thật khi đo.
  - [ ] Bổ sung thông tin còn thiếu của 3 lượt 07/12. Bộ điện trở: nhóm xác nhận 09/12 chỉ có bộ như lần trước (4,7; 5; 6,8; 10; 15 Ω), dùng cho thang tải T1–T11.
  - [ ] Khớp mô hình 1 diode (n, I0, Rs, Rsh, hệ số nhiệt) theo số đo. Bàn với nhóm, rồi chạy lại 3 × 3 và 4 × 4 với hai cận (nhãn, khớp số đo).
    - 09/12: đã khớp thử bằng Python trên lượt nóng vuông góc, ra hai nghiệm A, B (mục "Khớp thử mô hình 1 diode" ở trên). Chờ L9 để chọn nghiệm, chờ L1 để có hệ số nhiệt. Còn phải viết script khớp trong MATLAB (hoặc đưa A/B vào `pv_module_params.m`) rồi mới chạy sim chính thức.
  - [ ] **Đo tiếp trên tấm 1 (lập 10/12/2026), nhắc nhóm buổi tới.** Danh sách này thay bảng 09/12 ngay dưới: bỏ L7 tấm 2 (tấm 2 khác loại), thay L8 bằng quét nhanh D1.
    1. **Quét nhanh Voc–Isc** (2 phút, ghi vào khối D1): ở các góc lệch 0°, 45°, 65°, 75°, mỗi góc đo Voc rồi đo Isc ngay sau. Tấm đã biết không rò nên dãy số này cho thẳng độ mềm của diode.
    2. **L9, lệch 65°** (4 phút, ghi vào khối L9): đo theo thứ tự tải T4, T8, T11, T10, T9, T7. Dự đoán Voc khoảng 7,6–7,8 V.
    3. **Bóng đặc** (bóng tường, bóng nhà):
       - Tỉ lệ che (phiếu chung mục D; ô vật che ghi "bóng tường" hoặc "bóng nhà"): ngoài nắng đo Isc, Voc. Đưa trọn tấm vào bóng, cách mép bóng ít nhất 0,5 m, đo Isc, Voc. Ra nắng đo lại. Tấm giữ tư thế chính diện.
       - I–V trong bóng (khối D2): làm luôn, xong trong 4 phút vì tấm nguội dần trong bóng. Ghi nhiệt độ mặt sau lúc đầu và lúc cuối. Chọn bộ tải theo Isc trong bóng: Isc 0,3–0,7 A thì đo 41,5 Ω, T7, T10, T11, T9, T8; Isc 0,7–1,2 A thì đo T4, T8, T11, T10, T9, T7. **Đây là đường I–V tấm bị che thật, thứ sim cần nhất.**
    4. **Bóng cây** (phiếu chung mục D, mỗi lần đọc ghi một dòng): đặt trọn tấm trong bóng cây, đọc Isc 5 lần cách nhau khoảng 5 s, đo Voc một lần, rồi ra chỗ nắng ngay cạnh đo Isc. Ghi cây thưa hay rậm, có gió không. Không đo I–V: bóng cây lốm đốm nên là che một phần, Isc bị cell tối nhất kéo xuống và nhảy theo gió.
    - Mỗi loại bóng chụp một ảnh cho thấy bóng phủ lên tấm thế nào.
    - Để buổi khác: L1 (tấm mát, sáng sớm, để lấy hệ số nhiệt); mục C (Voc, Isc từng tấm, khi đã mua đủ tấm); mục E, F (sụt áp dây, áp pin khi sạc thật).
    - Có số rồi thì sim dùng hai mức che (bóng đặc, bóng cây) thay mức 30 % đang giả định. **Bàn với nhóm trước** khi ước lại 3x3 và 4x4.
  - [ ] **Đo tiếp, ưu tiên cho 4x4 (lập 09/12/2026; đã thay bằng danh sách 10/12 ở trên, giữ để tham khảo).** 3x3 nóng đã gần như hết lợi nên các ô đo phục vụ riêng 3x3 hạ ưu tiên; thứ tự dưới đây theo mức ảnh hưởng tới sim 4x4 (tấm nóng, PWM 12,5–14,3 V):

    | # | Đo gì | Để làm gì | Thời gian |
    |---|---|---|---|
    | 1 | L9: tấm 1 nóng, lệch 65°; có điểm V dưới 4 V và trên 6,5 V; đặc biệt ghi Voc | Chọn nghiệm A hay B (mô hình tấm bị che) | 3 phút, ngay sau lượt vuông góc |
    | 2 | L8: tấm 1 nóng, lệch 45° | Kiểm tra mô hình ở nắng vừa | 3 phút |
    | 3 | L7 cho tấm 2 (nóng, vuông góc) | Xác nhận hai tấm giống nhau | 6 phút |
    | 4 | Mục D: Isc của tấm dưới vật che thật | Thay giả định tấm che nhận 300 W/m² | vài phút |
    | 5 | Mục E, F: sụt áp dây; áp pin khi sạc thật bằng ST-S1230 | Chốt áp làm việc thật của dàn | 1 buổi sạc |
    | 6 | L1: mát, vuông góc | Hệ số nhiệt, để chạy 25 °C và khung giờ; không quyết định kết luận lúc nóng | 3 phút sáng sớm |

    - Mục 1–3 làm gọn trong một buổi trưa: phơi 30 phút, rồi L7 tấm 2, L9 và L8 tấm 1, khoảng 15 phút.
    - Lượt vuông góc tới đây thêm một điểm khoảng 2,7–3 V: ghép 4,7 // 5 // 6,8 // 10 Ω (khoảng 1,52 Ω), để phủ vùng 3,25 V/tấm của 4x4.
    - Có thể bỏ: các ô ấm (L4–L6), lệch góc lúc mát hoặc ấm (L2, L3, L5, L6), rất nóng lệch góc (L11, L12), mục C đủ 9 tấm (đo khi có đủ tấm).
  - [ ] **Quy ước góc (thống nhất 09/12/2026), sửa vào phiếu và hướng dẫn:**
    - "Lệch 0° / 45° / 65°" là góc giữa tia nắng và pháp tuyến mặt tấm; mốc 0° là tư thế vuông góc mặt trời (bóng bút dựng theo pháp tuyến chỉ còn một chấm). Bóng bút dài bằng bút là 45° (còn khoảng cos 45° ≈ 70 % nắng), dài khoảng 2,1 lần bút là 65° (khoảng 42 %). Ghi tư thế vuông góc là "lệch 0°", không ghi "90°".
    - Ô "Góc nghiêng" chỉ dùng cho góc tấm so với mặt đất (nằm phẳng 0°, dựng đứng 90°), đo bằng điện thoại đặt trên khung. Giữa trưa tháng 12 ở TP.HCM mặt trời cao khoảng 56°, nên tấm vuông góc nắng nghiêng khoảng 34° so với mặt đất, quay về hướng nam.

- [ ] Hỏi thầy phạm vi đo khi mở bộ sạc: chỉ phía PV, thêm phía pin, hay cả trạng thái bên trong (giai đoạn sạc, lúc đóng ngắt PWM). Đã đưa vào câu 3 slide câu hỏi.

- [x] Kiểu bộ sạc: **PWM**; ngưỡng sạc B01 axit-chì 14,3 V, B02 Li-ion 12,7 V, B03 LiFePO4 14,6 V (29/10/2026).
- [x] Thông số ST-S1230 theo trang bán hàng (chưa có datasheet hãng, 29/10/2026): 12/24 V tự nhận, **30 A**, **áp PV tối đa 50 V** (dàn 3 × 3 V_oc ≈ 21,6 V theo nhãn; theo số đo thật khoảng 25,7 V với 3 × 3 và 34 V với 4 × 4 lúc mát, vẫn dưới 50 V), tự tiêu thụ ≤ 10 mA, USB 5 V/2 A. Axit-chì B01: sạc 14,3 V, float 13,7 V, ngắt tải 10,7 V, đóng lại 12,6 V. Nguồn: [hub360](https://hub360.cc/product/super-st-s1230-pwm-solar-charge-controller/), [acquyhaiphong](https://acquyhaiphong.vn/san-pham/bo-dieu-khien-sac-nang-luong-mat-troi-12v-24v-30a-suoer-st-s1230). Đối chiếu nhãn mặt sau khi có thể.
- [ ] Mô phỏng: thay V_pin cố định 13 V bằng dải 12,5–14,3 V (Pbat ở nhiều mức áp) cho mức 1, 2, 4.
- [ ] Lấy datasheet tấm TEKI 6 V/15 W, hoặc đo từng tấm ngoài nắng: V_oc, I_sc, và đường I–V (bằng tải điện tử hoặc biến trở). **Quan trọng nhất là Vmp và dáng đường cong lúc nóng** (07/12: sửa lại, trước ghi là V_oc; xem mục "Số đo tấm thật"). Ghi kèm nhiệt độ mặt sau tấm và bức xạ lúc đo để quy về 25 °C.
- [ ] Đo nhiệt độ tấm khi nắng (nhiệt kế hồng ngoại hoặc NTC dán mặt sau) để chốt NOCT thay cho giả thiết 45 °C trong `pv_thermal.m`.
- [x] Kiểm tra mỗi tấm đã có diode bypass sẵn chưa: **04/12/2026 nhóm báo tấm không có diode bypass.** Mô hình mô phỏng đang giả định mỗi tấm có bypass (0,52–0,55 V), nên cần chọn: thêm 9 diode Schottky (vd SS54, SB540; ≥ 5 A, ≥ 20 V), hoặc chạy lại mô phỏng không bypass. **Đã chốt 04/12: tự lắp 9 diode Schottky** (mua thêm dự phòng), giữ giả định có bypass trong mô phỏng; sau khi có diode thì chỉnh `Is_bp`, `n_bp` theo datasheet (Schottky khoảng 0,4–0,45 V ở 2,5 A, mô hình đang 0,55 V). Xem [05](05-thiet-ke-pcb.md).
- [ ] Xem nhãn pin XUPAI 6-DZF-20: dòng sạc tối đa, so với ~8 A dàn có thể đẩy vào qua PWM.
- [ ] Sửa `pvreconfig-sim/pv_module_params.m` (hàm `default_datasheet()`), rồi chạy lại mọi mức: `run_all`.
- [ ] Cập nhật bảng số trong [`docs/info/simulink-handoff-pv3x3.md`](../../info/simulink-handoff-pv3x3.md), README và các file `done/`.
- [ ] Đo hoặc ước lượng điện dung tấm (Cpv) cho mô phỏng quá độ ở mức 3.
- [ ] Chốt công suất tải (tải tĩnh).
