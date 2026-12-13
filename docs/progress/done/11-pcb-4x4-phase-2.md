# PCB 4 × 4 — Phase 2, kiến trúc và BOM

**Hoàn thành phần thiết kế ngày 13/12/2026.** Nhóm yêu cầu thực hiện Phase 2 trong lúc chờ nghiệm thu phần cứng Phase 1. [Task 12](../undone/12-pcb-4x4-ke-hoach-6-phase.md) vẫn mở cho các phase tiếp theo.

## Bàn giao

| Tệp | Nội dung đã hoàn thành |
|---|---|
| [Kiến trúc và tính chọn](../../pcb/4x4-phase-2.md) | Sơ đồ khối, lý do chọn linh kiện, cách ly, nhiệt, bảo vệ và dự toán |
| [BOM CSV](../../pcb/4x4-bom-phase-2.csv) | Mã đặt hàng, số lượng mẫu và cả bo, nguồn mua, giá tham khảo, lựa chọn thay thế |
| [Bảng kiểm footprint](../../pcb/4x4-project-log.md#bảng-kiểm-footprint-phase-2) | Đối chiếu bản vẽ hãng với thư viện KiCad 10, các thư viện cần thêm và rủi ro cơ khí |

## Quyết định thiết kế

- 16 cọc tấm và 1 cọc ra Phoenix 1711725, mỗi tấm có STPS10L60D. Mỗi khóa gồm 2 CSD18533KCS, VOM1271T và đệm DMN2056U-7. Bắt đầu Rg 100 Ω riêng, chưa lắp Cgs ngoài.
- DevKit ESP32-S3 N16R8 nhận USB Suoer. Nguồn đo dùng B0505S-1WR3 với tải 180 Ω 1 W, MCP1702 3,3 V và ISO1640BDR cho I²C. Tách GND_USB khỏi PV_MINUS.
- INA228AIDGSR hàn trực tiếp. Shunt Bourns CRE2512-FZ-R005E-3 5 mΩ 3 W, 1%, TCR ±50 ppm/°C. VBUS ở phía dàn, đo dòng Kelvin.
- Chọn mẫu để thử riêng một khóa, nguồn đo và diode trước khi nhân kênh. Các mã F1, TVS, đế và tản vẫn chờ xác minh.

## Kiểm tra và chi phí

Đã kiểm **34 dòng** gồm 22 BASE, 4 DNP, 4 ALT, 4 HOLD. Phân biệt số lượng lắp, số lượng để tính giá và linh kiện mua dư. Phần có giá là **115,2656 USD + 130.340 đ**, tương đương **3.127.246 đ** theo 26.000 đ/USD. Chưa gồm DevKit, hai cầu 0 Ω, linh kiện bảo vệ, tản, tùy chọn, cơ khí, PCB, thuế và vận chuyển. Giá tham khảo, chưa xác nhận tồn và giao hàng.

**Chuyển tiếp.** [Phase 3](12-pcb-4x4-phase-3.md) đã dùng BOM này để kiểm số lượng vị trí điện. Phase 4 tính đường đồng, lỗ và vành đồng. Phase 5 sửa pad VOM, shunt và INA228, xác minh chân diode, thay đế ATO/ATC nếu chọn MINI, rà tản và socket. [P1-A đến P1-G](../undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) vẫn mở. Chưa đặt hàng hoặc thay KiCad.
