# Phase 2 — Kiến trúc và danh mục linh kiện 4 × 4

## Phương án sau P6

[Giải thích thiết kế](4x4-co-so-thiet-ke.md) · [KiCad R7 và kết quả kiểm](r7/README.md) · 14/12/2026

**Dòng công suất** đi từ dàn qua đường đo dòng của module INA228 và F1 tới Suoer. **Nguồn điều khiển** lấy từ USB độc lập, ưu tiên pin dự phòng chạy riêng. Nhờ đó phần đo có thể dùng I²C trực tiếp khi đã xác nhận không có đường USB hoặc thiết bị đo nối về BAT−.

```text
16 tấm + 16 diode bypass        Đo điện áp giữa đầu dàn và PV−
PV_ARRAY_PLUS ── [shunt của module INA228] ── F1 ── J_OUT+ ── Suoer
                                                      │
                                              TVS dự kiến, HOLD
PV_MINUS ─────────────────────────────────────────── J_OUT− ── Suoer

USB 5 V độc lập ── ESP32-S3 ── I²C ── module INA228
                      └─ 9 GPIO ── đầu vào 9 VOM1271T
                                      └─ 9 cặp STP55NF06L
```

Sơ đồ mô tả chức năng. Điểm lấy VBUS thực tùy đường nối trên module. Không lắp thêm shunt nối tiếp nếu module đã có shunt đo dòng. Mỗi đầu ra VOM chỉ tham chiếu source của đúng cặp ST.

### BOM thiết kế theo chức năng

