# PCB 4 × 4 — Phase 4, quy tắc thiết kế

**Bàn giao ngày 14/12/2026.** Đã áp dụng quy tắc 2 oz trong project chính và thử phương án 1 oz trên bản tạm. [Task 12](../undone/12-pcb-4x4-ke-hoach-6-phase.md) còn theo dõi các phép đo và Phase 5–6.

## Đầu ra và kết quả kiểm

| Đầu ra | Kết quả |
|---|---|
| [Project KiCad](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) | 10 net class ngoài Default. Mỗi net trong [108 net Phase 3](../../pcb/phase3/netlist.csv) khớp đúng một nhóm thiết kế |
| [Custom rules](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_dru) | 22 quy tắc cho độ rộng, via, vành đồng, mép bo, lớp, khoảng cách USB và các vùng ngoại lệ |
| [Tính toán](../../pcb/4x4-phase-4.md) và [CSV tổn hao](../../pcb/phase4/losses.csv) | 22 trường hợp cho 2 oz và 1 oz. Bus 13,75 A, khóa 6,875 A, bypass 6,775 A dựa trên dự phòng Phase 1 |
| [Xuất cấu hình](../../pcb/phase4/pv_rules.py) | Kiểm cả 22 tên quy tắc, độ rộng của từng nhóm và khả năng từ chối ghi đè thư mục có sẵn |
| [Kiểm thử KiCad 10.0.6](../../pcb/phase4/test_rules.py) | Mỗi bo thử phát hiện đủ 124 ca sai dự kiến. 125 báo lỗi vì một cặp pad xuyên lỗ xuất hiện trên hai lớp. Không có lỗi hình học ngoài dự kiến |

## Phương án đi dây

| Đường | 2 oz, mục tiêu / tối thiểu | 1 oz, mục tiêu / tối thiểu |
|---|---:|---:|
| Bus | 10 / 6 mm | 20 / 12 mm |
| Khóa và nhánh riêng | 4 / 2,5 mm | 8 / 5 mm |
| Nguồn USB | 0,8 / 0,5 mm | 0,8 / 0,5 mm |
| Gate | 0,30 / 0,25 mm | 0,30 / 0,25 mm |
| Kelvin sau R_F | 0,20 / 0,20 mm | 0,20 / 0,20 mm |

Đường công suất ưu tiên đi một lớp. Khi chuyển toàn dòng, dự trù 11 via cho bus, 6 via cho khóa hoặc bypass, giả định đồng mạ thành lỗ 15 µm và 1,5 A/via có dự phòng. Cần kiểm lại số via, chia dòng và nhiệt theo xưởng và layout. Xem [các lệnh tái lập](../../pcb/4x4-phase-4.md#tái-lập).

## Việc còn lại

- **[Phase 5](../undone/05-thiet-ke-pcb.md)** sửa schematic và thư viện theo BOM, giữ tên net hoặc cập nhật mẫu tên tương ứng, kiểm ERC và so netlist. Dùng chân tạo hình cho MCP1702 hoặc sửa footprint để đạt vành đồng 0,26 mm. Kiểm PS_ISO khi đổi số linh kiện và giữ pad DGS của INA228 theo bản vẽ hãng.
- **Phase 6** đặt stackup theo đồng thực, tạo Rule Area tại đúng chỗ, kiểm cặp Kelvin, gate F.Cu và hồi source B.Cu, đường hẹp sau fill, via và tản. Chạy DRC lại sau đồng bộ. Bo chính chỉ có đường bao nên kết quả 0 lỗi hiện tại chưa xác minh layout.
- **[P1-A đến P1-G](../undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp)** vẫn mở. Chưa duyệt ghép dàn hoặc đặt gia công.
