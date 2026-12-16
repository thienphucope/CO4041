# PCB 4 × 4 R8 · 200 × 150 mm

**Bản rà soát ngày 14/12/2026. Chưa duyệt gia công hay ghép dàn.** Mở [project R8](../../archives/PV_Reconfig_4x4_compact/PV_Reconfig_4x4.kicad_pro) hoặc [layout](../../archives/PV_Reconfig_4x4_compact/PV_Reconfig_4x4.kicad_pcb) trong thư mục `docs/archives/PV_Reconfig_4x4_compact`. [R7](../r7/README.md) nằm bên cạnh trong `docs/archives/PV_Reconfig_4x4`.

[Bản in A4 1:1](layout-R8.pdf) · [Mặt trên](R8.png) · [Sơ đồ giữ nguyên](../r7/schematic-R7.pdf) · [BOM giữ nguyên](../r7/bom-R7.csv) · [ERC](erc.rpt) · [DRC và đối chiếu schematic](check.rpt) · [Kiểm tra bổ sung](audit.txt)

[Bàn giao dựng 3D sản phẩm hoàn chỉnh](handoff-3d.md) · [Tọa độ 214 footprint](assembly-map.csv)

![Bố trí R8 với hai hàng cọc PV, chín cụm khóa và socket ESP32 bên phải](R8-angle.png)

## So với R7

| Hạng mục | R7 | R8 |
|---|---:|---:|
| Viền bo | 312 × 228 mm | 200 × 150 mm |
| Diện tích | 711,36 cm² | 300 cm², giảm 57,8% |
| Bước cụm khóa ngang × dọc | 56 × 48 mm | 35 × 36 mm |
| Bước tâm cọc PV | 21–35 mm | 13 mm trong cặp, 22 mm giữa hai cặp |
| Đường từ cọc tới diode | 20 mm | 11,5 mm |
| Cụm via tại mỗi lần chuyển lớp N2 hoặc N3 | 12 | 6 |
| Via chuyển lớp bus dương | 20 | 16 |

Thử đặt ba hàng khóa trên bo **180 × 120 mm** với bước dọc 26,5 mm làm chồng vùng lắp linh kiện. Ví dụ, QB23 và RIN23 vướng QMB33, QB31 vướng D32. Bản thử dừng ở bước bố trí. Mốc này chỉ đánh giá cách xếp một mặt đã thử. R8 dùng phương án dự phòng 200 × 150 mm. Giữ hai lớp đồng 2 oz, 16 diode trên bo, 18 STP55NF06L, mạch đệm, cách ly, module INA228 nối dây và nguồn USB độc lập. Linh kiện đều ở mặt trước.

## Kiểm tra thiết kế

KiCad 10.0.6 báo 0 lỗi và cảnh báo ERC, 0 vi phạm DRC sau đổ đồng, 0 kết nối hở và 0 sai khác với sơ đồ. Các mục bỏ qua theo cấu hình R7 nằm cuối hai báo cáo. [Script](verify.py) so R8 với R7 về sơ đồ, project, quy tắc, 214 footprint kể cả tám lỗ gá, trạng thái lắp và 494 pad điện. Đã đối chiếu 512 mã GPIO với bảng Phase 3. Đây là kiểm tra ánh xạ, chưa chạy lại mô phỏng công suất.

Đường gate ở mặt trước, có vùng hồi source phía sau. Đã kiểm cả hai mặt đồng tại tâm via của 12 cụm nhánh và cụm bus dương. Bề rộng lấy mẫu ở 18 đoạn gồm 6,0–7,8 mm trên đường bus, 3,8 mm trên N2 và 3,65 mm trên N3. Phép kiểm lấy 11 điểm mỗi mặt cắt, cách nhau tối đa 0,2 mm dọc đường. Phép đo dựa trên hình đa giác đã đổ, chưa trừ lỗ khoan. Cần xác minh cổ đồng sát pad, mạ lỗ, chia dòng và nhiệt theo [Phase 4](../4x4-phase-4.md).

Chạy ở thư mục gốc với Python đi kèm KiCad 10. Nếu đã sửa layout, đổ đồng và lưu trong KiCad trước khi kiểm.

```powershell
$bin = 'D:/Programs/KiCad/10.0/bin'
$base = 'docs/archives/PV_Reconfig_4x4_compact/PV_Reconfig_4x4'
& "$bin/kicad-cli.exe" sch erc --exit-code-violations -o docs/pcb/r8/erc.rpt "$base.kicad_sch"
& "$bin/kicad-cli.exe" pcb drc --refill-zones --all-track-errors --schematic-parity --exit-code-violations -o docs/pcb/r8/check.rpt "$base.kicad_pcb"
& "$bin/python.exe" -B docs/pcb/r8/verify.py
```

## Cần thử với mẫu thật

- In A4 ngang ở 100%, đo vạch chuẩn 100 mm. Đối chiếu tám lỗ M3 mới, vít, 32 dây PV, hai dây dòng đi module và không gian thao tác cọc. Hàng trên từ trái sang phải là P21, P11, P22, P12, P23, P13, P24, P14. Hàng dưới là P31, P41, P32, P42, P33, P43, P34, P44.
- Hai chân J_INA1 đều thuộc đường dương. Xác minh chiều dòng và thứ tự chân module theo [bảng chân R7](../r7/README.md#ina228-đặt-riêng-trong-hộp). Giữ GND_USB tách khỏi PV_MINUS.
- Rà các tab TO-220 giữa hàng diode trên và hàng MOSFET đầu. Khoảng cách giữa hai đường biên courtyard chỉ khoảng 0,6 mm tại chỗ gần nhất. Kiểm dung sai, độ nghiêng sau hàn, cách điện và nhiệt nhiều diode cùng dẫn trong hộp.
- J1 bắt đầu tại (152, 87) mm. Chỉ lắp một hàng J3. Cổng USB hướng xuống cạnh dưới. Kiểm vỏ cáp, vùng anten và Wi-Fi. Mô hình 3D thiếu thân DevKit, module, dây, DC-DC và linh kiện HOLD.
- **F1 và D_TVS1 vẫn HOLD.** F1 để trống làm hở đầu ra. Không nối tắt. Vẫn còn [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).
