# Thư mục Thư viện `impart GUI for KiCad` Nội bộ Dự án (`${KIPRJMOD}/libs/impartGUI/`)

Dự án **Hệ thống Tái cấu hình Dàn PV 4×4** đã tự chứa **100% Symbol & Footprint cốt lõi** bên trong `libs/PV_Reconfig_4x4.kicad_sym` và `libs/PV_Reconfig_4x4.pretty/` (đã khai báo sẵn trong `sym-lib-table` và `fp-lib-table` qua biến đường dẫn tương đối `${KIPRJMOD}`).

Thư mục `libs/impartGUI/` được tạo sẵn hợp lệ để nếu người dùng cần tải thêm linh kiện/mô hình 3D `.step` từ **SnapEDA / Ultra Librarian / SamacSys / EasyEDA (LCSC)** bằng plugin **`impart GUI for KiCad`** (ví dụ `VOM1271T` LCSC `C146286` hoặc mô hình 3D bổ sung), mọi tệp tải về sẽ nằm gọn trong thư mục dự án mà không phụ thuộc máy tính cá nhân.

## Cách cấu hình plugin `impart GUI for KiCad` trên KiCad 10
1. Mở **PCB Editor → Tools → External Plugins → impartGUI**.
2. Tại mục **Destination / Library save path**, chọn đúng thư mục:
   `e:\dh\DoAngd1\kicad\libs\impartGUI`
3. Đặt tên thư viện đích trùng **`impartGUI`** (để ghi nối vào `impartGUI.kicad_sym` và `impartGUI.pretty/` đã đăng ký sẵn trong `sym-lib-table` & `fp-lib-table`).
4. Chọn tùy chọn lưu đường dẫn 3D tương đối (hoặc chép `.step` vào `libs/impartGUI/3dmodels/`).
5. **Bắt buộc kiểm tra lại Footprint tải ngoài bằng Footprint Editor** theo Bảng Cơ khí 8 cột `2.4.C` trong `project_log.md` (đặc biệt dung sai lỗ khoan đồng `2oz` `±0.10 mm` và khe cách ly `≥ 4.90 mm` của `VOM1271T`).
