# USB độc lập và đường đo INA228

**20/12/2026 · Phân biệt hai kênh đo của [PA1](pa1/README.md) và [PA2](p10/README.md).**

| Kênh | Mốc điện và đường dữ liệu | Trạng thái |
|---|---|---|
| Dàn PV | ESP32-S3 dùng USB độc lập. NT1 nối GND_LOGIC với PV−. INA228 qua J3 dùng I²C trực tiếp, J51 nối shunt ngoài | Đã có trên sơ đồ hai bo, còn kiểm module và đường hồi |
| Ắc quy | INA228 bổ sung lấy mốc cực âm bình, đo áp tại hai cọc và dòng hai chiều. Dự kiến cách ly I²C bằng ISO1640 và cấp nguồn qua DC–DC cách ly | [Đề xuất GĐ2](../progress/undone/13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất), chưa có trên PCB |

Giữ riêng hai mốc khi kiểm dây nạp, nguồn và thiết bị đo. Xem [phép đo thông mạch](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) và [sơ đồ chức năng](../../report/final/report.pdf#page=55). Các tính toán P6 dưới đây dùng cấu hình nguồn khác.

**14/12/2026** · [Thiết kế sau P6](4x4-plan.md#nguồn-usb-và-mass-đo) dùng USB 5 V độc lập cấp cho ESP32. Suoer sạc bình. Việc tách nguồn điều khiển giúp tránh dùng cáp USB Suoer làm đường nối giữa mass điều khiển và cực âm của bình.

Có thể dùng chung tham chiếu PV− tại một điểm và nối I²C trực tiếp nếu mức logic phù hợp và đã loại trừ đường về BAT− qua nguồn, máy tính, cáp và dụng cụ đo trong mọi chế độ sử dụng. Nếu chưa xác minh được, giữ cách ly cả nguồn đo và I²C. Chín VOM vẫn phải kích theo source riêng của từng khóa. Xem [điều kiện P1-B/C](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

---

<details>
<summary>Tính nguồn cách ly và I²C cho P6 dùng USB Suoer</summary>

**Phase 1 · 13/12/2026 · Chưa chốt mua.** Ưu tiên thử [B0505S-1WR3 có tải tối thiểu và ổn áp](#phương-án-tiết-kiệm) cùng ISO1640BDR theo giá tìm được ở Việt Nam. Giữ UCC12050DVE nếu cần gọn hoặc nguồn thử không đạt. ISO1641BDR vẫn phù hợp khi mua chung đơn ở nơi có giá tốt. Thử 100 kHz, đọc cờ chuyển đổi qua I²C, chưa dùng dây ALERT.

## Đường cấp điện

[Kết quả đo Suoer](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) cho thấy GND_USB thông với BAT−, còn PV− không thông với hai điểm này. Duy trì [hai miền mass](4x4-plan.md#nguồn-usb-và-mass-đo) cả khi đo thử.

```text
GND_USB                             ║ PV_MINUS
USB Suoer → cổng USB DevKit         ║
            ├─ 5 V → B0505S-1WR3    ║ → tải song song và LDO → 3V3_PV → INA228 và VCC2
            └─ LDO → 3V3_USB → VCC1 ║
ESP32-S3 ↔ SDA1            ISO1640  ║ SDA2 ↔ INA228
ESP32-S3 ↔ SCL1            ISO1640  ║ SCL2 → INA228
```

Kiểm tra đường từ cổng USB đến chân 5V trên [đúng DevKit](esp32-s3-n16r8.md) trước khi lấy điện ở đó. Chưa biết chiều diode, sụt áp và dòng cho phép qua bo. Nếu không đạt, xét tách nhánh từ **cùng nguồn USB** trước DevKit, giữ cổng USB nuôi ESP32 trực tiếp. Không cấp ngược vào header. Không nối hai đường 3,3 V, hai mass hoặc kéo tín hiệu xuyên qua ranh giới này bằng điện trở.

## Chọn IC cách ly

Theo [TI ISO164x, bảng chân và mục 6.3, 6.9–6.10](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=6), chọn phía 1 cho ESP32 và phía 2 cho INA228. Cả hai dùng nguồn 3,3 V cục bộ. Dòng dưới đây lấy mức lớn nhất trong các hàng thử tĩnh ở 3,0–3,6 V, chưa gồm điện trở kéo lên.

| IC | SDA | SCL | ICC1 / ICC2 (mA) | Khi nào dùng |
|---|---|---|---:|---|
| [ISO1641BDR](https://www.digikey.vn/en/products/detail/texas-instruments/ISO1641BDR/15856966) | ↔ | 1 → 2 | 6,1 / 5,2 | Tiết kiệm dòng. [SCL của INA228 là ngõ vào](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=3), không cần giữ SCL thấp từ phía PV. |
| [ISO1640BDR](https://www.digikey.vn/en/products/detail/texas-instruments/ISO1640BDR/13627078) | ↔ | ↔ | 7,1 / 6,7 | Ưu tiên theo giá JLC, cho phép kéo dài xung clock. Cùng thứ tự chân bản D, SOIC-8. |
| [ISO1642](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=6) | ↔ | ↔ | 11,6 / 10,5 | Nếu cần ngắt ALERT, dùng kênh B từ INB phía 2 đến OUTB phía 1. Bản DW 16 chân, phải đổi footprint. |

**Mức logic cần kiểm** theo [TI ISO164x](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=14), [TI INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=6) và [Espressif ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=65).

| Chiều truyền | Kiểm mức thấp tại đầu nhận |
|---|---|
| Phía 1 → ESP32 | VOL1 tối đa 0,710 V. ESP nhận thấp đến 0,25 × VDD, dư 115 mV ở 3,3 V và chỉ 40 mV ở 3,0 V. Đảo hai phía sẽ đưa mức 0,710 V đến INA228, vượt ngưỡng 0,400 V. |
| ESP32 → phía 1 | Cần ≤ 0,480 V. Espressif công bố VOL ≤ 0,1 × VDD với tải trở kháng cao. Phải đo ở dòng kéo lên thực, kể cả khi Wi-Fi phát. |
| Phía 2 → INA228 | VOL2 tối đa 0,400 V bằng giới hạn VIL của INA228. Biên bảo đảm bằng **0 mV**. Đo cả nhiễu ngay chân nhận so với GND của INA228. |
| INA228 → phía 2 | VOL tối đa 0,400 V tại 3 mA. Ngưỡng phía 2 là 0,3 × VCC2, ít nhất 0,90 V trong dải tính. |

Khi nhả bus, cần đạt mức cao ≥ 0,75 × VDD phía ESP32 và ≥ max(1,2 V, 0,5 × VCC2) phía INA228, bao gồm ngưỡng hai IC cách ly. Hai bên đều kéo lên nguồn của chính mình. Nếu mức thấp chạm ngưỡng khi có nhiễu, rà đường hồi và tải, rồi đánh giá lại IC trước khi chốt.

### Điện trở và thời gian sườn

- Thử **4 × 2,2 kΩ ±1%**, mỗi miền một con cho SDA và một con cho SCL. Tắt kéo lên nội, kiểm cả điện trở có sẵn trên bo. Dùng 100 nF sát mỗi cặp VCC/GND của bộ cách ly và 100 nF sát VS/GND của [INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=39).
- Với 3,0–3,6 V, dòng mỗi dây khi thấp tối đa 3,6 / 2,178 = **1,653 mA**. Tối thiểu khi bộ cách ly kéo thấp là (3,0 − 0,710) / 2,222 = 1,03 mA phía 1 và (3,0 − 0,400) / 2,222 = 1,17 mA phía 2. Đều trên 0,5 mA theo điều kiện thử VOL, dưới 3,5 mA phía 1 và 3 mA của INA228.
- [TI SLVA689A](https://www.ti.com/lit/an/slva689a/slva689a.pdf#page=3) cho `tr(30–70%) ≈ 0,8473 × Rp × Cbus`. Áp dụng **300 ns** cho cả hai dây theo [bảng thời gian INA228, 1–400 kHz](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=7). Với Rp lớn nhất 2,222 kΩ, giới hạn RC khoảng 159 pF. Giữ phía 1 ≤ 80 pF theo TI (151 ns), nhắm phía 2 ≤ 100 pF (188 ns), tính cả đầu đo. 4,7 kΩ danh định với 100 pF mất 398 ns.
- Khởi đầu 100 kHz. Chỉ thử 400 kHz khi đo được cả sườn, trễ qua IC, ACK, thời gian thiết lập và giữ dữ liệu. Kiểm tại INA228 cả tLOW ≥ 1,3 µs, tHIGH ≥ 0,6 µs và sườn xuống ≤ 300 ns.

### Mất nguồn và ALERT

Theo [bảng 8-2 và 8-3 của TI](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=34), ngõ ra I²C về trở kháng cao khi VCC1 < 2,3 V hoặc VCC2 < 1,7 V. Phía còn nguồn có thể vẫn đọc được hai dây cao. Không dựa vào mức đó để xác nhận INA228 hoạt động. Bỏ mẫu khi lỗi ACK, hết thời gian chờ hoặc mất nguồn. Khi nguồn ổn định, kiểm tra lại ID, cấu hình ADC và [SHUNT_CAL](4x4-plan.md#shunt-và-hiệu-chuẩn-ina228) trước khi lấy mẫu mới.

Đề xuất kích từng lần chuyển đổi và đọc [DIAG_ALRT.CNVRF, bit 1](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=28). Với ALATCH = 1, đọc thanh ghi sẽ xóa cờ, cần lưu cả từ vừa đọc. Nếu dùng ALERT, kéo lên **10 kΩ ±1% về 3V3_PV** và đưa qua ISO1642, định mức thêm tối đa 0,364 mA khi thấp. Kênh GPIO có thể xuất thấp khi mất nguồn phía PV, trùng mức báo động mặc định. Xác minh sự kiện qua I²C và phân biệt lỗi nguồn.

## Dòng phía PV

[INA228](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=6) dùng 2,7–5,5 V, IQ tối đa 1,1 mA ở VSENSE = 0 V trong dải −40 đến 125 °C. Cộng hai đường cùng thấp, mỗi miền thêm 3,306 mA. Lấy điện áp cao nhất 3,6 V để dự trù.

| Phương án | 3V3_USB cho IC và hai trở | 3V3_PV gồm INA228, IC, hai trở và ALERT nếu lắp | Công suất phía PV |
|---|---:|---:|---:|
| ISO1641 | 9,41 mA | 1,1 + 5,2 + 3,306 ≈ **9,61 mA** | 34,6 mW |
| ISO1640 | 10,41 mA | 1,1 + 6,7 + 3,306 ≈ **11,11 mA** | 40,0 mW |
| ISO1642 và ALERT | 14,91 mA | 1,1 + 10,5 + 3,306 + 0,364 ≈ **15,27 mA** | 55,0 mW |

Đây là tổng theo các điều kiện tĩnh đã nêu. Chọn **20 mA liên tục** làm mục tiêu thử nguồn, tương ứng 66 mW tại 3,3 V. Chưa có trần dòng động hoặc dòng nạp tụ lúc bật. Đo cả lúc bus rỗi, truyền liên tục và khởi động.

## So sánh nguồn từ USB 5 V

### Phương án tiết kiệm

**Thử riêng cụm nguồn trước khi ghép INA228.** [Mornsun B0505S-1WR3](https://www.mornsun.cn/public/uploads/pdf/B_S-1WR3.pdf?t=20260611#page=1) dạng cắm, vào 4,5–5,5 V, ra danh định 5 V chưa ổn áp, dải tải 20–200 mA. Tải đo có thể dưới 20 mA ngay cả khi đang đọc. Đề xuất mắc như sau.

```text
5V_USB → B0505S-1WR3 ║ +V_RAW ──┬──► MCP1702-3302E/TO ──► 3V3_PV
                     ║          └──► 180 Ω ±1%, 1 W ──► PV_MINUS
GND_USB              ║ 0V_OUT ─────► PV_MINUS (gồm GND của MCP1702)
```

- **Tải tối thiểu nằm trước ổn áp**, mắc song song ngõ ra Mornsun. Với cửa sổ thử V_RAW = 4,2–6,5 V, dòng nhỏ nhất 4,2 / 181,8 = 23,1 mA. Trở tỏa 0,139 W ở 5 V danh định, tối đa trong cửa sổ 6,5² / 178,2 = 0,237 W. Kể cả tải thử 20 mA sau ổn áp, tổng dòng xác lập trước ổn áp khoảng 57 mA trở xuống. Không tháo tải này khi chạy.
- [Microchip MCP1702-3302E/TO](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP1702-Data-Sheet-DS20002008.pdf#page=3) là ổn áp tuyến tính 3,3 V dạng TO-92. Dùng biên ±3% và dropout tối đa 0,725 V tại 250 mA để sàng lọc. Cần VIN ≥ 3,3 × 1,03 + 0,725 = 4,124 V. Chọn kiểm từ 4,2 V kể cả đáy gợn. Ở 6,5 V và 20 mA, ước tỏa (6,5 − 3,3) × 0,020 = 0,064 W. Kiểm chiều chân theo đúng vỏ TO-92.
- Theo [Mornsun, bảng 1 trang 5](https://www.mornsun.cn/public/uploads/pdf/B_S-1WR3.pdf?t=20260611#page=5), thử 4,7 µF đầu vào và 10 µF đầu ra, loại 16 V. Đặt sát ổn áp thêm 1 µF X7R ở IN và OUT theo Microchip, bảo đảm điện dung hữu hiệu. Kiểm khởi động với tổng điện dung thực. Giữ các tụ 100 nF của IC.
- **4,2–6,5 V là tiêu chí thử do nhóm thiết kế đặt ra**, chưa có số đo bảo đảm. Mornsun ghi độ thay đổi theo tải tới 15% từ 10–100% tải, gợn và nhiễu tới 75 mVpp ở điều kiện hãng. Hiệu suất 82% điển hình ở toàn tải. Đo ở tải thực cả khi bật và khi Wi-Fi phát. Nếu V_RAW xác lập ra ngoài cửa sổ, hoặc đỉnh khi bật vượt 6,5 V, dừng ghép tải thật và rà lại. Phải kiểm riêng 3V3_PV sau ổn áp.

| Giá tham khảo ngày tra cứu 13/12/2026 | Một chiếc |
|---|---:|
| [Mornsun B0505S-1WR3, LK13441, Linh Kiện X](https://www.linhkienx.com/san-pham/on-ap-xung-dc-dc-han-pcb) | 35.340 đ |
| [MCP1702-3302E/TO, DigiKey VN](https://www.digikey.vn/en/products/detail/microchip-technology/MCP1702-3302E-TO/1098463) | 0,65 USD |
| [ISO1640BDR / ISO1641BDR, JLC Việt Nam](https://jlc.com.vn/linh-kien/i2c-isolators/) | 95.000 / 158.000 đ |

Tạm quy đổi 26.000 đ/USD để so linh kiện. Cụm Mornsun + MCP1702 + ISO1640 khoảng **147.240 đ** so với **306.800 đ** cho UCC12050 + ISO1641 ở DigiKey. Chưa tính trở, tụ, diện tích bo, thuế, phí chia đơn và vận chuyển. Giá JLC lấy từ danh mục được lập chỉ mục, chưa xác minh được báo giá trực tiếp hay tồn kho. Nếu phải tách đơn chỉ để mua ổn áp, so lại tổng tiền về tay. Giữ đúng hãng Mornsun vì nhiều hãng cùng dùng tên B0505S.

### Nguồn tích hợp dự phòng

| Nguồn | Tải nhỏ và khởi động | Gợn, hiệu suất và nhiệt | Kích thước và giá lẻ tham khảo |
|---|---|---|---|
| [TI UCC12050DVE](https://www.ti.com/lit/ds/symlink/ucc12050.pdf#page=7) | 4,5–5,5 V vào. SEL nối GNDS cho 3,3 V. Hãng ghi 3,1–3,5 V tại 100 mA, thay đổi theo tải điển hình 1,5% từ 0–145 mA. Cần đo đỉnh khi bật và điện áp ở 0–20 mA. | 50 mV tại 145 mA, 20 MHz, hiệu suất điển hình 50% tại tải này. Không tải điển hình 90 mA, tiêu tán khoảng 0,45 W ở 5 V. | SOIC-16, thân 10,3 × 7,5 mm. [7,58 USD](https://www.digikey.vn/en/products/detail/texas-instruments/UCC12050DVE/11502317). |
| [RECOM R05CT05S-R](https://recom-power.com/pdf/Econoline/RxxCTxx.pdf#page=2) | 4,5–5,5 V vào. 3,1–3,5 V từ 0–110 mA tại 4,5 V vào. Khởi động khi cấp điện khoảng 1,5 ms theo điều kiện hãng. | 50 mVpp tại 150 mA, 20 MHz. 60% ứng với ngõ ra 5 V, 100 mA. Chế độ 3,3 V không tải khoảng 80 mA, tức 0,40 W ở 5 V. | SMD-16, 10,3 × 7,5 × 2,65 mm. [11,84 USD](https://www.digikey.vn/en/products/detail/recom-power/R05CT05S-R/13283482). |

**Trong hai nguồn tích hợp, ưu tiên TI** vì giá thấp hơn. RECOM có thông số sát tải cần dùng hơn, kể cả khi USB tụt xuống 4,5 V. Kiểm lại chân và pad nếu đổi mã. Không cấp thẳng từ B0505S vào khối đo.

- Theo [TI, mục 7.3.6](https://www.ti.com/lit/ds/symlink/ucc12050.pdf#page=17), đặt SEL trước khi bật. Hãng đọc SEL trong 1 ms đầu. Khoảng này chưa xác định khi nào có thể lấy mẫu. Kiểm khởi động nguội, bật lại nhanh và sụt áp ngay tại VINP. Với nguồn 5,0 V, toàn tuyến chỉ được mất 0,5 V để còn 4,5 V.
- Theo [TI, mục 9–10](https://www.ti.com/lit/ds/symlink/ucc12050.pdf#page=24), dùng 10 µF song song 100 nF sát từng phía DC-DC. Trên bo hai lớp, ưu tiên đường nguồn ngắn, rộng và đồng tản nhiệt riêng cho GNDP và GNDS. Hồi tụ về mass cùng phía.
- Không áp hiệu suất toàn tải cho 10 mA. Ví dụ nếu đo được 100 mA vào tại 5 V và 10 mA ra tại 3,3 V thì hiệu suất 6,6%, tổn hao 0,467 W. Đo nhiệt khi chạy lâu và sai lệch điểm không trên shunt. Tách DC-DC khỏi đường Kelvin.
- Giá theo các trang DigiKey Việt Nam đã tra, một chiếc, chưa cộng vận chuyển và thuế. [ISO1641BDR](https://www.digikey.vn/en/products/detail/texas-instruments/ISO1641BDR/15856966) 4,22 USD, [ISO1640BDR](https://www.digikey.vn/en/products/detail/texas-instruments/ISO1640BDR/13627078) 3,98 USD. Cặp TI và ISO1641 khoảng **11,80 USD**. Trang tra cứu có hàng ISO1641 và UCC12050DVE, ISO1640BDR hiển thị hết hàng. Cần xác nhận lại thời điểm giao về Việt Nam, chưa xác minh kho nội địa.

## Dòng USB khi TCT

**Phương án mới có [tầng đệm DMN2056U](4x4-kich-gate.md)** dùng 5 V USB cho cả chín LED VOM và LED báo. Dùng mức dự trù **934 mA** để chọn ca thử. Dành 574 mA qua LDO DevKit, 160 mA cho các LED và 200 mA cho đầu vào DC-DC gồm cả phần tải tối thiểu. Phần 200 mA là giả định ở tải đo nhỏ, phải đo dòng nạp tụ và thử khởi động lại. Khi đo bo thật, kiểm dòng qua cổng, diode và header nếu hai nhánh 5 V đi qua DevKit.

### Mốc cũ khi kích trực tiếp từ GPIO

Giả sử DevKit dùng LDO tuyến tính, dòng vào gần bằng dòng ra cộng dòng riêng. Nhánh cách ly lấy trực tiếp từ đường 5 V. Không cộng tải 3V3_PV lần nữa.

| Khoản | Cách dự trù |
|---|---|
| [ESP32-S3-WROOM-1, bảng 6-2 và 6-4](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf#page=28) | Đỉnh Wi-Fi TX 355 mA ở 3,3 V, 25 °C. Dùng 500 mA theo yêu cầu khả năng cấp của nguồn module, đã gồm Wi-Fi. |
| [9 LED VOM1271T](https://www.vishay.com/docs/83469/vom1271.pdf#page=2) | 85–105 mA theo [ước tính 3,3 V](4x4-linh-kien-thu.md#kích-gate-và-kiểm-tra-chuyển-trạng-thái). Thử biên 3,6 V, VF 1,2 V, 180 Ω −1% cho 121,2 mA, làm tròn lên 122 mA. VF hãng đo tại 10 mA, còn phải đo dòng và VOH đồng thời. |
| 9 LED báo nếu lắp | Giả sử VF ≥ 1,9 V, 1 kΩ −1%, dự trù 16 mA. |
| I²C và phần phụ | 11 mA cho ISO1640 hoặc ISO1641 phía 1 và hai trở. Tạm dành 50 mA cho phụ tải bo, USB-UART, LED bo và dòng riêng ổn áp. |
| Sơ cấp DC-DC | Dành thử 200 mA ở đầu vào 5 V. Chưa đo dòng đỉnh khi cấp nguồn. |

Tổng dự trù **500 + 122 + 16 + 11 + 50 + 200 = 899 mA**. Đây là mức để chọn ca thử khoảng 0,90 A, không phải số đo hay giới hạn USB của Suoer. Nếu dùng ISO1642 thay 11 bằng 15 mA. Ở 0,90 A và nguồn đúng 5 V, sụt 0,5 V tương đương 0,56 Ω cho cả vòng dây nếu bỏ qua diode. Phải trừ sụt áp diode và đầu nối thực.

Riêng đường 3,3 V trên DevKit có thể phải cấp đến 699 mA theo cách cộng trên. Nếu toàn bộ phần này qua LDO và đầu vào LDO là 5 V thì tổn hao tức thời khoảng **1,19 W**. Kiểm đúng mã ổn áp, nhiệt ổn định, sụt áp và reset. Công suất USB đủ chưa bảo đảm LDO đủ dòng.

## Kiểm chứng trên bàn

1. Trước khi ghép dàn, thử tải giả 0 / 5 / 10 / 20 mA trên 3V3_PV ở 4,5 / 5,0 / 5,5 V tại đầu vào **riêng DC-DC**. Với Mornsun, giữ tải 180 Ω cả khi 3V3_PV không tải và đo thêm V_RAW. Ghi dòng vào đỉnh và xác lập, thời gian lên ổn định, đỉnh quá áp, gợn đỉnh–đỉnh ở 20 MHz và nhiệt độ. Mục tiêu sau ổn định 3,0–3,6 V cả gợn, không vượt giới hạn linh kiện khi bật.
2. Trên đúng DevKit và cáp, đo đồng thời điện áp cổng USB, VINP, 3V3_USB và 3V3_PV lúc khởi động, Wi-Fi phát và chín kênh sáng. Giả lập tải LED khi chưa ghép tầng công suất. Ghi nhiệt LDO, DC-DC và lỗi reset. Nếu VINP < 4,5 V hoặc 3V3_USB ra ngoài 3,0–3,6 V thì xử lý đường cấp trước khi tiếp tục.
3. Kiểm các mức logic và thời gian tại chân nhận, lỗi truyền, mất từng nguồn và phục hồi. Đối chiếu công suất với nguồn chuẩn trước và sau khi bật Wi-Fi. Khi có PWM, theo [cách đo vi sai tại task 03](../progress/undone/03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động), tránh nối hai mass qua thiết bị đo.

</details>
