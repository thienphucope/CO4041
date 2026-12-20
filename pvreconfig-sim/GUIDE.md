# Hướng dẫn chạy mô phỏng dàn 3 × 3 và 4 × 4

Tài liệu này gom các lệnh cho những kịch bản đã dựng sẵn. Mọi lệnh gõ trong Command Window của MATLAB R2026b, cần Simulink, Simscape và Simscape Electrical.

## 1. Chuẩn bị

```matlab
cd D:\Documents\261\4041\pvreconfig-sim
setup_path();
```

- Luôn chạy `setup_path()` trước. Lệnh này thêm `common/`, `grid/`, `simulink/`, `models/`… vào path và cho cache Simulink ghi vào `models/cache`, không sinh rác ở thư mục gốc.
- MATLAB desktop cần khoảng 2–3 GB RAM. Nếu đang có lượt quét dài chạy nền, đóng bớt Chrome trước khi mở.
- Khi đóng model mà MATLAB hỏi lưu, chọn **No**. Model được dựng bằng script, không sửa tay.

### Tái lập kết quả báo cáo

Đọc [bảng dữ liệu đã lưu](HANDOFF.md) trước khi chạy. Các lệnh tạo kết quả ghi lại CSV tương ứng. Nếu mới tải kho mã và chưa có các tệp SLX trong `models/`, chạy `sl_build_model()` sau `setup_path()`. Đóng các mô hình trước khi chạy bộ PA1 để thông số 9 V chỉ được áp dụng trong bộ nhớ.

| Nội dung | Lệnh MATLAB | Kết quả trong `results/` |
|---|---|---|
| PA1, kiểm tra mô hình và chín kịch bản | `sl_report_pa1()` | `sl_pa1_9v.csv`, `sl_pa1_diagonal.csv`, `sl_diagonal_3x3_tr.csv` và `sl_diagonal_4x4_tr.csv` |
| PA1, phân phối mức tăng | `pa1_gain_distribution()` | `pa1_gain_distribution.csv`. Dùng `screen_3x3_9v.csv` có sẵn để đối chiếu |
| PA1, cực trị dòng, áp và tổn hao | `stress_3x3_9v()` | `stress_3x3_9v.csv` |
| PA2, các mã chuẩn và đường P–V | `sl_report_comparison()` | `sl_pa2_standard.csv` và `sl_pa2_diagonal.csv` |

Các ca kiểm tra dùng khóa 0,1 mΩ. Khi tính mức tăng của chín kịch bản, dùng khóa 20 mΩ và TCT của chính dàn đang xét. Các lệnh còn lại của PA2 ở mục 4.

## 2. Xem model Simulink

| Model | Nội dung | Lệnh |
|---|---|---|
| `pv4x4` | 16 tấm, mỗi tấm gồm Solar Cell và diode bypass STPS10L60D; 9 khóa S11…S33 giữa các cột như PCB; nguồn áp thay cho ắc quy và bộ sạc PWM | `open_system('pv4x4')` |
| `pv4x4_tr` | Như trên, thêm tụ tương đương mỗi tấm, điện trở và cuộn cảm dây ra ắc quy, khóa đổi trạng thái tại thời điểm định trước | `open_system('pv4x4_tr')` |

Model chỉ là mức công suất: khóa là công tắc có điện trở đóng 20 mΩ, không có MOSFET, bộ kích VOM1271T, ESP32 hay INA228.

## 3. Chín kịch bản che bóng có sẵn

Mỗi lệnh mất khoảng 1 phút: duyệt đủ 512 mã bằng mô hình tham chiếu, chọn mã cho công suất lớn nhất ở 13 V, rồi chạy Simulink cho TCT và mã đã chọn. Kết quả là hình bản đồ bóng với các khóa đóng và đường P–V có dải áp ắc quy 12,5–14,3 V. **Không ghi gì vào `results/`.**

