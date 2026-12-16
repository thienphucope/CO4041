# Rà soát thiết kế PCB 4 × 4 ngày 14/12/2026

**Phạm vi.** Bốn commit PCB trên `main`: `f0c9a77` (Phase 1), `c3e98e4` (Phase 2–4), `60c26fc` (Phase 5–6) và `7ab3297` (footprint cũ). Rà netlist xuất từ [schematic](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_sch), [bản in layout](layout-review.pdf) và [bo](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb). Chỉ đọc, **chưa sửa** thiết kế hay tài liệu. Chưa chạy `verify.py --matlab`.

## Đã kiểm lại

- **DRC.** KiCad 10.0.6 chạy lại với đổ lại đồng, `--severity-all` và kiểm schematic–PCB: 0 vi phạm, 0 kết nối bỏ ngỏ, 0 sai khác. File bo không bị ghi.
- **Chân linh kiện.** INA228 (VSSOP-10), ISO1640 (GND1 về GND_USB, GND2 về PV_MINUS), MCP1702 TO-92 (GND/VIN/VOUT), VOM1271 (OUT+ về DRV/gate, OUT− về SRC) và hai hàng chân DevKit S3 khớp tài liệu hãng và [bảng chân](../phase3/pinout.csv).
- **Kênh khóa.** QMA/QMB mắc ngược chung source. Diode bypass K ở cực +, A ở cực − của tấm.
- **Trạng thái mặc định.** Khi GPIO thả nổi, RPD 2k2 giữ QB tắt nên khóa tắt và dàn về SP.
- **GPIO.** Không dùng chân strapping 3/45/46, chân USB 19/20 hay GPIO35–37.
- **Thư viện.** Mười hai footprint `PV_Custom` trên bo khớp thư viện cả pad lẫn đồ họa.

## Vấn đề còn mở

| # | Mức | Vấn đề | Đề nghị |
|---|---|---|---|
| R1 | Cao | **Anten ESP32.** Anten quay vào lòng bo. Vùng cấm chỉ phủ x = 296–351, y = 117–137 mm. Đồng GND_USB bao sát hai phía, bus PV_MINUS rộng 12 mm bên phải cách mép vùng cấm khoảng 2 mm (ước trên bản in). [Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#positioning-a-module-on-a-base-board) ưu tiên anten nhô ra mép, hoặc chừa 15 mm. Khó sửa sau khi đặt bo. | Quyết trước khi đặt: dời hoặc xoay DevKit cho anten nhô ra mép, hoặc mở rộng vùng cấm hai lớp và dời bus. Thử rẻ trước: cắm DevKit trên socket đặt trên tấm đồng hay nhôm cỡ tương tự, đo RSSI. |
| R2 | Cao | **Tản mang điện.** Tab STPS10L60D là cathode, nên mỗi [tản V5229W](../../archives/PV_Reconfig_4x4/libs/PV_Custom.pretty/V5229W_HOLD.kicad_mod) ở một điện áp nút khác nhau. Hai tản cạnh nhau cách 3 mm. Chạm hoặc cong tản sẽ chập một hoặc nhiều tấm. | Chốt bắt buộc đệm cách điện từng tản hoặc nới khe. Hiện vẫn HOLD. |
| R3 | Trung bình | **Kích thước và giá.** Bo 368 × 228 mm, hai lớp 2 oz. | Lấy báo giá theo đúng stackup trước khi coi kích thước là cố định. |
| R4 | Thấp | **Courtyard.** DRC bỏ qua `missing_courtyard` cho cả bo. Chỉ `V5229W_HOLD` thiếu courtyard, va chạm tản đang dựa vào [verify.py](verify.py). | Thêm courtyard theo hình bao tản cho footprint này rồi bật lại kiểm tra. |
| R5 | Thấp | **Footprint cũ.** Commit `7ab3297` thêm năm footprint không dùng trên bo: DCDC_VRB1205YMD_6WR3 (nhánh 12 V đã bỏ), NetTie_2_SMD_1mm (NT1 đã bỏ), Fuseholder_5x20mm, Fuseholder_Blade_Auto_15A, TerminalBlock_KF7.62_2P. Tên commit dễ hiểu là đang dùng. | Dời sang `libs/legacy/` hoặc xóa. |
| R6 | Thấp | **Tài liệu lỗi thời.** Mục "Đối chiếu log ↔ schematic" trong [task 12](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-cần-làm) còn ghi "thay MOSFET 40 V và loại TVS 1.5KE36A". Schematic đã dùng CSD18533KCS 60 V, TVS đang HOLD. | Viết lại mục này hoặc đánh dấu xong phần đã thay. |

Không nhắc lại các mục đã theo dõi riêng: mức thấp I²C qua ISO1640 ([nguồn đo](../4x4-nguon-do.md)), F1 và D_TVS1 (P1-F), tốc độ bật chậm của VOM và SOA (P1-D).
