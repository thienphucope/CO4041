# Đưa kết quả vào báo cáo

## Rà soát ngày 20/12/2026

- [x] Sửa trình tự PA1 rồi PA2 trong mục 1.3 và vào thẳng mục 2.1. Đã rà lại [báo cáo](../../../report/final/report.pdf) và [slide](../../../report/final/slides.pdf) sau các thay đổi ở chương 4 và 5.
- [x] Gộp hai mục dòng và áp thành [5.2.1](../../../report/final/report.pdf#page=30). Giữ cực trị trong phần giải thích và [bảng 5.2](../../../report/final/report.pdf#page=31) chung cho hai bo. Mục 5.2.2 trình bày khóa hai chiều. Đã sửa tham chiếu ở chương 5, 6 và ghi chú diễn giả.
- [x] Đã xử lý nhóm góp ý của Phúc Phan và rà dàn trang chiều 20/12: thêm danh mục từ viết tắt, bổ sung mục tiêu 1.2 và Bảng 1.1, nguyên lý cell PV, nguồn TI SLVA948, kết luận chọn PWM, ngắt trang mục 2.5.2, dời quyết định nguồn ESP32-S3 khỏi mục 3.5.2, xếp dọc Hình 4.1, diễn giải tên chức năng trước ký hiệu linh kiện ở Chương 5 và xóa chỗ sót *"cọc nối shunt J51"*. Dựng lại [báo cáo 68 trang](../../../report/final/report.pdf) 3 lượt sạch (0 lỗi, 0 `Overfull`, 0 `Underfull`).
- [ ] Còn kiểm bản in A4 100% cho cỡ chữ schematic KiCad PA1/PA2 và cập nhật hai ảnh P10 mốc 17/12 khi cần; chi tiết ghi trong [bàn giao báo cáo](../../../report/final/HANDOFF.md).

## Nội dung đã cập nhật

- [x] Đã bổ sung [78 trường hợp kiểm tra PA1](../../../report/final/report.pdf#page=23), bảng chín kịch bản, đường P–V, phân phối mức tăng, ảnh hưởng điện áp và quá độ của cả hai dàn. [Mục 5.5](../../../report/final/report.pdf#page=47) so sánh hai bo và tách sụt áp shunt khỏi đường đồng. Đã đồng bộ slide 6 và 7. [Mục 4.4](../../../report/final/report.pdf#page=24) trình bày đặc tuyến khi sạc, [mục 4.5](../../../report/final/report.pdf#page=25) đánh giá mức tăng so với TCT của từng dàn. [Slide 5](../../../report/final/slides.pdf#page=5) minh họa PA1 khi che hai tấm.

**20/12/2026 · [Báo cáo 65 trang](../../../report/final/report.pdf#page=55) đã có kế hoạch IoT ở mục 7.3.**

- [x] Bổ sung sơ đồ đo ngoài Suoer và ắc quy, bảng tín hiệu, chu kỳ gửi và ví dụ Wh ròng. Cập nhật chương điều khiển và tài liệu tham khảo. Dựng ba lượt và kiểm tra PDF. Phần thực nghiệm theo [task 13](13-du-lieu-suoer-va-acquy.md).

[Phần PCB](../../../report/final/report.pdf#page=29) và [phụ lục C–D](../../../report/final/report.pdf#page=63) đã cập nhật cho cả hai phương án.

- [x] Mục 5.3 trang 36–39 trình bày sơ đồ và mạch in PA1. Đã kiểm lại [kết nối và hình học](../../pcb/pa1/README.md), nêu rõ 12 cảnh báo và giới hạn kiểm chứng. PA2 bắt đầu ở trang 40.
- [x] Đồng bộ tóm tắt, phạm vi, thời gian quét và kết luận. Đối chiếu các bảng C.1, C.2 và D.1 với hai bo. Dựng ba lượt, kiểm hình và bảng, không thiếu tham chiếu, trùng nhãn hoặc tràn hộp.
- [x] [Bảng D.2](../../../report/final/report.pdf#page=65), giả mã và bảng thử bo đã có cả PA1 và PA2. [Bài trình chiếu](../../../report/final/slides.pdf) có 17 trang và [nguồn Beamer](../../../report/final/slides.tex).
- [ ] Trước khi chọn phần cứng giai đoạn 2, đo tấm 9 V và so điện năng ròng trên cùng lịch che. Chưa duyệt gia công.

## Kết quả ngày 19/12/2026 trong bản hiện tại

**19/12/2026 · Đã đưa [phân phối mức tăng ở 13 V](../../info/ket-qua-mo-phong-4x4.md#phân-phối-mức-tăng-ở-13-v) vào [báo cáo](../../../report/final/report.pdf#page=26).**

- [x] Đối chiếu MAT, CSV và log. Ở 13 V, mức tăng trung bình so với TCT là 8,38 % theo NOCT và 10,06 % ở 25 °C. Theo Pmax, hai mức tăng là 3,95 % và 5,12 %.
- [x] Mục 4.5.2 trang 26 gồm hình 4.3 và bảng 4.6. Đã phân biệt tập quét đủ MATLAB với chín kịch bản Simulink, cập nhật kết luận ở mục 7.1, giữ nguyên tóm tắt và thiết kế quét 512 mã. Ước tính chi phí quét và điện nuôi chỉ lưu trong docs.
- [x] Bản ngày 19/12 có 56 trang. Không có tham chiếu thiếu, nhãn trùng hoặc hộp tràn.

## Lịch sử biên tập

**17/12/2026 · Báo cáo 64 trang, dựng sạch.** Đã đưa kết quả Simulink 16/12 vào ch.04, thêm bốn hình Simulink gồm demo che chéo, góc 2 × 2, quá độ và ảnh model, rồi đồng bộ ch.00 và ch.08. Mọi chương đã viết lại theo trình tự làm việc, giảm ngoặc đơn. Ch.04 có mục riêng giải thích vì sao chuyển từ 3 × 3 sang 4 × 4; ch.05 nêu lý do chọn từng khối linh kiện. Ngày truy cập hai tài liệu đã điền 17/12. Ch.03 bỏ `\dien` đo tấm vì GĐ1 không đo thêm; ch.06 thay hai `\dien` bằng giả mã và bảng tham số; ch.07 bỏ hai `\dien` thử dàn vì GĐ1 không có bo thật. Còn 1 chỗ `\dien` ở ch.04, chờ quét đủ 4 × 4 với bộ số đo đang chạy từ 17/12. Chi tiết ở [handoff](../../../report/final/HANDOFF.md). Chưa commit.

**16/12/2026 · Báo cáo 50 trang, còn 7 chỗ `\dien` ở chương 03, 04, 06 và 07.** PDF đã dựng 3 lượt, không còn tham chiếu thiếu hay hộp tràn. Đọc [bàn giao phiên viết tiếp](../../../report/final/HANDOFF.md) trước khi sửa. Thay đổi chưa commit.
- Nhóm xác nhận chỉ đo tấm 1 và coi 16 tấm như nhau; theo nhóm, một tấm loại khác đo thử cũng tương tự. Đã bỏ "8 tấm còn lại" khỏi ch.03 và ch.08. Ch.03 còn chờ các phép đo trên tấm 1 (quét góc, bóng đặc, che từng cell, lượt mát).
- Simulink 4 × 4 chạy lại bằng bộ số đo (`results/sl_gain_4x4_do*.csv`), trung bình 9 ca ở 13 V: NOCT +7,25 / +3,52 / +1,64 % và 25 °C +8,40 / +4,38 / +2,21 % ở G_sh 50 / 300 / 500 W/m²; khóa 40 mΩ không đổi; MPPT 0 trừ G_sh 50. **Chưa đưa vào ch.04.** Che chéo NOCT ra +14,2 %, nên câu "~14 % không có nguồn" ở mục 15/12 dưới đây là sai: số này tái lập được, chỉ là trước đây chưa lưu.
- Hình demo, quá độ và ảnh model chưa có: phần demo bị dừng vì máy thiếu RAM, và trial MATLAB hết hạn 16/12.
- Bìa đã chốt 16/12: giữ tên đề tài như trên hệ thống, môn "Đồ án môn học Kỹ thuật Máy tính" (bỏ "Đồ án chuyên ngành /" ở bìa và trang thông tin). Còn chờ ngày truy cập tài liệu CSD18533KCS, catalogue Suoer. Sáu datasheet đã ghi ngày 16/12.
- Chương 05 đã thêm bảng 5.2, phép tính đường đồng, hình sơ đồ và hai lớp đồng mới. P10 có 530 đoạn, 121 via, 9 vùng cấm 4,90 mm trên hai lớp và 6 cảnh báo đã truy đường. Bước tiếp theo là đưa kết quả Simulink vào chương 04, chương 08 và tóm tắt.

### Mốc 15/12 để đối chiếu lịch sử

**15/12/2026 · [Handoff phiên viết báo cáo](../../../report/final/HANDOFF.md).** Bắt đầu từ khung `report/final/` đã có trong Git. Dùng P10 cho chương 05–07 và phụ lục. Các ghi chú P6, R8, R9 bên dưới lưu lại tiến trình trước đó. Chưa viết nội dung báo cáo trong phiên bàn giao.

**15/12/2026 (phiên viết) · Đã viết phần có bằng chứng, còn 9 chỗ `\dien`.** Chương 00–10 đã viết trong `report/final/chapters/`, dựng 3 lượt không lỗi, 48 trang, không còn tham chiếu hoặc trích dẫn thiếu. Hình mới trong `report/final/graphics/`: I–V/P–V tấm 1 (vẽ từ `diem.csv`), ảnh nhãn, mặt trước, Suoer, layout và hai lớp đồng P10, sơ đồ P10 (xuất bằng `kicad-cli`). Chỗ còn `\dien` (tìm bằng `rg -n -F '\dien{' report/final/chapters`):
- Ch.03: số đo chưa có (quét góc trời quang, bóng đặc, che từng cell, lượt mát L1, 8 tấm còn lại).
- Ch.04: chạy lại quét đủ 3x3, 4x4 bằng bộ số đo (cần số đo nắng yếu, bàn trước, sao lưu `results/`); hình demo và ảnh model Simulink.
- Ch.05, phụ lục D: giá, báo giá xưởng, tổng chi phí P10.
- Ch.06: giả mã, chu kỳ quét, ngưỡng và tập mã ứng viên 4x4 (cần mức 2 cho 4x4); ngưỡng an toàn, thứ tự đóng cắt.
- Ch.07: số lần lặp, thời lượng, tải thay thế; bảng đo so mô phỏng (chưa có bo).
Số tự tính lại bằng Python khi viết (không phải trích file): bộ tham số bốn số của `'do'` (Rs 1,30 Ω, Rsh 9,8 Ω, I0 1,5e-8 A, Iph 2,32 A), sai số 48 mA RMS / 82 mA max trên 10 điểm (bản nháp ghi 46 mA), Voc 25 °C 8,66 V, tỉ lệ P/Pmax tại 3,25 / 4,33 / 4,51 / 6,76 V. Bản nháp "che chéo ~14 % ở 13 V" của demo không có nguồn trong `results/`, đã bỏ; con số che chéo dùng là 12,79 / 13,17 % (`candidate_4x4_gain.csv`). Chưa thêm ngày truy cập cho 7 mục datasheet mới ở chương 09.

**Ưu tiên:** trung bình (sau khi có kết quả MATLAB) · **Phụ trách:** biên tập, cùng người làm mô phỏng

## Việc cần làm

- [x] Đã đưa [dự toán linh kiện P10 ngày 16/12](../../pcb/p10/du-toan-P10.xlsx) vào chương 05 và bảng D.2.
- [ ] Chờ tồn kho, giá mua, báo giá xưởng 2 oz, thuế, vận chuyển và công hàn. Theo [bàn giao PCB](../../pcb/p10/HANDOFF.md) để cập nhật các mục còn chờ xác nhận và thử phần cứng.

- [x] 14/12/2026 · [Cơ sở thiết kế toàn hệ thống](../../pcb/4x4-co-so-thiet-ke.md) và [thiết kế sáu phase](../../pcb/4x4-plan.md#lộ-trình-sáu-phase) cho chương 3–7 và phụ lục.
- [x] Chương 05 đã phân biệt 34,2 V ngoại suy từ 4 × 8,55 V chưa rõ nhiệt độ với 38,85 V giả định ở −10 °C cộng 5%. Hình, BOM và kết luận theo P10.

- [x] 14/12/2026 · Đã lưu [lý do chọn linh kiện sau P6 và đoạn dự thảo về USB](../../pcb/4x4-doi-chieu-linh-kien.md#lý-do-lựa-chọn-để-viết-báo-cáo) cho [chương 5](../../../report/final/chapters/05-thiet-ke-pcb.tex). Bốn lựa chọn gồm bỏ tản rời, dùng STP55NF06L, module INA228 và nguồn USB độc lập. Mã diode và tầng đệm còn mở.
- [ ] Khi viết chương 5, phân biệt PCB P6 đã kiểm DRC với phương án sau P6. Dẫn [số đo thông mạch](03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) cho quyết định nguồn và [ca mô phỏng](../../pcb/4x4-ca-thu.md) cho ứng suất diode. Chỉ ghi mức tiết kiệm khi có báo giá so sánh và kết quả nhiệt khi đã đo mẫu.
- [ ] Chương 6 cập nhật hiệu chuẩn theo shunt của module thực. Chương 7 ghi riêng kết quả thử nhiệt diode, một khóa ST, nguồn USB dưới tải và đường mass khi nối ngoại vi.

- [x] **Khung báo cáo cuối kỳ đã dựng 12/12/2026** ở `report/final/` (chép lớp `hcmut-report` từ `report/proposal/`, build thử 3 lượt không lỗi, 10 trang). Mỗi chương có comment nguồn để viết, chỗ trống đánh dấu `\dien{...}` (chữ đỏ; tìm bằng `grep -rn "dien{" chapters/`; trước khi nộp đổi `\dien` thành rỗng). Ánh xạ: 03 đặc tính tấm (số đo `panel-characteristics/`), 04 mô phỏng (PV-01..04, ARR-01..04, 3x3 và 4x4), 05 PCB, 06 firmware, 07 thực nghiệm, 08 kết luận, phụ lục số đo. Tiêu đề, loại báo cáo ("BÁO CÁO CUỐI KỲ") và tháng trên bìa chưa chốt với thầy. File build đã đưa vào `.gitignore`; chưa commit thư mục `report/final/`.
- [x] **Dàn ý cập nhật 14/12/2026** theo phạm vi 4 × 4: mỗi mục có `\dien{...}` ghi ý chính, số liệu đã có và nguồn (comment đầu chương). Chương 4 thêm Simulink, kiểm chéo, quá độ và demo 4 × 4; chương 5 viết lại theo 6 phase PCB; chương 6, 7 ghi là thiết kế và kế hoạch vì chưa có firmware, bo; phụ lục thêm pinout, bảng mã và BOM. Build 3 lượt không lỗi, 14 trang.
- [ ] Viết phần kết quả mô phỏng vào báo cáo LaTeX (`report/`), nối tiếp chương 06 "Kế hoạch mô phỏng":
  - PV-01..04 (bảng + đồ thị I–V, P–V).
  - ARR-01..04 (bảng 16 trạng thái × 9 ca, xếp hạng cấu hình, P–V của SP / TCT / BL / trạng thái tốt nhất).
  - Ứng suất công tắc làm cơ sở chọn linh kiện.
  - ARR-05: điện năng theo thuật toán, so với oracle.
  - Quá độ đóng/cắt.
  - DES: tăng thêm so với 4 công tắc, và chọn theo EI so với chọn theo công suất.
- [ ] Nêu rõ giả thiết: thông số tấm, kiểu bộ sạc, 25 °C, công tắc lý tưởng, tỉ lệ diện tích bóng.
- [ ] Sau thực nghiệm: thêm chương so sánh mô phỏng với đo đạc ([undone/07](07-thuc-nghiem.md)).
- [ ] Chương PCB: schematic, layout, BOM, kết quả kiểm tra từng khối ([undone/05](05-thiet-ke-pcb.md)).
- [ ] Build PDF (MiKTeX portable, `pdflatex` 3 lần) rồi nộp theo mốc trên LMS.
