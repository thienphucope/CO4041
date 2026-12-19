# Bàn giao viết báo cáo cuối kỳ CO4041

## Quy tắc trình bày (nhóm yêu cầu 16–17/12/2026, bắt buộc)

1. **Báo cáo phải standalone.** Phần hiển thị không tham chiếu thư mục, file, script, CSV, task hay commit của repo; nguồn chỉ ghi trong comment `%`. Tên ca che dùng tên tiếng Việt: Sáng đều, Một tấm, Hai tấm, Hàng trên, Cột trái, Chéo, Góc 2×2, Bóng dài, Ngẫu nhiên.
2. **Đề mục kiểu báo cáo thông thường**, không "Bước 1/2/3/4", không rải tiêu đề in đậm đầu đoạn; cần chia nhỏ thì dùng tiểu mục.
3. **Số liệu và danh sách để ở bảng hoặc gạch đầu dòng**; đoạn văn chỉ cho lập luận ngắn.
4. **Hạn chế ngoặc đơn** trong văn xuôi.
5. **Chỉ dùng kết quả cuối cho từng phép so sánh.** Trình bày theo câu hỏi kỹ thuật, bỏ các bảng liệt kê phiên bản PCB, lịch sử chạy mô phỏng và ước tính sơ bộ. Giữ điều kiện đo và giả thiết cần thiết để hiểu kết quả.
6. **Không nhắc lịch đặt làm bo** trong báo cáo; GĐ1 không đo thêm, mô phỏng theo số lý thuyết; ngày truy cập thiếu thì điền ngày viết.

## Cập nhật ngày 19/12/2026

