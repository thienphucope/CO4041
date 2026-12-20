# Thiết kế PCB mạch chuyển cấu hình (mốc M4)

**Ưu tiên:** cao (gia công là rủi ro tiến độ chính) · **Phụ trách:** PCB (Lê Thanh Phú) · Kế hoạch: tuần 3–5, làm song song với mô phỏng

**20/12/2026 · GĐ1 đã có sơ đồ và PCB cho cả hai phương án.** [PA1](../../pcb/pa1/README.md) dùng bo 120 × 120 mm, 78 vị trí, 16 mã và còn 12 cảnh báo bề rộng. [PA2](../../pcb/p10/README.md) dùng P10 150 × 150 mm, 142 vị trí, 512 mã và còn 6 cảnh báo. Cả hai chưa duyệt gia công hoặc ghép dàn.

## Phiên tiếp theo

Theo [bàn giao PCB](../../pcb/p10/HANDOFF.md) và [kế hoạch IoT](13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất), hai bo đều có kết nối đo PV qua J3 và J51. Khối đo bình cách ly và đầu đo nhiệt chưa nằm trong BOM.

- [x] Đã chạy lại ERC, DRC, đối chiếu kết nối và hình học PA1. Xem [bảng 5.6](../../../report/final/report.pdf#page=39).
- [x] Tính [dòng qua khóa và diode PA1](../../pcb/pa1/mua-hang-vn.md#dòng-và-nhiệt) theo tấm giả định. [BOM và dự toán](../../../report/final/report.pdf#page=64) có cả hai bo.
- [ ] PA1 cần kiểm dòng và nhiệt ở nhánh 4 mm, thử đầu cáp USB gần D31 và đối chiếu thông số tấm 9 V.
- [ ] Cả hai bo cần kiểm đường hồi tại NT1, chân đo J3.6, shunt và pinout INA228 thực. F1 và D50 giữ HOLD. Bổ sung chi phí khối đo bình riêng sau khi xác minh phần cứng.

- [x] 17/12/2026 · Giữ [P10 sau khi giãn MOSFET](../../pcb/p10/README.md#giãn-cách-mosfet-ngày-1712) làm nền. Đã kiểm lại 578 đoạn, 121 via, 512/512 mã GPIO và sáu cảnh báo cũ.
- [ ] 18/12/2026 · Đối chiếu [khảo sát mua hàng](../../pcb/p10/mua-hang-vn.md) với BOM và dự toán. Ghi riêng các mã thay thế, chi phí chưa xác minh và linh kiện HOLD.

- [x] 16/12/2026 · [Đối chiếu 16 diode và 18 MOSFET](../../pcb/p10/doi-chieu-D-Q.pdf). Đã gắn model cho đủ 130 vị trí linh kiện, gồm 9 LED đỏ. [Ảnh mặt trên](../../pcb/p10/P10-3D-top.png) · [Mô hình xoay 3D](../../pcb/p10/P10-3D.glb).
- [x] Lập [dự toán P10](../../pcb/p10/du-toan-P10.xlsx) cho linh kiện trên bo và hai module rời.
- [x] Giữ khe 4,90 mm theo sơ đồ, chuyển via source và N33. [Đã kiểm cả chín vùng trên hai lớp](../../pcb/p10/audit.txt).
- [ ] Xác nhận với nhóm phạm vi dải cấm đồng tại VOM1271T trước khi duyệt.
- [x] Sửa chữ Q111 đè lên ký hiệu trong `Switch_Channel.kicad_sch`, kiểm lại cả chín kênh khi xuất PDF.
- [ ] Xác nhận giá mua thực tế và xin báo giá PCB 150 × 150 mm, hai lớp đồng 2 oz. Tách phí vận chuyển, thuế và công hàn.
- [x] 15/12/2026 · [P10 trên nền PhucPhan](../../pcb/p10/README.md). Đã thử hai hướng diode trên khung 125 × 95 mm, [lưu các cặp chồng lấn](../../pcb/p10/trial-125.csv) và mở khung lên 150 × 150 mm. Hoàn tất đi dây, đổ đồng, kiểm sơ đồ, 512 mã và [bản in](../../pcb/p10/pdf/layout-P10.pdf). Giữ R8/R9 riêng.
- [x] Đã truy từng đoạn trong [6 cảnh báo P10](../../pcb/p10/check.rpt) tại đường hồi NT1 và sense J3.6.
- [ ] Xác minh dòng hồi và VBUS trên mẫu. Kiểm cả [bốn điểm đo mặt sau](../../pcb/p10/pdf/back-P10.pdf) khi lắp vào hộp.
- [x] 14/12/2026 · [Thử 180 × 120 mm và hoàn thành R8 ở 200 × 150 mm](../../pcb/r8/README.md). Giữ nguyên sơ đồ và linh kiện R7.
- [ ] Đối chiếu mẫu với bản in 1:1, kiểm tab TO-220, vít, dây, anten, USB và nhiệt trong hộp.
- [x] 15/12/2026 · [Sơ đồ R9](../../pcb/r9/README.md) dựa trên [PhucPhan và R8](../../pcb/4x4-so-sanh-phucphan.md). Giữ Suoer sạc bình, dùng USB 5 V độc lập cho ESP32. ERC 0 lỗi và cảnh báo, netlist khớp 512 mã.
- [x] 15/12/2026 · [Bố trí và đi dây R9](../../pcb/r9/README.md) 264 × 180 mm, hai lớp 2 oz. Đã kiểm 16 cọc KF301 chân 1 âm, 2 dương, chín vùng hồi source và 126 via. [DRC](../../pcb/r9/check.rpt) không có lỗi, kết nối hở hay sai khác sơ đồ. Hai cảnh báo độ rộng còn mở.
- [ ] Đối chiếu bản in của PCB mới với mẫu, kiểm khoảng hàng socket, vị trí F1, D50, J51 và J3. Rà đường PV− tới NT1 và VBUS tới J3.6, đo mass, xung và nhiệt theo [P1-A–G](12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

Đã cập nhật [thiết kế sáu phase](../../pcb/4x4-plan.md#lộ-trình-sáu-phase) và [lý do chọn từng khối](../../pcb/4x4-co-so-thiet-ke.md). [KiCad R7](../../pcb/r7/README.md) đã sửa và kiểm, còn xác minh linh kiện và mẫu trong hộp.

- [x] 14/12/2026 · [Đối chiếu linh kiện từ kế hoạch gốc đến P6](../../pcb/4x4-doi-chieu-linh-kien.md), ghi lý do thay đổi, ảnh hưởng đến PCB, giá tham khảo và câu hỏi còn mở.
- [x] 14/12/2026 · [Ghi nhận mục 1, 3 và 5](../../pcb/4x4-doi-chieu-linh-kien.md#lựa-chọn-cho-bản-tiếp-theo) cho bản tiếp theo. Không dùng tản rời, dùng 18 STP55NF06L và module INA228.
- [x] Mục 2 · R9 dùng 16 STPS10L60D TO-220AC.
- [ ] Kiểm lại ca D22 và nhiệt khi nhiều diode cùng dẫn trong hộp.
- [ ] Mục 4 · Thử GPIO trực tiếp qua 180 Ω, 10 Ω và 1 nF mỗi gate. Rà lại DMN2056U nếu chín kênh không đạt khi boot, reset và Wi-Fi phát.
- [ ] Mục 5 · Chọn mẫu INA228 R005, xác minh đầu nối, VBUS, pull-up, ALERT GPIO15, công suất shunt và hiệu chuẩn.
- [x] Mục 6 · Ngày 14/12 chọn USB 5 V độc lập cho ESP32 theo kế hoạch gốc, ưu tiên pin dự phòng chạy riêng.
- [ ] [Kiểm đường mass](../../pcb/4x4-plan.md#nguồn-usb-và-mass-đo) khi chạy, nạp firmware và đo trước khi bỏ cách ly nguồn và I²C. Kiểm khả năng cấp tải và tự tắt của pin dự phòng. Rà bảo vệ và dự toán lại.
- [x] [Dựng 3D R7](../../pcb/r7/R7.png) với hai hàng socket và vỏ linh kiện tham khảo. Còn kiểm kích thước cả cụm, dây, bộ DC-DC, anten và USB trong hộp.
- [ ] Dùng [hình 3D P10](../../pcb/p10/P10-3D.png) để cùng nhóm rà lại linh kiện theo [BOM P10](../../pcb/p10/bom.csv). Ghi các lựa chọn đã thống nhất và những mục còn chờ đo.

## Hồ sơ P6 và các phiên bản trước khi đổi linh kiện

[Phase 5](../../pcb/4x4-phase-5.md) đã thay schematic và đồng bộ bo. [Kết quả](../done/14-pcb-4x4-phase-5.md) thay cho nhận xét về bản 27/11. [Phase 6](../../pcb/4x4-phase-6.md) đã đi dây, đổ đồng và kiểm DRC trên bo 368 × 228 mm. [Bộ tệp rà soát](../done/15-pcb-4x4-phase-6.md) kèm [quy trình thử](../../pcb/phase6/kiem-thu.md). Chưa duyệt đặt bo.

## Phạm vi đã chốt ngày 13/12/2026

Các mục dưới đây là hồ sơ P6 và các bản cũ, dùng để đối chiếu lịch sử.

Dùng dàn **4 × 4** với 9 khóa theo [quy ước MATLAB](../../pcb/4x4-plan.md#quy-ước-matlab), ESP32-S3 N16R8 44 chân cấp 5 V qua USB của Suoer ST-S1230 và IC INA228 hàn trực tiếp với shunt ngoài R005 5 mΩ 3 W. Theo dõi các bước sửa tại [task 12](12-pcb-4x4-ke-hoach-6-phase.md). Các số liệu và sơ đồ 3 × 3 dưới đây lưu lại để so sánh.

**Kết quả thông mạch Suoer** — [Nhóm đo](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) GND_USB thông với BAT−, không thông với PV−. PV+, BAT+ và LOAD+ thông nhau. Với nguồn USB Suoer, giữ mass ESP32 riêng với PV−. INA228 tham chiếu PV−, dùng nguồn và giao tiếp cách ly. Còn kiểm tra chênh áp khi PWM hoạt động.

**Phase 2** — Dùng [kiến trúc](../../pcb/4x4-phase-2.md), [BOM](../../pcb/4x4-bom-phase-2.csv) và [bảng kiểm footprint](../../pcb/4x4-project-log.md#bảng-kiểm-footprint-phase-2) khi sửa KiCad ở Phase 5. Các bảng rà schematic cũ bên dưới chỉ phản ánh phiên bản cũ.

**Phase 3** — [Pinout và netlist mục tiêu](../../pcb/4x4-phase-3.md) đã đạt thử phần mềm 512/512. Ở Phase 5, đã đối chiếu netlist KiCad với [108 net](../../pcb/phase3/netlist.csv), kể cả chân 1–4 VOM, ba chân MOSFET, cặp Kelvin, nguồn USB và PV, I²C, cực diode và biến thể J3. Kết quả ERC của schematic 07/12 chỉ áp dụng cho bản cũ.

**Phase 4** — [Quy tắc KiCad đã áp dụng](../../pcb/4x4-phase-4.md). Đã đổi điều kiện DRU thành PS_ISO1 và dùng TO-92_Inline_Wide. Cần xác nhận tạo hình chân MCP1702. Rà vành đồng ≥ 0,26 mm, khe chân INA228 và vùng Kelvin.

**Rà cuối Phase 1** — [Bảo vệ, nhiệt và chi phí](../../pcb/4x4-phan-tich-phase-1.md). Không giữ 1.5KE36A. Chưa chốt F1. Chừa không gian cho thử nhiệt đồng thời tám diode, kiểm cách điện các tab và kiểm vị trí V5229W trên mẫu, xác nhận xưởng, anten S3 và bảo vệ F1/TVS.

## Đầu vào cũ của dàn 3 × 3

- **Topology:** 4 công tắc nối chéo S1–S4; phần nối tiếp đấu cứng nên không thể tạo 9S hay 9P ([done/03](../done/03-chot-pham-vi-va-cau-hinh.md)).
- **Ứng suất mỗi công tắc:** dòng max 3,55 A, áp max 7,77 V (tính với Voc 7,2 V; tấm thật Voc khoảng 8,5–8,8 V lúc mát nên áp có thể tới khoảng 9–10 V, vẫn dư). Gợi ý MOSFET có V_DS ≥ 20 V, dòng ≥ 5 A ([done/05](../done/05-ung-suat-cong-tac.md)).
- **Project KiCad đang dùng** là [P10](../../../kicad/PV_Reconfig_4x4.kicad_pro). Xem [các bản đã lưu](../../archives/README.md) và [lịch sử thiết kế](12-pcb-4x4-ke-hoach-6-phase.md).
- **Báo giá gia công:** thienlampcb.com ([`docs/pcb/order-pcb-at.md`](../../pcb/order-pcb-at.md)).

## Đi dây và linh kiện dự kiến (30/10/2026)

**Đi dây:** mỗi cột 3 tấm nối tiếp ngay ở mặt sau dàn. Cực + của 3 cột luôn nối chung ở mọi cấu hình, nên gom bằng đầu nối chữ Y (3→1, loại MC4) ngay ở dàn thành 1 dây đỏ to (≥ 2,5 mm², ≤ 8,25 A); cực − cũng vậy. Hộp PCB nhận 8 dây: 6 dây nút (nút 1, nút 2 của 3 cột) và cặp dây nguồn; có 2 dây ra đầu vào PV của ST-S1230.

**Bố cục bo (bản phác 30/10/2026, 100 × 80 mm, 2 lớp):** J1 (3 cực nút 1) và J2 (3 cực nút 2) đặt ngay trên 4 ô công tắc, thứ tự trái → phải khớp cực D nên dây đi thẳng, không bắt chéo. Đường công suất là 2 cột đồng phủ rộng khoảng 8 mm dọc mép phải: J3 (vào) → shunt R17 (đo phía +) → cầu chì F1 → J4 (ra), cột − chạy thẳng song song, TVS D6 bắc ngang hai cột. GND phía điều khiển là lớp đồng phủ mặt dưới, nối liền cột −. Mô hình 3D: artifact "Hộp PCB dàn PV 3×3".

Đóng Sk tức là nối 2 dây nút tương ứng: S1 = nút 1 cột 1–2, S2 = nút 1 cột 2–3, S3 = nút 2 cột 1–2, S4 = nút 2 cột 2–3. Dòng tối đa: dây cột ≤ 2,75 A, dây nút ≤ 3,55 A, dây ra ≤ 8,25 A.

**Mỗi ô công tắc (× 4):**

| Linh kiện | Vai trò |
|---|---|
| 2 MOSFET đấu ngược, chung cực S | Chặn cả hai chiều |
| Driver photovoltaic (ví dụ VOM1271, TLP3906) | Tạo áp cổng thả nổi khoảng 8 V từ LED bên trong, cách ly với ESP32 |
| Điện trở GPIO → LED driver | Giới hạn dòng LED, khoảng 10 mA |
| Điện trở G–S 100 kΩ – 1 MΩ | Giữ MOSFET tắt khi không kích |
| TVS hoặc zener G–S (tùy chọn) | Chống quá áp cổng |

**Phần chung:**

| Linh kiện | Vai trò |
|---|---|
| Shunt + IC đo (ví dụ INA226, I²C) | Đo V, I đầu ra để tính P cho thuật toán quét |
| ESP32 | Điều khiển 4 công tắc (4 GPIO), đọc IC đo |
| Ổn áp 3,3 V + tụ 10 µF, 100 nF | Nuôi ESP32 từ 5 V (cổng USB 5 V/2 A của ST-S1230) |
| TVS đầu vào PV: V_WM ≥ 30 V (07/12: Voc dàn 3 × 3 thật khoảng 25,7 V lúc mát, loại 24 V sẽ dẫn; 1.5KE36A dùng được) | Chống xung áp |
| Cầu chì đầu ra | Bảo vệ chạm chập |
| Cực bắt vít: J1, J2 3 cực nút ≥ 5 A; J3 vào, J4 ra 2 cực ≥ 10 A; J5 5 V | Theo dòng tối đa |
| LED trạng thái + điện trở | Gỡ lỗi |

Khoảng 40–50 linh kiện; bo ước lượng 10 × 8 cm, hộp khoảng 16 × 11 cm. Chỗ khó: thời gian bật/tắt của driver photovoltaic (cỡ ms), đường mạch đầu ra 8,25 A (rộng khoảng 3–4 mm với đồng 1 oz), và mass của ESP32 so với PV−.

## Danh sách cũ cho 3 × 3

- Kiểm tra mass của bộ sạc được chuyển sang [task 03](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) cho dàn 4 × 4.

- [ ] **Công tắc:** 2 MOSFET đấu ngược chung cực S mỗi công tắc (áp trên công tắc mở đổi chiều theo bóng che, một MOSFET sẽ dẫn qua diode ký sinh), hoặc relay. Chọn mã linh kiện; tính tổn hao dẫn I²·2R_DS(on).
- [ ] **Mạch kích:** cực S chung nằm ở điện thế nút (nút 1 ≈ 12 V, nút 2 ≈ 6 V, thay đổi theo điểm làm việc), nên mạch kích cổng phải thả nổi theo cực S, cách ly với mass của vi điều khiển. Một mạch kích cho cả cặp MOSFET (G chung – S chung). Dùng photovoltaic driver, charge-pump cách ly, hoặc nguồn cách ly nhỏ + gate driver. **Không dùng bootstrap:** công tắc giữ trạng thái đóng liên tục, không băm xung nên tụ bootstrap không được nạp lại. Tham khảo phân tích áp chịu đựng theo vị trí công tắc trong Ref R4 (Ng & Ertugrul 2025).
- [ ] **Đo lường:** bắt buộc áp và dòng đầu ra dàn, vì thuật toán quét phải đo công suất từng trạng thái (giả thiết 20 ms mỗi trạng thái trong `algo/run_arr05.m`). Mở rộng: áp tại các nút trung gian, dòng từng nhánh, để nhận biết bóng che.
- [ ] **Bảo vệ:** diode bypass (04/12/2026: tấm TEKI không có sẵn, **chốt tự lắp 9 diode Schottky 5 A** mắc ngược song song từng tấm, anode cực −, cathode cực +), cầu chì đầu ra, đầu nối chịu khoảng 8 A, công tắc ngắt dàn khỏi bộ sạc.
- [ ] **Xung dòng khi đóng:** đỉnh 123–368 A ở mức 3 ([done/10](../done/10-chay-simulink.md)) chỉ là cận trên của mô hình: công tắc lý tưởng đóng tức thì nên đỉnh = ΔV / R_on, chưa có điện cảm vòng và thời gian bật MOSFET. Xung do điện dung tấm xả qua công tắc (không phải dòng tấm cấp, dòng xác lập vẫn ≤ I_sc), năng lượng nhỏ (≤ 1,8 mJ mỗi lần, `transient_simulink.csv`). Photovoltaic driver vốn bật chậm nên nhiều khả năng **không cần mạch đóng chậm riêng**. Khi chọn MOSFET và driver: so I_DM và SOA xung trong datasheet với xung ước lượng lại theo thời gian bật thật. Với 4 công tắc, mọi tổ hợp trung gian đều là trạng thái hợp lệ, nên thứ tự đóng không ảnh hưởng an toàn.
- [ ] Vẽ schematic và layout, rà soát chéo, xuất BOM và file gia công, rồi đặt gia công.
- [ ] Sau khi chọn MOSFET: cập nhật `cfg.tr.Rsw` trong `pvreconfig-sim/simulink/sl_config.m` và thời gian chuyển mạch trong `algo/run_arr05.m`.

## Schematic 4 × 4 trong `docs/archives/PV_Reconfig_4x4/` (rà soát 07/12/2026)

Kế hoạch 6 phase và log Phase 1 của bản 4 × 4, kèm bảng lệch giữa log và schematic: [12](12-pcb-4x4-ke-hoach-6-phase.md).

Mở bằng KiCad 10.0.6 (MCP `kicad`). "4x4 PV Array Reconfiguration Matrix", A2, rev 1.0, 25/11/2026, 89 linh kiện, 4 khối:

1. 16 cọc đấu tấm `J_P11`–`J_P44` + 16 diode bypass SB540.
2. 9 công tắc hai chiều S11–S33 nối giữa các cột tại các nút hàng N1–N3: mỗi công tắc 2 × IRLB3034 đấu ngược chung S, kích bằng VOM1271 qua 180 Ω. Đúng cấu trúc 9 công tắc, 512 trạng thái đã quét trong mô phỏng 4 × 4 (khác thiết kế 4 công tắc ở trên).
3. Đo dòng phía + bằng shunt 5 mΩ 3 W + module INA226 (gỡ R100 trên module), cầu chì 15 A, TVS 1.5KE36A, cọc ra bộ sạc.
4. Nguồn cách ly lấy từ pin 12 V (F2 1 A → 1N5819 → VRB1205YMD-6WR3 ra 5 V), ESP32 DevKit 30 chân; GND_BAT tách khỏi GND_ISO/PV− vì ghi chú trong schematic nói Suoer nối chung cực dương. Khác phương án cũ (nuôi ESP32 từ cổng USB của bộ sạc).

**Đã kiểm:** netlist xuất bằng `kicad-cli` cho thấy mọi chân đã nối, chỉ để trống có chủ đích (GPIO thừa của ESP32, ALE của INA226, CTRL/TRIM của DC-DC). Ảnh xuất qua MCP không vẽ dây nên không dùng để kiểm kết nối. ERC: 0 lỗi, 106 cảnh báo (phần xem được đều về thư viện).

**Đánh giá sơ bộ ngày 07/12, cần rà lại theo plan mới.** SB540 (40 V/5 A, toả khoảng 1–1,2 W/con khi dẫn); IRLB3034 (40 V, khoảng 1,4–2 mΩ, dư nhiều nhưng không hại); VOM1271 + 180 Ω (LED khoảng 10 mA, ngõ ra khoảng 8,4 V đủ mở MOSFET; có sẵn mạch tắt nhanh nên không gắn điện trở G–S); shunt 5 mΩ (11 A cho 54 mV < 81,9 mV, toả 0,6 W, phân giải 0,5 mA; lọc 10 Ω + 100 nF đúng khuyến nghị); VRB1205YMD-6WR3 (vào 9–18 V, ra 5 V 1,2 A, cách ly 1500 V); F2, 1N5819, các tụ; GPIO không đụng chân strapping (0, 2, 5, 12, 15).

### Kết quả sửa schematic ngày 14/12

- [x] Thay diode, MOSFET, tầng đệm, socket S3 và khối đo. Bỏ nhánh 12 V, NT1 và 1.5KE36A. Giữ F1 và TVS chờ duyệt.
- [x] Đưa symbol và footprint vào thư viện dự án, sửa VOM, annotation, đối chiếu từng chân và kiểm ERC.
- [ ] Kiểm lắp thật, tản nhiệt, cách điện, tải USB, thử một kênh và đo PWM theo [P1-A đến P1-G](12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

<details>
<summary>Danh sách trước Phase 5, lưu để đối chiếu</summary>

- [x] Chốt thiết kế 4 × 4 và quy ước MATLAB.
- [ ] Thay SB540 bằng STPS10L60D trên mẫu. Kiểm hướng K/A, tản và cách điện từng tab theo [bảng kiểm](../../pcb/4x4-project-log.md#bảng-kiểm-footprint-phase-2).
- [ ] Thay hai header 15 chân bằng hai hàng 22 chân theo [mẫu ESP32-S3 N16R8 nhóm chọn trên Shopee](../../pcb/esp32-s3-n16r8.md). Kiểm tra phương án J3 lắp ở 22,86 hoặc 25,40 mm. Đối chiếu nhãn với [bảng GPIO Phase 3](../../pcb/phase3/pinout.csv) trước khi cấp điện.
- [ ] Loại 1.5KE36A. Chưa gán mã TVS hay cầu chì khi chưa đủ bằng chứng P1-A/F. Giữ vị trí logic như [Phase 2](../../pcb/4x4-phase-2.md#đo-và-bảo-vệ).
- [ ] Thay module INA226 bằng IC INA228 hàn trực tiếp, shunt R005 3 W và đường đo Kelvin.
- [ ] **Thư viện:** `libs/` chỉ có `PV_Custom.pretty`, không có file symbol `PV_Lib` (symbol chỉ nằm nhúng trong schematic) và không có `sym-lib-table`. Footprint `TerminalBlock:TerminalBlock_bornier-2_P5.08mm` không còn trong KiCad 10, đổi loại khác. Đây là nguồn chính của 106 cảnh báo ERC.
- [ ] **Đánh số:** `kicad-cli` báo lỗi annotation, có thể do tên `Q11A`/`Q11B` (KiCad hiểu là unit A/B). Đánh số lại trước khi làm PCB. Lưu bảng đối chiếu tên logic → reference và so từng chân với [netlist Phase 3](../../pcb/phase3/netlist.csv).
- [ ] Bỏ nhánh 12 V → PS1 cấp ESP32. Giữ F1 phía PV. Chừa chỗ cắm USB và kiểm tra sụt áp khi Wi-Fi phát. Tách net GND_ISO cũ, bỏ đường nối mass ESP32 với PV− qua NT1, kiểm tra nguồn, I²C và ALERT theo [phương án cách ly khối đo](../../pcb/4x4-plan.md#nguồn-usb-và-mass-đo).
- [ ] Sửa footprint VOM1271 do sai khác với [bản vẽ hãng](../../pcb/4x4-plan.md#các-điểm-đã-rà-ở-bản-thử-trước-phase-5).
- [ ] Thay IRLB3034 và tầng kích cũ bằng [kênh thử Phase 2](../../pcb/4x4-phase-2.md#một-kênh-và-linh-kiện-công-suất). Đo theo P1-D trước khi chốt thời gian chờ.

</details>

- [ ] (Tuỳ chọn) Đo áp các nút N1_x, N2_x bằng ADC ngoài (ADS1115) để biết tấm nào bị che mà không cần quét thử cấu hình.
