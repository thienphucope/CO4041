# Bàn giao dựng 3D sản phẩm PV 4 × 4 R8

> **15/12/2026** · Bàn giao này chỉ dành cho R8. [R9](../r9/README.md) đã thay mạch, linh kiện và layout. Khi dựng R9 dùng [tọa độ R9](../r9/assembly-map.csv) và xuất hình học từ chính PCB đó.

**14/12/2026 · Việc tiếp theo là dựng sản phẩm sau khi lắp ráp.** Người xem cần xoay được cả cụm, thấy DevKit cắm trên bo, module đo bên cạnh, dây cắm vào từng cọc và cách cố định trong hộp. Mở đầu bằng góc nhìn chéo từ phía cổng USB, nắp hộp tháo ra. Giữ bố trí đúng tỉ lệ để nhóm nhìn được những chỗ khó lắp.

## Bắt đầu từ R8

- Dùng [PCB 200 × 150 mm](../../archives/PV_Reconfig_4x4_compact/PV_Reconfig_4x4.kicad_pcb) trong `docs/archives/PV_Reconfig_4x4_compact`. Thư mục `docs/archives/PV_Reconfig_4x4` chứa R7 cũ. Giữ nguyên file điện, vị trí linh kiện, lớp đồng và chữ in của R8. Dựng cụm lắp ráp ở cảnh riêng.
- [Ảnh KiCad hiện tại](R8-angle.png) và [bản in 1:1](layout-R8.pdf) dùng để đối chiếu. [Bảng tọa độ](assembly-map.csv) liệt kê 214 footprint với trạng thái lắp và đường dẫn model. Tọa độ là gốc footprint, có thể lệch tâm thân linh kiện. Đọc hình học pad khi đặt chân, vít và đầu dây.
- [BOM R7 dùng chung](../r7/bom-R7.csv) có 103 FIT, 29 REVIEW, 36 DNP và 2 HOLD. Ngoài BOM còn 36 pad thử và 8 lỗ M3. Không dựng linh kiện trên các pad thử.

## Hai chế độ xem

1. **Sản phẩm dự kiến** là chế độ mở đầu. Hiện FIT, REVIEW, DevKit, INA228 rời, dây, vít, trụ và vỏ mở. Có thể hiện hình bao minh họa của F1 và D_TVS1 để hình dung sản phẩm hoàn tất. Gắn nhãn “minh họa, chưa chốt linh kiện” và cho phép ẩn riêng hai chi tiết này. Vỏ, vị trí module rời và chiều dài dây cũng là giả định cho đến khi có mẫu.
2. **Theo cấu hình R8** hiện 132 vị trí FIT và REVIEW, ẩn F1 và D_TVS1, giữ nguyên pad trống. Cả hai chế độ mặc định bỏ 36 DNP gồm CGSA/B, LED và RLED. Có thể bật chúng để xem phương án tùy lắp. Ghi rõ F1 còn để trống làm hở đầu ra và bo chưa được duyệt vận hành.

## Xuất hình học gốc

Đã thử bằng KiCad 10.0.6 trên máy dự án. Từ thư mục gốc, chạy PowerShell bên dưới. Dùng tên tệp mới nếu bản xuất trước cần giữ lại.

```powershell
$bin = 'D:/Programs/KiCad/10.0/bin'
$pcb = 'docs/archives/PV_Reconfig_4x4_compact/PV_Reconfig_4x4.kicad_pcb'
New-Item -ItemType Directory -Force -Path 'tmp/r8-3d'
& "$bin/python.exe" -B docs/pcb/r8/assembly_map.py
& "$bin/kicad-cli.exe" pcb export glb --no-dnp --include-silkscreen --include-soldermask --include-pads --include-tracks --user-origin 0x0mm -o tmp/r8-3d/R8-base.glb $pcb
```

Bản GLB thử có 131 linh kiện gắn model trong nhóm FIT và REVIEW. Kiểm theo tên linh kiện trong cây đối tượng vì file còn có mesh thân bo, chữ và đồng. Bổ sung PS_ISO1 để đủ 132. Dùng [script trích tọa độ](assembly_map.py) nếu cần cập nhật CSV. Bản GLB gốc khoảng 19,5 MB có thể tạo lại, không cần lưu vào Git.

Hệ tọa độ KiCad tính bằng mm, gốc ở góc trên trái, X sang phải, Y xuống dưới khi nhìn từ mặt linh kiện. Trong GLB mới xuất, trục X và Z tương ứng với X và Y của KiCad, trục Y là chiều cao, đơn vị mét. Đã kiểm nút J1 ở `(0.152, 0.00156, 0.087)` và J3 ở `(0.17486, 0.00156, 0.087)`. Sau khi nhập vào Blender, dùng các nút này để kiểm hệ trục và tỉ lệ trước khi đặt chi tiết mới.

