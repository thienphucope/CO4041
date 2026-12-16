# PCB 4 × 4 R7 · 14/12/2026

**Bản rà soát, chưa duyệt gia công hay ghép dàn.** [KiCad 10](../../archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_pro) · [Sơ đồ 10 trang](schematic-R7.pdf) · [Layout A3 1:1](layout-R7.pdf) · [BOM trên bo](bom-R7.csv) · [ERC](erc.rpt) · [DRC và đối chiếu sơ đồ](check.rpt)

![Bo R7 với cọc tấm ở hai mép, chín khóa ở giữa và đầu nối INA228 ở góc trên bên phải](R7.png)

Viền bo **312 × 228 mm**, hai lớp 2 oz. Diện tích giảm từ 839,04 xuống 711,36 cm² so với P6 368 × 228 mm, giảm 15,2%. So với bản so le 292 × 252 mm, diện tích giảm 3,3% nhưng cạnh dài tăng 20 mm. Chừa chỗ cho dây, vít, đầu USB và nắp hộp. Tâm tám lỗ M3 đã đổi theo layout. In PDF đúng tỷ lệ để đối chiếu trước khi làm hộp.

## Phần đã triển khai

- Thay 18 MOSFET TI bằng STP55NF06L. [Bản vẽ ST trang 11](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf#page=11) cho bước chân 2,40–2,70 mm, khoảng cách hai chân ngoài 4,95–5,15 mm, tiết diện chân tối đa 0,88 × 0,70 mm. [Footprint R7](../../archives/PV_Reconfig_4x4/libs/PV_Custom.pretty/TO220_STP55NF06L.kicad_mod) dùng bước 2,54 mm, lỗ 1,30 mm, pad 1,90 mm. Kiểm thêm dung sai lỗ thành phẩm. Tab là drain, hai tab trong một cặp khác điện thế.
- Bỏ 16 V5229W, 32 lỗ neo và khung tản. Giữ 16 vị trí STPS10L60D để đánh giá nhiệt. [Đưa diode ra sau tấm PV](../4x4-phase-6.md#phương-án-sau-p6) là lựa chọn để so sau. [Bảng nhiệt MOSFET](../4x4-phan-tich-phase-1.md#nhiệt-mosfet-khi-pcb-đặt-trong-hộp) tách nhiệt trong hộp khỏi nhiệt độ tấm.
- Giữ chín VOM1271T và tạm giữ chín DMN2056U. Bỏ QB riêng lẻ sẽ làm hở đường dòng LED của VOM. Phương án kích trực tiếp cần đổi mạch đầu vào và kiểm lại lúc reset.
- Dùng **USB 5 V độc lập** qua DevKit, ưu tiên pin dự phòng chạy riêng. R7 giữ B0505S, LDO và ISO1640B vì chưa xác minh đường mass khi nạp và đo. Không ghép GND_USB với PV_MINUS trên bo. Vùng cấm anten vẫn nằm trong bo, cần kiểm Wi-Fi trong hộp thật.

## INA228 đặt riêng trong hộp

R7 dùng **module nối dây**, chưa chọn loại cắm thẳng. Bỏ U_MEAS1, R_SHUNT1, R_F1, R_F2, C_F1 và C_INA1. Module cần có đường dòng qua shunt phù hợp, đo VBUS theo PV− và tương thích logic 3,3 V. Chọn theo sơ đồ thực, kể cả phía lấy VBUS và tụ nguồn. BOM chỉ gồm linh kiện trên PCB. Module, DevKit, cáp và chi tiết cố định cần dự toán riêng.

| Chân trên R7 | Chức năng |
|---|---|
| J_INA1.2 · TO MOD | PV_ARRAY_PLUS đến đầu dòng vào module |
| J_INA1.1 · FROM MOD | Đầu dòng ra module về PV_SHUNT_OUT rồi F1 |
| J_INA2.1 | PV_MINUS, mass của khối đo |
| J_INA2.2 / .3 | SDA_PV / SCL_PV |
| J_INA2.4 | 3V3_PV từ nguồn đo cách ly |
| TP7 / TP8 | Điện áp trước và sau cả cụm dây và module. Chênh áp bao gồm sụt trên dây và cọc. |

**Cả hai chân J_INA1 đều nằm trên đường dương.** J_INA2 chỉ dành cho tín hiệu và nguồn đo. Không dùng thứ tự chân R7 để suy ra thứ tự chân module. Xác minh chiều dòng, sụt áp, nhiệt hai đầu nối, dây, shunt, dòng nguồn và điện trở kéo lên của module trước khi chọn RPU3/4. Địa chỉ và hệ số hiệu chuẩn còn mở.

## Kết quả kiểm

KiCad 10.0.6 kiểm cả cảnh báo và lỗi. ERC 0, DRC sau đổ đồng 0, kết nối hở 0, sai khác schematic–PCB 0. Báo cáo DRC liệt kê bốn phép kiểm đang tắt trong project. R7 bật lại cảnh báo thiếu courtyard và bỏ ngoại lệ dành cho INA228 rời.

Đối chiếu XML từ sơ đồ với 494 pad điện trên PCB, 472 chân logic kể cả chân NC, 106 net có tên sau khi loại 26 net NC. Kiểm cực tính 16 nhánh, G/D/S và đường kích chín khóa, hai đầu nối INA228, F1 và cọc ra. Đối chiếu mặt nạ GPIO với [512 mã](../phase3/states.csv). Kiểm vùng đồng đã đổ, đường hồi gate, cụm via và lấy mẫu dọc các đoạn bus chính. Chưa chạy lại mô phỏng công suất MATLAB hoặc đo mẫu R7.

Trong BOM, FIT là cấu hình dự kiến, DNP để trống, REVIEW cần xác minh và HOLD chờ duyệt bảo vệ. **F1 và D_TVS1 còn HOLD.** F1 để trống làm hở đường ra. Không nối tắt. Mô hình 3D dùng vỏ tham khảo, chỉ thể hiện một hàng J3, thiếu thân DevKit, module, dây, bộ DC-DC và các linh kiện HOLD. Chưa xác nhận khoảng hở trong hộp.

Các script kiểm Phase 3–6 cũ vẫn theo P6 tại `1378c84`. Dùng [phiếu kiểm mẫu](../phase6/kiem-thu.md) và [P1-A đến P1-G](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp) cho các phép thử còn mở.
