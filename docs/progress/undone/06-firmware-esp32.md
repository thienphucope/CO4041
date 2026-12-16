# Firmware ESP32: đo, điều khiển công tắc, thuật toán chọn cấu hình (mốc M5)

**Ưu tiên:** trung bình (sau khi có PCB) · **Phụ trách:** firmware (Hoàng Ngô Thiên Phúc) · Kế hoạch: tuần 6–8

> **17/12/2026 · Chuyển sang kỳ sau:** GĐ1 không có bo thật, kỳ sau mới đặt làm bo. Báo cáo ch.06 đã có giả mã thuật toán 4 × 4 và bảng tham số khởi đầu (`fig:gia-ma`, `tab:tham-so-fw`): tập ứng viên 86 mã, t_on 10 ms, một lần quét khoảng 2,2 s, ngưỡng đổi 5 %, T_q chưa chọn. Ngưỡng bảo vệ khởi đầu theo dòng bus 13,75 A và áp 38,85 V; P10 không có cảm biến nhiệt. Viết firmware và chỉnh tham số khi có bo.

## Cập nhật cho bản sau P6 ngày 14/12/2026

ESP32 dùng [USB 5 V độc lập](../../pcb/4x4-plan.md#nguồn-usb-và-mass-đo). Kiểm khởi động lại sau khi nguồn ngoài ngắt và xác nhận module INA228 đã có dữ liệu mới trước khi quét. Cập nhật địa chỉ I²C và hiệu chuẩn theo module và shunt thực.

## Quy ước của P6 ngày 13/12/2026

Dàn 4 × 4 dùng ESP32-S3 N16R8 44 chân lấy nguồn từ USB 5 V của Suoer ST-S1230 và INA228 hàn trực tiếp với shunt R005 5 mΩ 3 W. Theo [kế hoạch PCB](../../pcb/4x4-plan.md#quy-ước-matlab), lưu mã 0–511 trong biến ít nhất 9 bit. S11 ở bit 8, S33 ở bit 0. Dùng [pinout Phase 3](../../pcb/4x4-phase-3.md) và kiểm nhãn [mẫu Shopee](../../pcb/esp32-s3-n16r8.md) trước khi chạy. GPIO35–37 dành cho bộ nhớ Octal.

**Ánh xạ cho firmware.** Tra [GPIO theo bit 0 đến 8](../../pcb/phase3/switches.csv) bằng `[14,13,12,11,10,7,6,5,4]`. Chỉ cập nhật mặt nạ `0x00007CF0`, mức cao yêu cầu đóng. GPIO8 là SDA, GPIO9 là SCL. Dùng địa chỉ 7 bit 0x40. Mục tiêu khởi động SP, không tự đóng TCT theo bản cũ. Firmware chỉ bắt đầu quét sau khi kiểm nguồn và có mẫu đo mới.

[Kết quả Suoer](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) đặt ESP32 ở miền BAT− và INA228 ở miền PV−, qua I²C cách ly. [Phương án thử](../../pcb/4x4-nguon-do.md) dùng ISO1640, 100 kHz và CNVRF. Chưa ấn định thời gian chờ chuyển khóa.

## Việc cần làm

- [ ] Thử trường hợp ESP32 khởi động trước nguồn INA228 hoặc nguồn đo mất riêng. Kiểm tra lại giao tiếp, hiệu chuẩn và độ mới của mẫu trước khi xếp hạng cấu hình.

- [ ] Sau mỗi lần cấp nguồn hoặc reset, khởi tạo INA228 theo shunt, địa chỉ và dải đo thực của module. Tính ADCRANGE, CURRENT_LSB, POWER_LSB, SHUNT_CAL, kiểm điểm không, nhiều dòng chuẩn và bão hòa. [Hệ số R005 của P6](../../pcb/4x4-plan.md#shunt-và-hiệu-chuẩn-ina228) chỉ dùng đối chiếu.
- [ ] Kiểm tra khởi động khi USB độc lập mất rồi có điện trở lại (USB Suoer nếu thử riêng bản P6). Xác nhận trạng thái của 9 khóa, giao tiếp I²C và số đo trước khi quét.
- [ ] [Đo chu kỳ PWM và đối chiếu với V và I đồng thời](../../pcb/4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm). Không xếp hạng từ tích hai giá trị trung bình. Kiểm lệch pha, mẫu cũ và độ trôi so với TCT.
- [ ] Theo [Phase 3 mới](../../pcb/4x4-phase-3.md#phương-án-sau-p6), xác minh cực tính lệnh và mặc định SP khi boot/reset cho tầng kích đã chọn. Cập nhật thời gian chờ từ phép đo cặp ST. Không quét khi mất dữ liệu đo.
- [ ] Hiện thực thuật toán chọn cấu hình. Ứng viên lấy từ kết quả mức 2 ([undone/02](02-chay-muc-2-day-du.md)): so sánh quét tập trạng thái chọn trước, quét khi công suất đổi và leo đồi. Thời gian chuyển và đo thật phải khớp giả thiết của mô phỏng, hoặc đưa ngược vào mô phỏng.
- [ ] Ghi dữ liệu (thời gian, trạng thái, V, I, P) và gửi lên nền tảng IoT.
- [x] [Đối chiếu ánh xạ thiết kế với MATLAB](../done/12-pcb-4x4-phase-3.md) đủ 512 mã.
- [ ] So đầu ra của hàm điều khiển trong firmware với [states.csv](../../pcb/phase3/states.csv) cho 512 mã. Kiểm từ chối mã ngoài dải, boot, reset và lỗi nguồn.
- [ ] Trên PCB kiểm từng khóa, SP, TCT, BL, HC và hiệu chuẩn phép đo.

## Ghi chú lịch sử từ schematic 4 × 4 (07/12/2026)

Bảng GPIO sau dành cho DevKit 30 chân và INA226 cũ. Cần xác minh lại thời gian chờ, trạng thái khởi động và điện năng tiêu thụ với phần cứng mới.

Xem [05, mục "Schematic 4 × 4"](05-thiet-ke-pcb.md).

- **Chân điều khiển:** S11 GPIO13, S12 GPIO14, S13 GPIO16, S21 GPIO17, S22 GPIO18, S23 GPIO19, S31 GPIO23, S32 GPIO25, S33 GPIO26. INA226 qua I²C: SDA GPIO21, SCL GPIO22 (kéo lên 4,7 kΩ).
- GPIO cao thì LED của VOM1271 sáng, công tắc đóng. Khi ESP32 khởi động lại, mất nguồn hay ngủ sâu, GPIO thả nổi nên mọi công tắc mở và dàn về SP.
- [ ] Sau mỗi lần đổi trạng thái, đợi khoảng 100 ms trở lên rồi mới đo (VOM1271 nạp gate 2 × IRLB3034 mất cỡ vài chục ms). Cập nhật giả thiết 20 ms mỗi trạng thái trong `algo/run_arr05.m`.
- [ ] Ngay sau khởi động, đặt lại cấu hình mặc định (TCT khi tấm nóng), vì lúc khởi động dàn ở SP.
- [ ] Ban đêm cho ESP32 ngủ sâu: ESP32 và DC-DC hao khoảng 1 W liên tục, khoảng 2 Ah mỗi ngày, cỡ 10 % pin 20 Ah.
