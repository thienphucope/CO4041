# Rà soát Rg và Cgs trên Compact R8

15/12/2026 · [Layout R8](../README.md) · [Nhận xét trước](../../4x4-so-sanh-phucphan.md) · [Mạch kích](../../4x4-kich-gate.md)

**Thử một khóa với hai điện trở 10 Ω và hai tụ 1 nF.** Mỗi STP55NF06L có một Rg riêng và một Cgs từ gate sau Rg về source chung. Giữ VOM1271T, DMN2056U và toàn bộ footprint. Nếu mẫu đạt mới áp dụng cho cả chín khóa. File KiCad và BOM R8 vẫn giữ 100 Ω, Cgs 1 nF DNP.

Đây là kết quả mô phỏng và đo hình học từ PCB. Chưa có số đo điện trên mẫu thật. Tải thay Suoer chưa xác định.

## So sánh trên cùng điều kiện

Cột xung lấy đỉnh VGS dương lớn hơn trong hai MOSFET khi khóa được lệnh tắt. Hai cột đầu dùng điện cảm giả định 5 nH mỗi nhánh, cả hai sườn lên 100 ns. Cột thứ ba thử sườn nhanh hơn và điện cảm lớn hơn. Cột cuối đo trong bài đóng khóa riêng, tính từ đầu lệnh bật đến khi cả hai VGS đạt 5 V.

| Rg mỗi con | Cgs lắp mỗi con | 17,1 V / 100 ns | 34,2 V / 100 ns | 34,2 V / 20 ns, 50 nH | Đến 5 V |
|---|---|---:|---:|---:|---:|
| 100 Ω · R8 | Trống | 0,549 V | 1,068 V | 1,473 V | 3,28 ms |
| Nối thẳng · PhucPhan | Trống | 0,321 V | 0,624 V | 0,970 V | 3,28 ms |
| Nối thẳng | 1 nF | 0,190 V | 0,368 V | 0,574 V | 3,79 ms |
| 10 Ω | Trống | 0,364 V | 0,707 V | 1,218 V | 3,28 ms |
| **10 Ω** | **1 nF** | **0,228 V** | **0,443 V** | **0,631 V** | **3,78 ms** |
| 22 Ω | 1 nF | 0,268 V | 0,520 V | 0,666 V | 3,78 ms |
| 33 Ω | 1 nF | 0,289 V | 0,562 V | 0,681 V | 3,78 ms |
| 100 Ω | 1 nF | 0,334 V | 0,649 V | 0,706 V | 3,79 ms |
| 10 Ω | 2,2 nF | 0,168 V | 0,326 V | 0,440 V | 4,39 ms |
| 33 Ω · mô phỏng V2 | 4,7 nF | 0,136 V | 0,263 V | 0,304 V | 5,66 ms |

Trong các hàng nối thẳng, điện trở mô phỏng là 0,1 Ω. Để so riêng Rg và Cgs, tất cả hàng trong bài đóng khóa dùng mạch kích tương đương R8. Mạch thật của PhucPhan cấp LED bằng GPIO.

### Vì sao đổi đề xuất