| Nhóm | Số lượng trên một bo | Lựa chọn hiện tại | Lý do và điều kiện |
|---|---:|---|---|
| Khóa ngang | 18 | STP55NF06L, TO-220 | Hai con chung source mỗi khóa. Giữ hạng 60 V và ưu tiên hàn tay. [Tổn hao nóng](4x4-phan-tich-phase-1.md#phương-án-sau-p6) là giới hạn cần kiểm. |
| Driver nổi | 9 | VOM1271T | Một driver cho hai gate cùng tham chiếu. Không cần chín nguồn DC-DC riêng. |
| Rg, Cgs | 18 trở, tối đa 18 vị trí tụ | 100 Ω mỗi gate làm mốc, Cgs mặc định bỏ trống trên mẫu đầu | Giá trị cuối phụ thuộc xung Miller, điện tích gate và thời gian chuyển. |
| Đầu vào VOM | 9 nhánh | R7 giữ DMN2056U | Chờ thử để quyết định có đơn giản hóa được hay không. |
| LED báo lệnh | Tối đa 9 LED + 9 trở | Tùy chọn | Mỗi LED có trở riêng, không ghép nối tiếp LED VOM. |
| Bypass | 16 | R7 giữ STPS10L60D để thử, **0 tản rời** | Chọn theo dòng của mạng và khả năng tỏa nhiệt trên bo. Không dự trù neo V5229W. |
| Đo công suất | 1 module | INA228, chưa chốt biến thể | Ưu tiên module thử và thay được. Kiểm shunt, đầu dòng, chân logic, pull-up và phía lấy VBUS. |
| Điều khiển | 1 DevKit + 2 socket 22 chân | ESP32-S3 N16R8, USB độc lập | J3 chỉ lắp một hàng đúng khoảng cách của mẫu. |
| Đầu nối | 16 cọc vào, 1 cọc ra, J_INA1 và J_INA2 | 18 cọc hai cực 5,08 mm và 1 header 4 chân 2,54 mm | J_INA1 chịu dòng dàn. J_INA2 dành cho nguồn đo và I²C cách ly. |
| Bảo vệ | 1 F1 và đế, 1 TVS dự kiến | **HOLD** | Cần đặc tuyến cắt, giới hạn sạc và dạng xung thực. Bảo vệ bình và ngắt DC bên ngoài tính riêng. |

### Hai phương án đầu vào, mỗi bo chỉ dùng một

| | GPIO trực tiếp | Có đệm |
|---|---|---|
| Đường dòng qua LED VOM | GPIO 3,3 V qua R_S đến LED | 5 V độc lập qua R_S và LED, DMN2056U đóng dòng |
| Trị số đối chứng | 9 × 180 Ω theo kế hoạch gốc | 9 × 270 Ω, 9 × DMN2056U, 9 × 470 Ω ở đầu vào, 9 × 2,2 kΩ kéo xuống gate đệm theo P6 |
| Đánh đổi | Ít linh kiện, phụ thuộc VOH và tổng dòng 9 GPIO | Giảm tải GPIO, thêm nhánh 5 V và linh kiện |
| Căn cứ chọn | Dòng LED khi Wi-Fi phát, hành vi reset, tốc độ điều khiển cặp ST | Cùng phép thử và kiểm thêm sụt áp 5 V, mức gate đệm |

Các giá trị đều là mốc so sánh. Với VF giả định 1,6 V và VOH 3,0 V, cách trực tiếp qua 180 Ω chỉ cho khoảng 7,8 mA. Không chuyển nguyên điện trở từ nhánh 5 V sang GPIO 3,3 V. Xem [phân tích tải](4x4-kich-gate.md).

### Phần giảm được và phần chưa tính giá

Không tính 16 tản, lỗ neo, IC INA228 rời hoặc bộ linh kiện đã tích hợp trong module vào BOM mới. Phương án chung tham chiếu PV− loại khối ISO1640, B0505S, MCP1702, tải 180 Ω và tụ riêng của khối đó **chỉ khi** đã xác minh [điều kiện nguồn độc lập](4x4-plan.md#nguồn-usb-và-mass-đo). Nếu cần cách ly, đưa khối này vào phương án riêng với nguồn phù hợp module. Pin dự phòng là phụ kiện ngoài bo.

[BOM R7](r7/bom-R7.csv) gồm linh kiện trên bo, kể cả cách ly nguồn và I²C. Module INA228 và dây lắp riêng trong hộp. Bảng trên là BOM thiết kế. [CSV Phase 2](4x4-bom-phase-2.csv) và [BOM KiCad](phase5/bom.csv) là hồ sơ P6. Tổng cũ 3,13 triệu đồng không đại diện cho cấu hình mới. Chưa có so sánh giá cùng số lượng cho ST, diode, module và PCB.

---

<details>
<summary>Hồ sơ lịch sử Phase 2 của P6 trước khi đổi linh kiện</summary>

**13/12/2026 · Bản thiết kế để thử mẫu.** Nhóm cho phép chuyển sang Phase 2 và giữ riêng [bảy mục nghiệm thu Phase 1](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp). Dùng [BOM CSV](4x4-bom-phase-2.csv) cùng [bảng kiểm footprint](4x4-project-log.md#bảng-kiểm-footprint-phase-2). Schematic cũ vẫn còn trong project. Chưa duyệt đặt cả bo hay ghép dàn vào bình.

## Luồng điện và tín hiệu

```text
16 tấm + 16 diode bypass, hàng 1 ở PV+, hàng 4 ở PV−
              VBUS, IN+         IN−
                 │               │
PV_ARRAY_PLUS ───●─── R_SHUNT ───●── F1 ── J_OUT+ ── Suoer
                                             ┆ vị trí xét TVS, chưa duyệt
PV_MINUS ───────────────────────────────── J_OUT− ── Suoer

USB Suoer → ESP32-S3 → 9 GPIO → 9 DMN2056U → LED của 9 VOM1271T
                                                 ║ 9 ngõ ra thả nổi
                                                 ↓
                                9 cặp CSD18533KCS chung source từng cặp

5V_USB  ─── B0505S-1WR3  ║ V_RAW ── MCP1702 ── 3V3_PV
                          ║   └───── 180 Ω ──── PV_MINUS
ESP32-S3 ── ISO1640 bên 1 ║ bên 2 ── INA228 đo VBUS và shunt
3V3_USB / GND_USB         ║          3V3_PV / PV_MINUS
```

- **Ma trận.** Giữ [tọa độ và thứ tự bit MATLAB](4x4-plan.md#quy-ước-matlab). Mỗi J_Prc nhận hai dây, chân 1 nối cực dương tấm, chân 2 cực âm. Drc mắc song song ngược, K về cực dương. Mỗi Slc nối hai nút ngang liền kề. Chín source chung của chín cặp phải độc lập với nhau.
- **Đầu ra.** Đặt VBUS tại cực dương dàn trước shunt. IN+ và IN− lấy Kelvin từ hai đầu shunt theo chiều phát vào sạc. Chọn F1 ở phía cọc ra để khi có dòng ngược từ cọc vào ma trận, dòng đi qua F1 trước shunt. Nhánh TVS ở cọc ra nếu lắp sẽ nằm ngoài đường này đối với nguồn từ cọc. Phải xét riêng sự cố TVS chập và bảo vệ phía bình. Không nối tắt F1 khi chưa xác định bảo vệ.
- **Nguồn điều khiển.** USB Suoer cấp thẳng DevKit. Chỉ lấy 5V_USB tại header sau khi kiểm đường diode và tải. Nếu sụt áp quá mức, tách nhánh từ cùng USB trước DevKit, ngăn cấp ngược. GND_USB thông BAT− theo [phép đo](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer). Không nối với PV_MINUS qua đồng, net tie, cáp nạp hay đầu đo.
- **Nguồn đo.** Dùng [phương án Mornsun](4x4-nguon-do.md#phương-án-tiết-kiệm) vì có nguồn mua trong nước, dễ hàn và đủ dòng dự kiến. 4,7 µF đầu vào, 10 µF đầu ra. Tải 180 Ω ±1% 1 W ở V_RAW, tối đa 6,5² / 178,2 ≈ 0,237 W trong cửa sổ thử. Chọn 2,2 µF X7R danh định ở cả IN và OUT của [MCP1702](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/22008E.pdf) để dự phòng suy giảm điện dung. Kiểm còn ≥ 1 µF hữu hiệu, khởi động, gợn và độ ổn định. UCC12050DVE là phương án thiết kế lại nếu P1-B/C không đạt.
- **I²C.** [ISO1640BDR](https://www.ti.com/lit/ds/symlink/iso1640.pdf) cho SCL và SDA hai chiều. Mỗi bên dùng hai trở 2,2 kΩ về 3,3 V cùng miền. Mỗi phía cách ly và INA228 có một tụ 100 nF riêng. Bắt đầu 100 kHz, đọc CNVRF, để ALERT hở. A0 và A1 về PV_MINUS cho địa chỉ 7 bit 0x40. Kiểm mức thấp phía INA228 vì biên danh định 0,4 − 0,4 = 0 V. Chỉ xét ISO1641 nếu chấp nhận SCL một chiều, ISO1642 nếu cần ALERT cách ly.

## Một kênh và linh kiện công suất

| Chọn cho mẫu | Lý do và điều kiện giữ lại |
|---|---|
| 2 × [CSD18533KCS](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf) | TO-220, 60 V, có RDS(on) tại VGS 4,5 V. Ở 5,5 A, cặp 18/24 mΩ tỏa 0,545/0,726 W theo hai giả định [đã quét](4x4-ca-thu.md). Đo xung và SOA trước khi nhân chín. |
| [VOM1271T](https://www.vishay.com/docs/83469/vom1271.pdf) + [DMN2056U-7](https://www.diodes.com/datasheet/download/DMN2056U.pdf) | Cách ly từng source, có xả gate, đệm LED để giảm tải GPIO. Từ GPIO qua 470 Ω, kéo xuống 2,2 kΩ ở gate đệm. LED VOM lấy 5 V qua 270 Ω 0,25 W. Mục tiêu khoảng 13,3 mA ở 5 V. [Đo IF và reset](4x4-kich-gate.md) trước khi quyết định đổi driver. |
| 2 × Rg 100 Ω, chừa 2 vị trí Cgs | Một Rg mỗi gate. Không kéo xuống gate công suất bằng 2,2 kΩ. Giữ Cgs trống, so Rg 0 Ω và chỉ thử 1 nF rồi 4,7 nF nếu có kích giả. LED báo lệnh và trở riêng tùy lắp. |
| [STPS10L60D](https://www.st.com/resource/en/datasheet/stps10l60.pdf) | Dòng bypass mô phỏng tới 5,42 A vượt mốc 5 A của SB540 cũ. Kiểm tản ở 2,82 W và ca dự phòng 4,065 W. Ở 55 °C, mục tiêu Tj 125 °C cần RθSA ≤ 70/4,065 − 2,6 ≈ 14,62 °C/W. [V5229W](https://www.assmann-wsw.com/uploads/datasheets/ASS_0871_HS.pdf) 12,5 °C/W là mẫu so, chưa duyệt 16 tản. |
| 17 × [Phoenix Contact 1711725](https://www.phoenixcontact.com/en-us/products/printed-circuit-board-terminal-mkds-3-2-508-1711725) | Một mã domino cho 32 dây tấm và 2 dây ra. 24 A danh định theo hãng, bước 5,08 mm. Kiểm cỡ dây, mô-men, nhiệt cọc và đồng tại J_OUT. 17 thân xếp một hàng đã chiếm 172,72 mm, cần chia cạnh và chừa khoảng thao tác. |

## Đo và bảo vệ

**Shunt chọn cho mẫu** là [Bourns CRE2512-FZ-R005E-3](https://www.bourns.com/docs/product-datasheets/cre.pdf), có mã bán lẻ, bản vẽ pad cho R005 và thông số quá tải. Giữ R = 5 mΩ, 3 W tại 70 °C, ±1%, TCR ±50 ppm/°C. Với chênh 60 °C, phần trôi có thể thêm 0,30% trước hiệu chuẩn. Giữ [cài đặt INA228](4x4-plan.md#shunt-và-hiệu-chuẩn-ina228) và kiểm bằng dòng chuẩn.

| Điều kiện | Sụt áp | Tỏa nhiệt danh định |
|---|---:|---:|
| 10,8 A | 54 mV | 0,583 W |
| 13,75 A dự phòng | 68,75 mV | 0,945 W |
| 40 A giả định khi sự cố | 200 mV, ngoài thang ADC | 8 W, tức 40 J nếu kéo dài 5 s |

Nội suy tuyến tính đường giảm công suất từ 70 đến 170 °C cho 2,1 W ở 100 °C. Datasheet nêu phép thử quá tải 5 lần công suất trong 5 s. Không suy ra khả năng chịu xung lặp hay dòng sự cố tùy ý. Hãng cho kích thước pad, chưa có diện tích đồng tối thiểu đủ cho bo này. Phase 4 tính đường đồng 2 oz và phương án 1 oz, sau đó kiểm nhiệt thực. Hai cầu 0 Ω ở đường sense giữ chỗ cho lọc vi sai. Nếu thay bằng 2 × 10 Ω và 100 nF giữa IN+ và IN−, tần số cắt lý tưởng khoảng 79,6 kHz. Đối chiếu sai số dưới PWM trước khi giữ lọc.

**Quyết định về bảo vệ** theo [dữ liệu Phase 1](4x4-phan-tich-phase-1.md#tvs-và-xung-chuyển-mạch) và P1-A/F.

- Loại 1.5KE36A. [1.5KE47A-E3/54](https://www.vishay.com/docs/88301/15ke.pdf) chỉ để khảo sát. VRWM 40,2 V cao hơn mốc lạnh giả định 38,85 V nhưng VC tới 64,8 V ở 23,1 A. Chưa có mã bảo đảm kẹp dưới mốc sàng lọc 50 V. Kiểm riêng đỉnh áp tại cọc và VDS cục bộ.
- Xét [MINI 997](https://www.littelfuse.com/products/fuses-overcurrent-protection/fuses/automotive-fuses/blade-fuses-shunt/mini/997) với [đế FL1](https://www.littelfuse.com/assetdocs/mini-fl1-datasheet?assetguid=86e3ab08-0473-4acb-98d6-4cf3dbe2f0fa), cùng 58 V DC. Ở 60 °C, 15 A chỉ mang điển hình 12 A, dưới 13,75 A dự phòng. Bản 20 A cần chứng minh phối hợp dây, cọc, đồng, shunt và khả năng cắt. Cả hai đều có thể không đứt khi chỉ có dòng ngắn mạch PV. Chưa duyệt cỡ nào.
- Bảo vệ và ngắt DC phía bình, ngắt phía PV, dây ngoài bo, vít và phụ kiện cách điện phải chọn theo dòng sự cố và cơ khí thực. Các phần này nằm ngoài BOM điện tử. Chưa dùng bộ sạc làm bằng chứng giới hạn dòng nạp.

## Đọc BOM và dự toán

Mỗi dòng có mã đặt hoặc mã phân loại, nguồn tra và số lượng. `lc` chạy từ 11 tới 33 trên lưới 3 × 3 khóa, `rc` từ 11 tới 44 trên lưới 4 × 4 tấm. Tên vị trí là quy ước thiết kế trước khi đánh số lại.

- `SL_mau` gồm một khóa, một diode với tản để thử riêng, hai domino, khối đo và DevKit. Có thể dùng chung linh kiện với bản lắp đủ. Riêng hai MOSFET, một driver và một đệm khoảng [7,69 USD ở giá lẻ](4x4-kich-gate.md#giữ-vom-hay-đổi-driver).
- `SL_bo` là số vị trí nếu dùng phương án của dòng. `BASE` là phương án chính, `DNP` mặc định để trống, `ALT` thay thế cùng vị trí, `HOLD` còn chờ kiểm chứng. Không cộng các phương án thay nhau. Chưa có lệnh mua.
- `SL_tinh_gia` chỉ tính BASE, gồm mua 10 thay vì 9 cho U, QB, RIF và RIN. Đơn giá theo số lượng tính cho cả bo, dấu chấm thập phân. Ô trống là chưa báo giá. Không nhân đơn giá lô với số lượng mẫu để suy ra tiền mua lẻ.
- Giá tham khảo ngày 13/12/2026 theo các đường dẫn trong CSV, quy ước 26.000 đ/USD của Phase 1. Phần có giá **115,2656 USD + 130.340 đ ≈ 3.127.246 đ**. Riêng 17 [domino](https://www.digikey.com/en/products/detail/phoenix-contact/1711725/260395) là 25,279 USD, khoảng 657.254 đ. Nếu dùng đủ 16 tản, cộng riêng 11,776 USD. Chưa gồm DevKit, hai cầu 0 Ω, bảo vệ, tùy chọn, cơ khí, PCB, vận chuyển và thuế. Không cộng chồng với dự trù Phase 1.
- Trong nước ưu tiên [Linh Kiện X](https://www.linhkienx.com/san-pham/on-ap-xung-dc-dc-han-pcb), [JLC Việt Nam](https://jlc.com.vn/linh-kien/i2c-isolators/) và [mẫu S3 của nhóm](esp32-s3-n16r8.md). [JLC có VOM1271T](https://jlc.com.vn/linh-kien/solid-state-relays-mos-output/vom1271t-vishay-intertech/) để so tổng phí. Linh kiện còn lại tra theo MPN ở DigiKey, [INA228 qua LCSC C2887910](https://www.lcsc.com/product-detail/Current-Sensing-Amplifiers_Texas-Instruments-INA228AIDGSR_C2887910.html). Đây là kênh đặt nhập, chưa xác nhận tồn tại Việt Nam. Kiểm lại giá, tồn, phí tách đơn và khả năng giao đúng mã, nhất là INA228, ISO1640 và tụ 10 µF.

[Phase 3](4x4-phase-3.md) đã lập ánh xạ GPIO, rà chân nguồn và boot, kiểm từng bit và đối chiếu 512 mã bằng phần mềm. Các mục P1-A đến P1-G tiếp tục theo dõi độc lập.

</details>