## Các chi tiết cần dựng

| Cụm | Cách đặt và đặc điểm cần thấy |
|---|---|
| ESP32-S3 N16R8 | [Ảnh và kích thước tham chiếu](../esp32-s3-n16r8.md). Dựng cả PCB con, vỏ chắn kim loại, anten, hai USB-C, nút BOOT và RST, hàng chân cắm. J1.1 tại (152, 87) mm, J3.1 tại (174,86, 87) mm. Dùng khoảng cách hàng 22,86 mm như model socket hiện tại. Nếu chọn bo rộng 25,40 mm, dời duy nhất socket J3 sang dãy dự phòng X = 177,40 mm. Không lắp cả hai dãy. Anten hướng lên, USB hướng cạnh dưới. |
| PS_ISO1 | [Footprint B0505S-1WR3](../../archives/PV_Reconfig_4x4_compact/libs/PV_Custom.pretty/B0505S_1WR3.kicad_mod) có thân SIP-4 kích thước 11,60 × 6,00 × 10,16 mm. Chân 1 tại X = 171, Y = 56,81 mm, xoay 90°. Đặt thân theo F.Fab, bốn chân cách nhau 2,54 mm. |
| INA228 | Dựng module riêng trong hộp, có shunt và đầu nối. [Đối chiếu chân R7](../r7/README.md#ina228-đặt-riêng-trong-hộp). Hai dây dòng ở J_INA1 đều nằm trên đường dương. J_INA2 có bốn dây tín hiệu và nguồn đo. Chưa chốt biến thể module, kích thước, shunt hay vị trí gá. Dùng hình tham khảo có thể thay thế. |
| Công suất | Kiểm đủ 18 STP55NF06L, 16 diode TO-220 và chín VOM1271T. Không thêm tản rời của P6. Hình bao F1 và D_TVS1 lấy từ [FL1](../../archives/PV_Reconfig_4x4_compact/libs/PV_Custom.pretty/FL1_HOLD.kicad_mod) và [DO-201AD](../../archives/PV_Reconfig_4x4_compact/libs/PV_Custom.pretty/DO201AD_TVS_HOLD.kicad_mod). Không tự chọn định mức. |
| Dây ngoài | Đủ 16 cặp dây PV đi ra hai cạnh dài, hai dây ra J_OUT1 bên phải, một dây USB cấp nguồn độc lập từ cạnh dưới. Theo dấu cực và [thứ tự cọc R8](README.md#cần-thử-với-mẫu-thật). Cho dây đi từ miệng cọc, chừa chỗ siết vít. Có thể kết thúc dây tại mép cảnh để nhìn rõ bo. |
| Cơ khí | Đặt trụ và vít theo H1–H8 trong CSV. Dựng đáy, thành hộp, lối dây, khe cắm USB và nắp có thể ẩn. Để hở khu vực anten. Chọn kích thước vỏ theo khoảng bao cụm đã lắp và ghi lại các khoảng hở giả định. |

## Kết quả cần bàn giao

- Cảnh 3D có thể chỉnh sửa và cách dựng lại. Tách từng cụm để thay DevKit, INA228, hộp hoặc dây mà không cần dựng lại bo.
- File GLB hoàn chỉnh và trang xem tương tác chạy cục bộ. Cho xoay, phóng to, trở về góc ban đầu, ẩn vỏ, ẩn dây và chuyển hai chế độ lắp. Ghi cách mở ngay cạnh file.
- Ba ảnh gồm góc chéo toàn bộ sản phẩm mở nắp, mặt trên và góc thấp nhìn cổng USB cùng chiều cao linh kiện. Dùng vật liệu và ánh sáng đủ rõ để đọc nhãn cọc. Ghi nguồn model, các kích thước ước tính và những điểm chưa xác minh.
- Kiểm bằng mắt và đo trong cảnh tại tab diode sát MOSFET hàng đầu, vít M3 cạnh cọc, đầu dây, socket J3, anten, USB và khoảng hở nắp. Đối chiếu khung bo 200 × 150 mm và số lượng linh kiện. Nếu thấy va chạm, lưu ảnh và vị trí thay vì dịch footprint cho vừa hình.
- Cập nhật [tiến độ](../../progress/README.md) và [task 12](../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#kicad-r8) khi có bản xem. Nghiệm thu phần cứng P1-A–G vẫn còn mở.
