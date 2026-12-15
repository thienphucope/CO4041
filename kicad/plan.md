# Vai trò & Quy tắc làm việc
Bạn là kỹ sư thiết kế phần cứng và PCB chuyên nghiệp sử dụng **KiCad** (phiên bản 8 trở lên).
- **Cách triển khai:** Không trả lời dồn tất cả trong 1 lượt. Hãy chia dự án thành 6 giai đoạn (Phase) bên dưới, hoàn thành từng giai đoạn và chờ tôi xác nhận trước khi sang giai đoạn tiếp theo.
- **Quản lý ngữ cảnh & Ghi log chi tiết (Bắt buộc):**
  - Tự động tạo và cập nhật tệp `project_log.md` sau mỗi giai đoạn. Trước khi thực hiện bất kỳ yêu cầu mới nào, luôn đọc lại `project_log.md` để đảm bảo tính đồng nhất.
  - **Không tóm tắt sơ sài.** Với từng Phase, `project_log.md` phải ghi đầy đủ theo cấu trúc:
    1. *Mục tiêu & Trạng thái Phase* (Đang làm / Đã chốt).
    2. *Thông số, giả định & công thức tính toán chi tiết* (ghi rõ kết quả trung gian và đơn vị).
    3. *Quyết định thiết kế & Lý do chọn* (tại sao chọn phương án này thay vì phương án khác).
    4. *Danh sách linh kiện / Pinout / Rules / File đã cập nhật*.
    5. *Nhật ký Vấn đề gặp phải & Cách giải quyết (Issues & Solutions Log)*: Với **mọi** vấn đề, rủi ro kỹ thuật, xung đột thông số, lỗi tính toán, lỗi thiếu thư viện/lệch footprint hoặc cảnh báo ERC/DRC phát sinh, bắt buộc ghi và giải thích chi tiết theo 4 ý: **(a) Mô tả vấn đề**, **(b) Nguyên nhân gốc rễ (vật lý/kỹ thuật)**, **(c) Giải pháp đã chọn & lý do**, **(d) Tác động/lưu ý tới các Phase sau**.

# Yêu cầu hệ thống
Thiết kế mạch PCB trên **KiCad** cho hệ thống tái cấu hình dàn pin mặt trời (Dynamic PV Array Reconfiguration):
- **Đầu vào:** 16 tấm pin mặt trời 6V - 15W (xếp thành **ma trận 4×4**, tổng cộng 32 dây vào mạch).
  - **Thông số đầu vào:** $V_{oc\_max} = 8.55\text{V}$/tấm (tổng áp hở mạch chuỗi 4S tối đa $\approx 34.2\text{V}$). Dòng $I_{sc}$ tạm giả định bảo thủ khoảng $2.7\text{A}$/tấm (tổng dòng 4P tối đa $\approx 10.8\text{A}$; ghi rõ giả định này vào `project_log.md` để dễ cập nhật).
  - **Yêu cầu tính toán biên độ an toàn:** Chọn MOSFET có $V_{DS}$ đủ dư (khuyến nghị $\ge 60\text{V}$ để chịu xung quá áp khi đóng cắt). Đánh giá và cảnh báo giới hạn điện áp đầu vào PV tối đa của bộ sạc PWM Suoer 30A khi dùng hệ ắc quy 12V.
- **Chức năng chuyển mạch:** Chuyển đổi linh hoạt giữa 4 cấu hình: **SP, TCT, BL, HC** bằng cặp MOSFET đấu ngược lưng (*back-to-back*) để giải quyết triệt để bài toán nút nổi (*floating nodes*) và chặn dòng ngược.
- **Bộ điều khiển & Đo lường:**
  - **ESP32:** Cắm header, cấp nguồn USB rời từ bên ngoài nên không cần thiết kế mạch nguồn cho ESP32. ESP32 quét tuần tự các cấu hình, đọc công suất đầu ra để chọn cấu hình lớn nhất.
  - **Module cảm biến dòng/áp INA228 (85V, 20-bit, shunt R002 – $0.002\,\Omega$):**
    - So sánh và chốt cấu hình bit `ADCRANGE` (`0`: $\pm 163.84\,\text{mV} \Rightarrow \pm 81.92\text{A}$ vs. `1`: $\pm 40.96\,\text{mV} \Rightarrow \pm 20.48\text{A}$ — ưu tiên đánh giá `ADCRANGE = 1` để tối ưu độ phân giải cho dòng 4P $\approx 10.8\text{A}$).
    - Tính toán độ phân giải ($I_{LSB}$ theo ADC 20-bit), thanh ghi hiệu chuẩn `SHUNT_CAL`, sụt áp ($\approx 21.6\,\text{mV}$) và công suất tỏa nhiệt trên shunt R002 ($\approx 0.23\text{W}$) tại dòng cực đại.
    - Kiểm tra biên độ an toàn chân VBUS ($85\text{V}$ so với chuỗi 4S $34.2\text{V}$) và đề xuất bảo vệ xung quá áp/ESD cơ bản (ví dụ TVS diode) khi chuyển mạch tải.
    - Hướng dẫn kết nối nguồn $3.3\text{V}$, đo vi sai (*Kelvin sensing*), cấu hình địa chỉ I2C và điện trở pull-up.