- **Rg lớn làm xung ở gate đang bị kích nhiễu tăng trong phép thử này.** Khi drain D1 tăng áp, dòng qua điện dung gate–drain nạp gate thứ nhất. Hai Rg lớn hạn chế tốc độ chia điện tích sang gate thứ hai và đường xả qua VOM. Phép tính 15 µA × 100 Ω = 1,5 mV trong review cũ chỉ xét dòng nạp quang điện. Dòng do biến thiên điện áp drain có thể khác xa mức đó.
- **Vẫn giữ Rg nhỏ.** Với 1 nF, nối thẳng cho đỉnh thấp hơn 10 Ω. Tuy nhiên ở ca 20 ns, 50 nH, điện áp G2 vượt ngược lại G1 tới 0,436 V trong 400 ns sau sườn lên. Với 10 Ω và 1 nF, không thấy G2 vượt G1 trong cửa sổ này. Đây là một chỉ báo về dao động giữa hai gate. Cần xem dạng sóng thực để xác nhận. Trong các điện trở rời đã thử, 10 Ω cho đỉnh thấp nhất khi có 1 nF.
- **Lắp 1 nF trước.** So với R8, 10 Ω và 1 nF giảm đỉnh 58,5% ở ca 34,2 V / 100 ns. Thời gian lên 5 V tăng 0,51 ms. Nếu còn xung đáng kể, thử 2,2 nF với 10 Ω. Mức 4,7 nF mỗi gate làm tăng thời gian đóng và năng lượng tiêu tán nhiều hơn. Nếu đã lắp 100 Ω, có thể thử thêm 1 nF trước khi thay điện trở.
- **Ý nghĩa mốc 1 V.** [ST, bảng 3](https://www.st.com/resource/en/datasheet/stp55nf06l.pdf#page=4) quy định VGS(th) tối thiểu 1 V ở ID = 250 µA, VDS = VGS, 25 °C. Xung 1,068 V cho thấy cần kiểm tra biên dự phòng. Chưa thể suy ra khóa đã dẫn dòng lớn. Model có VTO danh định 1,692 V, chưa đại diện con có ngưỡng thấp nhất hay mọi nhiệt độ.

## Dữ liệu và giới hạn

**Hình học.** [Đo 18 nhánh](layout.csv) cho tổng chiều dài đoạn đồng từ VOM.4 qua hai phía Rg đến gate là 14,405 mm ở nhánh A và 16,945 mm ở B. Đo từ tâm pad, bỏ thân Rg và nhánh rẽ. Đoạn Rg.2 tới gate là 5,0875 mm, Cgs.1 tới gate là 6,9 mm. Đường gate ở F.Cu, [kiểm tra trước](../audit.txt) đã lấy mẫu đồng hồi source. Chưa trích điện cảm ký sinh. Nếu sửa layout, ưu tiên rút ngắn vòng gate–tụ–source và tính cả nhánh test point.

**Xung Miller.** [220 lượt ngspice 46](miller.csv) gồm 20 tổ hợp × 10 điều kiện và 20 lượt kiểm tra bước thời gian. Bài chính theo sơ đồ 03, source cố định ở 0 V, D2 ở 15 V, nguồn xung qua 5 Ω đến D1, Roff giả định 20 kΩ, 25 °C. Đo 3 µs đầu, chỉ có sườn lên. 17,1 V lấy từ [lượt quét tĩnh trước](../../4x4-stress.md). 34,2 V là bước áp thử bằng Voc suy từ bốn tấm. Chưa xác nhận sườn xung hay biên độ này xuất hiện trên khóa thực.

- Đọc 20.813 điểm LTspice trong file 03 của commit `2ac185e`. Nhánh nối thẳng ở 50 nH cho 0,642 V và nhánh 33 Ω, 4,7 nF ở 5 nH cho 0,263 V. Mô phỏng lại trong ngspice lần lượt cho 0,631 V và 0,263 V. Giảm bước tối đa 0,5 xuống 0,25 ns trong bài chính thay đổi đỉnh tối đa 1,35 mV trên 20 cấu hình.
- Bài có source thả nổi đặt D2 = 0 V, khởi tạo source ở 0 V rồi để hở qua 1 GΩ. Ở 34,2 V / 100 ns, R8 cho 0,910 V, nối thẳng không tụ 0,031 V, 10 Ω và 1 nF cho 0,147 V. Việc đổi cả D2 và ràng buộc source cho thấy kết quả nhạy với cách mắc. Trong bài source cố định, thay Roff bằng 1 Ω của model gốc làm đỉnh 10 Ω và 1 nF giảm từ 0,443 xuống 0,193 V. Hai giá trị Roff đều là giả định mô hình.
- Chưa mô phỏng cả ma trận, sườn xuống, sai lệch linh kiện, tải mới hay cảm kháng không đối xứng. Các ca 85 °C chỉ thay nhiệt độ mô hình. Chưa chứng minh được biên an toàn trong hộp.

**Đóng khóa.** [20 lượt thử](turn-on.csv) dùng nguồn 25,65 V qua 4,75 Ω như bài 04, VOM có Roff = 1 Ω, LED từ nguồn áp lý tưởng 5 V qua 270 Ω, bỏ qua sụt áp DMN. Dòng LED mô phỏng 13,18 mA. Điện áp 5 V là mốc so sánh RDS(on) theo ST. Với 10 Ω và 1 nF, dòng đạt 4,86 A sau 1,12 ms. Tích phân điện áp hai đầu cặp nhân dòng tải từ đầu lệnh đến mốc 5 V tăng từ 12,82 lên 14,17 mJ so với R8. Đây là năng lượng của cặp trong cửa sổ đó, gồm cả tổn hao dẫn. Cần kiểm SOA từng con theo dạng sóng. [Vishay](https://www.vishay.com/docs/83469/vom1271.pdf#page=2) nêu dòng ngắn mạch tối thiểu 6 µA và điển hình 15 µA tại IF = 10 mA. Chưa dùng thời gian trên làm thời gian chờ firmware.

Bài 04 gốc đặt một tụ chung trước hai Rg 100 Ω. Đọc tại đầu ra VOM so với source của file LTspice, mốc 5 V là 4,33 và 5,91 ms cho 1 pF và 4,7 nF. Chạy lại với 3,2 V, 180 Ω và cùng vị trí tụ, đo tại gate được 4,38 và 5,97 ms. Bảng chính dùng hai tụ riêng sau Rg.

## Xác minh trên một kênh trước khi đổi BOM

1. Dùng cùng cặp MOSFET, dây, tải giới hạn dòng và điều kiện nhiệt để so 100 Ω bỏ trống tụ, 10 Ω với 1 nF và cấu hình nối thẳng. Ghi dòng LED thực. Kiểm cả hai chiều dòng.
2. Dùng đầu dò vi sai phù hợp đo VGS tại từng chân so với source chung, VDS từng con và dòng qua khóa. Giữ source thả nổi. Ghi khi khóa bên cạnh chuyển trạng thái, lúc bật, tắt, reset và mất nguồn. Đo cả khi nóng.
3. So đỉnh, thời gian dao động, dòng mở ngoài ý muốn, thời gian ngắt, nhiệt và SOA. Thử thêm 2,2 nF nếu cần. Chỉ chốt linh kiện và khoảng chờ firmware sau khi có số đo với tải thật theo [P1-D](../../../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

## Tái lập

Chạy ở thư mục gốc bằng Python của KiCad 10 trên Windows. Cần có commit `2ac185e` trong Git. [Script mô phỏng](compare.py) đọc model và raw bằng `git show`, chuyển nguồn POLY sang biểu thức tương đương và quy đổi chuỗi 13 diode cho ngspice. [Script hình học](layout.py) đọc trực tiếp PCB. Hai script ghi lại ba CSV trong thư mục này.

```powershell
& 'D:/Programs/KiCad/10.0/bin/python.exe' -B docs/pcb/r8/gate/layout.py
& 'D:/Programs/KiCad/10.0/bin/python.exe' -B docs/pcb/r8/gate/compare.py
```
