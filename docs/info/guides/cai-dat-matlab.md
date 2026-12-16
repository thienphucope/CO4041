# Cài đặt MATLAB cho mô phỏng dàn PV 3 × 3

Dùng cho toàn bộ code trong `pvreconfig-sim/`. Cập nhật 13/10/2026.

## Gói cần cài

**Bắt buộc (4 gói):**

| Gói | Dùng làm gì |
|---|---|
| **MATLAB** | Nền, chạy script |
| **Simulink** | Sơ đồ khối, chạy mô phỏng |
| **Simscape** | Mạch điện: Switch, nguồn áp điều khiển, điện trở, tụ, cuộn cảm, Solver Configuration, Electrical Reference |
| **Simscape Electrical** | Block **Solar Cell** (tấm PV) và **Diode** (diode bypass) |

Simscape Electrical cần Simscape; Simscape cần Simulink. Installer thường tự chọn các gói phụ thuộc này.

**Tùy chọn (nên cài):**

| Gói | Dùng làm gì |
|---|---|
| **Parallel Computing Toolbox** | Chạy song song (`parsim`) cho các lần quét nhiều mô phỏng: 144 lần ở mức 1, gần 1000 lần nếu dựng bảng mức 2 từ Simulink. Không có thì script tự chạy tuần tự (chậm hơn) |
| **Stateflow** | Chỉ cần nếu muốn vẽ thuật toán chọn cấu hình dạng máy trạng thái trong Simulink. Code hiện tại **không** dùng |

**Không cần:**
- Các gói Simscape khác: Fluids, Multibody, Driveline, Battery. Mô phỏng không có mô hình pin; pin chỉ là điện áp cố định 13 V.
- Control System Toolbox, Optimization Toolbox.

## Kích hoạt / gia hạn license dùng thử

Đang dùng license **dùng thử (trial) 30 ngày**. Hết hạn thì xin trial mới bằng mail edu là dùng tiếp được (đã làm 17/11/2026: trial cũ hết 11/11, trial mới hết 16/12/2026). Gia hạn lần thứ ba ngày 16/12/2026: **trial hiện tại hết hạn 15/01/2027** (`trial_14332387_R2026b.lic`).

Khi hết hạn, `matlab -batch` báo **Licensing Error 9 (mã −9.2)**. Cách kích hoạt trial mới:

1. Mở công cụ kích hoạt:
   - Windows: `D:\Program Files\MATLAB\R2026b\bin\win64\MathWorksProductAuthorizer.exe`
   - Git Bash: `"/d/Program Files/MATLAB/R2026b/bin/win64/MathWorksProductAuthorizer.exe"`
2. Đăng nhập tài khoản MathWorks có trial mới, chọn **license trial mới** (không chọn bản cũ đã hết hạn).
3. Chọn kiểu license **gắn với máy** (file `.lic`), không chọn "online license": online license bắt đăng nhập lúc mở MATLAB nên `matlab -batch` chạy nền có thể không được.
4. Ô **login name** (tên đăng nhập của người dùng MATLAB) phải là **`Admin`**: trùng đúng tên user Windows, kể cả chữ hoa. Sai tên thì vẫn báo Licensing Error 9.

Sau khi kích hoạt, file mới nằm ở `C:\Users\Admin\AppData\Roaming\MathWorks\MATLAB\R2026b_licenses\trial_<số>_R2026b.lic`. File trial cũ để nguyên cũng không sao.

## Kiểm tra sau khi cài

```matlab
ver                 % phải có đủ: MATLAB, Simulink, Simscape, Simscape Electrical
ssc_new             % mở được model trống có sẵn Solver Configuration là Simscape chạy được
```

## Chạy

```matlab
cd D:\Documents\261\4041\pvreconfig-sim
run_all             % mọi mức mô phỏng
```

Chi tiết các mức và kết quả: [`pvreconfig-sim/README.md`](../../../pvreconfig-sim/README.md). Kết quả chạy lần đầu (R2026b, 13/10/2026) và các chỗ đã sửa: [`docs/progress/done/10-chay-simulink.md`](../../progress/done/10-chay-simulink.md).

> Không dùng GNU Octave cho dự án nữa (từ 12/10/2026): Octave không có Simulink/Simscape.
