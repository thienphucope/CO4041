# PCB 4 × 4 — Phase 5, schematic và đồng bộ PCB

**14/12/2026.** [Project KiCad](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) đã có ESP32-S3 44 chân, chín sheet khóa S11–S33, 16 đầu tấm và diode, khối đo INA228 với R005, nguồn và I²C cách ly. Đã bỏ NT1 và nhánh cấp 12 V cũ.

- [Schematic PDF](../../pcb/phase5/schematic.pdf) có 10 trang. ERC đạt 0 lỗi và 0 cảnh báo.
- [BOM từ KiCad](../../pcb/phase5/bom.csv) gồm 174 vị trí. Cộng 36 điểm đo thành 210 footprint. Đã kiểm 508 pad điện.
- [Script và hướng dẫn](../../pcb/4x4-phase-5.md#chạy-lại) đối chiếu 108 net, 423 đầu nối logic, chân NC, J3 và tên net phân cấp. MATLAB đạt 512/512 trên netlist xuất từ KiCad.
- [Nhật ký](../../pcb/4x4-project-log.md) ghi thay đổi thư viện, lỗi đã sửa và kết quả DRC. [Bản in 1:1](../../pcb/phase5/footprints-1to1.pdf) dành cho buổi thử cơ khí.

[Task 05](../undone/05-thiet-ke-pcb.md) và [task 12](../undone/12-pcb-4x4-ke-hoach-6-phase.md) tiếp tục theo dõi Phase 6 và phần cứng. Còn 373 kết nối chưa đi dây. Chưa duyệt F1, TVS, tản, đặt bo hay ghép dàn.
