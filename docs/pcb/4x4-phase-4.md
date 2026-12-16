# Phase 4 — Quy tắc điện, nhiệt và bố trí đồng 4 × 4

## Phương án sau P6

[Giải thích thiết kế](4x4-co-so-thiet-ke.md) · [KiCad R7 và kết quả kiểm](r7/README.md) · 14/12/2026

Dùng hai lớp ngoài 2 oz, giả định đồng thành phẩm 70 µm, điện trở suất nóng 0,021 Ω·mm²/m. Phương án 1 oz có chiều dày bằng một nửa. Với cùng chiều dài và yêu cầu sụt áp, bề rộng phải gấp đôi. Đây là cơ sở chọn 2 oz khi muốn giảm diện tích bo.

### Tiết diện dự kiến

Với L, w, t theo mm, R (mΩ) = 0,021 L / (w × t). Các hàng dưới là các đoạn mẫu độc lập. Công suất chưa gồm tiếp điểm, shunt, chân linh kiện hay vùng thắt. Mỗi đoạn dùng chung nhiều nhánh được tính theo dòng bus nếu chưa chứng minh được giới hạn thấp hơn.

| Đoạn | I sàng lọc | L | w mục tiêu 2 oz / 1 oz | R ở 2 oz | IR | I²R |
|---|---:|---:|---:|---:|---:|---:|
| Bus, đường qua cọc dòng module và F1 | 13,75 A | 100 mm | 10 / 20 mm | 3,00 mΩ | 41,25 mV | 567 mW |
| Nhánh khóa và đoạn source chung | 6,875 A | 30 mm | 4 / 8 mm | 2,25 mΩ | 15,47 mV | 106 mW |
| Nhánh bypass | 6,775 A | 30 mm | 4 / 8 mm | 2,25 mΩ | 15,24 mV | 103 mW |

Ví dụ có hai đoạn bus như trên, tổng R đồng là 6 mΩ. Nếu module dùng R002, tổng đồng và shunt là 8 mΩ, sụt 110 mV và tỏa 1,51 W ở 13,75 A. Với R005, tổng 11 mΩ, sụt 151,25 mV và tỏa 2,08 W. Phần tăng khi chọn shunt lớn là chi phí để có tín hiệu dòng lớn hơn. Hai trường hợp chưa tính điện trở đấu nối của module.

### Phân vùng và quy tắc theo chức năng

| Vùng | Quy tắc thiết kế | Vì sao |
|---|---|---|
| Công suất | Giữ mốc tối thiểu 6 mm cho bus và 2,5 mm cho nhánh đơn ở 2 oz, ưu tiên bề rộng mục tiêu bên trên. Cách mép 1 mm cho đường công suất. | Bề rộng tối thiểu chỉ để sàng lọc. Kiểm riêng chỗ cổ ở chân xuyên lỗ, via và đầu nối. |
| Chuyển lớp | Ưu tiên dòng lớn đi liên tục cùng lớp. Theo giả định P6 là 1,5 A/via với một via dự phòng, mức 13,75 A cho ít nhất 11 via theo phép chia đều. | Phân bố dòng thực và mạ thành lỗ phụ thuộc hình học, xưởng và nhiệt, nên không thay phép đo bằng số lượng via. |
| Gate và source | Gate 0,30 mm mục tiêu, tối thiểu 0,25 mm trên F.Cu. Không via trên gate. B.Cu có đường hồi riêng từng cặp dưới đường kích. | Giảm vòng dòng gate. Đoạn source mang dòng khóa phải đủ rộng kể cả nơi tách đường hồi VOM. |
| Diode | Không lỗ neo tản. Dành vùng đồng theo vỏ diode, làm rõ net của tab hoặc pad nhiệt. | Diện tích tỏa nhiệt phụ thuộc cách nối nhiệt ra PCB. Không nối chung các tab khác điện thế bằng đồng. |
| Module | Đường dòng qua đầu công suất. Kelvin nội bộ theo sơ đồ module. Nếu có cặp sense ngoài, tách khỏi đường dòng và gate. | Hai đường sense mảnh không mang dòng dàn. Đầu nối, shunt và đồng trên module đều có thể giới hạn dòng. |
| USB và đo | Với phương án trực tiếp, dòng trả của dàn không đi qua mass tín hiệu. Với phương án cách ly, duy trì ranh giới hai miền trên cả hai lớp. | Quy tắc PS_ISO1, V_RAW, SENSE ngoài và pull-up hai phía của P6 chỉ có ý nghĩa khi phần cứng đó còn tồn tại. |
| Giao tiếp và RF | I²C và điều khiển 0,25 mm mục tiêu. Chừa khoảng không anten, cáp và vùng cấm đồng theo DevKit thật. | Tránh vùng nhiễu chuyển mạch và che anten bằng bus hoặc kim loại. |