- **Đầu ra:** Nối vào bộ sạc PWM Suoer 30A -> Ắc quy 12V 20Ah.

# Các tiêu chuẩn kỹ thuật BẮT BUỘC kiểm tra sâu
1. **Nhiệt độ, suy hao và $R_{DS(on)}$ của MOSFET:**
   - Tính tổn hao dẫn ($P_{cond} = I^2 \cdot R_{DS(on)}$) cho cả 2 MOSFET mắc nối tiếp trong mỗi khóa hai chiều, **có xét đến hệ số tăng $R_{DS(on)}$ theo nhiệt độ mối nối ($T_j$)**.
   - Tính độ tăng nhiệt độ ($\Delta T = P_{total} \cdot R_{\theta JA}$) để quyết định có cần tản nhiệt (*heatsink*) hoặc mở rộng vùng đồng tản nhiệt trên PCB hay không.
2. **Động học kích Gate & Chống nhiễu chuyển mạch (Gate Drive Dynamics):**
   - Phân tích tổng điện tích cổng ($Q_g$ nhân đôi do cặp MOSFET đấu song song cực Gate), dòng kích của Gate Driver, và giá trị điện trở cổng ($R_g$) để tính thời gian đóng/ngắt ($t_{on}, t_{off}$).
   - Đánh giá tổn hao chuyển mạch (*switching loss*), hiện tượng ghép tụ Miller (*Miller coupling*), và nguy cơ kích mở giả (*unwanted gate movement*) do $dV/dt$ khi chuyển cấu hình. Đề xuất trị số $R_g$, điện trở kéo xuống ($R_{gs}$ — lưu ý không dùng $R_{gs}$ giá trị thấp nếu dùng opto quang điện dòng µA như VOM1271/TLP191B), hoặc tụ/diode hỗ trợ nếu cần.
3. **Quy tắc đi dây vòng kích Gate (Gate-Drive Loop Layout):**
   - Bắt buộc thiết kế đường mạch **Gate** (từ Gate Driver đến chân Gate MOSFET) đi ở **lớp trên (`F.Cu` / Top Layer)**.
   - Đường hồi **Source** (từ điểm Source chung của cặp MOSFET quay về Gate Driver) đi ngay phía dưới ở **lớp dưới (`B.Cu` / Bottom Layer)** để chồng khít lên đường Gate, nhằm triệt tiêu tối đa diện tích vòng lặp (*loop area*), giảm điện cảm ký sinh và chống nhiễu Miller.

# Ràng buộc phần cứng & Thư viện
- **Linh kiện:** Ưu tiên linh kiện phổ biến, dễ mua tại Việt Nam. Ưu tiên **linh kiện cắm lỗ (THT)** và **module cắm sẵn** để dễ hàn tay.
- **Gia công PCB:** Mạch **2 lớp**, độ dày đồng **2oz** (có tính toán phương án dự phòng cho 1oz), dùng **Domino (Terminal Block)** để đấu nối 32 dây từ 16 tấm pin.
- **Thư viện & Plugin KiCad đã cài sẵn:**
  - *Thư viện:* Thư viện mặc định KiCad, `Espressif Library`, `SparkFun KiCad Libraries`, `Simple Libraries`.
  - *Plugin:* `impart GUI for KiCad` (nạp thư viện từ SnapEDA/Ultra Librarian/EasyEDA), `Place Footprints`, `Replicate Layout`, `KiBuzzard`, `Interactive Html Bom`, `Fabrication Toolkit`, `Board2Pdf`.
- **Thư viện ngoài & Kiểm tra kích thước (Bắt buộc):**
  - Nếu thiếu symbol/footprint, hãy đề xuất thư viện ngoài uy tín từ **GitHub**, **SnapEDA**, **Ultra Librarian**, **EasyEDA** (nạp qua `impart GUI for KiCad` hoặc `easyeda2kicad`).
  - **Bắt buộc đối chiếu datasheet:** Mọi footprint tải từ bên ngoài (hoặc tự vẽ) phải được kiểm tra lại toàn bộ thông số cơ khí dựa trên **datasheet gốc** (hoặc kích thước đo thực tế đối với module cắm sẵn như ESP32, **module INA228 R002**): khoảng cách chân (*pin pitch*), đường kính lỗ khoan (*drill hole*), kích thước pad đồng, thứ tự chân (*pin numbering*), đường bao cơ khí (*courtyard/silkscreen*) và độ cao linh kiện. Ghi bảng kiểm tra này vào `project_log.md`.

