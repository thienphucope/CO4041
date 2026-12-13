# Đo tấm PV TEKI 6 V / 15 W

Số đo trên tấm thật, dùng để khớp mô hình tấm trong `pvreconfig-sim/` thay cho thông số nhãn. Việc cần làm được theo dõi ở [`progress/undone/03`](../docs/progress/undone/03-xac-nhan-thong-so.md).

## Tài liệu

| File | Nội dung |
|---|---|
| [`ke-hoach-do.md`](ke-hoach-do.md) | Kế hoạch: đo gì, ở điều kiện nào, bao nhiêu lượt, tiêu chí nhận số, tiến độ |
| [`huong-dan-do.md`](huong-dan-do.md) | Quy trình thao tác: dụng cụ, an toàn, cách nối, thứ tự đo từng mục A–F |
| [`bieu-mau/phieu-tam.md`](bieu-mau/phieu-tam.md) | Phiếu đặc tính một tấm (in mỗi tấm một bản): kiểm tra không cần nắng, 12 khối lượt I–V (mỗi ô điều kiện một khối) và 2 khối dự phòng, mẫu tin nhắn gửi số |
| [`bieu-mau/phieu-chung.md`](bieu-mau/phieu-chung.md) | Phiếu các mục chung C–F (in một bản mỗi buổi) |
| [`bieu-mau/`](bieu-mau/) | File CSV trống: `luot.csv`, `diem.csv`, `sac-pin.csv` |

## Cấu trúc thư mục

```
panel-characteristics/
├── README.md
├── ke-hoach-do.md
├── huong-dan-do.md
├── bieu-mau/
│   ├── phieu-tam.md      phiếu đặc tính một tấm
│   ├── phieu-chung.md    phiếu mục C–F
│   ├── luot.csv          mẫu trống, mỗi cột một lượt
│   ├── diem.csv          mẫu trống, mỗi cột một điểm đo
│   ├── sac-pin.csv       mẫu trống cho mục F
│   └── cong-cu/          script sinh phieu-tam.md và xuất PDF
├── anh/                  ảnh nhãn và mặt trước tấm (chung cho 9 tấm)
├── tam-1/ … tam-9/       số đo riêng của từng tấm (mục A, B)
│   ├── README.md         thông tin tấm, nhật ký đo
│   └── <yyyy-mm-dd>/     luot.csv, diem.csv, tom-tat.md, anh/
├── chung/                số đo nhiều tấm hoặc cả hệ (mục C, D, E, F)
│   └── <yyyy-mm-dd>/
└── chua-ro-tam/          số đo chưa ghi số tấm
    ├── 2026-12-04/       định dạng cũ: so-lieu-tho.csv, tom-tat.md
    └── 2026-12-07/       luot.csv, diem.csv, tom-tat.md
```

Mỗi buổi đo, mỗi tấm có một thư mục `tam-<k>/<yyyy-mm-dd>/`, gồm `luot.csv`, `diem.csv`, `tom-tat.md` và `anh/` (nếu có ảnh). Lượt đo cả 9 tấm (mục C) và các mục D, E, F ghi vào `chung/<yyyy-mm-dd>/`. Lượt chưa rõ số tấm ghi vào `chua-ro-tam/<yyyy-mm-dd>/`; khi biết số tấm thì chuyển sang `tam-<k>/`.

## Quy ước

- **Mã lượt** có dạng `yyyymmdd-n`, ví dụ `20261207-2`; n đếm từ 1 trong ngày, đếm chung cho mọi thư mục (không đếm lại theo từng tấm), để mã lượt không trùng.
- **Số tấm** 1–9 theo băng dính dán ở mặt sau tấm. Chưa rõ thì ghi `?`.
- **Số thô giữ nguyên như lúc đọc.** Điểm sai không xoá: đổi hàng Trạng thái thành `bỏ` và ghi lý do vào hàng Ghi chú. Các giá trị tính ra (P, V/I, I/Isc, FF) chỉ ghi trong `tom-tat.md`.
- **CSV:** UTF-8, dấu phẩy ngăn cột, dấu chấm thập phân, ô trống nghĩa là chưa đo. Trong file `.md` dùng dấu phẩy thập phân.
- **Ảnh:** `<thư mục buổi đo>/anh/<mã lượt>_<stt>.jpg`, ví dụ `20261207-2_03.jpg`.

## Định dạng CSV

File CSV xếp theo hàng: cột đầu ghi tên hàng, mỗi cột sau là một lượt hoặc một điểm đo (mở bằng Excel đọc từ trên xuống). Tên hàng và giá trị chữ viết tiếng Việt có dấu, đơn vị ghi trong ngoặc ở tên hàng. Hàng đầu luôn là Mã lượt.

### `luot.csv`: mỗi cột một lượt

| Hàng | Ý nghĩa, cách ghi |
|---|---|
| Mã lượt | `yyyymmdd-n` |
| Ngày | Ngày đo, `yyyy-mm-dd` |
| Giờ bắt đầu, Giờ kết thúc | `hh:mm` |
| Loại | `B rút gọn`, `B đầy đủ` (đường I–V), `C`, `D`, `E` |
| Tấm | Số tấm `1`–`9`, chưa rõ ghi `?`; mục C ghi `1-9` |
| Người đo | Tên viết tắt |
| Hướng | Hướng tấm: `vuông góc`, `lệch 45°`, `lệch 65°`, `lắp thật` |
| Góc nghiêng (°) | Góc nghiêng so với mặt đất |
| Trời | `quang`, `mây mỏng`, `mây trôi`, `âm u` |
| T không khí (°C) | Nhiệt độ không khí trong bóng râm |
| T mặt sau đầu (°C), T mặt sau cuối (°C) | Nhiệt độ mặt sau tấm đầu và cuối lượt |
| Chỗ kẹp V | Chỗ kẹp đồng hồ V: `cực tấm`, `đầu tải` |
| Dài dây (m) | Chiều dài dây từ cực tấm tới tải, một chiều |
| Số đồng hồ | `1`, `2` |
| Trạng thái | Đánh giá lượt: `đạt`, `một phần`, `bỏ` (xem [kế hoạch](ke-hoach-do.md), mục 8) |
| Ghi chú | |

