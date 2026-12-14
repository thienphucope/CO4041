# Phase 6 — Bố trí PCB và đánh giá mẫu không dùng tản rời

## Phương án sau P6

[Giải thích thiết kế](4x4-co-so-thiet-ke.md) · [KiCad R7 và kết quả kiểm](r7/README.md) · 14/12/2026

Mục tiêu là bố trí đủ 16 đầu vào, 9 khóa ST, module INA228 và nguồn điều khiển độc lập với đường dòng ngắn, kiểm tra được từng khối. Chưa chọn kích thước sản xuất. Sơ đồ phân vùng dưới đây không theo tỷ lệ.

```text
Mép trên     P21  P11   P22  P12   P23  P13   P24  P14
             Diode bypass và vùng đồng tỏa nhiệt
             S11       S12       S13       Module INA228 ─ F1 ─ J_OUT
             S21       S22       S23       Vùng đo và điều khiển
             S31       S32       S33       DevKit, USB và anten ở mép
             Diode bypass và vùng đồng tỏa nhiệt
Mép dưới     P31  P41   P32  P42   P33  P43   P34  P44
```

**Cọc và diode.** Thứ tự cọc dự kiến giữ các cặp đầu vào của cùng cột ở gần nhau, tám cọc trên mỗi cạnh dài. Mỗi cọc có dấu +/− và tên tấm đọc được khi đã lắp. Đặt diode gần cọc để giảm chiều dài nhánh bypass. Thiết kế mới không có HS11–HS44, 32 lỗ neo tản hoặc khối kim loại chung. Lỗ gá bo là hạng mục cơ khí riêng. Khoảng cách diode phụ thuộc đồng tỏa nhiệt, vỏ diode, độ thoáng và thao tác với 32 dây.

