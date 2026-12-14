# Phase 3 — Ánh xạ chân và kết nối logic 4 × 4

## Phương án sau P6

[Giải thích thiết kế](4x4-co-so-thiet-ke.md) · [KiCad R7 và kết quả kiểm](r7/README.md) · 14/12/2026

Các kết nối dưới đây định nghĩa chức năng của mạch mới. [Pinout DevKit](phase3/pinout.csv) và [bảng khóa](phase3/switches.csv) là mốc chân giữ từ P6. [Netlist CSV](phase3/netlist.csv) vẫn mô tả phần đo rời, nguồn cách ly và tầng đệm cũ.

### Ma trận và từ điều khiển

Đọc từ phía PV+ xuống PV−. Với cột c từ 1 tới 4, chuỗi nối cố định là `PV_ARRAY_PLUS → P1c → N1_c → P2c → N2_c → P3c → N3_c → P4c → PV_MINUS`. Cọc tấm có chân 1 dương, chân 2 âm. Cathode diode nối cực dương, anode nối cực âm. Chín khóa chỉ thay đổi đường ngang giữa các nút cùng tầng.

| Bit | Khóa | GPIO | Chân socket | Drain trái | Drain phải |
|---:|---|---:|---|---|---|
| 8 | S11 | 4 | J1.4 | N1_1 | N1_2 |
| 7 | S12 | 5 | J1.5 | N1_2 | N1_3 |
| 6 | S13 | 6 | J1.6 | N1_3 | N1_4 |
| 5 | S21 | 7 | J1.7 | N2_1 | N2_2 |
| 4 | S22 | 10 | J1.16 | N2_2 | N2_3 |
| 3 | S23 | 11 | J1.17 | N2_3 | N2_4 |
| 2 | S31 | 12 | J1.18 | N3_1 | N3_2 |
| 1 | S32 | 13 | J1.19 | N3_2 | N3_3 |
| 0 | S33 | 14 | J1.20 | N3_3 | N3_4 |

Bit 1 yêu cầu đóng. SP = 0, TCT = 511, BL = 341 và HC = 170. Với hai phương án kích tác động mức cao, mặt nạ GPIO tương ứng là `0x00000000`, `0x00007CF0`, `0x00005450` và `0x000028A0`. Từ điều khiển 9 bit khác mặt nạ thanh ghi GPIO. GPIO8 và 9 dành riêng cho I²C. Mục tiêu khi reset là SP kể cả khi chân đang ở trở kháng cao.

### Giao diện module và nguồn

| Điểm logic | Kết nối chức năng | Điều kiện |
|---|---|---|
| GPIO8 / J1.12, GPIO9 / J1.15 | SDA, SCL của module qua I²C | Dự kiến 100 kHz, mức 3,3 V. Địa chỉ phụ thuộc cầu cấu hình trên module. Kiểm điện trở kéo lên đã có trước khi thêm. |
| USB độc lập | Nuôi DevKit. Chân 3V3 cấp logic nếu module cho phép | J1.21 chỉ cấp nhánh 5 V khi xác nhận đường nguồn và dòng cho phép của DevKit. |
| GND điều khiển | Phương án trực tiếp có một điểm tham chiếu PV− | Không có đường về BAT− qua cáp nạp, sạc pin dự phòng, thiết bị đo hoặc dây phụ. Nếu chưa xác minh, giữ hai miền và cách ly. |
| Đầu dòng vào / ra | PV_ARRAY_PLUS → shunt module → PV_SHUNT_OUT → F1 → PV_OUT_PLUS | Quy ước dòng dương từ dàn sang sạc. Chân dòng lớn tách chức năng khỏi header logic. |
| VBUS và GND đo | Điện áp đầu dàn so với PV− | Xác định VBUS lấy trước hay sau shunt. ALERT chưa dùng, kiểm theo chân thực. |