Tấm sáng 1000 W/m², tấm che 300 W/m², nhiệt độ theo NOCT: tấm sáng khoảng 61 °C, tấm che khoảng 39 °C.

| Tên trong báo cáo | Tên lệnh | Tấm bị che | Lệnh |
|---|---|---|---|
| Sáng đều | `deu` | không có | `sl_demo_4x4('deu')` |
| Một tấm | `mot-tam` | tấm hàng 2, cột 2 | `sl_demo_4x4('mot-tam')` |
| Hai tấm | `hai-tam` | hàng 1 cột 1 và hàng 2 cột 2 | `sl_demo_4x4('hai-tam')` |
| Hàng trên | `hang-1` | cả hàng 1, sát cực dương | `sl_demo_4x4('hang-1')` |
| Cột trái | `cot-1` | cả cột 1 | `sl_demo_4x4('cot-1')` |
| Chéo | `cheo` | đường chéo chính | `sl_demo_4x4('cheo')` |
| Góc 2 × 2 | `goc-2x2` | khối 2 × 2 góc trên trái | `sl_demo_4x4('goc-2x2')` |
| Bóng dài | `bong-dai` | cột 1 ở 300 W/m², cột 2 ở 600 W/m² | `sl_demo_4x4('bong-dai')` |
| Ngẫu nhiên | `ngau-nhien` | mỗi tấm 300–1000 W/m², phân bố cố định | `sl_demo_4x4('ngau-nhien')` |

Xem danh sách và ma trận bức xạ: `c = pv_grid_cases(4, 4); {c.name}` và `c(6).G`.

### Tùy chọn thêm

```matlab
sl_demo_4x4('cheo', struct('transient', true))   % thêm dòng quá độ khi đổi TCT -> mã chọn lúc 10 ms
sl_demo_4x4('cheo', struct('open', true))        % mở pv4x4 với đúng G, T và mã đã chọn để bấm xem từng khối
sl_demo_4x4('cheo', struct('thermal', 'stc'))    % mọi tấm 25 °C thay vì NOCT
sl_demo_4x4('cheo', struct('Rsw', 0.04))         % khóa đóng 40 mΩ, ước cho cặp STP55NF06L
```

Các tùy chọn ghép chung được, ví dụ `struct('transient', true, 'thermal', 'stc')`.

### Tự đặt kịch bản

```matlab
G = 1000 * ones(4);          % hàng 1 = trên cùng, nối cực dương
G(2, 3) = 300;               % che tấm hàng 2, cột 3
G(4, :) = 500;               % hàng dưới cùng nắng yếu
sl_demo_4x4(G)

c = pv_grid_cases(4, 4);     % lấy ca có sẵn rồi đổi mức che
G = c(strcmp({c.name}, 'goc-2x2')).G;
G(G < 1000) = 50;            % bóng đặc 50 W/m²
sl_demo_4x4(G)
```

Hàm trả về struct gồm mã chọn, công suất và đường I–V: `D = sl_demo_4x4('cheo');`.

## 4. Chạy lại số liệu trong báo cáo

Các lệnh dưới đây **ghi đè file trong `results/`**. Sao lưu trước khi chạy, ví dụ trong PowerShell:

```powershell
$d = "D:\Documents\261\backup_sim\truoc_<ten-viec>_$(Get-Date -Format yyyyMMdd)"
Copy-Item D:\Documents\261\4041\pvreconfig-sim\results $d -Recurse
Get-ChildItem $d -Recurse -File | ForEach-Object { $_.IsReadOnly = $true }
```

