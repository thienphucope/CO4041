# Đưa kết quả vào báo cáo

**Ưu tiên:** trung bình (sau khi có kết quả MATLAB) · **Phụ trách:** biên tập, cùng người làm mô phỏng

## Việc cần làm

- [ ] Chương 05 và phụ lục D đã có [dự toán linh kiện P10 ngày 16/12](../../../outputs/p10-20261216/du-toan-P10.xlsx). Còn cập nhật vào báo cáo, xác nhận giá mua, báo giá xưởng 2 oz và tổng chi phí. Xem [bàn giao PCB](../../pcb/p10/HANDOFF.md) trước khi kết luận về vùng cấm đồng dưới VOM1271T.

- [x] 14/12/2026 · [Cơ sở thiết kế toàn hệ thống](../../pcb/4x4-co-so-thiet-ke.md) và [thiết kế sáu phase](../../pcb/4x4-plan.md#lộ-trình-sáu-phase) cho chương 3–7 và phụ lục.
- [ ] Khi viết lại dàn ý chương 5, sửa cách gọi 34,2 V là Voc khi lạnh. Đây là 4 × 8,55 V từ số đo tạm, chưa rõ nhiệt độ. 38,85 V là giả định sàng lọc ở −10 °C cộng 5%. Tách các kết quả P6 khỏi phương án mới ở cả hình, BOM và kết luận.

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
