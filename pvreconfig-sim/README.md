# pvreconfig-sim — mô phỏng dàn PV 3 × 3 và 4 × 4 chuyển cấu hình

**Báo cáo cuối kỳ, 20/12/2026.** Xem [bảng kết quả và tệp nguồn](HANDOFF.md) hoặc [hướng dẫn tái lập](GUIDE.md). Dàn TEKI 6 V 3 × 3 là đối chứng. PA1 dùng tấm 9 V giả định, PA2 dùng TEKI 6 V 4 × 4.

Trong MATLAB, chuyển đến thư mục này rồi chạy `setup_path()`. Khi chưa có các tệp SLX, dùng `sl_build_model()` để dựng chúng. Dùng `sl_report_pa1()` và `sl_report_comparison()` cho các kết quả bổ sung của chương 4. `run_all` dành cho các bài thử cũ và có thể ghi đè dữ liệu theo nhãn.

Cần: MATLAB + Simulink + Simscape + Simscape Electrical. Tùy chọn: Parallel Computing Toolbox (`parsim`), Stateflow. Danh sách đầy đủ và cách kiểm tra: [`docs/info/guides/cai-dat-matlab.md`](../docs/info/guides/cai-dat-matlab.md). Đặc tả thông số và số liệu tham chiếu: [`docs/info/guides/simulink-handoff-pv3x3.md`](../docs/info/guides/simulink-handoff-pv3x3.md).

