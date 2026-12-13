# PCB 4 × 4 — Phase 3, pinout và netlist

**Hoàn thành thiết kế và kiểm thử phần mềm ngày 13/12/2026.** Kế thừa [BOM Phase 2](11-pcb-4x4-phase-2.md). [Sơ đồ khối, bảng 44 chân và quy trình khởi động](../../pcb/4x4-phase-3.md) áp dụng cho ESP32-S3 N16R8 2 × 22. Schematic cũ, board thật và firmware chưa được xác nhận với ánh xạ này.

## Dữ liệu bàn giao

| Tệp | Kết quả |
|---|---|
| [pinout.csv](../../pcb/phase3/pinout.csv) | 44 chân J1/J3, gồm 18 chân có net và 26 chân để hở. Có thêm số pad nếu dùng footprint nguyên bo |
| [switches.csv](../../pcb/phase3/switches.csv) | 9 dòng bit → khóa → GPIO → socket → tín hiệu → hai nút |
| [netlist.csv](../../pcb/phase3/netlist.csv) | 108 net mục tiêu, 423 đầu nối logic, kể cả pad tùy lắp. Diode dùng K/A, F1 và D_TVS giữ vị trí chờ duyệt |
| [states.csv](../../pcb/phase3/states.csv) | 512 mã kèm chuỗi bit và mặt nạ GPIO để đối chiếu firmware |

**Điều khiển.** Bit 8 → 0 tương ứng S11 S12 S13 S21 S22 S23 S31 S32 S33 và GPIO 4, 5, 6, 7, 10, 11, 12, 13, 14. Mức cao yêu cầu đóng. Giữ riêng GPIO8/9 cho SDA/SCL qua ISO1640, 100 kHz, INA228 ở 0x40. Tránh GPIO18 do có xung cao lúc cấp nguồn. Mục tiêu khi reset là SP, còn phải đo trên mẫu.

| Ca kiểm tra | Kết quả |
|---|---|
| 9 mã bật riêng | Đúng chân J1, kênh, cặp nút và chiều đánh số |
| SP 0, TCT 511, BL 341, HC 170 | Mặt nạ lần lượt 0x00000000, 0x00007CF0, 0x00005450, 0x000028A0 |
| 16 tấm và 12 nút giữa | Đúng cực, hàng 1 ở PV+, hàng 4 ở PV− |
| Nguồn, mass, I²C và shunt | Đúng các chân dự kiến, ALERT để hở. Chưa kiểm điện áp và mức logic thực |
| So [SmAll](../../../pvreconfig-sim/results/exhaustive_4x4.mat) bằng MATLAB R2026b | Đạt 512/512, mỗi mã có mặt nạ riêng |
| Cố ý đảo Q11A.2 với Q21A.2 trên bản sao tạm | Bộ kiểm thử phát hiện sai Q11A.2 trên N1_1. Bản chính giữ nguyên |

## Chạy lại

Từ thư mục gốc repo, chạy [trình kiểm CSV và BOM](../../pcb/phase3/generate.py) rồi [kiểm thử MATLAB](../../../pvreconfig-sim/grid/test_pinout_4x4.m). Không cần chạy lại quét mô phỏng.

```powershell
python docs/pcb/phase3/generate.py
matlab -batch "addpath('pvreconfig-sim/grid'); test_pinout_4x4"
```

Khi đổi thiết kế, cập nhật khai báo trong generate.py, dùng `--write` để sinh lại bốn CSV, rà thay đổi với tài liệu hãng và cập nhật kiểm thử độc lập nếu yêu cầu đã đổi.

## Chuyển tiếp

- **[Task 12, Phase 4](../undone/12-pcb-4x4-ke-hoach-6-phase.md)** dùng các net để phân nhóm dòng, khoảng cách, via, đường Kelvin, vòng gate và source. [Đã bàn giao Phase 4 ngày 14/12](13-pcb-4x4-phase-4.md).
- **[Task 05, Phase 5](../undone/05-thiet-ke-pcb.md)** thay pinout 30 chân cũ, kiểm biến thể J3 và đường 5 V. So netlist xuất từ KiCad theo từng chân với bảng đích và chạy ERC.
- **[Task 06](../undone/06-firmware-esp32.md)** kiểm mặt nạ firmware trên cả 512 mã, sau đó đo boot, reset, mất nguồn, I²C, từng khóa và bốn cấu hình trên phần cứng. Chưa chốt thời gian chờ hoặc duyệt ghép dàn.
