# Hướng dẫn Chạy 4 File Mô phỏng LTspice (`simulation/`)

> **Lưu ý quan trọng:** Mở trực tiếp các file `.asc` trong chính thư mục này để LTspice tự động nhận các symbol cục bộ (`VOM1271.asy`, `VOM1271_miller.asy`, `TVS_1P5KE43A.asy`) và các thư viện `.lib` (`stp55nf06l.lib`, `VOM1271.lib`, `VOM1271_miller.lib`, `1.5KE43A.lib`).
>
> Nếu LTspice 24 hiện cảnh báo nhỏ về dòng `.backanno` trong `VOM1271.lib` gốc của Vishay, chỉ cần mở `VOM1271.lib` bằng Notepad và đổi `.backanno` thành `*.backanno`.

---

## 1. `01_back2back_vs_single_leakage.asc` — Khối 1: Back-to-Back MOSFET vs. MOSFET đơn (Dòng rò & Nút nổi)

- **Kịch bản 4 giai đoạn (0 → 80 ms):**
  - `0 – 20 ms`: **OFF**, `N1 = 25.65 V`, `N2 = 0 V` ($\Delta V = +25.65\text{ V}$) → cả hai đều chặn.
  - `20 – 40 ms`: **OFF đảo chiều**, `N1 = 0 V`, `N2 = 25.65 V` ($\Delta V = -25.65\text{ V}$) → **kiểm chứng dòng rò body diode!**
  - `40 – 60 ms`: **ON nút nổi** (`CTRL_3V3 = 3.2 V`), `N1 = 25.65 V`, `N2 = 15.25 V` → dẫn $+5.2\text{ A}$.
  - `60 – 80 ms`: **ON đảo chiều**, `N1 = 15.25 V`, `N2 = 25.65 V` → dẫn đối xứng $-5.2\text{ A}$ (*3rd-quadrant*).
- **Tín hiệu cần Plot & Kết quả kỳ vọng:**
  1. **So sánh dòng rò:** `I(R_PV1_B2B)` vs. `I(R_PV1_SGL)` → đoạn `20–40 ms`, MOSFET đơn phun dòng rò ngược **$\sim 12\text{ A}$** qua body diode trong khi Back-to-Back giữ **$0\text{ A}$**!
  2. **Kiểm chứng nút nổi & $V_{GS} \le 16\text{ V}$:** Plot `V(SRC_B2B)` (đoạn `0–40 ms` bám $\min(V_{N1}, V_{N2}) \approx 0\text{ V}$), `V(G_B2B)` (lúc ON vọt lên **$\sim 28.5\text{ V}$** so với GND), và `V(G_B2B)-V(SRC_B2B)` (luôn ghim ở **$+8.4\text{ V} \ll 16\text{ V}$**).
  3. **Kiểm chứng sụt áp ON:** Plot `V(D1_B2B)-V(D2_B2B)` đoạn `40–80 ms` ($\approx \pm 0.25\text{--}0.3\text{ V} \ll 0.7\text{ V}$).

---

## 2. `02_suoer_pwm_spike_and_tvs.asc` — Khối 2: Gai điện áp $L_{\text{wire}} \cdot \frac{di}{dt}$ khi Suoer đóng/ngắt (Có vs. Không có TVS `1.5KE43A`)

- **Thiết lập:** Kiến trúc **Dương chung (`PV+ ≡ BAT+ = +13.5 V`)**, MOSFET Suoer lý tưởng `Q_SUOER_IDEAL` băm xung $1\text{ kHz}$ (cắt dòng $\sim 10\text{ A}$ trong $2\,\mu\text{s}$), điện cảm dây $L_{\text{wire}} = 4\,\mu\text{H}$, tụ ký sinh $C_{\text{par}} = 100\text{ nF}$, shunt `R015` ($0.015\,\Omega$).
- **Tín hiệu cần Plot & Kết quả kỳ vọng:**
  1. **So sánh gai áp (quan trọng nhất):** Plot `V(PV_POS_NO)-V(PV_NEG_NO)` vs. `V(PV_POS_TVS)-V(PV_NEG_TVS)` → **Không TVS** vọt lên **$\sim 80\text{--}90\text{ V}$** (vượt xa định mức $60\text{ V}$ MOSFET và $85\text{ V}$ INA228); **Có TVS `1.5KE43A`** bị ghim gọn ở **$\approx 49.5\text{ V} < 60\text{ V}$**!
  2. **Kiểm chứng Common-Mode Dương chung:** Plot `V(PV_NEG_TVS)` (so với `BAT- = 0V`) → thấy rõ sóng vuông nhảy từ **$0\text{ V}$ xuống $-20.7\text{ V}$** mỗi chu kỳ PWM!
  3. **Kiểm chứng công suất TVS & Shunt R015:**
     - Nhấn `Alt + Click` vào `TVS1` để vẽ công suất tức thời $P(\text{TVS1})$, sau đó `Ctrl + Click` lên tên đồ thị để đọc **công suất trung bình** ($\approx 0.35\text{--}0.5\text{ W}$ ở $1\text{ kHz}$ → rất mát!).
     - Plot `V(PV_POS_TVS)-V(BAT_POS_TVS)` để xem sụt áp shunt `R015` ($\approx 150\text{ mV}$ @ $10\text{ A}$, `Alt+Click` vào `R_SHUNT_TVS` để xem $P_{\text{shunt}} \approx 1.5\text{ W}$).
  4. **Thử hiệu quả xoắn đôi dây (`twisted pair`):** Bỏ dấu `*` ở dòng `*.step param Lwire list 1u 2u 4u 6u` rồi chạy lại để thấy giảm $L_{\text{wire}}$ làm giảm gai áp mạnh ra sao.

