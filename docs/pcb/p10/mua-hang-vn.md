# Nguồn mua linh kiện P10 tại Việt Nam (khảo sát 17/12/2026)

Khảo sát dừng giữa chừng vì hết quota. Giá và tồn kho dưới đây đã thấy trên trang vào ngày 17/12/2026. Chỗ nào không xem được thì ghi "chưa xác minh". Quy đổi theo tỷ giá dự toán 26.000 đ/USD. Không gồm PCB, công hàn, VAT nhập khẩu và phí thông quan.

## 1. Tóm tắt

- **Mua toàn bộ trong nước: khoảng 3,27 triệu đ.** Nguồn gồm Thegioiic, icdayroi và jlc.com.vn (giao 2–3 tuần, phí ship 50.000 đ). Phương án này phải **thay STPS10L60D bằng MBR1060** vì trong nước không còn hàng STPS10L60D.
- **Phối hợp với DigiKey: khoảng 3,71 triệu đ**, gồm 650.000 đ phí ship DigiKey cho đơn dưới 150 USD. Giữ đúng 4 mã bán dẫn STP55NF06L, STPS10L60D, VOM1271T và 1.5KE43A.
- **Không có hàng trong nước:** STPS10L60D (jlc.com.vn hết hàng, các shop bán lẻ không có), 1.5KE43A (chỉ có biến thể 1.5KE43A-B ở jlc.com.vn), điện trở 180R 1206 1% (bán lẻ chỉ có loại 5%) và module INA228 R005 (Thegioiic hết hàng, không tìm thấy bản R005).
- **VOM1271T vẫn mua được.** jlc.com.vn còn 5.707 con, DigiKey còn 73.676 con. Không cần thay mã.
- **STP55NF06L:** DigiKey chỉ còn 25 con, jlc.com.vn còn 98. Hatech bán 16.000 đ, rẻ hơn giá đại lý nên rủi ro hàng giả cao.
- **Mã cần nhóm quyết:** MBR1060 thay STPS10L60D nếu mua thuần trong nước, và module INA228 có shunt khác R005.

## 2. Bảng chi tiết

Thegioiic: tồn kho lấy từ dữ liệu trang sản phẩm. icdayroi: trang không hiện tồn kho khi không chạy JS nên ghi "chưa xác minh". DigiKey: giá USD trên digikey.vn.