[Quy tắc KiCad R7](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_dru) giữ cách ly và bỏ lớp Kelvin, vùng INA_FINE dành cho IC rời. [DRC sau đổ đồng](r7/check.rpt) đạt. [Bảng tổn hao cũ](phase4/losses.csv) thuộc P6. Chưa đo nhiệt trong hộp.

---

<details>
<summary>Hồ sơ lịch sử Phase 4 của P6 trước khi đổi linh kiện</summary>

**13–14/12/2026 · KiCad 10.0.6.** Project chính dùng quy tắc **hai lớp, đồng 2 oz**. Đã cập nhật [net class trong project](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) và thêm [custom rules](../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_dru). Có thể xuất riêng phương án 1 oz. Hai tệp này quy định hình học đi dây. [Phase 6](4x4-phase-6.md) đã đi dây và đặt 70 µm mỗi lớp trong stackup. Cần xác nhận với xưởng trước khi phát hành.

## Dòng, sụt áp và nhiệt

Dùng [mốc dự phòng Phase 1](4x4-phan-tich-phase-1.md), [linh kiện Phase 2](4x4-phase-2.md) và [108 net Phase 3](phase3/netlist.csv). Dòng bus 13,75 A, khóa 6,875 A, diode 6,775 A là ba trường hợp độc lập. Dùng 1 A để kiểm đường USB theo dự trù 0,934 A, 60 mA cho V_RAW và 18 mA cho nhánh LED. Đây là giả định thiết kế, chưa bao gồm dòng sự cố.