---

## 3. `03_miller_coupling_mitigation.asc` — Khối 3 (Bản tối ưu V2): Nhiễu Miller Coupling khi OFF (Không vs. Có triệt tiêu)

- **Thiết lập:** Hệ quy chiếu cục bộ `SRC = 0 V` (nên `V(G1_NO)` và `V(G1_OK)` chính là điện áp $V_{GS1}$ trực tiếp!), dùng `VOM1271_miller` (`Roff = 20 kΩ`), `D2 = +15 V` (phản ánh `Q2` phân cực ngược thực tế), còn `D1` chịu sườn xung nhanh $0 \rightarrow 34.2\text{ V}$ trong $100\text{ ns}$:
  - **Nhánh A (Không chống):** không $C_{gs}$, $R_g = 0.1\,\Omega$, $L_{\text{loop}} = 50\text{ nH}$.
  - **Nhánh B (Tối ưu V2):** $C_{gs1} = C_{gs2} = 4.7\text{ nF}$ **đặt trực tiếp sát từng chân `G–S` (sau $R_g$)**, $R_{g1} = R_{g2} = 33\,\Omega$ ($\zeta = 3.04$), $L_{\text{loop}} = 5\text{ nH}$.
- **Tín hiệu cần Plot & Kết quả kỳ vọng (zoom vào đoạn `9.8 µs – 13 µs`):**
  1. **So sánh trực tiếp $V_{GS1}$:** Plot `V(G1_NO)` vs. `V(G1_OK)` → Nhánh A vọt vượt ngưỡng $V_{GS(th)} > 1.7\text{ V}$ kèm **sóng ringing ~17 MHz**, còn Nhánh B phẳng lì **$< 0.5\text{ V}$** ($\ll 0.8\text{ V}$ nóng), triệt sạch dao động!
  2. **So sánh dòng rò mở giả:** Plot `I(R_LD_NO)` vs. `I(R_LD_OK)` để thấy rõ dòng kích mở giả ở Nhánh A bị triệt tiêu hoàn toàn ở Nhánh B.

---

## 4. `04_extra_checks_ton_Rgs_LED.asc` — Khối 4: Kiểm chứng Mở rộng (`t_on`/`E_on` SOA, Tác hại `R_gs`, LED Song song vs. Nối tiếp)

- **4A — Thời gian đóng $t_{on}$ & Năng lượng chuyển mạch $E_{on}$ (SOA) ở $25.65\text{ V} / 5.4\text{ A}$:**
  - Plot `V(G_4A)-V(SRC_4A)` và `I(R_LOAD_5A4)` (tự động quét 2 đường: `Cgs_val = 1p` không tụ vs. `4.7n` có tụ chống Miller).
  - Nhấn `Alt + Click` vào `Q1_4A` để vẽ công suất chuyển mạch, rồi `Ctrl + Click` lên tên biểu thức (trong cửa sổ zoom đoạn chuyển mạch) để đọc trực tiếp **năng lượng $E_{on}$** ($\ll 300\text{ mJ}$ của `STP55NF06L`).
- **4B — Chứng minh tác hại của điện trở kéo xuống $R_{gs}$:**
  - Plot cùng lúc `V(VG_NO_RGS)`, `V(VG_100K)`, `V(VG_10K)` → thấy ngay $R_{gs}=10\text{ k}\Omega$ kéo tụt áp xuống **$0.15\text{ V}$**, $100\text{ k}\Omega$ xuống **$1.5\text{ V}$** (MOSFET chết đứng không mở được!), chỉ khi loại bỏ $R_{gs}$ mới đạt đủ **$8.4\text{ V}$**.
- **4C — So sánh LED báo mắc Song song vs. Nối tiếp ở `3.2 V`:**
  - Plot `I(R_LED_PAR)`, `I(R_STAT_1K)` vs. `I(R_LED_SER)` và `V(VOC_PAR)` vs. `V(VOC_SER)` → thấy ngay mắc song song giữ đúng $I_F \approx 10\text{ mA}$, $I_{\text{stat}} \approx 1.2\text{ mA}$, $V_{OC} \approx 8.4\text{ V}$, còn mắc nối tiếp bị sụt áp làm `VOM1271` suy giảm nghiêm trọng!
