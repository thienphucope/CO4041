# Khảo sát tấm PV cho dàn 3 × 3 ngày 19/12/2026

Trong [sáu ứng viên tấm rời 9 V](#nơi-bán-và-giá-tham-khảo), **Hames HM15Wp-18M và HM10Wp-18M** có đủ Vmp, Imp, Voc và Isc do nhà bán công bố. Tại 13 V theo NOCT, mô phỏng cho mức tăng trung bình lần lượt **8,93% và 8,81%** so với TCT. Ưu tiên Hames 15 W để minh họa tác dụng đổi cấu hình và TEKI 20 W nếu cần giữ công suất sáng đều gần dàn 4 × 4. Tấm 18 W là phương án dự phòng cần xin tem.

**Vmp 9 V ở 25 °C là tiêu chí sàng lọc.** Với dàn 3 × 3 làm việc ở 12,5–14,3 V, nên kiểm tra xem khi nóng tấm còn cấp được bao nhiêu dòng ở [6,76 V và 7,41 V](#cách-sàng-lọc). Mức tăng còn phụ thuộc đường I–V và hình bóng che. Chưa có số đo của các tấm mới để chốt mua chín tấm cho [GĐ2](p10/HANDOFF.md).

**Kết luận cho GĐ2.** Với giả định tấm 9 V 20 W, ở 13 V theo NOCT, giữ TCT đạt trung bình 60,73 W. Chọn mã theo bóng che đạt 65,48 W, hơn 4,75 W tương ứng 7,82%. Không mã cố định nào đạt gần tối ưu trên cả 512 kiểu che. Tám mã đủ để đạt ít nhất 99,5% công suất tối ưu ở cả mười điều kiện mô phỏng. Kết quả này đủ để ưu tiên thử mẫu 3 × 3. [P10 và kết quả 4 × 4 của GĐ1](../info/ket-qua-mo-phong-4x4.md) vẫn là mốc đối chiếu.

[Nguồn mua](#nơi-bán-và-giá-tham-khảo) · [Tấm rời 9 V 18 W và các nguồn bổ sung](#khảo-sát-bổ-sung-trên-sàn-việt-nam) · [Điều kiện điện áp](#cách-sàng-lọc) · [Mã cố định](#so-sánh-với-mã-cố-định-tốt-nhất) · [Tám mã đề xuất](#tập-mã-cho-lượt-quét-ngắn) · [Đối chiếu hai dàn](#đối-chiếu-hai-dàn) · [Nội dung hỏi shop](#nội-dung-hỏi-shop)

## Nơi bán và giá tham khảo

Giá tại thời điểm khảo sát 19/12/2026, đơn vị đồng, chưa tính vận chuyển. Giá chín tấm bằng chín lần đơn giá và chưa gồm PCB, linh kiện hay công lắp. Shopee và Lazada được tra qua kết quả tìm kiếm đã lập chỉ mục. Giá theo phân loại, tồn kho chín tấm cùng lô và khả năng cấp tài liệu kỹ thuật đều cần xác nhận lại.

### Sáu ứng viên tấm rời 9 V

Hai mẫu Hames có thông số để chạy mô hình riêng. Với bốn mẫu còn lại, cột cuối chỉ nêu [kịch bản giả định cùng công suất](../../pvreconfig-sim/results/screen_3x3_9v_supplement.csv) nếu 9 V đúng là Vmp và đường I–V có dạng như [bộ 20 W và 25 W](../../pvreconfig-sim/results/screen_3x3_9v.csv). Mức tăng là trung bình các tỉ lệ trên 512 mẫu ở 13 V theo NOCT, so với TCT của chính dàn đó.

| Tấm và nguồn | Giá một tấm | Giá chín tấm | Dữ liệu nguồn và mức tăng mô phỏng |
|---|---:|---:|---|
| [Hames HM15Wp-18M 15 W · Điện Chuẩn](https://dienchuan.vn/tam-pin-nang-luong-mat-troi-mono-15w-9v-hames-hm15wp-18) | 190.000 | 1.710.000 | Vmp 9 V, Imp 1,70 A, Voc 11,3 V, Isc 2,12 A. **+8,93%** theo bộ số của shop. |
| [Hames HM10Wp-18M 10 W · Điện Chuẩn](https://dienchuan.vn/tam-pin-nang-luong-mat-troi-mono-10w-9v-hames-hm10wp-18) · [Shopee 159.600 đ](https://shopee.vn/product/46942130/25792357090) | 150.000 | 1.350.000 | Vmp 9 V, Imp 1,12 A, Voc 10,8 V, Isc 1,35 A. **+8,81%** theo bộ số của shop. |
| TEKI 20 W · [Shopee, chọn 20 W](https://shopee.vn/product/1029550180/25384355728) · [Lazada, tìm “Mono Solar Panel 9V 20W 35X45Cm”](https://www.lazada.vn/tag/t%E1%BA%A5m-pin-m%E1%BA%B7t-tr%E1%BB%9Di-6v-50w/) | 179.550 | 1.615.950 | 35 × 45 cm. Giá của TEKI STORE trên Lazada. Kịch bản giả định 20 W cho +8,27%. |
| Tấm quạt 18 W · [Cuộc Sống Xanh trên Shopee](https://shopee.vn/product/1412343289/44256823729) · [đối chiếu Lazada](#khảo-sát-bổ-sung-trên-sàn-việt-nam) | 243.000 / 250.000 | 2.187.000 / 2.250.000 | Giá tin gộp, chưa xác nhận riêng 9 V. Kịch bản giả định 18 W cho +8,28%. |
| TEKI 15 W · [Shopee, chọn 15 W](https://shopee.vn/product/1029550180/25384355728) · [Mô tả Lazada](https://www.lazada.vn/videodetail/?video_id=8000149826339) | Chưa tách giá | Chưa rõ | 35 × 35 cm, Imp 1,67 A. Thiếu Voc và Isc. Kịch bản giả định 15 W cho +8,28%. |
| [TEKI 25 W · Shopee](https://shopee.vn/product/1029550180/18883099046) | 360.000–415.000 | 3.240.000–3.735.000 | 35 × 53 cm, giá của tin có bốn phân loại. Kịch bản giả định 25 W cho +8,27%. |

Điện Chuẩn hiển thị hai giá khác nhau trên mỗi trang. Bảng dùng giá ở phần đặt hàng. Phần mô tả ghi 250.000 đ cho 15 W và 190.000 đ cho 10 W. Mức 134.100 đ sau voucher của tin TEKI gộp 12 phân loại chưa gắn được với mức công suất cụ thể. Chưa kiểm chứng được Voc, Isc và Imp của TEKI 20 W và 25 W từ trang sản phẩm. Chưa tìm thấy đường I–V và hệ số nhiệt từ hãng cho các mã TEKI và Hames trên.

### Các mẫu khác đã rà và tấm đối chứng

Giữ các đường dẫn này để tra lại khi có ảnh tem hoặc thông tin mới. Tin gộp nhiều phân loại có thể hiển thị giá phụ kiện. Mức giá của tin gộp không dùng để tính ngân sách chín tấm.

| Mẫu và nguồn | Kết quả khảo sát |
|---|---|
| [TEKI 6 V 15 W, tấm đang dùng](https://shopee.vn/product/1029550180/20894545104) · [Thông tin ban đầu](../info/qa2.md) | Đối chứng. Nhãn 6 V, 2,5 A, Voc 7,2 V, Isc 2,7 A. Khi mô phỏng dùng [đường khớp từ số đo](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md). |
| [Tấm 6 V hoặc 9 V 15 W, nganphuc_26 trên Shopee](https://shopee.vn/product/1836531109/47512839848) | Tin có năm phân loại, giá 48.710–197.915 đ. Chưa rõ mã tấm 9 V và giá của riêng tấm. |
| [Tấm 9 V 15 W kèm quạt DC trên Shopee](https://shopee.vn/product/442662939/42650873530) · [Mô tả Lazada](https://www.lazada.vn/videodetail/?video_id=30145356933) | Chưa xác nhận có bán tấm riêng và đầu ra chưa qua điều áp. |
| SunTek SP-P 20 W · [Cửa Hàng Dụng Cụ](https://cuahangdungcu.vn/san-pham/tam-pin-nang-luong-mat-troi-sp-p-20w) · [Tiki](https://tiki.vn/tam-pin-nang-luong-mat-troi-suntek-sp-p-20w-p8824131.html?spid=8824132) | Trang đầu ghi 589.000 đ/tấm, Voc 7,2 V, Isc 2,75 A. Vmp 6 V × Imp 2,5 A chỉ bằng 15 W. Chờ xác minh nhãn. Chưa xác nhận lại tình trạng trên Tiki. |
| [LK Solar 6 V 40 W trên Tiki](https://tiki.vn/tang-day-5m-tam-pin-nang-luong-mat-troi-mono-40w-6v-dung-cho-den-nang-luong-mat-troi-p208588460.html) · [TEKI 6 V 20 W trên Lazada](https://www.lazada.vn/videodetail/?video_id=8000149826368) | Tăng công suất danh định ở 6 V chưa giải quyết được yêu cầu điện áp của hai tấm sáng khi bypass. |
| [Poly 10 W](https://www.lazada.vn/products/tam-pin-nang-luong-mat-troi-10w-polycrystalline-i102599286.html) · [Mono mini 10/20 W trên Lazada](https://www.lazada.vn/products/10w20w-bang-tam-thu-nang-luong-mat-troi-mini-mono-dien-nang-luong-mat-troi-di-dong-bang-dieu-khien-cho-xe-pin-sac-xe-hoi-ngoai-troi-cung-cap-pin-i2330212011.html) | Hai trang chưa truy cập được khi kiểm lại. Chưa rõ Vmp, Voc và mạch đầu ra. Giữ link để đối chiếu. |
| [TEKI 18 V 20 W](https://www.lazada.vn/videodetail/?video_id=30247568927) · [Các mẫu mini ICO](https://banlinhkien.com/pin-nang-luong-mat-troi-mini-nao-dang-hot-nhat-tai-banlinhkien-n67139.html) | Nếu Vmp là 18 V, ba tấm nối tiếp có Vmp 54 V, vượt mốc đầu vào dưới 50 V của catalogue Suoer. Các mẫu mini 9 V 1,5 W và 6 V 1,8 W có công suất quá thấp cho mục tiêu so sánh với dàn hiện tại. |

## Khảo sát bổ sung trên sàn Việt Nam

**Ưu tiên hỏi tấm rời 9 V 18 W của Cuộc Sống Xanh.** Đây là ứng viên mới có tin bán riêng tấm rõ nhất sau khi loại các mẫu ở trên. Hai sàn có cùng cặp phân loại nên tạm tính là một ứng viên. Chưa có ảnh tem để xác định nhà sản xuất. Giá bên dưới lấy từ nội dung công khai được lập chỉ mục. Chưa xác nhận được giá khi chọn đúng bản 9 V, số lượng cùng lô hoặc phí giao hàng.

| Tin bán tấm cho quạt | Giá hiển thị | Nếu cả chín tấm cùng đơn giá |
|---|---:|---:|
| [Shopee · Cuộc Sống Xanh, Hà Nội · 44256823729](https://shopee.vn/product/1412343289/44256823729) | 243.000 đ sau voucher | 2.187.000 đ |
| [Lazada · Năng Lượng Sạch - Năng Lượng Mặt Trời](https://www.lazada.vn/tag/t%E1%BA%A5m-pin-n%C4%83ng-l%C6%B0%E1%BB%A3ng-m%E1%BA%B7t-tr%E1%BB%9Di-18v/) · tìm “Solar Fan Panels 18W/9V and 20W/16V” trong danh sách | 250.000 đ | 2.250.000 đ |

Tin gộp **18 W / 9 V** và **20 W / 16 V**. Chỉ xét bản đầu. Nếu 9 V là Vmp và công suất đúng 18 W thì Imp suy ra là 2,00 A. Ở 13 V khi sáng đều, cần biết dòng tại 4,33 V/tấm để so với mốc 2,34 A mỗi nhánh của dàn cũ. Khi một tấm được bypass, cần biết dòng lúc nóng ở 6,76–7,41 V. Không thể suy các dòng này từ Imp. Chưa có cơ sở thay thông số của tấm 18 W vào kết quả mô phỏng 20 W.

> Shop cho mình xin ảnh tem mặt sau và đầu dây của riêng tấm 18 W 9 V được không? Mình cần biết 9 V là Vmp hay Voc, các trị số Vmp, Imp, Voc, Isc và đầu dây có qua mạch ổn áp hay không. Shop báo giúp giá một tấm mẫu và giá chín tấm cùng lô, chưa tính voucher, kèm kích thước tấm nhé.

### Nguồn hỏi mua tấm thay thế và các tin đã lọc

Ba mẫu quạt dùng tấm 20 W dưới đây là nguồn hỏi thêm ngoài sáu ứng viên. 9 V là điện áp ghi cho tấm đi kèm. Chưa xác nhận Vmp hoặc mã tấm để tính mức tăng riêng.

| Nguồn | Kết quả đối chiếu |
|---|---|
| [TP Solar TP.QD11.25](https://www.tpsolar.vn/quat-dung-nang-luong-mat-troi-tp-solar-qd11) và [KITAWA KQ15.20](https://kitawa.vn/quat-treo-tuong-nang-luong-mat-troi-20w-kitawa-thong-minh-kq15-20) · [kích thước trên META](https://meta.vn/quat-treo-tuong-nang-luong-mat-troi-kitawa-kq15-20-p122746) | Tấm mono 9 V 20 W, 35 × 40 cm. Cả hai là bộ quạt. Có thể hỏi tấm thay thế theo mã quạt. Chưa biết hai hãng có dùng chung tấm hay bán lẻ. |
| [Rovano RQL-T218](https://rovano.vn/quat-nang-luong-mat-troi/quat-nang-luong-mat-troi-rql-t218.html) | Tấm poly 9 V 20 W, 35 × 40 × 1,7 cm. Chưa có giá tấm rời. |
| [SunTek SP-P 35 W tại Cửa Hàng Dụng Cụ](https://cuahangdungcu.vn/san-pham/tam-pin-nang-luong-mat-troi-sp-p-35w) | Ngoài sàn, 849.000 đ/tấm, 7.641.000 đ cho chín tấm. Voc 12 V, Isc 3,31 A. Vmp 10 V × Imp 3,01 A chỉ ra 30,1 W. Chờ ảnh tem xác nhận trước khi mô phỏng. |
| [SunTek SP-P 40 W](https://suntek.com.vn/tam-pin-nang-luong-mat-troi-suntek-sp-p-40w6v-dp480.html) | Loại khỏi danh sách ngắn. Trang hãng ghi Voc 6 V thấp hơn Vmp 10 V và phần đóng gói lại ghi SP-P 35 W. |
| [Shopee · Linh kiện điện tử Hưng Yên](https://shopee.vn/product/119714962/29476222939) · [bảng phân loại của shop](https://linhkiendientuhungyen.com/san-pham/tam-pin-nang-luong-mat-troi-3v-5v-6v-10v-12v-dc/) | Bản AK150X125 ghi 10 V 300 mA, chỉ khoảng 3 W theo tích hai số. |

Chưa tìm được tin tấm rời phù hợp khác có thể kiểm tra trên Tiki, TikTok Shop và Chợ Tốt. Các bộ quạt chưa có giá tấm rời và các tin 9 V qua cổng USB không tính vào dự toán.

## Cách sàng lọc

Giả sử Suoer làm việc kiểu [PWM](https://www.victronenergy.com/upload/documents/Technical-Information-Which-solar-charge-controller-PWM-or-MPPT.pdf#page=1). Khi dẫn, điện áp dàn gần điện áp bình. Các phép tính dưới đây bỏ qua sụt áp dây, khóa và bộ sạc, trừ diode bypass khi có ghi rõ.

| Điện áp dàn | Điện áp mỗi tấm khi ba tấm sáng đều | Điện áp mỗi tấm sáng khi một tấm được bypass trong chuỗi SP |
|---:|---:|---:|
| 12,5 V | 4,17 V | 6,51 V |
| 13,0 V | 4,33 V | 6,76 V |
| 14,3 V | 4,77 V | 7,41 V |

Cột cuối lấy (V dàn + 0,52 V) / 2 theo [giả định cũ của nhóm](../progress/undone/03-xac-nhan-thong-so.md#voc-và-nhiệt-độ-tấm-quyết-định-kết-luận-ở-13-v-30102026). Sụt áp diode thực phụ thuộc dòng và nhiệt độ. Đây là một ca SP cụ thể. Với che một phần, diode có thể chưa dẫn. Để đánh giá lợi ích tái cấu hình cần so cả 16 mã với TCT trên cùng kiểu che.

### Vmp bao nhiêu thì đổi cấu hình có lợi?

Ở 14,3 V, nếu hai tấm sáng giống nhau có **Vmp nóng ≥ 7,41 V** thì điểm làm việc ước tính còn ở phía dòng lớn của đường I–V, nơi mỗi tấm thường cấp được ít nhất Imp nóng. Ở 13 V, mốc tương ứng là **6,76 V**. Các bộ Vmp 9 V ở 25 °C cho Vmp nóng 7,62–7,70 V ở 61,25 °C, dư 0,21–0,29 V mỗi tấm ở đầu trên dải điện áp, trước các sụt áp bổ sung.

Mốc này giúp kiểm tra khả năng giữ dòng khi bypass. **Không có một ngưỡng Vmp đảm bảo tăng công suất.** Các tấm nối tiếp phải mang cùng dòng và các nhánh song song phải có cùng điện áp ở đầu nối chung, như [Sandia PVPMC giải thích về tổn thất do chênh lệch đặc tính](https://pvpmc.sandia.gov/modeling-guide/3-dc-array-iv/mismatch-losses/). Đổi mã có lợi khi nó làm dòng tổng ở cùng điện áp lớn hơn dòng của TCT. Khi sáng đều, cả 16 mã cho cùng công suất trong mô hình. Ngược lại, ca thử 8 V 16 W chỉ còn Vmp nóng 6,68 V vẫn tăng trung bình 7,91% ở 13 V. Mức tăng ròng ngoài trời còn phải trừ điện năng quét và tổn hao mạch.

- **Giữ công suất sáng đều.** [Simulink 4 × 4](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv) cho 91,365 W ở 13 V theo NOCT. Dàn 3 × 3 cần 91,365 / (13 × 3) ≈ 2,34 A mỗi nhánh ở 4,33 V/tấm để ngang mốc này. Đây là mốc so sánh tùy mục tiêu. Dàn có thể tăng phần trăm so với TCT riêng mà vẫn thu ít W hơn dàn 4 × 4.
- **Hames 15 W.** Ngay cả khi lấy Isc công bố làm trần dòng ở điều kiện công bố, 13 × 3 × 2,12 ≈ 82,68 W. Điều kiện đó chưa chắc trùng NOCT. Mẫu này phù hợp hơn để khảo sát bóng che.
- **TEKI 20 và 25 W.** Nếu 9 V là Vmp, Imp suy ra lần lượt là 2,22 và 2,78 A. Dòng ở 4,33 V và 7,41 V còn thiếu. Cùng [thương hiệu với tấm 6 V đang dùng](../info/qa3.md), cần kiểm chứng chất lượng bằng đường đo. [Tấm hiện tại](../../panel-characteristics/README.md) từng cho kết quả khác nhãn.
- **Điện áp hở mạch.** Ba tấm Hames 15 W nối tiếp có Voc theo công bố là 33,9 V. [Catalogue Suoer, trang 13](https://chinasuoer.com/upload/soft/2023%20catalogue/2023-New-Inverter-Charger-catalogue.pdf#page=13) ghi dưới 50 V. Cần xác nhận đúng phiên bản sạc, Voc lạnh, dung sai và [giới hạn dòng nạp của bình](4x4-phan-tich-phase-1.md#điều-kiện-ghép-suoer-và-bình) trước khi ghép dàn.

## Kết quả MATLAB cho dàn 3 × 3

[Chương trình MATLAB](../../pvreconfig-sim/grid/screen_3x3_9v.m) quét đủ 16 mã của bốn khóa ngang cho 512 mẫu sáng/che, kể cả sáng đều. Mỗi mẫu có cùng trọng số. Mức tăng là trung bình của 100 × (P tốt nhất / P TCT − 1). Bảng dùng NOCT 45 °C, không khí 30 °C, tấm sáng 61,25 °C ở 1.000 W/m² và tấm che 39,375 °C ở 300 W/m² theo quy ước mô hình.

[Bảng gốc](../../pvreconfig-sim/results/screen_3x3_9v.csv) gồm bảy bộ tham số, hai chế độ nhiệt và năm điện áp. [Lượt bổ sung](../../pvreconfig-sim/results/screen_3x3_9v_supplement.csv) dùng cùng thuật toán với hai giả định 15 W, 18 W và một bộ 20 W đối chiếu. Cả mười dòng 20 W khớp bảng gốc. Để tái lập trong bản sao của chương trình, thay hai dòng Hames bằng `'assumed15', panel(9,15/9,10.8,1.80)` và `'assumed18', panel(9,2,10.8,2.16)`, lặp `for k = [2 3 4]` và lưu vào thư mục kết quả riêng.

| Bộ tham số | Vmp nóng | P sáng đều 13 V | Tăng ở 12,5 V | Tăng ở 13 V | Tăng ở 14,3 V | Số mẫu tăng trên 5% ở 13 V |
|---|---:|---:|---:|---:|---:|---:|
| Tấm 6 V hiện tại, khớp số đo | 5,06 V | 63,18 W | 0,90% | 0,37% | 0,00% | 12/512 |
| Hames 9 V 10 W, theo nhà bán | 7,64 V | 50,44 W | 8,77% | 8,81% | 8,83% | 136/512 |
| Hames 9 V 15 W, theo nhà bán | 7,70 V | 78,08 W | 8,88% | 8,93% | 8,97% | 221/512 |
| Giả định 9 V 15 W | 7,62 V | 71,00 W | 8,34% | 8,28% | 7,97% | 111/512 |
| Giả định 9 V 18 W | 7,62 V | 85,20 W | 8,33% | 8,28% | 7,97% | 111/512 |
| Giả định 9 V 20 W | 7,62 V | 94,67 W | 8,33% | 8,27% | 7,96% | 111/512 |
| Giả định 9 V 25 W | 7,62 V | 118,34 W | 8,33% | 8,27% | 7,96% | 111/512 |
| Thử độ nhạy 8 V 16 W | 6,68 V | 89,77 W | 8,12% | 7,91% | 7,09% | 210/512 |
| Thử Voc 10 V, Vmp 8,25 V | 6,80 V | 94,23 W | 7,96% | 7,74% | 6,85% | 157/512 |

**Ý nghĩa ở 13 V.** Khi một tấm được bypass trong chuỗi SP, hai tấm sáng cần khoảng 6,76 V mỗi tấm. Tại điện áp này, mô hình cho 0,71 A với tấm cũ, 1,88 A với Hames 15 W và 2,37 A với kịch bản 20 W. Khi bình lên 14,3 V, điểm cần xét là 7,41 V. Kịch bản 20 W vẫn cho 2,27 A nhưng Vmp nóng chỉ còn cao hơn điểm này 0,21 V. Cần kiểm thêm sụt áp và nhiệt độ thực.

**Ca che tấm giữa ở 13 V.** Hames 15 W tăng từ 73,60 lên 76,53 W (+3,98%). Kịch bản 20 W tăng từ 92,46 lên 93,90 W (+1,55%). Mức tăng trung bình 8,27% của kịch bản 20 W gồm cả các mẫu tăng tới 43,60%. Chỉ 21,7% số mẫu vượt 5%. Khi chọn ca demo cần xét hình dạng bóng che.

### So sánh với mã cố định tốt nhất

Tại 13 V theo NOCT, với mỗi bộ tham số, chọn một mã cố định có công suất trung bình cao nhất trên 512 kiểu che. Sau đó so với cách chọn mã tốt nhất riêng cho từng kiểu. Cột cuối tính bằng tỉ số hai công suất trung bình trừ 1. Các giá trị được làm tròn sau khi tính.

| Tấm hoặc giả định | Mã cố định tốt nhất | Giữ mã đó (W) | Chọn theo bóng (W) | Tăng so với mã cố định |
|---|---|---:|---:|---:|
| Tấm 6 V hiện tại | 15 (TCT) | 30,79 | 30,88 | 0,31% |
| Hames 9 V 10 W | 5 và 10 | 31,32 | 33,98 | 8,49% |
| Hames 9 V 15 W | 0 (SP) | 48,13 | 52,25 | 8,55% |
| Giả định 9 V 15 W | 15 (TCT) | 45,55 | 49,11 | 7,82% |
| Giả định 9 V 18 W | 15 (TCT) | 54,66 | 58,93 | 7,82% |
| Giả định 9 V 20 W | 15 (TCT) | 60,73 | 65,48 | 7,82% |
| Giả định 9 V 25 W | 15 (TCT) | 75,92 | 81,85 | 7,82% |
| Thử độ nhạy 8 V 16 W | 3 và 12 | 53,78 | 58,07 | 7,99% |
| Thử Voc 10 V | 15 (TCT) | 58,91 | 63,38 | 7,59% |

Tăng công suất danh định từ 20 W lên 25 W trong mô hình làm tăng số watt thu được. Mức tăng tương đối do đổi mã gần như giữ nguyên vì hai giả định dùng cùng Vmp, Voc và tỉ số Imp/Isc. Hames 15 W có nhiều kiểu tăng trên 5% hơn, phù hợp khi cần minh họa sự khác biệt giữa các cấu hình.

### Có mã cố định nào chiếm ưu thế không?

[Bảng đủ 16 mã](../../pvreconfig-sim/results/fixed_3x3_9v.csv) đếm cả trường hợp đồng hạng. Ở 13 V theo NOCT, với kịch bản 9 V 20 W, TCT cho công suất trung bình cao nhất nhưng chỉ đứng đầu hoặc đồng hạng ở 114/512 mẫu. Mã 3 và 12 đứng đầu hoặc đồng hạng ở 137/512 mẫu mỗi mã. Cả hai thấp hơn TCT khoảng 0,013 W tính theo trung bình. Từng mẫu có thể chọn mã khác hẳn.

Bốn bit theo thứ tự S11, S12, S21, S22, đọc từ trái sang phải theo [quy ước MATLAB](../../pvreconfig-sim/grid/pv_grid_code2sm.m). Bit 1 đóng khóa. Các mã có cùng số liệu được gộp thành một hàng. Mỗi số đếm áp dụng cho **từng mã** trong hàng. Cột đứng đầu tính cả đồng hạng với sai khác dưới 10⁻⁷ W, nên tổng có thể vượt 512.

| Mã thập phân | Mã nhị phân | Trung bình (W) | Đứng đầu | Đứng đầu duy nhất | Đạt ≥99,5% tối ưu |
|---|---|---:|---:|---:|---:|
| 0 (SP) | 0000 | 60,440 | 128 | 40 | 173 |
| 1, 2, 4, 8 | 0001, 0010, 0100, 1000 | 60,569 | 81 | 11 | 214 |
| 3, 12 | 0011, 1100 | 60,721 | 137 | 34 | 318 |
| 5, 10 | 0101, 1010 | 60,602 | 65 | 0 | 214 |
| 6 (HC), 9 (BL) | 0110, 1001 | 60,658 | 40 | 11 | 244 |
| 7, 11, 13, 14 | 0111, 1011, 1101, 1110 | 60,722 | 80 | 0 | 279 |
| 15 (TCT) | 1111 | 60,734 | 114 | 28 | 281 |

Mã 3 và 12 đạt gần tối ưu thường xuyên nhất, nhưng mỗi mã vẫn cách tối ưu hơn 0,5% ở 194 kiểu che. Nếu chỉ so trung bình các mã cố định, chênh lệch lớn nhất chỉ là 0,294 W. Lợi ích xuất hiện khi chọn mã theo vị trí bóng.

### Tập mã cho lượt quét ngắn

| Lựa chọn, 9 V 20 W ở 13 V theo NOCT | Công suất trung bình | Số mẫu đạt ít nhất 99,5% tối ưu |
|---|---:|---:|
| Giữ SP (0) | 60,44 W | 173/512 |
| Giữ mã 3 hoặc giữ mã 12 | 60,72 W | 318/512 |
| Giữ TCT (15) | 60,73 W | 281/512 |
| Chọn giữa SP và TCT | 63,94 W | 386/512 |
| Chọn giữa SP, HC, BL, TCT | 64,90 W | 453/512 |
| Chọn trong 7 mã 0, 3, 5, 6, 9, 10, 12 | 65,47 W | 512/512 |
| Chọn trong cả 16 mã | 65,48 W | 512/512 |

**Hai cách tính mức tăng.** Tại 13 V theo NOCT, trung bình các tỉ lệ tăng so với TCT là 8,27%. Nếu cộng công suất trước rồi so, mức tăng là 65,482 / 60,734 − 1 ≈ 7,82%. Với Hames 15 W, SP đứng đầu về trung bình ở 13 V với 48,132 W, sát mã 1 ở 48,1319 W. Chọn theo bóng đạt 52,247 W, tăng 8,55% theo tỉ số hai trung bình. Với tấm cũ 6 V, TCT đã đạt ít nhất 99,5% tối ưu ở 458/512 mẫu, chọn lại mã chỉ tăng 0,31% theo cùng phép tính.

**Tập chung đề xuất cho giả định 20 W** gồm `0000`, `0011`, `0101`, `0110`, `1001`, `1010`, `1100`, `1111`.

| Nhiệt độ | Điện áp dàn đã thử | Số mã tối thiểu | Một tập đạt ≥99,5% trên cả 512 mẫu |
|---|---|---:|---|
| 25 °C | 12,5 / 13 / 13,5 / 14 / 14,3 V | 6 | 0, 3, 5, 6, 10, 12 |
| NOCT | 12,5 / 13 / 13,5 V | 7 | 0, 3, 5, 6, 9, 10, 12 |
| NOCT | 14 / 14,3 V | 8 | 0, 3, 5, 6, 9, 10, 12, 15 |

[Kết quả xét tập con](../../pvreconfig-sim/results/subsets_3x3_9v.csv) dùng phép duyệt theo số mã tăng dần. Với kịch bản 20 W, thêm TCT vào bảy mã trên được tập 0, 3, 5, 6, 9, 10, 12, 15. Tập này chứa một tập tối thiểu của từng điểm thử, nên đạt ít nhất 99,5% tối ưu cho cả 512 mẫu ở 12,5 / 13 / 13,5 / 14 / 14,3 V theo NOCT và 25 °C. Ở 14 V và 14,3 V theo NOCT cần ít nhất tám mã. Hames 15 W cần 12 mã ở 13 V theo NOCT. Cần kiểm lại tập mã khi có đường đo, bóng không đồng đều hoặc tổn hao khóa.

### Đối chiếu hai dàn

| Tiêu chí | 3 × 3 dùng giả định 9 V 20 W | 4 × 4 dùng tấm hiện tại |
|---|---:|---:|
| Tấm PV | 9 | 16 |
| Khóa ngang | 4 | 9 |
| MOSFET / VOM1271T / diode bypass | 8 / 4 / 9 | 18 / 9 / 16 |
| Số mã nếu quét hết | 16 | 512 |
| Công suất sáng đều ở 13 V theo NOCT | 94,67 W | 91,37 W |
| Trung bình mức tăng so với TCT ở 13 V theo NOCT | 8,27% | 8,38% |
| Tỉ lệ mẫu tăng trên 5% ở 13 V theo NOCT | 21,7% | 66,5% |
| Trung bình mức tăng so với TCT ở 13 V, 25 °C | 8,41% | 10,06% |

Bảng đếm linh kiện 3 × 3 theo giả định giữ kiến trúc [P10](p10/README.md), mỗi khóa dùng hai MOSFET và một VOM1271T, mỗi tấm có một diode bypass. Quét đủ 16 mã trên dàn 3 × 3 chỉ cần thử 1/32 số mã của dàn 4 × 4. Thời gian thực còn phụ thuộc thời gian ổn định, cửa sổ đo và số lần đo TCT. Cần lập lại sơ đồ, bố trí và dự toán cho bốn khóa.

[Số liệu 4 × 4](../info/ket-qua-mo-phong-4x4.md) dùng 65.506 kiểu sau khi loại các mẫu hiển nhiên. Công suất sáng đều lấy từ [Simulink](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv). Trước khi chọn phần cứng, cần áp cùng hình bóng và điều kiện nhiệt lên hai dàn, so công suất, chi phí và Wh ròng sau khi trừ quét. Các phần trăm trên thuộc tập che riêng của từng dàn.

### Giả định và giới hạn

- Voc là điện áp khi dòng bằng 0. Trong chuỗi SP có một tấm đang được bypass, điều kiện cấp dòng I là tổng điện áp **tại dòng I** của hai tấm sáng đủ bù điện áp bình và sụt áp trên đường dẫn. Chỉ cần cấp được dòng dương để có công suất, còn duy trì gần Imp là yêu cầu cao hơn. Khi tấm che vẫn phát dòng hoặc khi có khóa ngang đóng, điện áp có thể phân bố khác.
- Trường hợp Voc đúng 10 V cần phân biệt với 10,8 V. Với 18 cell, n = 1,3, Isc 2,4 A và nhiệt độ 25 °C, ngay cả giới hạn lý tưởng Rs = 0, Rsh vô hạn của mô hình cũng chỉ cho 1,945 A ở 9 V, dưới 20/9 A. Vì thế không gán bộ 9 V, 10 V, 20 W này cho sản phẩm thật. Kịch bản riêng `voc10test` dùng Vmp 8,25 V, Imp 2,2 A, Voc 10 V và Isc 2,4 A để thử độ nhạy.
- Hames dùng bốn số do nhà bán đăng ở bảng nguồn mua, coi là số ở 25 °C. Với bốn kịch bản 15, 18, 20 và 25 W, giả sử cùng tỉ số Vmp/Voc và Imp/Isc như [nhãn 6 V ban đầu](../info/qa3.md). Suy ra Voc 10,8 V, Isc lần lượt 1,80, 2,16, 2,40 và 3,00 A, Imp bằng Wp chia 9 V. Đây là lý do bốn mức tăng gần nhau dù công suất sáng đều khác nhau. Ca 16 W giảm Vmp xuống 8 V và Imp xuống 2 A, giữ Voc 10,8 V và Isc 2,40 A.
- Giả sử 18 cell nối tiếp cho các mẫu mới, dùng [mô hình một diode](../../pvreconfig-sim/common/pv_module_params.m) với n = 1,3, hệ số nhiệt Isc +0,05%/°C, bypass STPS10L60D, khóa lý tưởng. Mức sụt 0,52 V chỉ dùng để tính điểm kiểm dòng riêng. MATLAB giải mạng với diode phi tuyến. Chưa trừ chi phí quét và tổn hao phần cứng.
- [Bộ tham số cũ](../../pvreconfig-sim/common/pv_module_params.m) quy ước 1.000 W/m² là nắng trưa lúc đo. Chưa có phép đo bức xạ đồng thời để so công suất tuyệt đối của tấm cũ với tấm mới. Cũng không thể xếp hạng hai dàn chỉ theo trung bình 512 mẫu 3 × 3 và 65.506 mẫu 4 × 4 vì tập che khác nhau.
- Đã kiểm cân bằng dòng tại các nút, kiểm mọi mã cho cùng công suất khi sáng đều và đối chiếu 16 mã che tấm giữa với hàm tham chiếu riêng cho 3 × 3. Để chạy lại từ thư mục pvreconfig-sim, dùng `addpath grid; screen_3x3_9v();` trong MATLAB.

## Nội dung hỏi shop

> Bên mình cần 9 tấm cùng lô cho mô hình thí nghiệm. Shop cho xin giá tấm rời, ảnh tem mặt sau và hộp nối, mã nhà sản xuất, thông số Vmp, Imp, Voc, Isc cùng điều kiện đo được không ạ? Đầu ra có mạch ổn áp hoặc diode mắc sẵn không? Nếu có, xin shop gửi datasheet có đường I–V theo nhiệt độ và bức xạ, hệ số nhiệt Voc, Vmp, Isc, Pmax và NOCT. Shop có bán một tấm mẫu và giữ được tám tấm cùng lô không ạ?

Nếu thiếu tài liệu, ưu tiên kiểm một mẫu trước khi cân nhắc cả lô. Đo I–V lúc mát và khi tấm khoảng 55–65 °C, ghi bức xạ và nhiệt độ cùng lúc. Đối chiếu các điểm trong bảng khi sáng, sau đó đo thêm ở mức che tương ứng 300 W/m² của [mô phỏng GĐ1](../info/ket-qua-mo-phong-4x4.md). Chưa có kết quả đo thực tế của các mẫu mới.
