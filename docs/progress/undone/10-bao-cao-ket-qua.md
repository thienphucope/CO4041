# Đưa kết quả vào báo cáo

**Ưu tiên:** trung bình (sau khi có kết quả MATLAB) · **Phụ trách:** biên tập, cùng người làm mô phỏng

## Việc cần làm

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