R7 dùng [hai đầu nối J_INA1 và J_INA2](r7/README.md#ina228-đặt-riêng-trong-hộp). Số chân thuộc đầu nối trên bo. Xác minh chân của module riêng trước khi đấu dây.

### Quan hệ giữa một lệnh và phần cứng

Ví dụ S22 dùng bit 4, giá trị 16. GPIO10 cấp dòng LED VOM qua điện trở hoặc điều khiển QB22 để đóng dòng từ 5 V. Đầu ra VOM tham chiếu SRC_22, điều khiển cặp ST nối N2_2 và N2_3. Ở cả hai phương án, bit khác giữ nguyên. Chín SRC độc lập với nhau và với GND điều khiển.

Kiểm từng bit đơn phát hiện đảo chân mà phép thử SP/TCT không thể thấy. BL và HC kiểm hai mẫu xen kẽ. Kiểm đủ 512 mã đối chiếu ma trận kết nối với MATLAB. R7 đã khớp 512/512 mặt nạ GPIO khi đối chiếu netlist mới với bảng trạng thái bằng Python. Kết quả kiểm MATLAB trước đó thuộc P6.

---

<details>
<summary>Hồ sơ lịch sử Phase 3 của P6 trước khi đổi linh kiện</summary>

**13/12/2026 · Bản thiết kế đã đối chiếu bằng phần mềm.** Dùng cùng [kiến trúc và BOM Phase 2](4x4-phase-2.md). [Bảng chân](phase3/pinout.csv), [ánh xạ khóa](phase3/switches.csv), [netlist mục tiêu](phase3/netlist.csv) và [512 mã](phase3/states.csv) là đầu vào cho thiết kế PCB và kiểm thử firmware. [Phase 5](4x4-phase-5.md) đã đối chiếu netlist từ KiCad với các bảng này.

## Sơ đồ khối

```text
USB Suoer ── DevKit ESP32-S3 ── 9 CMD ── 9 đệm DMN2056U ── 9 LED VOM
             │    │                                             ║ quang
             │    └─ GPIO8/9 ── ISO1640 ║ I²C ── INA228          ↓
             └─ 5V_USB ── B0505S-1WR3  ║ LDO ── 3V3_PV      9 cặp MOSFET
                 GND_USB               ║ PV_MINUS          source riêng từng cặp

   PV_ARRAY_PLUS ──── R_SHUNT ─── F1 ── PV_OUT_PLUS ── J_OUT.1
       │                    │
     VBUS, IN+             IN−         16 diode K về cực dương từng tấm
       │
      P11          P12          P13          P14       (cùng bus dương)
     N1_1 ── S11 ─ N1_2 ── S12 ─ N1_3 ── S13 ─ N1_4
      P21          P22          P23          P24
     N2_1 ── S21 ─ N2_2 ── S22 ─ N2_3 ── S23 ─ N2_4
      P31          P32          P33          P34
     N3_1 ── S31 ─ N3_2 ── S32 ─ N3_3 ── S33 ─ N3_4
      P41          P42          P43          P44       (cùng bus âm)
   PV_MINUS ────────────────────────────────────────── J_OUT.2
```

Mỗi cột nối tiếp bốn tấm từ trên xuống. Sơ đồ chỉ vị trí các khối. [Netlist](phase3/netlist.csv) ghi chính xác từng chân. VBUS đo ngay bus dương dàn. Hai ngõ IN lấy Kelvin qua R_F1 và R_F2. Không cho dòng công suất đi qua các điện trở sense.

## Bảng 44 chân

Theo [DevKitC-1 v1.1, Header Block](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html#header-block), nhìn mặt linh kiện, anten trên, USB dưới. Số ở cột nhãn là GPIO. NC nghĩa là để hở trên bo mang, không nối chung các chân NC. Với hai socket, đếm mỗi hàng từ 1 đến 22 theo chiều xuống. Chỉ khi dùng footprint nguyên bo mới quy đổi J3.n thành pad 45 − n.

| n | J1 trái | Net hoặc lý do để hở | J3 phải | Net hoặc lý do để hở |
|---:|---|---|---|---|
| 1 | 3V3 | 3V3_USB | GND | GND_USB |
| 2 | 3V3 | 3V3_USB | 43 | NC · UART0 TX |
| 3 | EN | NC · reset trên DevKit | 44 | NC · UART0 RX |
| 4 | 4 | CMD_S11 | 1 | NC · dự phòng |
| 5 | 5 | CMD_S12 | 2 | NC · dự phòng |
| 6 | 6 | CMD_S13 | 42 | NC · JTAG |
| 7 | 7 | CMD_S21 | 41 | NC · JTAG |
| 8 | 15 | NC · XTAL_32K_P | 40 | NC · JTAG |
| 9 | 16 | NC · XTAL_32K_N | 39 | NC · JTAG |
| 10 | 17 | NC · dự phòng | 38 | NC · RGB v1.1 |
| 11 | 18 | NC · có xung cao lúc cấp nguồn | 37 | NC · bộ nhớ Octal |
| 12 | 8 | SDA_USB | 36 | NC · bộ nhớ Octal |
| 13 | 3 | NC · strapping | 35 | NC · bộ nhớ Octal |
| 14 | 46 | NC · strapping | 0 | NC · BOOT |
| 15 | 9 | SCL_USB | 45 | NC · strapping |
| 16 | 10 | CMD_S22 | 48 | NC · chừa cho biến thể RGB |
| 17 | 11 | CMD_S23 | 47 | NC · dự phòng |
| 18 | 12 | CMD_S31 | 21 | NC · dự phòng |
| 19 | 13 | CMD_S32 | 20 | NC · USB D+ |
| 20 | 14 | CMD_S33 | 19 | NC · USB D− |
| 21 | 5V | 5V_USB có điều kiện | GND | GND_USB |
| 22 | GND | GND_USB | GND | GND_USB |

**Lý do chọn chân.** Cả 11 tín hiệu trên J1, không phụ thuộc vị trí J3. Giữ GPIO0/3/45/46 cho strapping, GPIO19/20 cho USB và tránh GPIO35–37 trên N16R8 Octal theo [Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html). Không dùng chung GPIO10–14 với ngoại vi SPI. [Datasheet ESP32-S3, bảng 2-2 tr. 18–19](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=18) ghi xung thấp điển hình 60 µs trên GPIO4–14 và có cả xung cao trên GPIO18. Vì mức cao yêu cầu đóng khóa, loại GPIO18 khỏi danh sách. Giá trị điển hình không bảo đảm trạng thái khi reset hay sụt áp.

**Cơ khí.** Theo [bản vẽ đã đối chiếu](esp32-s3-n16r8.md), J1 cố định, J3 dùng một trong hai khoảng cách 22,86 hoặc 25,40 mm. Cùng thứ tự chân, chỉ lắp một thanh J3. Nếu làm hai dãy lỗ, nhân ba điểm GND trên mỗi dãy và giữ riêng các chân NC. Chưa xác nhận bo USB-C của shop giống bản tham chiếu. Kiểm nhãn, chiều socket, anten và lối cáp trước khi cấp điện.

## Ánh xạ bit đến nút

| Bit | Mã bật riêng | Khóa | GPIO | Socket | Drain trái A | Drain phải B |
|---:|---:|---|---:|---|---|---|
| 8 | 256 | S11 | 4 | J1.4 | N1_1 | N1_2 |
| 7 | 128 | S12 | 5 | J1.5 | N1_2 | N1_3 |
| 6 | 64 | S13 | 6 | J1.6 | N1_3 | N1_4 |
| 5 | 32 | S21 | 7 | J1.7 | N2_1 | N2_2 |
| 4 | 16 | S22 | 10 | J1.16 | N2_2 | N2_3 |
| 3 | 8 | S23 | 11 | J1.17 | N2_3 | N2_4 |
| 2 | 4 | S31 | 12 | J1.18 | N3_1 | N3_2 |
| 1 | 2 | S32 | 13 | J1.19 | N3_2 | N3_3 |
| 0 | 1 | S33 | 14 | J1.20 | N3_3 | N3_4 |

**Ví dụ S22.** Bit 4 điều khiển GPIO10 → RIN22 → QB22. Khi QB22 dẫn, dòng từ 5V_USB qua R_S22 và LED U_S22. Chân 4 của U_S22 qua RG22A/B đến hai gate. Chân 3 về SRC_22 nối riêng hai source. Hai drain Q22A.2 và Q22B.2 lần lượt ở N2_2 và N2_3. Cả chín kênh cùng cực tính, mức 1 yêu cầu đóng. LED tùy lắp chỉ báo lệnh.

| Cấu hình | s | Bit 8 → 0 | Mặt nạ GPIO mức cao |
|---|---:|---|---|
| SP | 0 | 000000000 | 0x00000000 |
| TCT | 511 | 111111111 | 0x00007CF0 |
| BL | 341 | 101010101 | 0x00005450 |
| HC | 170 | 010101010 | 0x000028A0 |

Firmware lưu s bằng số nguyên ít nhất 9 bit, chỉ nhận 0–511. Tra GPIO theo **bit 0 → 8** bằng `[14,13,12,11,10,7,6,5,4]`. Trong [states.csv](phase3/states.csv), `gpio_high` là tập GPIO cần ở mức cao sau chuyển trạng thái. Chỉ cập nhật các bit thuộc `0x00007CF0`, tách khỏi GPIO8/9. BL và HC rời nhau và hợp thành TCT. Mặt nạ không quy định thứ tự chuyển mạch hay thời gian chờ.

## Khởi động, nguồn và đo

1. Khi GPIO trở kháng cao, RPD 2,2 kΩ kéo gate đệm xuống. Mục tiêu lúc khởi động là SP. Nạp mức thấp trước khi cho phép xuất GPIO, giữ lệnh mở trong lúc tự kiểm tra. Đo reset, brownout, mất USB và sau nạp firmware trên mẫu. Nếu có xung đóng ngoài ý muốn, đánh giá mạch khóa cho phép chung trước khi nhân kênh.
2. J1.21 được ghi là 5V_USB để mô tả phương án lấy nguồn sau DevKit. Chỉ dùng khi P1-B xác nhận chiều diode, áp và tải. Nếu phải tách nhánh trước DevKit, để J1.21 hở và cập nhật đầu cấp cùng BOM. Không cấp ngược. GND_USB và PV_MINUS tách cả trên bo và qua dụng cụ đo.
3. GPIO8 SDA và GPIO9 SCL vào U_ISO.2/3. U_ISO.7/6 nối U_MEAS.4/5. Mỗi miền có hai kéo lên 2,2 kΩ về nguồn 3,3 V riêng. Khởi tạo 100 kHz sau khi hai nguồn ổn định, kiểm bus rảnh và ACK địa chỉ 7 bit 0x40. A1/A0 nối PV_MINUS, ALERT để hở, đọc CNVRF. Khi mất nguồn đo hay lỗi I²C, ngừng quét, bỏ mẫu cũ và khởi tạo lại trước khi đọc.
4. Dùng [hiệu chuẩn R005](4x4-plan.md#shunt-và-hiệu-chuẩn-ina228) với ADCRANGE = 0 và SHUNT_CAL = 0x1000. Chỉ đánh giá công suất khi khóa ổn định và có mẫu mới. Thời gian chuyển, xung và pha PWM còn chờ [P1-B đến P1-E](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

## Netlist và kiểm thử

- [netlist.csv](phase3/netlist.csv) có mỗi net một dòng, cột pins liệt kê các đầu nối cùng net. Dấu chấm phân cách tên linh kiện với chân. 26 chân socket NC và U_MEAS.3 không xuất hiện. Diode bypass dùng K/A tương ứng chân 1/2 vỏ ST đã kiểm ở Phase 5. F1 là một vị trí logic, D_TVS là vị trí đang xét. Không suy ra mã bảo vệ đã duyệt.
- Bảng gồm cả pad DNP. Các tùy chọn thay thế dùng chung vị trí. A1 cắm qua J1/J3, tản và đế không tạo thêm nhánh điện. Xem [tình trạng từng mã](4x4-bom-phase-2.csv). Khi nhân bản J3 ở Phase 5, quy đổi các vị trí cơ khí về một socket logic để so sánh.
- [generate.py](phase3/generate.py) kiểm số lượng với BOM, tạo dữ liệu từ khai báo chân và kênh. Mặc định chỉ đối chiếu bốn CSV. Chỉ dùng `--write` để cập nhật chúng sau khi sửa thiết kế. Từ thư mục gốc chạy hai lệnh sau.

```powershell
python docs/pcb/phase3/generate.py
matlab -batch "addpath('pvreconfig-sim/grid'); test_pinout_4x4"
```

[Test MATLAB](../../pvreconfig-sim/grid/test_pinout_4x4.m) đọc riêng biến SmAll từ [lượt quét đã lưu](../../pvreconfig-sim/results/exhaustive_4x4.mat). Với mỗi s, giải mã mặt nạ GPIO, xác định các cặp nút đóng, dựng lại ma trận 3 × 3 rồi so với SmAll(:,:,s+1) của [run_exhaustive_4x4](../../pvreconfig-sim/grid/run_exhaustive_4x4.m). Kiểm cả hướng 16 tấm, 12 nút giữa, 9 khóa độc lập, SP/TCT/BL/HC, kéo lên, nguồn và mass theo từng chân.

**Kết quả 13/12/2026.** Đạt 44 chân, 108 net, 423 đầu nối logic, 9/9 mã đơn, 4/4 cấu hình mẫu và 512/512 trạng thái. Chưa chạy ERC trên schematic mới, chưa đo trên bo thật. Đã dùng bảng net ở [Phase 4](4x4-phase-4.md) để thiết lập quy tắc PCB.

</details>