> **Cập nhật 14/12/2026 (chưa chạy lại `run_all`, các bảng số bên dưới vẫn là bản cũ theo nhãn):**
> - **Bộ số tấm mặc định là số đo** tấm 1 lượt 09/12 (Voc 8,1 V, Isc 2,05 A, Vmp 5,2 V, Imp 1,45 A ở 54 °C). Bộ nhãn cũ: `pv_module_params([], 'nhan')`. Mô hình 4 số này đúng khi tấm nắng đủ; **tấm bị che thì yếu quá mức** (Rsh khớp ra khoảng 10 Ω, số đo che 10/12 cho thấy tấm không rò) cho tới khi có số đo nắng yếu, xem [`docs/progress/undone/03`](../docs/progress/undone/03-xac-nhan-thong-so.md).
> - Diode bypass: STPS10L60D (mô hình mũ khớp đường VF max 25 °C), chọn độc lập với bộ số tấm qua `ds.bypass`; diode cũ (Schottky điển hình, mọi kết quả trước 14/12) là `'cu'`, các script tái lập số cũ (`test_stress_4x4`, `stress_inputs_4x4`, `run_sensitivity`, `run_voc_meas`) ghim `'cu'`. Tên file kết quả và cache mới có hậu tố `p.tag` (`_do`, `_nhan`), bộ cũ không hậu tố. Khóa ngang đóng 20 mΩ trong Simulink (kiểm với tham chiếu thì 0,1 mΩ). Chỉ tiêu tính thêm P tại 12,5 / 13 / 13,7 / 14,3 V (`cfg.Vbat_range`).
> - **Simulink có model 4 × 4** (`pv4x4`, `pv4x4_tr`): 9 khóa S11..S33, mã 9 bit như PCB, nhiệt độ riêng từng tấm. `sl_check_grid(4)` khớp mô hình tham chiếu. Demo: mục [Demo](#demo-4--4-khoảng-1-phút).
> - Dọn thư mục: hàm dùng chung chuyển vào `common/`, `setup_path` thêm cả `grid/`, đệm Simulink (`.slxc`, `slprj/`) ghi vào `models/cache`.
> - **Chạy lại `run_all` sẽ ghi đè các file kết quả theo nhãn** (`arr_summary*.csv`, `switch_stress*.csv`, `des_*`, `arr05_*`, `sensitivity_voc.csv`...) bằng số tính với bộ số đo; chỉ `run_exhaustive_4x4` và cache mức 2 có hậu tố `p.tag`. Bản theo nhãn đã sao lưu ở `D:\Documents\261\backup_sim\truoc_simulink4x4_20261214`. Muốn chạy cận nhãn với cùng diode mới: `pv_module_params([], 'nhan')`.

> **Trạng thái (30/10/2026):** `matlab -batch "run_all"` chạy đủ trên MATLAB R2026b (khoảng 12 phút); mọi CSV trùng lần chạy 13/10.
> - Mức 1 tĩnh, ứng suất công tắc, DES tĩnh: kiểm chứng bằng mô hình tham chiếu, số liệu ở `results/`.
> - Simulink PV-01..04: **ĐẠT** (Pmax lệch 0,00 %, bypass −0,552 V).
> - Simulink mức 1 (16 trạng thái × 9 ca): **ĐẠT**, lệch Pmax/Pbat ≤ 0,04 %. Ứng suất công tắc: 2,51 A / 7,58 V, khớp tham chiếu.
> - Simulink mức 3 (quá độ): đã chạy, xem `transient_simulink.csv`, `fig/`.
> - Simulink DES: 9/10 cấu hình đạt; `mot-tam` chia hàng 4-4-1 lệch Pbat 1,5 % (79,15 so với 80,36 W). **Nguyên nhân:** model DES có điện trở công tắc đóng 1 mΩ (`cfg.R_closed`), mô hình tham chiếu coi công tắc lý tưởng. Ở 13 V tấm sáng nằm sát Voc nên vài mV sụt áp đổi dòng nhiều; tính lại tham chiếu với 1 mΩ ra 79,19 W (hang-1 chia theo hàng: 63,33 W, trùng Simulink). Không phải lỗi model.
> - **Nhiệt độ tấm (30/10/2026):** thêm kịch bản ngoài trời `pv_thermal('noct')`, kết quả có hậu tố `_noct`. Kết luận ở 13 V đổi khi tấm nóng; xem mục [Nhiệt độ tấm và Voc](#nhiệt-độ-tấm-và-voc-30102026).
> - Mức 2 (30/10/2026, V_pin = 13 V): 4 công tắc chỉ hơn SP cố định ≤ 1 % khi bóng di chuyển; DES +6–10 %. Chi tiết: [`docs/progress/undone/02`](../docs/progress/undone/02-chay-muc-2-day-du.md), `results/arr05_summary.csv`.
> - Sửa cho R2026b: Solar Cell dùng mô hình 8 tham số (mô hình 5 tham số bỏ qua Rp); Diode chuyển sang biến thể `physical`; ô popup dạng enum chuỗi (`sl_set`); Simscape log bật sau khi có block (`sl_simlog_on`); điện áp Solar Cell lấy từ p.v − n.v (`sl_log_v`); tắt `parsim` mặc định (`cfg.parallel`).

## Demo 4 × 4 (khoảng 1 phút)

```matlab
setup_path();
sl_demo_4x4('cheo')                                   % ca che chéo, tấm nóng (NOCT)
sl_demo_4x4('goc-2x2', struct('transient', true))     % thêm quá độ TCT -> mã chọn lúc 10 ms
sl_demo_4x4(G, struct('open', true))                  % G là ma trận 4x4 W/m²; mở pv4x4.slx với cấu hình chọn
```

Bước 1 duyệt đủ 512 mã bằng mô hình tham chiếu (khoảng 15–30 s), chọn mã cho P lớn nhất ở 13 V. Bước 2 chạy Simulink `pv4x4` cho TCT và mã chọn (khoảng 10 s), vẽ bản đồ bóng, khóa đóng và đường P–V với dải áp pin 12,5–14,3 V. Không ghi gì vào `results/`. Tên ca có sẵn: `pv_grid_cases(4, 4)`. Bản quét đủ 65 506 kiểu che sau khi lọc × 512 mã (`grid/run_exhaustive_4x4_full`, khoảng 51 giờ cho hai chế độ nhiệt) là số thống kê, đưa kết quả có sẵn rồi chạy lại vài kiểu che bằng demo để đối chiếu.

## Các mức mô phỏng

**PCB 4 × 4 (13/12/2026)** — Từ thư mục này chạy `setup_path(); test_stress_4x4(); run_stress_4x4();` trong MATLAB (`setup_path` đã thêm `grid/`). Xem [phạm vi và kết quả](../docs/pcb/4x4-stress.md), [ứng suất từng khóa](results/stress_4x4.csv) và [gain theo điện trở cặp MOSFET](results/gain_4x4_ron.csv). Lệnh `run_stress` trong bảng dưới dành cho 3 × 3.

Để kiểm tra [các ca thử với CSD18533KCS và STPS10L60D](../docs/pcb/4x4-ca-thu.md), chạy `setup_path(); run_candidate_4x4(); test_candidate_4x4();`. Kết quả gồm [áp trước và dòng sau khi đóng một khóa](results/candidate_4x4_switch.csv), [dòng diode](results/candidate_4x4_diode.csv) và [gain so với TCT](results/candidate_4x4_gain.csv).

[Lượt nhiệt](results/candidate_4x4_heat.csv) lưu tổng tổn hao diode, khóa và R005 theo cùng mã, cùng ca ở các cực trị. Truyền thư mục có sẵn cho `run_candidate_4x4(outdir)` để xuất riêng. `test_candidate_4x4()` đọc `results/`. Chạy `test_window_4x4()` để thử [tích phân công suất](grid/pv_window_4x4.m) với tín hiệu giả lập. Xem [phép đo PWM và kết quả Phase 1](../docs/pcb/4x4-phan-tich-phase-1.md#đo-công-suất-dưới-pwm).

| Mức | Câu hỏi trả lời | Lệnh | Kết quả |
|---|---|---|---|
| **1. Tĩnh** | Mỗi dạng che bóng: trạng thái 4 công tắc nào cho công suất lớn nhất, hơn SP bao nhiêu (Pmax và P tại 13 V) | `run_reference` (tham chiếu), `sl_run_compare` (Simulink) | `arr_summary.csv`, `arr_summary_simulink.csv` |
| **1b. Ứng suất công tắc** | Dòng lớn nhất qua công tắc đóng, điện áp lớn nhất trên công tắc mở → chọn MOSFET | `run_stress`, `sl_run_compare` | `switch_stress.csv`, `switch_stress_simulink.csv` |
| **2. Thuật toán theo thời gian** | Bóng di chuyển: thuật toán quét/leo đồi thu được bao nhiêu điện năng so với cận trên (oracle), mất bao nhiêu do quét; ảnh hưởng của bộ sạc PWM / MPPT / P&O | `run_arr05` | `arr05_summary.csv`, `arr05_traces.mat` |
| **3. Quá độ đóng/cắt** | Xung dòng khi đổi cấu hình, đóng cùng lúc hay lần lượt, ảnh hưởng điện dung tấm | `sl_transient_tests` (chỉ Simulink) | `transient_simulink.csv`, `fig/transient_*.png` |
| **4. DES** | Đổi nhóm từng tấm giữa 3 hàng TCT (Ref 3): tăng thêm bao nhiêu so với 4 công tắc; chọn theo EI có tốt không | `run_des`, `run_arr05` (phần DES), `sl_des_check` | `des_summary.csv`, `des_check_simulink.csv` |

Mức 1, 1b, 2, 4 chạy ở 2 kịch bản nhiệt (`pv_thermal`): 25 °C (file như trên) và ngoài trời NOCT (cùng tên, thêm hậu tố `_noct`, vd `arr_summary_noct.csv`). Độ nhạy theo Voc tấm: `run_sensitivity` → `sensitivity_voc.csv`.

Chưa làm (cần thông tin chưa có): mạch kích cổng MOSFET và đặc tính chuyển mạch thật (chưa chọn linh kiện), mô hình đóng cắt bên trong ST-S1230 (đã biết là PWM, chưa có thông số), điện trở công tắc trong mô hình DES tham chiếu, firmware ESP32.

## Kết quả đã có (mô hình tham chiếu, thông số tấm giả thiết, 25 °C)

**Mức 1 — Pmax (W):**

| Ca | SP | TCT | BL | Tốt nhất | so với SP | P@13V SP | P@13V TCT |
|---|---|---|---|---|---|---|---|
| deu | 135,00 | 135,00 | 135,00 | 135,00 (mọi trạng thái) | 0 % | 104,71 | 104,71 |
| mot-tam | 103,84 | 111,09 | 107,94 | 111,09 (TCT) | +7,0 % | 91,06 | 82,22 |
| hai-tam | 88,64 | 105,48 | 104,27 | 105,48 (1011) | +19,0 % | 77,41 | 80,40 |
| hang-1 | 85,87 | 85,87 | 85,87 | 85,87 | 0 % | 63,76 | 63,76 |
| cot-1 | 100,98 | 100,98 | 100,98 | 100,98 | 0 % | 79,69 | 79,69 |
| cheo | 85,87 | 100,98 | 100,98 | 100,98 (BL) | +17,6 % | 63,76 | 79,69 |
| goc-2x2 | 70,53 | 72,19 | 72,02 | 72,19 (0011) | +2,4 % | 55,23 | 55,47 |
| bong-dai | 81,78 | 81,78 | 81,78 | 81,78 | 0 % | 65,40 | 65,40 |
| ngau-nhien | 56,33 | 78,72 | 62,27 | 78,72 (TCT) | +39,8 % | 42,95 | 61,21 |

**Mức 1b — ứng suất công tắc nối chéo:** quét 16 trạng thái × 26 ca (9 ca trên + 17 ca cực đoan có tấm tối hẳn), toàn dải 0..V_oc.
- Dòng lớn nhất qua công tắc đóng: **3,55 A** (S2, S3).
- Điện áp lớn nhất trên công tắc mở: **7,77 V**.
- Tại 13 V: 3,31 A / 7,76 V.

Từ đó, MOSFET cho mỗi nửa công tắc cần V_DS ≥ 20 V (dư cho V_oc lúc lạnh) và chịu dòng liên tục ≥ 5 A.

**Mức 4 — DES (W):**

| Ca | Chỉ tiêu | 4 công tắc tốt nhất | DES, mỗi hàng 3 tấm | DES, cho hàng không đều | Chọn theo EI (3025 cách) | Tham lam |
|---|---|---|---|---|---|---|
| hang-1 | Pmax | 85,87 | 100,99 | 100,99 | 100,99 | 100,99 |
| goc-2x2 | Pmax | 72,19 | 75,63 | **89,78** | 89,78 | 75,63 |
| ngau-nhien | Pmax | 78,72 | 82,88 | 82,88 | 82,88 | 82,88 |
| mot-tam | Pmax | 111,09 | 111,10 | 113,83 | 111,10 | 111,10 |
| mot-tam | P@13V | **91,06** (SP) | 82,23 | 82,23 | 82,23 | 82,23 |

- DES giúp được cả ca che nguyên hàng, là ca mà 4 công tắc nối chéo bó tay.
- Cho phép các hàng có số tấm khác nhau thì ca `goc-2x2` hơn 4 công tắc 24 % (89,78 so với 72,19 W).
- Nhưng DES thuộc họ TCT nên tại 13 V (bộ sạc PWM) có ca vẫn thua SP.
- Chọn theo EI không phải lúc nào cũng trùng với cấu hình cho công suất lớn nhất.

Bảng đầy đủ: `results/des_summary.csv`.

## Nhiệt độ tấm và Voc (30/10/2026)

Các bảng trên ở 25 °C. Ngoài trời, `pv_thermal('noct')` cho nhiệt độ từng tấm T = 30 °C + G/800 × (45 − 20): tấm nắng 61 °C, tấm bị che 39 °C. Voc giảm khoảng 0,34 %/°C (7,20 V ở 25 °C, 6,30 V ở 61 °C), dòng gần như không đổi.

**P@13V khi tấm nóng (W), `arr_summary_noct.csv`, `des_summary_noct.csv`:**

| Ca | SP | TCT | BL | HC | DES 3-3-3 | DES tự do |
|---|---|---|---|---|---|---|
| deu | 105,12 | 105,12 | 105,12 | 105,12 | 105,12 | 105,12 |
| mot-tam | 80,74 | **82,53** | 81,74 | 81,74 | 82,53 | 82,53 |
| hai-tam | 56,35 | **81,22** | 80,77 | 56,85 | 81,21 | 81,21 |
| hang-1 | 31,97 | 31,97 | 31,97 | 31,97 | **79,98** | 79,98 |
| cot-1 | 79,98 | 79,98 | 79,98 | 79,98 | 79,98 | 79,98 |
| cheo | 31,97 | **79,98** | 79,98 | 31,97 | 79,98 | 79,98 |
| goc-2x2 | 55,33 | 55,89 | 55,86 | 55,35 | 57,09 | **70,77** |
| bong-dai | 65,62 | 65,62 | 65,62 | 65,62 | 65,62 | 65,62 |
| ngau-nhien | 38,72 | 61,17 | 47,27 | 58,51 | **66,43** | 66,43 |

- Ở 13 V, cột SP có 1 tấm che chỉ chạy được dòng đầy khi 2 tấm sáng gánh đủ 13 V + 0,52 V sụt trên diode bypass (6,76 V mỗi tấm). Ở 25 °C, Voc 7,2 V còn dư; khi tấm nóng thì hết dư. Tấm che buộc phải góp áp, nên cả cột chỉ chạy bằng dòng tấm che (ca che cả hàng và ca chéo: SP 63,8 → 32,0 W).
- Ca 1 tấm: SP thắng TCT ở 13 V chỉ khi tấm ≤ khoảng 35 °C (cả dàn cùng nhiệt độ). Khi tấm nóng, SP không thắng ca nào. So với SP, trung bình 9 ca: cấu hình 4 công tắc tốt nhất +28 % (25 °C: +8 %), DES tự do +50 % (25 °C: +14 %).
- Pmax giảm theo nhiệt độ (nắng đều 135 → 114,7 W); P@13V gần như không đổi (104,7 → 105,1 W), nên PWM đạt 92 % Pmax thay vì 78 %.
- Ứng suất công tắc khi nóng nhỏ hơn 25 °C (3,05 A, 6,88 V). Áp lớn nhất xảy ra khi tấm lạnh, nên chọn V_DS theo 25 °C và có dư là đủ.
- **Độ nhạy theo Voc** (`run_sensitivity`, Voc 7,2–8,1 V, giữ Vmp, Imp, Isc): ở 25 °C, Voc càng cao thì SP càng mạnh (Voc ≥ 7,5 V: SP thắng cả ca 2 tấm). Ở nhiệt độ ngoài trời, SP không thắng ca nào trong cả dải. Voc thật của tấm vì vậy là thông số cần đo trước nhất.
- Mức 2 dùng một nhiệt độ cho cả dàn (`th.Tmove` = 61 °C): bóng qua trong vài chục giây, ngắn hơn hằng số thời gian nhiệt của tấm (vài phút), nên không đổi nhiệt độ theo bóng. Kết quả (`arr05_summary_noct.csv`, PWM): 4 công tắc tốt nhất +1,1 % (mép chéo) và +0,9 % (đám mây) so với SP cố định; DES EI +17,6 % và +7,7 % (25 °C: +9,8 % và +6,0 %); quét 16 trạng thái mỗi 10 s không còn thua SP (+1,1 %, 25 °C: −2,3 %).
- Sửa 30/10/2026: khoá bộ đệm `results/cache/` của `arr05_table` trước đây không có nhiệt độ và áp pin, nên đổi `o.T` vẫn dùng bảng cũ. Nay khoá gồm cả `T` và `Vbat`.

## Cấu trúc

| Thư mục / file | Nội dung |
|---|---|
| `run_all.m`, `setup_path.m` | Chạy tất cả; thêm path (mọi thư mục dưới đây) |
| `common/pv_module_params.m` | Tham số tấm: bộ `'do'` (số đo, mặc định) hoặc `'nhan'`. **Sửa thông số ở `default_datasheet()`** rồi chạy lại. Cũng chứa tham số diode bypass |
| `common/pv_thermal.m` | Kịch bản nhiệt độ tấm: `'stc'` (25 °C) hoặc `'noct'` (ngoài trời 30 °C, NOCT 45 °C) |
| `common/pv_shading_cases.m`, `pv_states.m`, `pv_metrics.m` | 9 ca che 3 × 3, 16 trạng thái 4 công tắc, chỉ tiêu (Pmax, P tại một hay nhiều áp pin) |
| `grid/` | Dàn N × N tổng quát (`pv_grid_iv`, `pv_grid_cases`, `pv_grid_states` duyệt mọi mã, `pv_grid_code2sm` mã → khóa), quét 4 × 4 (`run_exhaustive_4x4*`), ứng suất và ca thử 4 × 4, kiểm thử `test_*_4x4` |
| `reference/` | Mô hình vật lý tham chiếu (MATLAB thuần): `pv_module_current`, `pv_array_iv` (4 công tắc, giải KCL), `pv_des_*` (DES), `pv_switch_stress`; `run_reference`, `run_compare`, `verify_sp`, `verify_des`, `run_stress`, `run_sensitivity`, `plot_cases` |
| `algo/` | Mức 2 và DES: `shadow_profiles` (4 kịch bản bóng), `arr05_table`, `simulate_algo` (bộ mô phỏng thời gian), `run_arr05`, `des_partitions`, `des_assign`, `run_des`, `plot_arr05` |
| `simulink/` | Dựng model bằng code + chạy: `sl_build_model` (dựng `pv1`, `pv3x3`, `pv4x4`, `pv3x3_tr`, `pv4x4_tr`, `pv3x3_des`; dàn N × N qua `sl_build_grid`, tên khóa `sl_grid_names`), `sl_calibrate_ports`, `sl_module_tests`, `sl_run_compare`, `sl_compare`, `sl_transient_tests`, `sl_des_check`, `sl_check_grid` (3 × 3, 4 × 4 so với tham chiếu), `sl_demo_4x4`, `sl_run_4x4_do` (9 ca 4 × 4 với bộ số đo ở ba mức che, ghi `results/sl_gain_4x4_do*.csv`), `sl_hinh_bao_cao` (xuất hình Simulink cho báo cáo cuối kỳ vào `report/final/graphics/`, không ghi `results/`), `sl_sweep_batch`, `sl_run_all` |
| `uoc-nhanh/` | Ước nhanh bằng Python theo đường I–V đo của tấm thật (09/12/2026): khớp thử 1 diode, lợi đổi cấu hình 3x3 và 4x4. Không phải sim chính thức, xem README trong thư mục |
| `models/` | Các `.slx` được tạo ra (+ `portmap.mat`), đệm Simulink ở `models/cache/`; không đưa lên git, `sl_build_model` dựng lại |
| `results/` | CSV, MAT, `fig/` |

## Mức 2 — giả thiết của bộ mô phỏng thời gian

- **Kịch bản bóng (60 s):**
  - `canh-ngang`: mép bóng thẳng đứng đi ngang.
  - `canh-cheo`: mép bóng chéo.
  - `cot-dien`: dải bóng hẹp quét qua.
  - `dam-may`: đám mây tròn.

  Bức xạ tấm tính theo tỉ lệ diện tích bị bóng. Giả thiết này lạc quan: tấm bị phủ một phần thực tế còn giảm công suất mạnh hơn.
- **Thuật toán 4 công tắc:**
  - Cố định SP hoặc TCT.
  - Oracle: cận trên, không tốn thời gian quét.
  - Quét đủ 16 trạng thái mỗi 2/5/10/30 s.
  - Quét khi công suất đổi quá 5 %.
  - Leo đồi: mỗi lần chỉ thử đảo 1 công tắc.
- **Thời gian:** MOSFET chuyển 5 ms và đo 20 ms mỗi trạng thái; relay 20 ms và 100 ms. Trong lúc chuyển, công suất lấy bằng giá trị nhỏ hơn của cấu hình cũ và mới.
- **Bộ sạc:**
  - `pwm`: dàn bị kẹp ở 13 V.
  - `mppt`: MPPT lý tưởng, luôn ở điểm công suất cực đại toàn cục.
  - `po`: MPPT kiểu P&O, mỗi 0,1 s nhích 0,2 V, có thể kẹt ở đỉnh cục bộ.
- **DES:** mỗi 2 s ước lượng bức xạ từng tấm (có thể thêm sai số 5 %), rồi chia hàng theo một trong các cách: EI nhỏ nhất trong 3025 cách, EI nhỏ nhất trong 280 cách, tham lam, hoặc dùng mô hình để chọn.

## Mức 3 — giả thiết model quá độ (`sl_config.m`, mục `cfg.tr`)

| Thông số | Giá trị |
|---|---|
| Điện trở mỗi công tắc khi đóng (Rsw) | 20 mΩ (= 2 × R_DS(on) 10 mΩ) |
| Điện dung tương đương mỗi tấm (Cpv) | 5 µF (chưa đo, quét 1–10 µF) |
| Dây ra bộ sạc | 50 mΩ, 1 µH |
| Phía bộ sạc | Pin 13 V (bộ sạc PWM đang đóng) |

Công tắc đổi trạng thái tức thời, nên xung dòng tính được là trường hợp xấu nhất.

## Model Simulink được dựng thế nào

- Mỗi tấm `PVrc` là một subsystem gồm Solar Cell (tham số mạch tương đương, khớp mô hình tham chiếu) và Diode mũ mắc ngược song song.
- Công tắc dùng block Switch (Foundation).
- Nguồn quét là Ramp đưa vào Controlled Voltage Source. V và I đọc từ Simscape log, không dùng sensor.
- Biến điều khiển nằm trong model workspace (`G`, `S`/`R`, `T`, `Vmin`, `Vmax`…). Script đặt lại biến bằng `SimulationInput.setVariable(..., 'Workspace', mdl)`.
- Lần chạy đầu, `sl_calibrate_ports` dựng vài mạch thử nhỏ để biết cổng nào của block là +, −, hay cổng tín hiệu, rồi lưu vào `models/portmap.mat`. Đổi phiên bản MATLAB thì chạy `sl_build_model(true)`.