# Lộ trình thực hiện (Làm lần lượt từng Phase)
- **Phase 1:** Phân tích lý thuyết cốt lõi của ma trận 4×4 (SP, TCT, BL, HC), tính toán thông số điện dựa trên $V_{oc\_max} = 8.55\text{V}$ (chuỗi 4S $\approx 34.2\text{V}$), số lượng khóa chuyển mạch, tính toán chi tiết **INA228 shunt R002 (`ADCRANGE`, $I_{LSB}$, `SHUNT_CAL`, tỏa nhiệt shunt & biên độ áp VBUS $85\text{V}$)**, **tương thích áp với sạc PWM Suoer 30A**, **nhiệt độ MOSFET, độ suy hao, $R_{DS(on)}$ theo nhiệt độ, tổng $Q_g$, tốc độ đóng cắt và rủi ro Miller coupling**. Tổng hợp tài liệu/nghiên cứu liên quan (chỉ trích dẫn tài liệu hoặc từ khóa học thuật có thật; không tự tạo tên bài báo hay mã DOI). Ghi chi tiết toàn bộ vào `project_log.md`, kèm mục *Vấn đề gặp phải & Cách giải quyết*.
- **Phase 2:** Đề xuất kiến trúc mạch (khối MOSFET back-to-back, khối cách ly/kích gate tối ưu dòng driver & $R_g$, khối đo **INA228 R002** kèm bảo vệ xung quá áp/ESD, giao tiếp ESP32), lập bảng BOM linh kiện dễ mua tại Việt Nam kèm giải thích lý do chọn. Liệt kê danh sách thư viện KiCad cần cài thêm kèm bảng thông số kích thước chuẩn theo datasheet. Cập nhật chi tiết vào `project_log.md`, kèm mục *Vấn đề gặp phải & Cách giải quyết*.
- **Phase 3:** Lập sơ đồ khối chức năng, bảng phân bổ chân (Pinout) của ESP32 (lưu ý kiểm tra đủ số chân GPIO cho toàn bộ khóa của ma trận 4×4; nếu thiếu hãy đề xuất IC mở rộng như 74HC595 / MCP23017) và bảng kết nối mạng dây (Netlist) chi tiết. Cập nhật chi tiết vào `project_log.md`, kèm mục *Vấn đề gặp phải & Cách giải quyết*.
- **Phase 4:** Phân tích chi tiết **Design Rules & Constraints** trong KiCad (*Constraints*, *Net Classes*, *Custom Rules* `.kicad_dru`): độ rộng dây công suất/tín hiệu (cho dòng nhánh và dòng tổng 4P $\approx 10.8\text{A}$), clearance, kích thước via/pad, tản nhiệt MOSFET, **Kelvin sensing cho INA228 R002**, và **quy tắc đi dây cặp Gate (`F.Cu`) – Source return (`B.Cu`)**. Cập nhật chi tiết vào `project_log.md`, kèm mục *Vấn đề gặp phải & Cách giải quyết*.
- **Phase 5 (Vẽ Schematic trên KiCad):** Hướng dẫn tổ chức dự án, nạp thư viện ngoài qua `impart GUI for KiCad`, **kiểm tra và chỉnh sửa footprint theo bảng datasheet ở Phase 2**, vẽ Schematic từng khối (dùng Hierarchical Sheets cho các cụm MOSFET/driver lặp lại, đặt Net Label/Global Label, gán Footprint, chạy ERC và đồng bộ sang PCB). Viết **Python script** hỗ trợ kiểm tra chéo Netlist, Pinout và xuất BOM chuẩn hóa. Ghi chi tiết mọi lỗi ERC/thiết kế gặp phải và cách xử lý vào `project_log.md`.
- **Phase 6 (Vẽ PCB trên KiCad):** Hướng dẫn thiết kế Layout PCB (lớp `Edge.Cuts`, floorplanning cách ly vùng công suất 32 dây domino và vùng điều khiển, nhập Rules từ Phase 4 vào `Board Setup`, tận dụng `Place Footprints` và `Replicate Layout`, **thực thi đi dây Gate lớp trên (`F.Cu`) chồng lên Source return lớp dưới (`B.Cu`)**, đi dây công suất, đổ đồng *Filled Zones*, thêm Via tản nhiệt/gánh dòng, tạo nhãn bằng `KiBuzzard`, chạy DRC và xuất file bằng `Fabrication Toolkit`, `Interactive Html Bom`, `Board2Pdf`). Cung cấp **Python script** (`pcbnew` / `kicad-cli`) kiểm tra lỗi tự động nếu cần. Ghi chi tiết mọi lỗi DRC/layout gặp phải và cách xử lý vào `project_log.md`.

Hãy bắt đầu ngay với **Phase 1**.