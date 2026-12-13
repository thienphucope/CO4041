# Phase 5 — Schematic và đối chiếu PCB 4 × 4

**14/12/2026 · KiCad 10.0.6.** [Mở project](../../PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) hoặc xem [sơ đồ 10 trang](phase5/schematic.pdf). Trang 1 nối dàn, điều khiển, đo và nguồn. Trang 2–10 là chín sheet S11 đến S33 theo hàng. [PCB](../../PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pcb) đã nhận linh kiện và net. Bản tạm cuối Phase 5 còn 373 kết nối. [Phase 6](4x4-phase-6.md) đã đi dây đủ. Chưa phát hành sản xuất.

## Kết quả kiểm tra

| Kiểm tra | Kết quả |
|---|---|
| ERC toàn bộ schematic | 0 lỗi, 0 cảnh báo. Các chân bỏ trống có dấu NC riêng |
| [Bảng chân](phase3/pinout.csv) và [netlist](phase3/netlist.csv) | Khớp 44 chân, 108 net có kết nối, 423 đầu nối logic, 26 NC trên socket và ALERT của INA228 |
| [BOM xuất từ KiCad](phase5/bom.csv) | 135 vị trí BASE, 37 DNP và 2 HOLD. Cộng 36 điểm đo thành 210 footprint |
| PCB và schematic | Khớp đường dẫn UUID, reference, giá trị, cờ lắp và 508 pad điện. Có thêm một lỗ chốt không mạ của F1 |
| DRC tại vị trí tạm | 0 sai khác schematic–PCB, 0 vi phạm hình học. Còn 373 mục unconnected. Đã kiểm lại bộ quy tắc 2 oz và 1 oz, mỗi bộ bắt đủ 124 ca sai |
| [MATLAB](../../pvreconfig-sim/grid/test_pinout_4x4.m) | Đạt 16 tấm, chín bit đơn, SP/TCT/BL/HC và 512/512 ma trận SmAll từ netlist xuất ra |

Các mục BASE là linh kiện dự kiến cho thiết kế. DNP gồm C_F1, 18 tụ CGS và chín cặp LED/RLED. F1 và D_TVS1 giữ pad, bật cờ không lắp và để trống mã đặt trong CSV. F1 để trống sẽ hở đường ra. **Không nối tắt F1.** Đối chiếu [BOM Phase 2](4x4-bom-phase-2.csv) riêng cho DevKit cắm trên hai socket, đế cầu chì, tản nhiệt và mã thay thế.

Thử đảo từng cặp trên sáu bản sao XML. Script phát hiện đủ sáu trường hợp gồm hai drain S11, hai đầu RPD22, cực D11, hai mass U_ISO1, TP22/TP23 và J1.3/J1.4.

## Đọc sơ đồ

J_Prc.1 nhận cực dương tấm, chân 2 nhận cực âm. Hàng 1 ở PV_ARRAY_PLUS, hàng 4 về PV_MINUS. Shunt nằm trước F1. U_MEAS1 đo VBUS phía dàn, IN+ và IN− qua hai cầu 0 Ω. C_F1 để trống. GND_USB tách khỏi PV_MINUS qua nguồn B0505S và ISO1640B. Chân 5 của ISO1640B ghi 0V2 trên symbol, tương ứng GND2 trong [bảng chân TI](https://www.ti.com/lit/ds/symlink/iso1640.pdf#page=3). Không còn nhánh 12 V hay NT1.

| Tên Phase 3 | Reference hoặc tên net KiCad | Ví dụ |
|---|---|---|
| QlcA/B | QMA / QMB theo sau là chỉ số kênh | Q22B → QMB22. QB22 vẫn là DMN2056U |
| RGlcA/B, CGSlcA/B | RGA / RGB, CGSA / CGSB theo sau là chỉ số | RG22A → RGA22 |
| Drc.K, Drc.A | 1 là K và tab, 2 là A theo [hình ST](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=1) | D22.1 về N1_2, D22.2 về N2_2 |
| Reference chưa có số cuối | Thêm 1 theo danh sách SINGLE trong [script](phase5/check.py) | PS_ISO1, U_MEAS1, R_SHUNT1, J_OUT1 |
| Net gốc và net nội bộ | KiCad thêm dấu / và tên sheet nếu có | /N2_2, /S22/G_22A |
| J3.n | Mỗi chân có hai pad cùng số, lắp một thanh | Từ J1 đến J3 là 22,86 hoặc 25,40 mm |

TP1–TP9 lần lượt là 5V_USB, 3V3_USB, GND_USB, V_RAW, 3V3_PV, PV_MINUS, SENSE_P, SENSE_N và PV_OUT_PLUS. Các bộ ba từ TP10–12 đến TP34–36 ứng với gate A, gate B và source chung của S11 đến S33. Ví dụ S22 dùng TP22–24. Khi bố trí, giữ pad đo sát nút, tránh kéo nhánh dài ra khỏi vòng gate hay cặp Kelvin. Không nối các mass qua dụng cụ đo.

## Đối chiếu cơ khí

In [bản A4 kiểm footprint](phase5/footprints-1to1.pdf) ở 100%, kiểm đoạn chuẩn 100 mm. Bảng kích thước và nguồn hãng nằm trong [nhật ký Phase 5](4x4-project-log.md#phase-5--schematic-và-đồng-bộ-ngày-14122026). Đã kiểm hình in điện tử, chưa thử linh kiện thật. Xác nhận vị trí J3 bằng cách cắm thử hai thanh rời theo [bảng chân DevKit](esp32-s3-n16r8.md).

## Chạy lại

Từ thư mục gốc, dùng Python đi kèm KiCad 10 có pcbnew. Đường dẫn dưới đây ứng với máy nhóm.

```powershell
python -B docs/pcb/phase3/generate.py
python -B docs/pcb/phase4/pv_rules.py
python -B docs/pcb/phase4/test_rules.py --cli 'D:/Programs/KiCad/10.0/bin/kicad-cli.exe'
& 'D:/Programs/KiCad/10.0/bin/python.exe' -B docs/pcb/phase5/check.py --matlab
```

[check.py](phase5/check.py) chạy ERC, xuất XML, kiểm từng net và từng pad, chạy DRC với kiểm tra schematic–PCB và đối chiếu BOM đã lưu. Bỏ `--matlab` để kiểm riêng KiCad. Với tùy chọn này, script tạo netlist.csv trong thư mục tạm từ XML, quy đổi tên ở bảng trên, loại riêng TP và NC sau khi kiểm, rồi chạy test MATLAB với ba CSV còn lại của Phase 3. Dùng `--write-bom` để ghi lại BOM sau khi rà thay đổi. Script không ghi đè schematic hay PCB. Kết quả đạt Phase 5 vẫn cho phép còn kết nối chưa đi dây.

## Trạng thái trước Phase 6

Giữ đường bao 180 × 130 mm để kiểm đồng bộ. Khi chuyển Phase 6, cần xác định lại kích thước theo tản và lối dây, chốt stackup, đặt lại các khối theo miền điện, di chuyển vùng INA_FINE cùng U_MEAS1, kiểm cặp Kelvin và từng vòng gate. Bố trí tạm hiện tại chưa dành đủ chỗ cho 16 tản rời. Chỉ nghiệm thu sau khi đi dây, fill, kiểm DRC và đối chiếu lại. Theo dõi [P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) riêng cho phần cứng.