### `diem.csv`: mỗi cột một điểm đo

| Hàng | Ý nghĩa, cách ghi |
|---|---|
| Mã lượt | |
| STT | Thứ tự điểm trong lượt: 1, 2, … |
| Giờ | Giờ đọc, `hh:mm` |
| Tấm | Số tấm (mục C mỗi cột một tấm) |
| Mã tải | `T1`–`T11` ([thang tải](huong-dan-do.md#b2-thang-tải)); mục D: `nắng`, `che`; mục E: `dây` |
| R (Ω) | R danh định |
| Cách ghép | Cách ghép tải, ví dụ `4.7//6.8`, `15+10` |
| Voc (V) | Voc đo ngay trước điểm |
| Isc (A) | Isc đo ngay trước điểm |
| V (V) | Áp khi có tải, tại chỗ kẹp V; mục E: áp tại cực tấm |
| I (A) | Dòng khi có tải |
| Isc sau (A) | Isc đo lại ngay sau điểm (nếu có) |
| T mặt sau (°C) | Nhiệt độ mặt sau tại điểm (nếu có) |
| V tại tải (V) | Áp tại hai đầu tải (điểm kiểm tra dây); mục E: áp ở đầu xa của dây |
| Trạng thái | `dùng`, `nghi ngờ`, `bỏ` |
| Ghi chú | |

### `sac-pin.csv`: mục F

Hàng: Mã lượt, Giờ, V pin (V), V PV (V), I sạc (A), T mặt sau (°C), Bộ sạc, Trời, Ghi chú. Hàng "Bộ sạc" ghi đèn hoặc màn hình của bộ sạc (sạc mạnh, giữ áp, float…).

## Nhật ký đo

| Ngày | Nội dung | Thư mục | Ghi chú |
|---|---|---|---|
| 04/12/2026 | Voc lúc mát và lúc nóng; đường I–V lượt nóng 12:42 (8 điểm, 15 → 3,2 Ω); Isc trong bóng râm | [`chua-ro-tam/2026-12-04/`](chua-ro-tam/2026-12-04/tom-tat.md) | Định dạng cũ. V kẹp ở đầu tải; Voc, Isc chỉ đo đầu lượt |
| 07/12/2026 | 3 lượt ngắn, 7 điểm 2,78–3,8 Ω, mỗi điểm có Voc, Isc riêng | [`chua-ro-tam/2026-12-07/`](chua-ro-tam/2026-12-07/tom-tat.md) | Thiếu giờ, nhiệt độ, số tấm |
| 13/12/2026 | Quét Voc–Isc theo góc 0°, 45°, 60° (tấm 1), 2 lượt | [`tam-1/2026-12-13/`](tam-1/2026-12-13/tom-tat.md) | Nhập tạm từ tin nhắn; mây nhiều, gió mạnh; thiếu giờ, nhiệt độ tấm; dải nắng hẹp, không dùng khớp n |

## Kết quả đến nay

| Đại lượng | Nhãn (25 °C, 1000 W/m²) | Đo được | Điều kiện đo |
|---|---|---|---|
| Voc | 7,2 V | 8,55 V lúc mát; 7,9–8,2 V lúc nóng | Mặt sau 60 °C (04/12), 50–58 °C (09/12); 07/12 chưa có nhiệt độ |
| Isc | 2,7 A | 1,8–2,2 A; 2,0–2,3 A vuông góc (09/12) | Trưa tháng 12 |
| Vmp | 6 V | 5,0–5,5 V (04/12, 07/12); **khoảng 5,2 V** (09/12, mô hình khớp) | Tấm nóng; 04/12, 07/12 V kẹp ở đầu tải hoặc chưa rõ; 09/12 V ở cực tấm |
| Imp | 2,5 A | **khoảng 1,45 A** (09/12, mô hình khớp, Isc 2,05 A) | Như trên |
| Pmax | 15 W | 7,1–7,7 W; 7,5–7,6 W (09/12) | Như trên |
| FF | 0,77 | 0,43–0,49; khoảng 0,46 (09/12) | Như trên |

So với nhãn: Voc cao hơn khoảng 1 V. Quy nhãn về cùng điều kiện đo 09/12 (55 °C, nắng khoảng 76 %) thì Vmp bằng nhãn (khoảng 5,2 V), còn Imp và Pmax chỉ khoảng 75 % nhãn vì đường cong mềm hơn hẳn. 2 tấm đã đo cho kết quả như nhau. Khớp thử mô hình 1 diode và danh sách đo tiếp: [`docs/progress/undone/03`](../docs/progress/undone/03-xac-nhan-thong-so.md#khớp-thử-mô-hình-1-diode-09122026). Ảnh nhãn: [`anh/pv-nhan.jpg`](anh/pv-nhan.jpg); mặt trước: [`anh/pv-mat-truoc.jpg`](anh/pv-mat-truoc.jpg).
