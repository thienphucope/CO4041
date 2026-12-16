# PCB 4 × 4 Phase 6 — Layout và hồ sơ rà soát

**14/12/2026.** Đã hoàn thành phần thiết kế [PCB chính](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb) và [quy trình thử](../../pcb/phase6/kiem-thu.md). Chưa đo phần cứng hoặc duyệt sản xuất.

- Đường bao 368 × 228 mm, hai lớp 2 oz, 16 cọc đấu tấm, một đầu ra, chín khóa, 16 vị trí tản HOLD và tám lỗ M3.
- KiCad 10.0.6 báo ERC và DRC sạch, 0 kết nối bỏ ngỏ và 0 sai khác schematic–PCB sau khi đổ lại đồng. MATLAB R2026b đạt 512/512 từ netlist KiCad. Xem [báo cáo và lệnh chạy lại](../../pcb/4x4-phase-6.md).
- Dùng [PDF A3](../../pcb/phase6/layout-review.pdf), [BOM tương tác](../../pcb/phase6/ibom-review.html) và [Gerber, drill](../../pcb/phase6/PV_4x4_P6-REVIEW-ONLY.zip) để rà soát. Đối chiếu linh kiện thực và [BOM](../../pcb/phase5/bom.csv). F1 và D_TVS1 chưa chốt. Không nối tắt F1.

Giữ [task 05](../undone/05-thiet-ke-pcb.md) và [task 12](../undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) mở cho xác nhận xưởng, cơ khí, bảo vệ và P1-A đến P1-G.