**Phương án để cân nhắc sau ngày 14/12** — Có thể chuyển từng diode ra sau đúng tấm PV mà nó bảo vệ. Bản R7 vẫn bố trí đủ 16 diode trong hộp. Nếu chuyển, mỗi diode vẫn mắc song song ngược với tấm tương ứng, cathode về cực dương. Xác minh diode tích hợp sẵn và tránh lắp trùng hai đầu dây. Đặt gần tấm có thể giảm nhiệt trong hộp và diện tích bo, đồng thời thay đổi dòng và sụt áp trên dây khi bypass. So nhiệt độ mặt sau tấm dưới nắng với [nhiệt trong hộp](4x4-phan-tich-phase-1.md#nhiệt-mosfet-khi-pcb-đặt-trong-hộp), kiểm khả năng chống ẩm, cách điện, cố định dây và thay diode trước khi quyết định.

**Ma trận khóa.** Ba hàng tương ứng ba tầng nút. Mỗi cụm hai ST và một VOM có đường kích ngắn, đường hồi riêng và chỗ đo VGS. Tránh để tab drain khác net chạm nhau, chạm vít hoặc vỏ. Chừa khoảng cách nhiệt giữa hai MOSFET và dãy diode. Bố trí lặp lại chỉ khi cả hai chiều dòng và vòng gate của một cụm đều phù hợp.

**Đầu ra và module.** Ưu tiên đoạn bus lớn ngắn giữa PV+, module, F1 và cọc ra. Tránh đưa dòng dàn qua header tín hiệu. Chừa khoảng tháo module, đầu vít và điểm đo hai phía shunt. Nếu phải cách ly, giữ ranh giới ngay cả dưới module, dây ngoài và vùng đồng sau đổ.

**Điều khiển.** Ưu tiên anten hướng ra mép bo, tránh bus và kim loại gần anten. Chừa lối cắm USB độc lập và thao tác nút reset. Nếu dùng chung tham chiếu PV−, ghi rõ giới hạn nguồn USB trên lụa và tài liệu sử dụng. Đường mass cảm biến tránh đoạn hồi dòng lớn. R7 giữ vị trí anten phía trong với vùng cấm đồng hai lớp. Cần kiểm thu phát khi đóng hộp.

### Kích thước và chi phí

[Layout R7](r7/layout-R7.pdf) rộng 312 × 228 mm, giảm 15,2% diện tích so với P6 chính. P6 có một hàng 8 tản chiếm 277 mm dọc mỗi cạnh. Phương án mới bỏ ràng buộc đó. Vẫn còn cọc, bán kính uốn dây, diện tích đồng, khoảng hở nóng và kích thước module. Không thể trừ trực tiếp tổng diện tích hình bao tản khỏi diện tích bo. P6 chính 368 × 228 mm và bản so le 292 × 252 mm đều dự trù tản. Mức giảm 12,3% chỉ là so sánh hai bo cũ. Báo giá cần cùng số lượng, số lớp, độ dày đồng, hoàn thiện và điều kiện giao hàng.

### Bằng chứng để đánh giá mẫu

| Nhóm | Tiêu chí | Giới hạn hiện tại |
|---|---|---|
| Sơ đồ và bo | Khớp chân và cực tính, không kết nối hở, xử lý vi phạm ERC/DRC sau đổ đồng, đối chiếu 512 mã | [R7 đã kiểm](r7/README.md), chưa thử mẫu |
| Cơ khí và nhiệt | 3D đúng vỏ, không va chạm, lắp được dây và module. Nhiệt diode, cặp ST, shunt, cọc và đồng trong giới hạn có xét sai số | Ca nóng dự phòng của ST còn ít biên. Chưa kiểm trên mẫu |
| Nguồn và điều khiển | Khởi động SP, không tự đóng khóa lúc reset, dữ liệu mới hợp lệ, không có đường mass ngoài ý muốn | Cần xác minh độc lập khi chạy, nạp và đo |
| Công suất | So cùng biên đo PV với chuẩn đồng bộ, TCT trước và sau mã thử, báo cáo ΔP và năng lượng mất khi quét | Chưa xác nhận gain thực nghiệm |
| Bảo vệ | Có căn cứ cho F1, TVS, giới hạn bộ sạc và bảo vệ bình | Chưa duyệt ghép dàn hoặc đặt bo |

[Phiếu thử](phase6/kiem-thu.md) phân biệt bản mới với P6. Dữ liệu xuất chế tạo, vị trí TP, kết quả DRC và dự toán ở phần lưu trữ chỉ thuộc P6.

---

<details>
<summary>Hồ sơ lịch sử Phase 6 của P6 trước khi đổi linh kiện</summary>

**14/12/2026 · KiCad 10.0.6 · P6 để rà soát.** Đã đi dây [bo chính](../../PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb) và đối chiếu với [sơ đồ](phase5/schematic.pdf). Chưa duyệt sản xuất, cấp tải hay ghép dàn. F1 và D_TVS1 đang HOLD. F1 trống làm hở đầu ra, tuyệt đối không nối tắt. Mười sáu vị trí tản cũng chờ xác nhận. [Quy trình thử](phase6/kiem-thu.md) chưa có kết quả phần cứng.

| Tệp | Cách dùng |
|---|---|
| [PDF A3 ngang](phase6/layout-review.pdf) | Trang 1–3 in 100%, kiểm đoạn chuẩn 100 mm. Hai mặt đồng cùng nhìn từ trên. Trang 4 phóng 3 lần kênh S11 và khối đo. |
| [BOM tương tác](phase6/ibom-review.html) · [CSV](phase5/bom.csv) | Mở HTML cục bộ để tìm vị trí theo reference và xem đường đồng. CSV phân biệt 135 BASE, 37 DNP và 2 HOLD. HTML gộp 39 vị trí không lắp dưới cờ DNP. Xem riêng [phụ kiện](4x4-bom-phase-2.csv). |
| [Gerber và Excellon chỉ để rà](phase6/PV_4x4_P6-REVIEW-ONLY.zip) | Bảy lớp, job, hai tệp khoan mm và báo cáo khoan. Không gửi đặt bo. |
| [DRC](phase6/drc.json) · [Kiểm lại](phase6/verify.py) | Kiểm cả bo đã lưu và chạy lại DRC sau khi đổ đồng. [Nhật ký](4x4-project-log.md) ghi các giả định cơ khí và vấn đề còn mở. |
| [Rà soát 14/12](phase6/ra-soat-14-12.md) | Sáu vấn đề còn mở về anten, tản, kích thước, courtyard, thư viện và tài liệu. Chưa sửa. |

## Bố trí và cơ khí

Giữ cách đưa dây ra hai cạnh dài từ bản thử 175 × 87 mm. Thay đường bao tạm 180 × 130 mm của Phase 5 bằng hình chữ nhật **368 × 228 mm** để có chỗ cho tản, đường dòng lớn và miền USB. Chọn bước cột khóa 70 mm và bước hàng 48 mm sau khi bố trí thử S11. Kích thước này cần nhóm xác nhận với hộp và xưởng. Tọa độ dưới đây theo mm từ góc trên trái, x sang phải, y xuống dưới.

| Vị trí | Thứ tự từ trái sang phải khi nhìn mặt linh kiện | Kiểm trên mẫu |
|---|---|---|
| Mép trên, y = 8 | P21 · P11 · P22 · P12 · P23 · P13 · P24 · P14 | Chân 1 là + ở bên phải, chân 2 là − ở bên trái |
| Mép dưới, y = 220 | P31 · P41 · P32 · P42 · P33 · P43 · P34 · P44 | Chân 1 là + ở bên trái, chân 2 là − ở bên phải |
| Mép phải | J_OUT1, + phía dưới | Kiểm cọc, đường tua vít và bán kính uốn dây |
| Giữa bo | S11–S13, S21–S23, S31–S33 theo hàng | Đối chiếu [bit, GPIO và hai nút](phase3/switches.csv) trước khi đấu 32 dây |

- **Cơ khí.** Tám lỗ M3 không mạ Ø3,2. Có 16 [vị trí V5229W](../../PV_Reconfig_4x4/libs/PV_Custom.pretty/V5229W_HOLD.kicad_mod) với cặp neo mạ riêng, không gán net. Bước 35 trừ bề rộng 32 còn 3 mm giữa các tản. Đối chiếu [bản vẽ Assmann](https://www.assmann-wsw.com/uploads/datasheets/ASS_0871_HS.pdf) và [tab K của diode ST](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=5). Cần lắp thử độ cao, đệm cách điện, vít và chiều dài chân. Đo cách điện từng tab với tản và khung. Hình bao trên bo chưa kiểm được va chạm theo chiều cao.
- **DevKit.** J1 tại (312, 140). Lắp duy nhất một hàng J3 ứng với 22,86 hoặc 25,40 theo [bản vẽ S3](esp32-s3-n16r8.md). USB hướng xuống, từ hình bao đến cạnh còn 26,66 mm. Kiểm đầu cáp, vỏ và nút nhấn. Anten trong lòng bo. S3_ANTENNA và S3_RF cấm track, via và đổ đồng hai lớp tại x = 296–351, y = 117–137 và x = 314–333, y = 136,9–146. [Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#positioning-a-module-on-a-base-board) ưu tiên anten nhô ra cạnh, khuyến nghị chừa 15 mm quanh anten nếu nằm trên bo. Chưa chứng minh khoảng này cho module thực. Kiểm vùng anten, dây và chất lượng RF trong hộp trước khi chốt, dời socket nếu cần.
- **Hai miền.** B.Cu tách GND_USB và PV_MINUS. Nguồn đo và I²C qua PS_ISO1 và U_ISO1. Giữ [quy tắc Phase 4](4x4-phase-4.md) cách miền 1 mm, ngoại lệ giữa pad PS_ISO1 ở 0,80 mm. Cần kiểm cả gầm linh kiện, dây, vít, dụng cụ đo và điều kiện môi trường.

## Đường đồng và phép đo

Dự kiến hai lớp đồng 70 µm mỗi mặt, FR4 1,44 mm và mask 0,01 mm mỗi mặt, tổng 1,60 mm. Xưởng cần xác nhận đồng thành phẩm, mạ thành lỗ, dung sai, cầu mask INA228 và kích thước panel. Nếu dùng 1 oz phải thiết kế lại theo [quy tắc dự phòng](4x4-phase-4.md).

- **Ma trận.** 32 đường từ domino tới diode rộng 4 mm, dài 20 mm. Dải nối ngang các nút rộng danh nghĩa 8,3 mm, cổ riêng tới drain 3,24 mm. Trục chính N2 và N3 trên B.Cu rộng 10 mm. Có bốn cụm chuyển lớp N2 và tám cụm N3, mỗi cụm 12 via. PV_ARRAY_PLUS chuyển lớp bằng 20 via. Với giả định 1,5 A/via và dự phòng một via, yêu cầu tính sơ bộ ở 13,75 A là 11 via. Phải kiểm mật độ dòng tại lỗ, cổ đồng, pad shunt, F1 và cọc.
- **Bus.** Dải ngang B.Cu rộng danh nghĩa 11,5 mm, nhánh đứng PV_MINUS bên phải rộng 12 mm. Script lấy mẫu 501 mặt cắt mỗi đoạn, 11 điểm cách nhau 1 mm trên bề rộng 10 mm. Bảng dưới tính trên 10 mm cho từng đoạn riêng với điện trở suất nóng 0,021 Ω·mm²/m. Dùng R (mΩ) = 0,021 L / (0,07 w) với L và w theo mm. Dòng trên dàn phân nhánh nên không cộng các hàng để suy ra tổn hao thật. Phép lấy mẫu có thể bỏ sót cổ đồng cục bộ.

| Đoạn kiểm | L × w (mm) | I giả định (A) | R (mΩ) | IR (mV) | I²R (W) |
|---|---:|---:|---:|---:|---:|
| PV_ARRAY_PLUS ngang | 224 × 10 | 13,75 | 6,72 | 92,4 | 1,271 |
| PV_MINUS ngang | 286 × 10 | 13,75 | 8,58 | 118,0 | 1,622 |
| PV_MINUS đứng | 170 × 10 | 13,75 | 5,10 | 70,1 | 0,964 |
| Một nhánh domino | 20 × 4 | 6,775 | 1,50 | 10,2 | 0,069 |

- **Gate.** Chín kênh đều dùng F.Cu, không via trên DRV và G. Mỗi cặp có một vùng SRC riêng ở B.Cu. Lấy mẫu hình chiếu tim đường lên đồng đã đổ với bước tối đa 0,05 mm. Mỗi DRV được phủ 18,325/18,325 mm. Sau Rg, mỗi nhánh tính cả đường tới TP và CGS dài 9,888 mm, có 8,337–8,360 mm nằm trên SRC. Còn tối đa khoảng **1,55 mm sát chân gate xuyên lỗ** do khoảng hở đồng. Kiểm xung Miller và đường hồi bằng phép đo VGS từng kênh.
- **Kelvin.** Tâm R_SHUNT1 (302, 17) và U_MEAS1 (302, 32,5) cách 15,5 mm. Hai đường 0,22 mm lấy từ mép trong pad shunt tới R_F1/R_F2. Sau đó SENSE_P/N rộng 0,20 mm trên F.Cu, không via, dài 11,123 và 10,862 mm kể cả nhánh TP. VBUS lấy riêng trước shunt. Cần kiểm nhiễu do PWM và sai số đo thực.

## Kết quả và cách chạy lại

Từ thư mục gốc với Python của KiCad 10 có pcbnew và MATLAB trên PATH, chỉnh đường dẫn cài đặt nếu cần.

```powershell
$bin = 'D:/Programs/KiCad/10.0/bin'
& "$bin/python.exe" -B docs/pcb/phase6/verify.py --matlab
python -B docs/pcb/phase4/test_rules.py --cli "$bin/kicad-cli.exe"
```

Bỏ `--matlab` để chỉ kiểm CSV và KiCad. Lệnh thứ hai cố tình tạo bo lỗi tạm để thử quy tắc.

| Hạng mục | Kết quả trên bản P6 |
|---|---|
| Schematic và MATLAB R2026b | ERC 0 lỗi, 0 cảnh báo. Khớp 44 chân, 108 net, 423 đầu nối logic, 27 NC, 36 TP, 508 pad điện. Đạt 16 tấm, chín bit đơn, SP/TCT/BL/HC và 512/512 ma trận SmAll. |
| PCB | 210 footprint điện và 24 footprint cơ khí. 689 đoạn, 84 vùng đồng có diện tích, 301 via gồm 198 lỗ Ø0,50 và 103 lỗ Ø0,40. Khe nhỏ nhất từ vành via đến hình bao pad SMD cùng net 0,325 mm. |
| KiCad 10.0.6 | 0 vi phạm, 0 kết nối bỏ ngỏ, 0 sai khác schematic–PCB trước và sau đổ lại đồng. Xem 5 mục bỏ qua theo cấu hình trong [JSON](phase6/drc.json). Hai bộ quy tắc thử bắt đúng 124/124 ca mỗi bộ. |
| Tệp xuất | InteractiveHtmlBom 2.12.0 có 234 footprint trong dữ liệu, 174 vị trí trong 28 nhóm BOM. Đã kiểm dữ liệu nhúng. Gerber kết thúc M02*, drill M30, đếm 530 lỗ mạ và 9 lỗ không mạ gồm 8 M3 và 1 chốt F1. Đã kiểm CRC của ZIP. |

KiCad CLI xuất F/B.Cu, F/B.Mask, F/B.Silkscreen và Edge.Cuts với `--check-zones`. Lụa mặt sau để trống. Gerber đường bao khép kín có kích thước theo tim **368 × 228 mm**. Job ghi 368,15 × 228,15 mm vì tính cả nét rộng 0,15 mm. PDF ghép từ bản vẽ vector KiCad. Mã SHA-256 PCB trong README của ZIP phải khớp bo khi rà. Sau mỗi thay đổi, chạy lại kiểm tra và xuất lại bộ tệp. Còn [P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) và xác nhận cơ khí, nguồn, bảo vệ, nhiệt trước khi duyệt.

</details>
