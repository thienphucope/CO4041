# Bàn giao PCB P10 ngày 16/12/2026

**Chưa duyệt đặt bo hoặc ghép dàn.** Mở [project KiCad 10](../../../kicad/PV_Reconfig_4x4.kicad_pro) trong `kicad/`. Dùng bản P10 150 × 150 mm, hai lớp đồng 2 oz. R8 và R9 chỉ để đối chiếu.

## Việc đầu tiên khi tiếp tục

Chốt yêu cầu vùng cấm đồng dưới chín VOM1271T với nhóm. [Sheet kênh](../../../kicad/Switch_Channel.kicad_sch) ghi ≥ 4,90 mm trên F.Cu và B.Cu. [Luật PCB](../../../kicad/PV_Reconfig_4x4.kicad_dru) dùng khoảng cách logic–PV 1,50 mm và NT1 nối GND_LOGIC với PV_NEG. Kết quả DRC hiện tại chưa xác nhận yêu cầu 4,90 mm.

- [ ] Đối chiếu [hình U11 và U33](doi-chieu-D-Q.pdf) với đồng đã đổ. Trên B.Cu, khe qua tâm tám kênh khoảng 1,60 mm. Đường N33 rộng 4 mm đi qua tâm U33. Trên F.Cu, mép via source cách mép pad 2 khoảng 3,70 mm ở cả chín kênh.
- [ ] Ghi lại yêu cầu đã thống nhất và lý do. Nếu giữ mức 4,90 mm, chỉnh vùng đổ, via và đường N33, thêm vùng cấm hoặc luật kiểm trên cả hai lớp. Đồng bộ ghi chú sơ đồ và kiểm tra lại cả chín kênh.
- [ ] Sửa tên và giá trị Q111 đè lên ký hiệu trong sheet dùng chung. Kiểm cả chín trang kênh sau khi xuất PDF.

## Trước khi đặt bo

- [ ] Rà [sáu cảnh báo bề rộng](check.rpt) ở nhánh hồi NT1 và nhánh đo J3.6. Xác minh đường mass khi cấp USB riêng, nạp và đo. Đối chiếu pinout, shunt R005 và VBUS trên module INA228 thật.
- [ ] Chốt F1 và D50 đang HOLD. Đặt mẫu lên [bản in 1:1](../../../output/pdf/layout-P10.pdf), kiểm cọc, tab, đế cầu chì, socket, USB, anten, lối dây và TP4–TP7 mặt sau. Mô hình cọc và F1 chỉ minh họa. ESP32-S3 và INA228 mới thể hiện socket.
- [ ] Lấy báo giá PCB đúng số lượng, kích thước và độ dày đồng. Cập nhật [dự toán](../../../outputs/p10-20261216/du-toan-P10.xlsx) theo tồn kho, đơn giá, vận chuyển, thuế và công hàn. Chuyển số liệu đã xác nhận cho chương 05 và phụ lục D.
- [ ] Sau khi sửa, đổ đồng và chạy [bộ kiểm P10](README.md#kiểm-lại-từ-thư-mục-gốc). Cập nhật báo cáo kiểm, ảnh 3D, tọa độ, BOM và bản in nếu có thay đổi. Giữ lại chỉnh sửa tay khi thử lại script bố trí.

## Kiểm chứng phần cứng

Theo dõi [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) và [task 05](../../progress/undone/05-thiet-ke-pcb.md). Thử một khóa trước khi thử cả chín kênh. Ghi dòng GPIO, VGS, thời gian đóng cắt, đáp ứng lúc boot/reset/Wi-Fi, xung PWM và nhiệt ở MOSFET, diode, shunt và đầu nối. Dùng [hai lớp đồng P10](../../../output/pdf/copper-P10.pdf) khi rà các ca tải.

## Mốc đã kiểm

- [BOM](bom.csv) gồm 142 vị trí, trong đó 130 vị trí có [model 3D](P10-3D.glb). Đã đối chiếu [16 diode hai chân, 18 MOSFET ba chân và 9 LED](P10-vi-tri-linh-kien.png). Sơ đồ và đường đồng giữ nguyên khi thêm model.
- ERC không có lỗi hoặc cảnh báo. DRC không có lỗi, kết nối hở hoặc sai khác sơ đồ. Bộ kiểm xác nhận 512/512 mặt nạ GPIO khớp netlist. Chưa có kết quả thử trên bo thật.
- Dự toán mua mới khoảng 1,69 triệu đồng cho linh kiện trên bo, 2,01 triệu đồng nếu mua cả hai module. Chưa tính PCB, công hàn, thuế và vận chuyển.