**Đã cập nhật [báo cáo 56 trang](report.pdf#page=27).** Mục 4.6 trên trang 27 trình bày [phân phối mức tăng so với TCT ở 13 V](../../docs/info/ket-qua-mo-phong-4x4.md#phân-phối-mức-tăng-ở-13-v) trên 65 506 kiểu che. Hình 4.5 chia thành năm khoảng. Bảng 4.3 ghi trung vị, trung bình, cực đại và số kiểu vượt 5 %. Mục 7.1 trang 46 đã phân biệt số MATLAB với chín kịch bản Simulink. Giữ nguyên tóm tắt và lựa chọn quét 512 mã. Ước tính điện nuôi và chi phí quét lưu riêng trong docs.

Dựng ba lượt, không thiếu tham chiếu, không trùng nhãn, không có hộp tràn. Các mốc bên dưới ghi lại lịch sử biên tập.

## Bản biên tập ngày 17/12/2026

Trang bìa dùng tên đề tài làm tiêu đề chính, ngay dưới đường kẻ đầu tiên. Mã đề tài nằm dưới tên. Đã bỏ dòng loại báo cáo theo yêu cầu ngày 17/12.

PDF hiện có **45 trang**. Chương 3 đặt hình ở từng mục thiết bị. Phụ lục A giữ 10 điểm đo dùng để xác định đặc tuyến.

- Chương 4, trang 16–19, dùng [kết quả Simulink](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv) với đặc tuyến tấm đo được và diode STPS10L60D. Bảng 4.1 đặt hình bóng che cạnh công suất của từng kịch bản. Bảng 4.2 so sánh bốn điện áp tại ba mức bức xạ. Mức tăng trung bình ở 13 V, NOCT, 300 W/m² là 3,52% trên chín kịch bản.
- Kết quả quét toàn bộ kiểu che có trong cập nhật ngày 19/12. Không dùng kết quả dựa trên nhãn tấm để suy ra tập mã cho mô hình hiện tại.
- **17/12 tối: viết lại chương 2** theo trình tự tấm → che bóng → cấu hình → tái cấu hình → bộ sạc. Thêm hình đặc tuyến định tính `fig:iv-pv`, hình bốn cấu hình `fig:cau-hinh-4x4`, bảng `tab:cau-hinh`, bảng so sánh nghiên cứu `tab:nghien-cuu`. Thêm tài liệu Villalva 2009 và Masters 2013 vào ch.09. Bỏ câu "DES cần 54 công tắc" vì không tìm thấy trong bài gốc. PDF 52 trang.
- **Đã xử lý 18/12:** lý do chọn 4×4 đã có ở ch.04 (mục Mô hình và cách so sánh, dùng số ước nhanh 0,3–0,8 %, ghi là ước tính sơ bộ) và ở mục Kết luận ch.08.
- Chương 5 chỉ trình bày P10, sơ đồ nguyên lý ở trang 25–26. Chương 6 dùng số mã ứng viên N và cộng hai lần đo TCT vào thời gian quét.

## Tình trạng trước khi biên tập ngày 17/12/2026

**PDF 62 trang, dựng 3 lượt sạch.** Không có lỗi, không thiếu tham chiếu, không có hộp `Overfull`. Đã viết lại theo các quy tắc trình bày ở trên: bỏ mọi tham chiếu repo trong phần hiển thị, đổi tên ca che sang tiếng Việt, số liệu vào bảng và gạch đầu dòng, đề mục kiểu báo cáo. Chưa commit.

- **Đề mục ch.04:** Công cụ mô phỏng; Thông số và kịch bản mô phỏng; Kết quả dàn 3 × 3 (`sec:mo-phong-3x3`); Lựa chọn quy mô 4 × 4 (`sec:vi-sao-4x4`); Kết quả dàn 4 × 4 (`sec:ket-qua-4x4`); Kiểm chứng bằng Simulink (`sec:sl-4x4`, gồm kiểm chéo, kết quả bộ số đo, mô phỏng minh họa `sec:demo-4x4`); Thảo luận. Các chương khác cũng đổi tên mục: ch.03 Thiết bị, Phương pháp đo, Kết quả đo, Mô hình tấm, So sánh với nhãn; ch.05 Lựa chọn linh kiện, Sơ đồ nguyên lý, Bố trí mạch in, Kiểm tra thiết kế; ch.06 "Thiết kế điều khiển"; ch.07 "Kiểm chứng và kế hoạch thực nghiệm". Phụ lục bỏ phần lệnh chạy lại.
- **Hình Simulink** do [sl_hinh_bao_cao.m](../../pvreconfig-sim/simulink/sl_hinh_bao_cao.m) xuất, chạy 16–17/12, không ghi `results/`: `graphics/sl-demo-cheo.png`, `sl-demo-goc2x2.png`, `sl-qua-do-cheo.png`, `sl-model-pv4x4.png`. Log ở `pvreconfig-sim/results/sl_hinh_bao_cao_log.txt` và `sl_hinh_goc2x2_log.txt`. Che chéo NOCT: mã 0, 82,95 W so với 72,63 W của TCT ở 13 V, tức +14,2 %; Pmax của mã 0 thấp hơn TCT 5,9 %. Góc 2 × 2: mã 224, +2,4 %. Quá độ: dòng dàn 5,56 A lên 6,30 A.
- **Sửa code:** `sl_demo_4x4.m`, hàm vẽ, vòng `for k = find(on)'` duyệt sai nên vạch khóa đóng bị vẽ thành đường gấp khúc. Đã sửa thành `reshape(find(on), 1, [])`. Chỉ ảnh hưởng hình, không ảnh hưởng số.
- **Ch.05** thêm bảng phiên bản P6 → P10 (`tab:phien-ban`), bảng tóm tắt chọn linh kiện (`tab:chon-tong`), bảng so ba MOSFET (`tab:mosfet`) và bảng ba shunt (`tab:shunt`). Mỗi khối nêu yêu cầu, phương án đã xét, lý do chọn và phần còn phải kiểm.
- **Ch.01** thêm mục trình tự thực hiện (`sec:trinh-tu`). Ch.00 và ch.08 đã đồng bộ số Simulink. `report.tex` đổi tên số nhiều của cleveref và thêm liên từ "và" để tham chiếu nhiều nhãn đọc thành "Bảng 4.9 và 4.10".
- **17/12, nhóm chốt: không đo thêm trong GĐ1, mô phỏng chạy theo mô hình lý thuyết hiện có.** Chỗ `\dien` đo tấm ở ch.03 đã đổi thành câu nêu GĐ1 dừng đo, các phép đo còn thiếu chuyển sang GĐ2. Ngày truy cập CSD18533KCS và catalogue Suoer điền 17/12/2026.
- **Quét toàn bộ kiểu che 4 × 4 với bộ số đo đang chạy** từ 17/12 khoảng 01:25, 22 giờ với 6 worker dạng luồng. Cách theo dõi, đọc CSV kết quả và các chỗ cần sửa trong báo cáo ở **[handoff mô phỏng](../../pvreconfig-sim/HANDOFF.md)**. Lần khởi chạy 00:30 bị dừng không rõ lý do, log ở `pvreconfig-sim/results/exhaustive_4x4_full_do_log_run1.txt`.
- **17/12, nhóm chốt: GĐ1 không có bo thật, kỳ sau mới đặt làm bo. Báo cáo không nhắc lịch đặt bo.** Ch.06 thay hai `\dien` bằng giả mã thuật toán 4 × 4 (`fig:gia-ma`), bảng tham số khởi đầu (`tab:tham-so-fw`) và đoạn ngưỡng bảo vệ, nhật ký. Ch.07 bỏ hai `\dien` về thử dàn.
- **Còn 1 chỗ `\dien`:** ch.04, chờ lần quét đủ trên.
- **Đã commit 17/12** báo cáo, mô phỏng, docs và các thay đổi KiCad P10 ngày 16/12. Ảnh `kicad/1797428190350_…jpg` không rõ nguồn nên để ngoài commit, chờ nhóm.

## Tình trạng 16/12/2026

**Tiếp tục từ [report.tex](report.tex) và [các chương hiện có](chapters/).** [PDF hiện tại](report.pdf) dài 50 trang, dựng 3 lượt không lỗi, không thiếu tham chiếu hoặc trích dẫn, không còn hộp `Overfull`. Việc có đủ dữ liệu để viết ngay là đưa kết quả Simulink ngày 16/12 vào chương 04 rồi đồng bộ chương 08 và tóm tắt. Phần KiCad đã cập nhật đến bản P10 sau khi sửa U33.

**Trạng thái Git ngày 16/12** — đã lỗi thời: mọi thay đổi trên được commit ngày 17/12/2026, chưa push.

### KiCad P10 trong báo cáo

Các project R7, R8, R9 và phương án 292 × 252 mm đã chuyển vào [docs/archives/](../../docs/archives/README.md). Dùng các bản này khi so sánh lịch sử thiết kế. Tệp P10 vẫn ở `kicad/`.

Đọc [bàn giao PCB](../../docs/pcb/p10/HANDOFF.md) trước khi sửa số liệu. Dùng [project trong kicad/](../../kicad/PV_Reconfig_4x4.kicad_pro) và [bản kiểm sau khi đổ đồng](../../docs/pcb/p10/audit.txt). Cửa sổ KiCad mở trước lần sửa có thể còn giữ bản cũ. Nếu chỉ viết báo cáo, có thể dùng các bản xuất dưới đây. Số trang ứng với lần dựng 50 trang ngày 16/12, ưu tiên nhãn LaTeX khi dàn trang thay đổi.

| Vị trí | Nội dung đã cập nhật và nguồn để viết tiếp |
|---|---|
| [Chương 05](chapters/05-thiet-ke-pcb.tex), tr. 25–35 | P10 150 × 150 mm, FR-4 1,6 mm, 2 lớp đồng 70 µm. Bảng 5.2 (`tab:p10-dinh-muc`, tr. 28) so định mức với điều kiện dùng. 34,2 V là ngoại suy 4 × 8,55 V, chưa biết nhiệt độ. 38,85 V là kịch bản lạnh, chưa đo trên dàn. |
| Hình 5.2–5.3, tr. 31–32 | [Sơ đồ 10 trang](../../docs/pcb/p10/pdf/schematic-P10.pdf) có trang chính và 9 bản của sheet khóa. Hình [chính](graphics/sch-p10-chinh.png) lấy trang 1, [kênh S11](graphics/sch-p10-kenh.png) lấy trang 8. Đã kiểm nhãn MOSFET và điện trở cả chín kênh. |
| Hình 5.4–5.5, tr. 34–35 | [Bố trí 1:1](../../docs/pcb/p10/pdf/layout-P10.pdf), [mặt sau nhìn từ dưới](../../docs/pcb/p10/pdf/back-P10.pdf), [F.Cu và B.Cu nhìn từ trên](../../docs/pcb/p10/pdf/copper-P10.pdf). Đã thay hai ảnh đồng trong bài. Chín vùng cấm 5,00 × 4,90 mm đều trống trên cả hai lớp. N33 rộng 4 mm vòng qua U33. Đây là yêu cầu cục bộ chờ nhóm xác nhận, NT1 vẫn nối hai mass. |
| Bảng 5.5 (`tab:kiem-tra-p10`, tr. 35) | 142 footprint, 349 pad điện, **530 đoạn và 121 via**. [ERC](../../docs/pcb/p10/erc.rpt) 0 lỗi, 0 cảnh báo. [DRC](../../docs/pcb/p10/check.rpt) 0 lỗi, 0 hở, 0 sai khác sơ đồ. Giữ 6 cảnh báo theo luật 6 mm, gồm 1 đoạn PV_NEG tới NT1.1 rộng 0,60 mm dài 1,45 mm và 5 đoạn từ F1.2 tới J3.6 rộng 0,30 mm dài tổng 23,76 mm. Đã truy đường trên PCB, còn chờ kiểm đường hồi và module thật. |
| [Chương 06](chapters/06-dieu-khien-firmware.tex), phụ lục C, tr. 48–49 | [Kiểm 512/512 mã](../../docs/pcb/p10/verify.py) xác nhận ánh xạ netlist–GPIO. Giữ S11 bit 8 tới S33 bit 0. ESP32-S3 cấp USB riêng, I²C trực tiếp, GPIO8 SDA, GPIO9 SCL, GPIO15 dự kiến ALERT tại J1.8. Bảng Phase 3 cũ ghi NC. Firmware chưa chạy trên bo. |
| [Chương 07](chapters/07-thuc-nghiem.tex) và [08](chapters/08-ket-luan.tex) | Giữ trạng thái **chưa duyệt gia công hoặc ghép dàn**. F1 và D50 HOLD. Chưa kiểm mẫu INA228 R005, công suất shunt, dòng hồi USB, lắp ráp, xung PWM và nhiệt. Theo [P1-A–G](../../docs/progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp), phân biệt kế hoạch thử với số đo thật. Kết quả Simulink thuộc phần mô phỏng. |
| [Phụ lục D](chapters/10-phu-luc.tex), tr. 49–50 | Bảng D.1 lấy [BOM](../../docs/pcb/p10/bom.csv), D.2 (`tab:p10-gia`) lấy [dự toán](../../docs/pcb/p10/du-toan-P10.xlsx). 130 vị trí cần lắp, mua 131 vì mua 10 VOM để lắp 9. Một bo 1.688.640 đ, thêm hai module thành 2.008.640 đ. Chưa có giá PCB đúng cấu hình, phí hàn, thuế, vận chuyển hay xác nhận tồn kho. 5 bo chỉ là giả định để hỏi giá. |

**Hai chỗ dễ nhầm khi biên tập.** Ví dụ ở 13,75 A dùng hai đường dài 100 mm mỗi đường cộng R005. Bề rộng 10 mm cho 151,25 mV và 2,08 W, còn 6 mm cho 206,25 mV và 2,84 W. Đây là phép tính minh họa. Công suất shunt 3 W của P6 chưa được xác nhận cho module P10. [Ảnh 3D hiện tại](../../docs/pcb/p10/P10-3D.png) chỉ thể hiện socket ESP32-S3 và INA228, cọc và đế F1 là mô hình minh họa.

### Còn 7 chỗ `\dien` (`rg -n -F '\dien{' report/final/chapters`)

| Chỗ | Còn thiếu | Chờ |
|---|---|---|
| Ch.03 | Quét Voc–Isc theo góc lúc trời quang, bóng đặc, che từng cell, lượt mát L1 (hệ số nhiệt). Tất cả trên tấm 1. | Buổi đo |
| Ch.04 (dòng ~180) | Quét đủ 65 536 × 512 bằng bộ số đo. Độ nhạy theo mức che và điện trở khóa đã có từ Simulink 16/12, xem mục dưới. | Số đo nắng yếu, MATLAB, khoảng 1 ngày |
| Ch.04 (dòng ~216) | Hình demo (bản đồ bóng, khóa đóng, P–V), ảnh model Simulink, hình quá độ | Giấy phép MATLAB |
| Ch.06 (2 chỗ) | Giả mã, chu kỳ quét, ngưỡng, tập mã ứng viên 4 × 4; ngưỡng bảo vệ, thứ tự đóng cắt, nhật ký, IoT | Mô phỏng mức 2 cho 4 × 4, số đo thời gian chuyển, firmware |
| Ch.07 (2 chỗ) | Số lần lặp, thời lượng ca, tải thay thế; bảng công suất đo so với mô phỏng | Bo P10 đã hàn và dàn 16 tấm |

**Chốt 16/12 (nhóm xác nhận):** chỉ đo một tấm (tấm 1); 16 tấm coi như nhau. Theo nhóm, một tấm loại khác đo thử cũng cho đặc tính tương tự, nhưng số đo của tấm này không có trong kho. Mục "8 tấm còn lại" đã bỏ khỏi ch.03 và ch.08.

### Kết quả Simulink 16/12 chưa đưa vào bài

[sl_run_4x4_do.m](../../pvreconfig-sim/simulink/sl_run_4x4_do.m) chạy `pv4x4` với bộ số đo (`'do'`), STPS10L60D và khóa 20 mΩ, so mã tốt nhất ở 13 V với TCT. Lần chạy có 9 ca chuẩn × {25 °C, NOCT}; 6 ca che theo vùng chạy ở G_sh = 50 / 300 / 500 W/m² (giả định), riêng G_sh = 300 chạy thêm khóa 40 mΩ. Kết quả nằm ở [sl_gain_4x4_do.csv](../../pvreconfig-sim/results/sl_gain_4x4_do.csv), [_tonghop.csv](../../pvreconfig-sim/results/sl_gain_4x4_do_tonghop.csv) và [_log.txt](../../pvreconfig-sim/results/sl_gain_4x4_do_log.txt). Trước khi chạy đã sao lưu `results/` vào `D:\Documents\261\backup_sim\truoc_chay_lai_4x4_do_20261215` (chỉ đọc); không file cũ nào bị ghi đè.

| Trung bình 9 ca, 13 V | G_sh 50 | G_sh 300 | G_sh 500 |
|---|---|---|---|
| 25 °C | +8,40 % | +4,38 % | +2,21 % |
| NOCT (T = 30 + G/800 × 25 °C) | +7,25 % | +3,52 % | +1,64 % |

- **Theo Pmax (MPPT):** 0 ở G_sh 300 và 500, +1,7–2,7 % ở G_sh 50. Khóa 40 mΩ gần như không đổi kết quả (4,38 % và 3,52 %).
- **Từng ca ở G_sh 300, NOCT:** che chéo +14,2 % (mã 8; STC +17,3 %, mã 0), `hai-tam` +9,1 %, `mot-tam` +4,2 %, `goc-2x2` +2,4 %, `ngau-nhien` +1,8 %, các ca đối xứng 0.
- **Đối chiếu với bài:** NOCT G_sh 300 (+3,52 %) gần con số 3,53 % ở ch.04 (đường đo nội suy, `candidate_4x4_gain.csv`). Che chéo thì Simulink cao hơn bài (14,2–17,3 % so với 12,8–13,2 %). Nên ghi hai số cạnh nhau, nói rõ mô hình tấm khác nhau, rồi sửa ch.08 và tóm tắt cho khớp.
- **Con số "~14 %" của dàn ý cũ:** tái lập được (che chéo NOCT, `sl_demo_4x4`), chỉ là trước đây chưa lưu vào `results/`. Câu "không có nguồn" trong task 10 cần sửa lại.
- **Quá độ che chéo (TCT → mã 0 lúc 10 ms):** dòng dàn 5,56 A → 6,30 A, chưa lưu hình. Phần demo cuối script bị hệ thống dừng vì máy thiếu RAM. Lần sau chạy demo tách riêng khỏi phần quét, và chạy khi máy còn trống RAM.

### Cần xác nhận

- ~~**Bìa**~~ — **đã chốt 16/12 (nhóm xác nhận):** giữ tên đề tài đúng như trên hệ thống (microgrid/IoT, HK261-DAGD1-133), môn "Đồ án môn học Kỹ thuật Máy tính", loại "BÁO CÁO CUỐI KỲ", "Tháng 12/2026", GVHD như hiện ghi.
- [Chương 09](chapters/09-tai-lieu-tham-khao.tex) đã ghi ngày 16/12/2026 cho STP55NF06L, STPS10L60, VOM1271, INA228, TVS 1.5KE và ESP32-S3. Còn kiểm ngày truy cập thực tế của CSD18533KCS và catalogue Suoer.
- ~~**Giấy phép MATLAB**~~ — đã gia hạn 16/12, trial mới hết hạn 15/01/2027.

### Việc tiếp theo đề xuất

1. Đưa bảng Simulink trên vào ch.04, bỏ phần độ nhạy khỏi `\dien` dòng ~180, sửa ch.08 và tóm tắt, rồi dựng lại.
2. Gia hạn MATLAB rồi chạy `sl_demo_4x4('cheo')` và `sl_demo_4x4('goc-2x2')`, lưu hình và ảnh model vào `graphics/`.
3. Chốt ngày truy cập (bìa đã chốt 16/12), rồi commit `report/final/` khi nhóm đồng ý.
4. Khi có mã hãng cọc, cầu chì và đế, module thật hoặc báo giá, cập nhật bảng 5.2, D.2 và kết luận tương ứng. Chạy lại [quy trình biên dịch](#biên-dịch-và-nghiệm-thu-phiên-sau) và rà PDF.

---

# Bàn giao 15/12 (lưu lại làm nguồn)

> Phần từ đây đến trước mục biên dịch ghi lại lịch sử. Dùng trạng thái Git, số liệu KiCad và danh sách việc còn mở ngày 16/12 ở đầu tệp.

**Mốc 15/12/2026 · Phiên sau viết báo cáo bằng tiếng Việt trong [report.tex](report.tex) và [chapters/](chapters/), sau đó biên dịch và kiểm tra [report.pdf](report.pdf).** Phiên bàn giao chỉ chuẩn bị tài liệu. Khung LaTeX và PDF lúc đó vẫn là dàn ý.

## Bắt đầu từ đâu

1. Ở thư mục gốc, kiểm tra nhánh và thay đổi đang có. Lúc bàn giao, nhánh `PhucPhan` ở `b9e20db` đã push, `main` chưa merge. Nếu chuyển máy hoặc nhánh, kiểm tra có [hồ sơ P10](../../docs/pcb/p10/README.md) và [project KiCad](../../kicad/PV_Reconfig_4x4.kicad_pro). Giữ riêng `docs/archives/PCB-292x252-review/`.
2. Đọc [task 10](../../docs/progress/undone/10-bao-cao-ket-qua.md) và [tiến độ dự án](../../docs/progress/README.md). Giữ mẫu HCMUT, thông tin nhóm, nhãn tham chiếu và bố cục 00–10. Bìa đang dùng tên đề tài microgrid/IoT, loại báo cáo cuối kỳ và tháng 12/2026. Đây là thông tin đang chờ xác nhận, tránh tự đổi tên đề tài chính thức.
3. Dàn ý có **51 chỗ `\dien{...}`**. Đọc cả bình luận đầu chương, kiểm lại theo nguồn bên dưới. Viết chương 03–05 trước, sau đó 01–02, 06–08, phụ lục và tài liệu tham khảo. Viết tóm tắt ở 00 sau cùng. Với kết quả chưa có, nêu phạm vi và cách kiểm chứng dự kiến. Đừng xóa các ý chưa giải quyết bằng cách ẩn macro.

## Câu hỏi và phạm vi

Với bộ sạc PWM ghim điện áp dàn gần điện áp ắc quy, chọn cấu hình nối ngang theo bóng che có tăng công suất so với giữ TCT cố định hay không? Giải thích vì sao cần so sánh công suất **tại cùng điện áp làm việc** bên cạnh cực đại P–V. Phân biệt mức tăng công suất tĩnh, điện năng sau chi phí quét và kết quả đo thực.

Giai đoạn 1 tập trung vào dàn **4 × 4, 16 tấm, 9 khóa, 512 trạng thái**. Dùng 3 × 3 để giải thích bước khảo sát ban đầu và lý do đổi quy mô. Mỗi bảng, hình hoặc kết luận định lượng cần nhận diện được nguồn, điều kiện, phiên bản mô hình và loại bằng chứng. Chưa có kết quả tăng công suất đo trên dàn P10.

## Nguồn cho từng chương

| Chương | Nội dung và nguồn ưu tiên |
|---|---|
| 00–01 | [Thông tin nhóm](chapters/00-thong-tin.tex), [phạm vi ban đầu](../../docs/info/qa2.md), [quyết định dùng 4 × 4](../../docs/pcb/4x4-plan.md). Giới thiệu mục tiêu toàn đề tài rồi giới hạn phần đã làm ở GĐ1. |
| 02 | [Mô hình PV](../../docs/info/guides/core-pv-model.md), [che bóng](../../docs/info/guides/core-partial-shading.md), [tái cấu hình](../../docs/info/guides/core-pv-reconfig.md). Trình bày I–V, P–V, diode bypass, SP, BL, HC, TCT và PWM. Có thể kế thừa lập luận từ [proposal](../proposal/chapters/) sau khi kiểm lại giả thiết. |
| 03 | [Nhật ký đo và hiệu chỉnh](../../docs/progress/undone/03-xac-nhan-thong-so.md), [dữ liệu gốc](../../panel-characteristics/README.md). Vẽ I–V và P–V từ [điểm đo 09/12](../../panel-characteristics/tam-1/2026-12-09/diem.csv), ghi rõ điểm thô và cách quy đổi theo Isc. Đối chiếu nhãn và số đo, nêu giới hạn khi suy rộng từ một tấm. |
| 04 | [Cách chạy MATLAB và Simulink](../../pvreconfig-sim/README.md), [trạng thái lần chạy](../../docs/progress/undone/01-hoan-thien-simulink.md), [phân hóa cấu hình](../../docs/progress/undone/11-phan-hoa-cau-hinh.md), [CSV kết quả](../../pvreconfig-sim/results/). Ưu tiên bảng 9 ca ở 13 V, hình P–V che chéo, bảng kiểm chéo và giới hạn mô hình. |
| 05 | Viết lại theo [P10](../../docs/pcb/p10/README.md), [nhật ký KiCad](../../kicad/project_log.md), [so sánh phương án](../../docs/pcb/4x4-so-sanh-phucphan.md) và [cơ sở tính ứng suất](../../docs/pcb/4x4-phan-tich-phase-1.md). Hình dùng [layout P10](../../docs/pcb/p10/pdf/layout-P10.pdf), [mặt sau](../../docs/pcb/p10/pdf/back-P10.pdf), [hai lớp đồng](../../docs/pcb/p10/pdf/copper-P10.pdf). |
| 06–07 | [Firmware dự kiến](../../docs/progress/undone/06-firmware-esp32.md), [cửa sổ PWM](../../pvreconfig-sim/grid/pv_window_4x4.m), [thực nghiệm](../../docs/progress/undone/07-thuc-nghiem.md), [P1-A–G](../../docs/progress/undone/12-pcb-4x4-ke-hoach-6-phase.md). Viết thuật toán và kế hoạch kiểm thử. Tách đo tấm, đo thông mạch và kiểm trên máy khỏi thử bo thật. |
| 08–10 | Kết luận trả lời câu hỏi theo từng điều kiện. Rà 8 mục có sẵn trong [thư mục tham khảo](chapters/09-tai-lieu-tham-khao.tex), kiểm các trích dẫn và bổ sung datasheet thực dùng. Phụ lục lấy [BOM P10](../../docs/pcb/p10/bom.csv), [tọa độ](../../docs/pcb/p10/assembly-map.csv), [9 khóa](../../docs/pcb/phase3/switches.csv) và [bảng mã](../../docs/pcb/phase3/states.csv). |

## Những điểm dễ viết sai

### Đo và mô phỏng

- Task 03 xác nhận dữ liệu 04 và 07/12 trong `panel-characteristics/chua-ro-tam/` cũng là tấm 1. [Lượt 09/12](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) là lượt nóng, dù phiếu ghi L1. [Lượt 13/12](../../panel-characteristics/tam-1/2026-12-13/tom-tat.md) nhập tạm, chưa đủ điều kiện khớp mô hình. **34,2 V = 4 × 8,55 V** là ngoại suy từ Voc chưa rõ nhiệt độ. 38,85 V là kịch bản sàng lọc −10 °C cộng 5%.
- [candidate_4x4_gain.csv](../../pvreconfig-sim/results/candidate_4x4_gain.csv) cho phép kiểm nhanh bằng cách lọc `model=hot_09dec`, `bus_V=13`, nhóm theo `diode_C` và `pair_mOhm`, lấy trung bình đều `gain_pct` của 9 ca. Hai cặp (25 °C, 18 mΩ) và (125 °C, 24 mΩ) lần lượt cho **3,53% và 3,83%**. Riêng `cheo` là **12,79% và 13,17%**. Đây là mô phỏng chọn tốt nhất trong 512 mã so với TCT, chưa trừ chi phí quét. Không lấy 6–8% của tập ca khác hoặc kết quả demo thay cho trung bình này.
- Chương 04 đang ghi cả hai dàn lệch 0,00%. Đọc lại cột `lech_max_pct`. Giá trị lớn nhất trong [3 × 3](../../pvreconfig-sim/results/sl_check_3x3.csv) là **0,45198%** ở `hang-1`, NOCT, mã 15, còn [4 × 4](../../pvreconfig-sim/results/sl_check_4x4.csv) là **0,000785%**. Kiểm định nghĩa trong [sl_check_grid.m](../../pvreconfig-sim/simulink/sl_check_grid.m) trước khi diễn giải.
- Theo task 01, nhiều bảng cũ còn dùng thông số nhãn hoặc diode cũ. Kiểm riêng ARR-05, DES, quá độ và quét toàn bộ. Phân biệt **512 trạng thái khóa** với **65.536 mẫu che nhị phân** của 16 tấm. Nếu cần chạy lại MATLAB, sao lưu kết quả gốc trước, kiểm số đo nắng yếu và tình trạng giấy phép. Có thể viết các phần đủ bằng chứng ngay.

### PCB, firmware và thử nghiệm

- Chương 05 còn mô tả P6, chương 06 còn ghi I²C cách ly, phụ lục còn dẫn BOM Phase 5. Thay bằng **P10 150 × 150 mm, hai lớp 2 oz**. [Hai thử nghiệm 125 × 95 mm](../../docs/pcb/p10/trial-125.csv) có 57 và 43 cặp vùng lắp chồng nhau. Không dùng số net, pad, chi phí, hình 3D hoặc DRC của P6/R8/R9 để kết luận cho P10.
- P10 dùng 18 STP55NF06L, 9 VOM1271T, 16 STPS10L60D, GPIO qua 180 Ω, Rg 10 Ω và Cgs 1 nF mỗi gate. ESP32 dùng USB độc lập, Suoer ST-S1230 sạc bình. I²C trực tiếp, NT1 nối GND_LOGIC với PV−. [INA228 R005 và hệ số dự kiến](../../docs/pcb/r9/README.md) còn phải kiểm trên module thật. GPIO8/9 cho SDA/SCL, GPIO15 tạm cho ALERT. Đối chiếu [netlist P10 qua bộ kiểm](../../docs/pcb/p10/verify.py) vì pinout Phase 3 cũ ghi J1.8 là NC. S11 bit 8, S33 bit 0, SP 0, BL 341, HC 170, TCT 511.
- Bản ngày 15/12 có 525 đoạn mạch. Sau khi sửa U33, [kiểm hình học ngày 16/12](../../docs/pcb/p10/audit.txt) ghi **530 đoạn**. Dùng bảng đối chiếu ở đầu tệp cho bản hiện tại.

## Biên dịch và nghiệm thu phiên sau

Đã xác nhận máy có MiKTeX portable tại đường dẫn dưới đây. Chạy PowerShell từ gốc repo sau khi viết. Chương 09 dùng `thebibliography` nên không cần BibTeX.

```powershell
git status --short --branch
rg -n -F '\dien{' report/final/chapters
$latex = (Resolve-Path '.miktex/texmfs/install/miktex/bin/x64/pdflatex.exe').Path
Push-Location report/final
try {
    foreach ($pass in 1..3) {
        & $latex -interaction=nonstopmode -halt-on-error -file-line-error report.tex
        if ($LASTEXITCODE -ne 0) { throw "Lỗi biên dịch lượt $pass" }
    }
    rg -n 'undefined|multiply defined|Overfull|Rerun' report.log
} finally {
    Pop-Location
}
```

Kiểm lại mọi chỗ `\dien`, trích dẫn, tham chiếu, dấu tiếng Việt, hình, bảng bị tràn và số trang trên PDF đã dựng. Chỉ kết luận hoàn tất khi đã đọc lại PDF. Ghi rõ phần nào còn thiếu đo đạc hoặc chờ xác nhận ở bìa. Cập nhật task 10 theo việc thực sự đã làm.