| Ref | Mã | SL cần | SL mua | Nguồn 1 | Nguồn 2 | Ghi chú |
|---|---|---:|---:|---|---|---|
| R112…R332 | 1,0k 1% 1206 | 9 | 1 gói | [icdayroi](https://icdayroi.com/dien-tro-1k-1206-1-goi-25-con), 6.000 đ/gói, tồn kho chưa xác minh | [banlinhkien](https://banlinhkien.com/tro-1206-1-1k-50c-p6650170.html), 6.000 đ/50 con, Còn hàng | Trang icdayroi ghi gói 25 con, kết quả tìm kiếm ghi 50 con |
| D50 | 1.5KE43A | 1 | 2 | [DigiKey](https://www.digikey.vn/en/products/detail/littelfuse-inc/1-5KE43A/688031), Littelfuse, 0,97 USD, còn 22.812 | [jlc.com.vn](https://jlc.com.vn/tim?q=1.5KE43A), 1.5KE43A-B Littelfuse, 32.300 đ, còn 500 | **HOLD.** Bán lẻ trong nước chỉ có 1.5KE39A và 1.5KE47A ([hatech](https://linhkienhatech.com/products/linh-kien-1-5ke47a-47v-1500w-do-201ad-diode-tvs), 3.000 đ) |
| C1 | 100nF 1206 | 1 | 10 | [Thegioiic IC7222](https://www.thegioiic.com/tu-gom-1206-100nf-0-1uf-50v), 50 V, 570 đ, còn 2.904, MOQ 10 | icdayroi, 4.000 đ/10 con | |
| RGA/RGB ×18 | 10R 1206 | 18 | 1 gói | [icdayroi](https://icdayroi.com/dien-tro-10-ohm-1206-1-goi-25-con), 1%, 6.000 đ/gói | [banlinhkien](https://banlinhkien.com/tro-1206-1-10r-50c-p6651967.html), 1%, 6.000 đ/50 con | |
| F1 | 15A 6×30 sứ + đế | 1 | 3 cầu chì + 5 đế | [Thegioiic IC11734](https://www.thegioiic.com/cau-chi-su-15a-6x30mm), 1.710 đ, còn 435. [Đế IC20074](https://www.thegioiic.com/de-cau-chi-6x30mm-han-pcb), 1.026 đ, còn 1.185, MOQ 5 | [hatech](https://linhkienhatech.com/products/10-cai-cau-chi-su-cam-15a-kich-thuoc-6x30mm), 30.000 đ/10 cầu chì sứ | **HOLD.** Chưa rõ IC20074 là một kẹp hay một cặp. Footprint PRELIM có 2 pad cách 26 mm, lỗ 1,7 mm. "Cầu chì ống" của icdayroi là ống thủy tinh |
| R111…R331 | 180R 1% 1206 | 9 | 20 | [jlc.com.vn](https://jlc.com.vn/tim?q=1206W4F1800T5E) 1206W4F1800T5E, 300 đ, còn 112.206 | [icdayroi](https://icdayroi.com/dien-tro-180-ohm-1206-5-goi-25-con), **5%**, 4.000 đ/50 con | Bán lẻ không có loại 1%. Thegioiic có mã 1% nhưng hết hàng |
| CGSA/CGSB ×18 | 1nF 1206 | 18 | 30 | [Thegioiic IC17953](https://www.thegioiic.com/tu-gom-1206-1nf-50v), 50 V, 456 đ, còn 777, MOQ 20, bội số 10 | [banlinhkien](https://banlinhkien.com/tu-1206-1021nf-10-50v-10c-p6650420.html), 4.000 đ/10 con, Còn hàng | |
| TP1–TP7 | Điểm đo | 7 | 0 | Không mua | | Pad đồng |
| J1, J2 | Socket 1×22 2,54 mm | 2 | 3 thanh 1×40 | [Thegioiic IC1328](https://www.thegioiic.com/hang-rao-cai-don-2-54mm-40-chan-1-hang-cao-11-8mm-xuyen-lo), 2.622 đ, còn 554 | [icdayroi](https://icdayroi.com/header-1x40-2-54mm-female), 2.000 đ | Cắt 22 chân, mỗi vết cắt mất 1 chân. Trang ghi "cao 11,8 mm", footprint ghi H8.5 |
| J3 | Socket 1×6 | 1 | lấy từ thanh 1×40 | Như J1 | [Thegioiic IC19198](https://www.thegioiic.com/hang-rao-cai-don-2-54mm-6-chan-1-hang-cao-11-8mm-xuyen-lo), 855 đ, MOQ 10 | |
| J11…J44 | KF301-2 | 16 | 18 | [Thegioiic IC7864](https://www.thegioiic.com/kf301-2-v-domino-2-chan-thang-5-08mm-300v-10a-han-pcb), 1.710 đ, còn 648 | [icdayroi](https://icdayroi.com/kf301-2p-5-0mm), 1.000 đ, ghi bước 5,0 mm | Kiểm chân cắm vừa lỗ 1,52 mm |
| J50, J51 | KF7.62-2 | 2 | 3 | [Thegioiic IC5404](https://www.thegioiic.com/kf7-62-2-terminal-khoi-han-pcb-2-cuc-20a-300v-7-62mm), 20 A, 1.824 đ, còn 7.134 | [banlinhkien](https://banlinhkien.com/con-2-kf7.622p-7.62mm-den-thang-p6649864.html), 2.000 đ. [icdayroi](https://icdayroi.com/domino-kf7-62-2p), 1.500 đ | Kiểm chân cắm vừa lỗ 1,65 mm |
| D111…D331 | LED đỏ 1206 | 9 | 20 | [Thegioiic IC5905](https://www.thegioiic.com/led-do-1206-dan-smd-trong-suot), 342 đ, còn 9.780, MOQ 20 | [icdayroi](https://icdayroi.com/led-mau-do-1206), 3.000 đ/10 con | Kiểm chiều chân K |
| H1–H4 | Lỗ M3 | 4 | 0 | Không mua | | |
| Q111…Q332 | STP55NF06L | 18 | 22 | [DigiKey](https://www.digikey.vn/en/products/detail/stmicroelectronics/STP55NF06L/1039551), 1,997 USD từ 10 con, **chỉ còn 25** | [jlc.com.vn](https://jlc.com.vn/tim?q=STP55NF06L), 64.600 đ từ 10 con, còn 98 | [hatech](https://linhkienhatech.com/products/mosfet-kenh-n-stp55nf06l-stp55nf06lfp-stb55nf06l-stb55nf06l-1-b55nf06l-60v-55a-moi-chinh-hang-100-check-gia) bán 16.000 đ, một tin ghi 5 mã, có cả FP và D²PAK. **Rủi ro hàng giả**. Findchips ghi element14 APAC còn 684, TME 787 |
| D11…D44 | STPS10L60D | 16 | 18 | [DigiKey](https://www.digikey.vn/en/products/detail/stmicroelectronics/STPS10L60D/1039596), 1,689 USD từ 10 con, còn 1.598 | [jlc.com.vn](https://jlc.com.vn/tim?q=STPS10L60D), 45.300 đ, **hết hàng** | Thay thế trong nước, cùng TO-220AC: MBR1060 ([hatech](https://linhkienhatech.com/products/linh-kien-b1060-mbr1060-diode-schottky-60v-10a-to-220-2) 7.000 đ, không rõ hãng; jlc.com.vn SMC 22.200 đ, còn 44; onsemi MBR1060G 87.000 đ, còn 64). VF cao hơn, chưa tra datasheet, phải tính lại nhiệt. Kiểm chân 1 = K/tab |
| NT1 | Net tie | 1 | 0 | Không mua | | Cầu đồng trên PCB |
| U11…U33 | VOM1271T | 9 | 11 | [DigiKey](https://www.digikey.vn/en/products/detail/vishay-semiconductor-opto-division/VOM1271T/3588700), 1,899 USD từ 10 con, còn 73.676 | [jlc.com.vn](https://jlc.com.vn/tim?q=VOM1271T), 72.600 đ từ 10 con, còn 5.707 | Không có ở shop bán lẻ. Findchips ghi element14 APAC còn 70.470. Phương án dự phòng TLP3906 (jlc.com.vn 54.600 đ, còn 9.657) **không thay trực tiếp được**: vỏ 4 chân SO6, chưa kiểm chân và footprint |
| — | ESP32-S3 N16R8 44 chân | 1 | 1 | [Thegioiic IC42459](https://www.thegioiic.com/esp32-s3-devkitc-n16r8-mach-phat-trien-wifi-bluetooth), 192.660 đ, còn 144 | [icdayroi](https://icdayroi.com/module-wifi-bluetooth-wroom-1-n16r8-esp32-s3-devkitc-1), 239.000 đ. [icdayroi bản Goouuu](https://icdayroi.com/esp32-s3-n16r8-devkitc-module-wifi-bluetooth-co-ipex), 259.000 đ | Không trang nào ghi khoảng cách hàng chân. P10 chỉ có vị trí 22,86 mm nên phải hỏi shop trước khi mua |
| — | Module INA228 R005 | 1 | 1 | [Thegioiic IC43553](https://www.thegioiic.com/ina228-cam-bien-dong-dien-dien-ap-10a), 241.680 đ, **hết hàng**, shunt chưa rõ | [Adafruit 5832](https://www.adafruit.com/product/5832), 14,95 USD, còn hàng, **shunt 15 mΩ** | Không tìm thấy bản R005. [done.land](https://done.land/components/power/measuringcurrent/viashunt/ina228/) ghi bản Trung Quốc thường là R002, R010 hoặc R100, có khi gắn chip INA226. Shunt rời [Bourns CRE2512-FZ-R005E-3](https://jlc.com.vn/tim?q=CRE2512-FZ-R005E-3) tại jlc.com.vn: 24.000 đ, còn 4.128 |

## 3. Kế hoạch mua đề xuất

| Đơn | Hàng | Tiền hàng | Giao, phí |
|---|---|---:|---|
| Thegioiic | KF301 ×18, KF7.62 ×3, header 1×40 ×3, LED ×20, 1nF ×30, 100nF ×10, cầu chì ×3, đế ×5, ESP32-S3 ×1 | 273.258 đ | Theo trang: hàng có sẵn gửi sau 8–12 giờ, phí ship báo khi nhận đơn. VAT 10% nếu lấy hóa đơn |
| icdayroi | 1k 1%, 10R 1%, 180R 5% | 16.000 đ | Theo trang: giao 1–5 ngày. Miễn phí ship từ 500.000 đ nếu chuyển khoản trước và hàng ≤ 0,5 kg |
| DigiKey (phương án B) | STP55NF06L ×22, STPS10L60D ×18, VOM1271T ×11, 1.5KE43A ×2 = 97,16 USD | 2.526.160 đ | digikey.vn ghi miễn phí ship từ 150 USD, dưới mức này DHL/FedEx/UPS quốc tế 25 USD. Thời gian về VN, VAT và phí thông quan chưa xác minh |
| jlc.com.vn (phương án A) | STP55NF06L ×22, VOM1271T ×11, 1.5KE43A-B ×2, MBR1060 SMC ×18, 180R 1% ×20 | 2.690.000 đ | Giao 2–3 tuần, ship 50.000 đ. Giá chỉ tham khảo, phải xin báo giá, chưa gồm VAT, không đổi trả |
| Module INA228 | Chưa có nguồn R005 | 241.680 đ (tạm tính theo giá Thegioiic) | Nhóm chọn loại shunt trước |

- **Phương án A, toàn bộ trong nước:** 80.598 + 12.000 + 2.690.000 + 434.340 (hai module) + 50.000 ship ≈ **3,27 triệu đ**. Phải dùng MBR1060 thay STPS10L60D. Hàng về đủ sau khoảng 2–3 tuần, phụ thuộc jlc.com.vn.
- **Phương án B, phối hợp DigiKey:** 80.598 + 16.000 + 2.526.160 + 434.340 + 650.000 ship ≈ **3,71 triệu đ**, chưa gồm VAT và phí thông quan. Đơn DigiKey cần đặt sớm vì STP55NF06L chỉ còn 25 con. Thời gian về chưa xác minh.
- Nếu thêm khoảng 53 USD linh kiện dự phòng để đơn DigiKey đạt 150 USD thì được miễn 25 USD phí ship.

## 4. Rủi ro và việc cần kiểm khi nhận hàng

- **STP55NF06L:** Tránh tin đăng gộp nhiều mã hoặc giá thấp hơn giá đại lý (DigiKey 1,10 USD ở mức 500 con). Kiểm chữ in, logo ST, vỏ TO-220 có tab kim loại, không phải FP. Đo VGS(th) và RDS(on) ở VGS = 5 V, so mức tối đa 20 mΩ trong datasheet ST.
- **VOM1271T:** Mua từ đại lý. Cấp IF = 10 mA, đo VOC ngõ ra, tối thiểu 7,8 V theo Vishay.
- **STPS10L60D hoặc MBR1060:** Kiểm chân 1 = K/tab theo footprint TO220AC. Đo VF ở vài ampe.
- **1.5KE43A và F1:** Vẫn HOLD. Phân biệt cầu chì sứ với ống thủy tinh. Đặt đế lên bản in 1:1 để kiểm khoảng 26 mm.
- **ESP32-S3:** Kiểm khoảng cách hàng chân 22,86 mm, hai cổng USB-C và chữ N16R8 trên module.
- **INA228:** Kiểm chip là INA228, không phải INA226. Đọc qua I²C thanh ghi DEVICE_ID 0x3F, giá trị mong đợi 0x228x theo datasheet TI. Kiểm giá trị shunt và thứ tự chân so với J3.
- **Đầu nối:** Kiểm chân KF301 và KF7.62 vừa lỗ 1,52 và 1,65 mm.

## 5. So với dự toán cũ (du-toan-P10.xlsx)

| Mục | Cũ | Mới (phương án B) | Lý do |
|---|---:|---:|---|
| STP55NF06L | 678.600 (18 × 1,45 USD element14) | 1.142.180 (22 × 1,997 USD DigiKey) | Mua thêm 4 con dự phòng. Giá DigiKey cao hơn element14 |
| STPS10L60D | 495.040 (16 × 1,19 USD) | 790.400 (18 × 1,689 USD) | Thêm 2 con dự phòng, giá DigiKey |
| VOM1271T | 410.800 (10 × 1,58 USD) | 543.140 (11 × 1,899 USD) | |
| Thụ động, đầu nối, LED | 64.200 | khoảng 86.300 | Mua theo MOQ và gói |
| F1 và D50 | 40.000 | khoảng 60.700 | |
| ESP32-S3 | 120.000 | 192.660 | Giá Thegioiic |
| INA228 | 200.000 | 241.680 | Hết hàng, shunt chưa đúng R005 |
| Phí ship DigiKey | 0 | 650.000 | Dự toán cũ không tính |
| **Tổng** | **2.008.640** | **khoảng 3,71 triệu** | Chưa gồm VAT và phí thông quan |

## Chưa làm

- Chưa mở được trang Mouser, element14, TME, LCSC để xem giá và phí ship. Số liệu element14 và TME chỉ lấy qua Findchips.
- Chưa xác minh thời gian giao từ DigiKey về VN, VAT nhập khẩu và phí thông quan.
- Chưa tra Shopee và Lazada vì trang cần JS. Chưa xem tồn kho trên icdayroi.
- Chưa tra datasheet để so VF của MBR1060, chân và footprint của TLP3906, thông số FQP30N06L (hatech 7.000 đ) và CSD18533KCS.
- Chưa tìm được module INA228 R005 hoặc khoảng cách hàng chân của các bo ESP32-S3.
- Chưa gửi yêu cầu báo giá cho jlc.com.vn. Giá của họ chỉ để tham khảo.