- Tính cho một lớp ngoài, đồng hữu hiệu 70 hoặc 35 µm, điện trở suất nóng 0,021 Ω·mm²/m. Với chiều dài L, rộng w và dày t đều tính bằng mm, R (mΩ) = 0,021 L / (wt). Sụt áp (mV) = IR, tổn hao (mW) = I²R khi R tính bằng mΩ.
- Sàng lọc tăng nhiệt qua [công thức IPC-2221 lớp ngoài](https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width), I = 0,048 × ΔT^0,44 × A^0,725 với A tính bằng mil². Chọn mục tiêu ΔT ≤ 10 °C cho riêng đường đồng. [IPC nêu các yếu tố ảnh hưởng nhiệt](https://www.ipc.org/system/files/technical_resource/E7%26S22_03.pdf) như lớp đồng lân cận, môi trường và cách lắp. Phải đo lại khi đồng thời có diode, MOSFET, shunt và tiếp điểm nóng.

| Đường và chiều dài một chiều | A | Rộng mục tiêu 2 / 1 oz (mm) | Sụt áp 2 / 1 oz (mV) | Tổn hao 2 / 1 oz (mW) | ΔT ước tính 2 / 1 oz (°C) |
|---|---:|---:|---:|---:|---:|
| Bus 100 mm | 13,75 | 10 / 20 | 41,25 / 41,25 | 567 / 567 | 3,83 / 3,83 |
| Nút hoặc cặp source 30 mm | 6,875 | 4 / 8 | 15,47 / 15,47 | 106 / 106 | 3,58 / 3,58 |
| Bypass 30 mm | 6,775 | 4 / 8 | 15,24 / 15,24 | 103 / 103 | 3,47 / 3,47 |
| USB 100 mm | 1 | 0,8 / 0,8 | 37,5 / 75 | 37,5 / 75 | 0,64 / 1,99 |
| Nguồn đo 50 mm | 0,06 | 0,4 / 0,4 | 2,25 / 4,50 | 0,135 / 0,270 | < 0,01 / 0,01 |

Ở 2 oz, ngưỡng tính theo 10 °C cho bus và khóa là 5,58 và 2,15 mm. Làm tròn lên 6 và 2,5 mm để kiểm DRC. Ở hai mức tối thiểu này ΔT tính được 8,88 và 7,77 °C. Ưu tiên kích thước mục tiêu để giảm sụt áp. Ví dụ có hai đường bus 100 mm và một R005, tổng sụt áp ở 13,75 A là 2 × 41,25 + 68,75 = **151,25 mV**, tỏa khoảng **2,08 W** trước khi tính cọc, dây, via, F1 và chỗ thắt. Kiểm lại nếu đồng thực mỏng hơn giả định.

[Bảng 22 ca](phase4/losses.csv) và [mã tính](phase4/losses.py) gồm các đường tín hiệu. Dòng nạp gate 15 µA và dòng minh họa 1 µA trên Kelvin chỉ phục vụ tính R và sụt áp. Không dùng mô hình DC để kết luận về xung, Miller hoặc sai số PWM.

## Net class đang áp dụng

Kích thước theo mm. Hai cột rộng ghi **mục tiêu / tối thiểu**. Clearance là khoảng cách trong class trước các quy tắc riêng. Khi hai class gặp nhau, dùng mức lớn hơn trừ ngoại lệ có điều kiện.

| Class | Số net | Tín hiệu | 2 oz | 1 oz | Clearance |
|---|---:|---|---:|---:|---:|
| PWR_BUS | 4 | PV_ARRAY_PLUS, PV_SHUNT_OUT, PV_OUT_PLUS, PV_MINUS | 10 / 6 | 20 / 12 | 0,60 |
| PWR_BRANCH | 12 | N1_1…N3_4 | 4 / 2,5 | 8 / 5 | 0,50 |
| PWR_SWITCH | 9 | SRC_11…SRC_33 | 4 / 2,5 | 8 / 5 | 0,50 |
| GATE | 27 | DRV_*, G_* | 0,30 / 0,25 | như 2 oz | 0,25 |
| KELVIN | 2 | SENSE_P, SENSE_N | 0,20 / 0,20 | như 2 oz | 0,20 |
| PV_AUX | 2 | V_RAW, 3V3_PV | 0,40 / 0,25 | như 2 oz | 0,20 |
| PV_I2C | 2 | SDA_PV, SCL_PV | 0,25 / 0,20 | như 2 oz | 0,20 |
| USB_POWER | 3 | 5V_USB, 3V3_USB, GND_USB | 0,80 / 0,50 | như 2 oz | 0,25 |
| USB_I2C | 2 | SDA_USB, SCL_USB | 0,25 / 0,20 | như 2 oz | 0,20 |
| USB_CTRL | 45 | CMD_S*, BUF_*, IF_*, SINK_*, LED_A_* | 0,25 / 0,20 | như 2 oz | 0,20 |

Các mẫu tên nhận cả nhãn toàn cục và nhãn có đường dẫn sheet. Giữ hậu tố định danh riêng từng kênh theo [netlist](phase3/netlist.csv). Sau khi đồng bộ PCB, rà net mới, net tự sinh và mọi net chỉ có Default. Vùng N có thể gom nhiều đường. Mức 6,875 A chỉ áp dụng cho đoạn đã biết mang tối đa dòng một khóa hoặc diode. Đoạn dùng chung chưa chứng minh được giới hạn này phải dự trù theo bus và kiểm bằng tay.

## Quy tắc đi dây và vùng ngoại lệ

Theo [cơ chế custom rules của KiCad 10](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html#custom_design_rules), net class gợi ý kích thước khi vẽ, tệp DRU áp giới hạn. Cách mép tối thiểu 0,50 mm, riêng PWR_* 1 mm. Khe đồng toàn bo ≥ 0,20 mm. Đồng USB cách miền khác 1 mm theo quy tắc dự án. Chỉ giữa hai pad của PS_ISO1 cho phép 0,80 mm vì bước 2,54 và pad Ø1,70 còn 0,84 mm. Nếu đổi reference phải cập nhật quy tắc tương ứng. Giữ vùng phân cách sạch cả hai lớp, kiểm đường rò bề mặt, vít và tản riêng. Các khoảng này chưa chứng nhận cách điện an toàn hoặc chịu môi trường ẩm.

- **Gate.** DRV và G chỉ đi F.Cu, không via. Mỗi Rg sát gate tương ứng. Hai source công suất nối bằng đồng rộng trên B.Cu. Đường hồi từ source chung về VOM đi B.Cu ngay dưới đường kích. Tách chín vòng, giữ chỗ cho một via chuyển lên pad SMD VOM. Không dùng đường hồi tín hiệu làm cầu dẫn dòng chính.
- **Kelvin.** Lấy hai đường riêng từ đầu shunt đến R_F1/R_F2 rồi vào INA228. Đi song hành trên F.Cu, không via, tránh dòng gate và đường chuyển mạch, không đổ đồng nối tắt điện trở lọc. SENSE_P/N rộng 0,20–0,30. Phần trước R_F thuộc net bus nên dùng vùng PV_TAP_K riêng. VBUS lấy ở phía dàn.
- **Nguồn đo.** Cặp 3V3_PV/PV_MINUS và 3V3_USB/GND_USB hồi tụ đúng phía. Kiểm riêng sụt áp J1.21 và đường 5 V theo P1-B. Không cho đồng, lỗ nối hoặc thiết bị đo tạo cầu qua hai mass.

Tại Phase 6, vẽ **Rule Area** không cấm đi dây, trên đúng lớp và chỉ bao trọn đoạn cần ngoại lệ. Dấu * là hậu tố tự chọn. Chia segment tại biên, chừa đủ khoảng cho toàn bộ bề rộng đồng. Không phủ cả bo bằng vùng ngoại lệ.

| Tên vùng | Áp dụng |
|---|---|
| `PV_FEED*` | Nhánh PWR_BUS riêng của một tấm hoặc diode, tối thiểu 2,5 / 5 mm theo 2 / 1 oz. Không dùng cho đoạn gom. |
| `PV_TAP*` | Chỉ nhánh đo, VBUS hoặc hồi nguồn đo dòng nhỏ thuộc PWR_BUS, 0,20–0,50 mm. |
| `PV_TAP_K*` | Nhánh Kelvin trước R_F. Kế thừa PV_TAP, thêm cấm B.Cu và via. Vùng cần bao cả hai lớp để bắt sai lớp. |
| `INA_FINE` | Cục bộ sát INA228, cho phép khe 0,20 mm khi cả hai đối tượng nằm trọn trong vùng và một bên là PWR_BUS. Bước chân 0,50 trừ pad 0,30 chỉ còn 0,20 mm. Không cho USB đi qua. |
| `SRC_TAP*` | Hồi source tín hiệu trên B.Cu rộng 0,25–0,50 mm. |
| `SRC_ESCAPE*` | Đoạn F.Cu ngắn từ pad OUT− VOM hoặc Cgs đến via source, rộng 0,25–0,50 mm. |

## Via, pad và tản nhiệt

Đối chiếu [khả năng sản xuất JLCPCB](https://jlcpcb.com/capabilities/Capab) làm mốc. Cần xưởng thực tế xác nhận độ dày sau mạ, vành đồng, sai số lỗ và cầu mask 0,20 mm quanh INA228. Quy tắc dự án đặt vành đồng ≥ 0,26 mm cho lỗ mạ, khoảng cách hai lỗ ≥ 0,30 mm, lỗ đến đồng khác net ≥ 0,25 mm.

| Vị trí | Pad / lỗ hoàn thiện (mm) | Vành nhỏ nhất (mm) và xử lý |
|---|---|---|
| Via tín hiệu | 1,00 / 0,40 | 0,30 |
| Via PWR_* | 1,10 / 0,50 | 0,30. Không thu nhỏ via hồi source chỉ vì là nhánh tín hiệu. |
| CSD18533KCS | 1,90 × 2,00 / 1,20 | 0,35. Khe cùng hàng 2,54 − 1,90 = 0,64. |
| STPS10L60D | 2,00 / 1,20 | 0,40. Xác nhận dung sai, tab và hướng K/A. |
| Domino Phoenix | 2,60 / 1,30 | 0,65. Kiểm chân vuông sau mạ. |
| Socket và Mornsun | 1,70 / 1,00 | 0,35. Kiểm socket theo lỗ hãng 1,02 ±0,05. |
| MCP1702 | 1,50 / 0,80, bước 2,54 | 0,35. Thử TO-92_Inline_Wide với chân tạo hình. Bản Inline cũ (1,05 − 0,75)/2 = 0,15 không đạt. |
| Shunt R005 | Hai pad 2,10 × 4,00, khe 4,10 | SMD. Theo [bản vẽ hãng và bảng kiểm](4x4-project-log.md#bảng-kiểm-footprint-phase-2), mở rộng đồng ở hai phía, giữ điểm lấy Kelvin riêng. |

**Via chuyển lớp.** Ưu tiên giữ đường công suất cùng lớp. Nếu phải chuyển, giả định lỗ 0,50 mm, chiều dày mạ tối thiểu để tính 15 µm và bo 1,6 mm. Tiết diện thành lỗ xấp xỉ π × 0,50 × 0,015 = 0,02356 mm², R ≈ 1,426 mΩ/via. Dùng 1,5 A/via làm giả định chia tải ban đầu và chừa thêm một via. Đây là ngân sách thiết kế cần kiểm bằng nhiệt, không phải định mức do xưởng cam kết.

- Bus 13,75 A dùng ceil(13,75/1,5) + 1 = **11 via** mỗi lần chuyển toàn dòng. Nếu chia đều, sụt khoảng 1,78 mV và tỏa 24,5 mW cả cụm.
- Khóa 6,875 A hoặc bypass 6,775 A dùng **6 via** mỗi lần chuyển toàn dòng. Ở 6,875 A, sụt khoảng 1,63 mV và tỏa 11,2 mW. Trải via ngang đường dòng, kiểm cổ đồng giữa lỗ và chỗ dồn dòng. Hai phương án đồng giữ số via nếu mạ lỗ như nhau.

**Kiểm bằng mắt và đo.** DRC không suy ra được tải ở chỗ chia dòng, số via thực sự chia tải, tiết diện vùng đồng sau fill, chiều dài đoạn thắt tại pad, mức chồng gate/source hoặc chất lượng lấy Kelvin. Sau fill kiểm cả hai lớp, không để thermal relief thu hẹp đường công suất. Tính lại từng đoạn bằng kích thước thực. So nhiệt ở cọc, R005, via, MOSFET và diode với [ca thử Phase 1](4x4-phan-tich-phase-1.md#nhiệt-đồng-thời), kể cả trạng thái kẹt và 8 diode nóng đồng thời. Đồng PCB không thay được việc xác minh tiếp xúc và tản riêng.

## Tái lập

Từ gốc repo, dùng Python 3 và KiCad 10. Đường dẫn CLI dưới đây là đường dẫn trên máy nhóm.

```powershell
python -B docs/pcb/phase4/pv_rules.py
python -B docs/pcb/phase4/losses.py
python -B docs/pcb/phase4/test_rules.py --cli 'D:/Programs/KiCad/10.0/bin/kicad-cli.exe'
```

- [pv_rules.py](phase4/pv_rules.py) kiểm phân lớp và đối chiếu hai tệp đang dùng. Để xuất riêng cặp tệp 1 oz, chạy `python -B docs/pcb/phase4/pv_rules.py --export-1oz PV_1oz` với tên thư mục mới. Chỉ ghép cặp tệp này vào bản sao cùng phiên bản của project. Cần đặt stackup thực, đi lại đường, fill và chạy DRC. Script không tự chuyển bo chính.
- [losses.py](phase4/losses.py) đối chiếu CSV. Chỉ dùng `--write` sau khi thay đầu vào. [test_rules.py](phase4/test_rules.py) tạo hai bo tạm, thử đoạn đúng và sai trên cả 108 net, tên phân cấp, ngoại lệ và tách miền. Các đoạn rời cố ý nên báo unconnected trên bo tạm nằm ngoài phép thử hình học.
- **Kết quả KiCad 10.0.6.** Mỗi phương án bắt đủ 124 ca sai dự kiến, sinh 125 báo lỗi vì một cặp pad xuyên lỗ được kiểm trên cả hai lớp. Không có lỗi hình học ngoài dự kiến. Sau Phase 5, 26 NC trên J1/J3 thuộc USB_CTRL, 108 net chức năng giữ nguyên nhóm. Bản tạm Phase 5 còn 373 kết nối chưa đi dây. Bản P6 còn 0.

</details>