| Nội dung trong báo cáo | Lệnh | Thời gian | Ghi ra |
|---|---|---|---|
| Lợi của 9 ca che, ba mức che 50 / 300 / 500 W/m², 25 °C và NOCT | `sl_run_4x4_do()` | khoảng 26 phút | `results/sl_gain_4x4_do*.csv`, hình demo ở `results/fig/` |
| Như trên nhưng chỉ vài ca, một mức che | `sl_run_4x4_do(struct('cases', {{'cheo','goc-2x2'}}, 'Gsh', 300, 'demo', false))` | vài phút | như trên |
| Đối chiếu MATLAB và Simulink, lệch dưới 0,5 % | `sl_check_grid(3)`, `sl_check_grid(4)`; chạy nhanh: `sl_check_grid(4, {'deu','cheo'})` | vài phút | `results/sl_check_3x3.csv`, `results/sl_check_4x4.csv` |
| Hình Simulink ở chương mô phỏng | `sl_hinh_bao_cao()` | khoảng 1 phút | `report/final/graphics/` |
| Dòng lớn nhất qua khóa và diode, dùng chọn linh kiện | `run_stress_4x4()`, `run_candidate_4x4()` | vài phút | `results/stress_4x4.csv`, `results/candidate_4x4_*.csv` |
| Ví dụ tính công suất dưới PWM: 52 / 94,4 / 60,48 W | `test_window_4x4()` | vài giây | chỉ in ra màn hình |

## 5. Quét toàn bộ kiểu che

Trong 65.536 mẫu, còn 65.506 mẫu sau lọc và 16.558 mẫu đại diện sau khi gộp đối xứng. Lượt chạy NOCT rồi 25 °C mất khoảng 51 giờ. Các tệp tạm đã được dọn sau khi kiểm tra với MAT tổng hợp. Chạy lại sẽ tính từ đầu. Chạy tách session, ưu tiên thấp, từ PowerShell:

```powershell
cd D:\Documents\261\4041\pvreconfig-sim
Start-Process matlab -WindowStyle Hidden -ArgumentList '-batch "cd(''D:/Documents/261/4041/pvreconfig-sim''); parpool(''Threads'', 6); run(''grid/run_exhaustive_4x4_full.m'')" -logfile results/exhaustive_4x4_full_do_log.txt'
Start-Sleep 20; Get-Process MATLAB | ForEach-Object { $_.PriorityClass = 'BelowNormal' }
```

`matlab.exe` chỉ là trình khởi động, nên đặt mức ưu tiên cho tiến trình `MATLAB` sau khi nó lên. Máy 13,7 GB RAM: dùng pool dạng luồng như trên, khoảng 1,6 GB; pool dạng tiến trình thì tối đa 5 worker.

- Tiến độ: xem cuối `results/exhaustive_4x4_full_do_log.txt`.
- Bị ngắt thì chạy lại đúng lệnh; các đợt đã lưu ở `results/cache/` được nạp lại, không tính lại. Đổi tên log cũ trước khi chạy lại.
- Kết quả: `results/exhaustive_4x4_full_noct_do.mat`, `results/exhaustive_4x4_summary_full_noct_do.csv` và bản 25 °C cùng tên không có `_noct`. Chi tiết cách đọc ở `HANDOFF.md`.

## 6. Ước nhanh bằng Python

Trong `uoc-nhanh/`, cần numpy và scipy:

```powershell
cd D:\Documents\261\4041\pvreconfig-sim\uoc-nhanh
py -I uoc_3x3.py     # 3 × 3: đổi cấu hình chỉ lợi khoảng 0,3–0,8 % khi tấm nóng
py -I uoc_4x4.py     # 4 × 4, đủ 2^16 kiểu che
```

## 7. Bộ số tấm

- Mặc định là **số đo tấm thật**, bộ `'do'`. Bộ theo nhãn: `p = pv_module_params([], 'nhan')`.
- Kịch bản nhiệt: `pv_thermal('noct')` cho ngoài trời, `pv_thermal('stc')` cho 25 °C.

## 8. Không nên chạy

- `run_all`: luồng cũ của dàn 3 × 3 bốn công tắc, ghi đè nhiều file kết quả theo nhãn, không tạo số nào của báo cáo cuối kỳ.
- Không dùng Octave.
