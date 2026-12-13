# Kết quả Phase 1 của PCB 4 × 4

**13/12/2026 · Đã hoàn tất phần tính toán và mô phỏng. Chưa đủ dữ liệu để duyệt sạc thật hoặc đặt bo.** Đề xuất thử khối đo và một khóa trên bàn trước. Giữ riêng ba quyết định cần bằng chứng thực tế gồm giới hạn sạc bình, phối hợp bảo vệ và khả năng đo dưới PWM.

| Kết quả để nhóm xem xét | Căn cứ |
|---|---|
| Tách GND_USB khỏi PV−. Thử Mornsun có ổn áp 3,3 V và ISO1640. | [Số đo thông mạch](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer), [dòng và mức logic](4x4-nguon-do.md) |
| Một VOM1271T qua đệm DMN2056U cho hai CSD18533KCS. Kiểm cả hai chiều. | [Kích gate](4x4-kich-gate.md), [ba ca thử](4x4-ca-thu.md#thử-khóa-theo-hai-chiều) |
| STPS10L60D cần thử tản nhiệt riêng và theo cụm. Không mặc định 16 diode TO-220 trần chịu được mọi mã. | [Nhiệt đồng thời](#nhiệt-đồng-thời) |
| Loại 1.5KE36A khỏi đường PV. Chưa có TVS trong nhóm đã rà bảo đảm kẹp dưới 50 V. Cầu chì tổng không xử lý được mọi sự cố. | [Bảo vệ](#tvs-và-xung-chuyển-mạch) |
| Đọc công suất INA228 để đối chiếu, dùng tích phân V và I đồng thời làm chuẩn. | [Phép đo PWM](#đo-công-suất-dưới-pwm) |

## Điều kiện ghép Suoer và bình

[Catalogue Suoer 2021, bảng ST-S trang 20](https://www.chinasuoer.com/upload/soft/2021A%20Suoer%20Solar%20Catalogue%20For%20Spring.pdf#page=20) ghi đầu vào dưới 50 V, ST-S1230 định mức 30 A, gợi ý tấm 300 W/18 V và bình 100–150 Ah cho hệ 12 V. [Catalogue 2023 trang 13](https://chinasuoer.com/upload/soft/2023%20catalogue/2023-New-Inverter-Charger-catalogue.pdf#page=13) cũng có bảng ST-S. Dàn 4S4P là 240 W theo nhãn, Vmp danh định 24 V, [đỉnh nóng suy từ một tấm](../../panel-characteristics/tam-1/2026-12-09/tom-tat.md) khoảng 18,7–21,6 V cho 4S. Cần đối chiếu đúng phiên bản sạc. Không dùng 18 V khuyến nghị làm trần Voc.

[Ảnh mặt trước](../info/images/charger.jpg) ghi B01 chì 14,3 V. [XUPAI Việt Nam](https://xupai.vn/san-pham/ac-quy-super-30-6-dzf-20/) xác nhận SUPER-30 6-DZF-20 là 12 V, 20 Ah. [Ảnh đã lưu](../info/images/pin.jpg) là ảnh gian hàng. Chưa thấy dòng nạp tối đa, điện áp nạp theo nhiệt độ và điều kiện dùng một bình ở chế độ này. Bình nhỏ hơn dải khuyến nghị của Suoer. Dòng 30 A của bộ sạc không xác định dòng mà bình chấp nhận.

- **Trường hợp PWM dẫn liên tục, tải phụ nhỏ** — Tại 12,5 V, mô hình nóng cho tới 7,15 A phía PV, mô hình NOCT tới 10,89 A. Nếu dòng tương đương đi vào bình 20 Ah thì lần lượt khoảng 0,36C và 0,54C. Đây là tình huống cần kiểm, chưa có dòng đo tại BAT. Không lấy 5–6 A từ quy tắc chung làm thông số XUPAI.
- **Trước khi ghép đủ dàn** — Cần tài liệu đúng mẫu về dòng nạp, điện áp hấp thụ, duy trì và nhiệt độ. Đối chiếu với đặc tuyến B01, kiểm giới hạn dòng độc lập với phần mềm, đo dòng riêng tại bình ở tải nhỏ nhất. Nếu không chứng minh được khả năng giới hạn đúng mức, dùng bộ sạc có giới hạn phù hợp hoặc đổi bình theo thiết kế đã kiểm. Khi đổi sạc phải kiểm lại hai miền mass, chế độ PWM và mô hình gain.
- **Trong lúc chưa có nhãn** — Dùng nguồn bàn giới hạn dòng cho mẫu thử. Dùng tải điện tử phù hợp để kiểm tĩnh phía PV ở 12,5 / 13 / 14,3 V khi đã kiểm bảo vệ. Không dùng bình để thử ngắn mạch, không dựa vào tải LOAD để khống chế dòng nạp. Mở cả chín khóa chỉ đưa dàn về SP, vẫn có đường cấp ra.

## Dự phòng điện áp và dòng

Đã giải hở mạch SP với [mô hình một diode](../../pvreconfig-sim/grid/stress_inputs_4x4.m), đặt Voc 8,55 V tại 25 °C, chiếu đều 1000 W/m², thay nhiệt độ cell. Nhiệt độ lúc đo 8,55 V chưa xác định. Đây là kiểm tra độ nhạy. Cột cộng 5% là giả định thử sai khác tấm, không phải dung sai TEKI.

| Nhiệt độ cell | Voc 4S (V) | Cộng 5% (V) |
|---:|---:|---:|
| 25 °C | 34,20 | 35,91 |
| 15 °C | 35,01 | 36,76 |
| 10 °C | 35,41 | 37,18 |
| 5 °C | 35,81 | 37,60 |
| 0 °C | 36,20 | 38,02 |
| −10 °C | 37,00 | 38,85 |

Dùng **38,85 V** để sàng lọc linh kiện cho đến khi có Voc lạnh, nhiệt độ và độ phân tán của các tấm thực. So với 50 V còn 11,15 V cho sai khác chưa mô hình hóa và xung. Không lấy chênh lệch này làm khả năng chịu xung của Suoer. Nếu nhãn đúng phiên bản cho giới hạn thấp hơn, tính lại trước khi nối.

[Quét tham chiếu](../../pvreconfig-sim/results/stress_4x4.csv) cho dòng ngắn mạch dàn tới 10,996 A. Thử độ nhạy **+25%** cho từng mốc độc lập để kiểm thiết kế. Cách này không mô phỏng lại bóng che và không thay cho tính dòng sự cố.

| Đường | Mốc tĩnh | Mốc thử thiết kế | Tổn hao cần xét |
|---|---:|---:|---|
| Bus, shunt 5 mΩ | 11 A | 13,75 A | 68,75 mV, 0,945 W tại shunt. Kiểm nhiệt đồng và giảm công suất R005 3 W. |
| Khóa hai chiều | 5,50 A | 6,875 A | 1,134 W cả cặp ở 24 mΩ, chưa cộng chuyển mạch. |
| Bypass | 5,42 A | 6,775 A | 3,49 W theo công thức ST với dòng liên tục, xem phần nhiệt. |

**Ước sụt áp đồng** — Giả sử điện trở suất đồng nóng 2,1 × 10⁻⁸ Ω·m và chiều dày hữu hiệu 70 µm. Một đoạn bus 100 mm rộng 5 mm có R ≈ 6 mΩ, sụt 82,5 mV và tỏa 1,13 W ở 13,75 A. Rộng 10 mm giảm còn 41,3 mV và 0,57 W. Đoạn khóa 30 mm rộng 3 mm sụt 20,6 mV và tỏa 0,142 W ở 6,875 A. Đồng 35 µm cần rộng gấp đôi để giữ R. Tính riêng đường về, chỗ thắt, via, cọc và tiếp xúc. Đây là mốc so sánh cho Phase 4, chưa chứng minh nhiệt độ đường mạch.

## TVS và xung chuyển mạch

Theo [Vishay 1.5KE, trang 2](https://www.vishay.com/docs/88301/15ke.pdf#page=2), so ở điều kiện thử của hãng. VRWM là áp làm việc liên tục, VBR đo tại 1 mA, VC là áp kẹp tối đa tại dòng xung IPP tương ứng.

| Mã | VRWM (V) | VBR (V) | VC (V) tại IPP (A) | Kết quả |
|---|---:|---:|---:|---|
| 1.5KE36A | 30,8 | 34,2–37,8 | 49,9 tại 30,1 | Loại, VRWM dưới 34,2 V. |
| 1.5KE39A | 33,3 | 37,1–41,0 | 53,9 tại 27,8 | Loại ngay ở 34,2 V. |
| 1.5KE43A | 36,8 | 40,9–45,2 | 59,3 tại 25,3 | Thiếu biên lạnh. |
| 1.5KE47A | 40,2 | 44,7–49,4 | 64,8 tại 23,1 | Còn 1,35 V so với 38,85 V. Chỉ xét làm mẫu thử trên bàn. |
| 1.5KE51A | 43,6 | 48,5–53,6 | 70,1 tại 21,4 | VBR cao nhất đã vượt 50 V. |

Với 47A, nội suy thô từ VBR cao nhất đến VC cho độ dốc (64,8 − 49,4) / 23,1 ≈ 0,67 Ω. Nếu xung qua TVS đạt 11 A thì phép tính này cho khoảng 56,7 V trước khi cộng cảm kháng dây. Dòng bus không mặc nhiên là dòng xung TVS. Không dùng đường nội suy để đảm bảo áp kẹp. Công suất 1.500 W của hãng áp dụng cho dạng xung 10/1000 µs có điều kiện.

**Rà xung theo hai vị trí** — Tại đầu vào Suoer đo áp PV+ so với PV− ngay cọc. Tại khóa đo VDS từng con và VGS so với source riêng. [Ứng suất khóa mở tĩnh](4x4-stress.md) tới 17,10 V. TVS ngang bus không bảo đảm VDS cục bộ dưới 60 V. Không dùng chung một phép so áp cho hai vị trí.

| Kịch bản cảm dây giả định, ΔI = 11 A | ΔV = L × ΔI / Δt | Năng lượng ban đầu L × I² / 2 |
|---|---:|---:|
| 1 µH, 10 µs | 1,1 V | 60,5 µJ |
| 5 µH, 10 µs | 5,5 V | 302,5 µJ |
| 5 µH, 1 µs | 55 V | 302,5 µJ |

Các số trên minh họa độ nhạy, không phải xung đo được. Tính riêng ở khóa với dòng và vòng dây thực, ví dụ 1 µH, 5,5 A trong 1 µs cho 5,5 V và 15,1 µJ. Tại cả hai vị trí cần dạng sóng, tần số lặp, nhiệt độ, sai số đo và năng lượng ∫v·i dt. [ST AN316](https://www.st.com/resource/en/application_note/an316-tvs-clamping-protection-mode-stmicroelectronics.pdf) hướng dẫn chọn TVS theo xung thực. Ưu tiên giảm vòng dây và đo lại, xét mạng dập dao động tại nơi phát xung. Nếu chưa chứng minh áp đỉnh kể cả sai số dưới giới hạn, dừng ghép sạc và đổi giải pháp bảo vệ hoặc bộ sạc.

## Cầu chì và cách ngắt

[Littelfuse MINI 997, trang 1–3](https://www.littelfuse.com/assetdocs/littelfuse-datasheet-997-mini58v?assetguid=f4bf5724-5a40-4a44-8f08-c52ae959a5ef) là dòng 58 V DC, khả năng cắt 1.000 A tại 58 V DC. So hai cỡ để kiểm lựa chọn F1 trên PV+, chưa phê duyệt mã hoặc đế.

| Mã | Tải cho phép điển hình ở 60 °C | Dòng 135% / thời gian mở | Dòng 200% / thời gian mở |
|---|---:|---:|---:|
| 0997015, 15 A | 12 A | 20,25 A / 0,75–600 s | 30 A / 0,15–5 s |
| 0997020, 20 A | 15 A | 27 A / 0,75–600 s | 40 A / 0,15–5 s |

- 15 A có thể mang mốc 11 A theo bảng điển hình nhưng không đủ cho dự trù 13,75 A ở 60 °C. Chỉ xét 20 A nếu dây, đồng, đế, cọc và shunt chịu được cả tải liên tục và năng lượng trước khi đứt. Ví dụ 40 A qua R005 gây 8 W, có thể tới 40 J trong 5 s nếu dòng giữ nguyên. Chưa có đường quá tải xung của mã shunt. Không tăng F1 lên 20 A chỉ để tránh đứt.
- Với PV đơn độc, ngắn mạch khoảng 11 A không buộc cả hai cỡ trên ngắt. F1 chỉ có thể cắt khi nguồn sự cố cấp đủ dòng. Dòng ngược giữa các cột có thể không qua F1, và khi đóng khóa ngang thì sơ đồ không còn là bốn chuỗi độc lập. Kiểm dòng ngược và giới hạn cầu chì nối tiếp của TEKI, phân tích đứt dây, chập diode, khóa kẹt và chập TVS. Không áp thẳng quy tắc cầu chì chuỗi cố định cho mọi mã. Xem [hướng dẫn PV Eaton](https://www.eaton.com/content/dam/eaton/products/electrical-circuit-protection/fuses/technical-literature/bus-ele-an-10191-pv-app-guide.pdf).
- Bố trí khả năng ngắt DC riêng cho PV và bình, bảo vệ dây bình sát cực dương bằng cầu chì DC có khả năng cắt đủ dòng sự cố dự kiến tại bình. Kiểm đường hồi qua sạc chung dương ở cả trạng thái PWM. Không lấy F1 làm bảo vệ duy nhất cho bình hoặc bộ giới hạn dòng sạc. Cần xác minh điện áp DC của cả đế, dây, tiếp điểm, dòng sự cố và đặc tuyến thời gian theo [hướng dẫn Victron](https://www.victronenergy.com/media/pg/The_Wiring_Unlimited_book/en/dc-wiring.html).

## Nhiệt đồng thời

[Lượt MATLAB 353.280 điểm](../../pvreconfig-sim/results/candidate_4x4_heat.csv) cộng từng diode thuận, từng cặp khóa và R005 **trong cùng mã và cùng ca**. Chỉ xét điểm phát công suất của dàn khi PWM dẫn. Chưa cộng dây, cầu chì, dòng rò ngược, nguồn, LED, chuyển mạch và nhiệt lan giữa các linh kiện. Nhiệt độ diode là tham số chọn đường VF, chưa giải cân bằng nhiệt.

| Mô hình, VF và R cặp | Ca tại 12,5 V | Mã ví dụ | Số diode ≥ 0,5 W | Tổng diode | Diode + khóa + shunt |
|---|---|---:|---:|---:|---:|
| 25 °C, 25 °C / 18 mΩ | split-21 | 194 | 8 | 9,62 W | 10,16 W |
| NOCT, 25 °C / 18 mΩ | split-23 | 182 | 8 | 8,41 W | 8,84 W |
| NOCT, 125 °C / 24 mΩ | split-23 | 176 | 8 | 6,49 W | 6,95 W |
| NOCT, 25 °C / 18 mΩ, TCT | row-4 | 511 | 4 | 5,06 W | 5,65 W |
| Đường nóng 09/12, 25 °C / 18 mΩ | cheo | 230 | 0 | 1,75 W | 1,98 W |

Ở 25 °C, mã 3 trong tập tốt nhất với inv-21 cũng đạt 9,62 W trên diode. Quét ít mã vẫn cần thử nhiệt khi giữ mã lâu. Áp ngược diode lớn nhất trong lượt này 9,10 V, chưa gồm xung và hở mạch. [Cực đại từng diode](../../pvreconfig-sim/results/candidate_4x4_diode.csv) là ca khác, D22 tới 2,824 W. Giữ cả hai phép thử.

Theo [STPS10L60D](https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=2), RθJC = 1,6 °C/W, Tj tối đa 150 °C. Đặt mục tiêu Tj ≤ 125 °C, không khí tại tản nhiệt 55 °C, giả sử tiếp xúc vỏ–tản 1 °C/W. Mỗi tản riêng cần RθSA ≤ 70/P − 2,6. Khi có PWM, dùng cả IF trung bình và RMS trong P = 0,42 × IF(AV) + 0,014 × IF(RMS)².

| Mốc | P mỗi diode | RθSA tối đa |
|---|---:|---:|
| D22 theo mô phỏng | 2,824 W | 22,2 °C/W |
| 6,775 A liên tục theo công thức ST | 3,49 W | 17,5 °C/W |
| Thử nhạy với VF = 0,60 V tại 6,775 A | 4,065 W | 14,6 °C/W |

Thử [V5229W, 12,5 °C/W danh mục](https://www.digikey.vn/en/products/detail/assmann-wsw-components/V5229W/3511475) nếu đủ chỗ. Ước Tj = 55 + 4,065 × (1,6 + 1 + 12,5) ≈ 116 °C nếu đúng điều kiện. [HSS-B20-053H-01](https://www.sameskydevices.com/product/resource/hss-b20-053h-01.pdf) ghi 15,79 °C/W ở độ tăng 75 °C, không đủ biên ở mốc 4,065 W. Kiểm lại đường cong, hướng lắp, khoảng cách, đối lưu và tiếp xúc thật. Không nối các tab ở điện thế khác nhau qua tản, vít hay chân hàn. Nếu dùng chung tản có đệm cách điện, tính lại nhiệt trở tiếp xúc và tổng công suất thực trên từng tản.

**Nghiệm thu nhiệt** — Đo Tc từng vị trí nóng và nhiệt độ không khí cục bộ khi giữ ca D22, ca 8 diode, TCT và lúc quét. Tính Tj ≈ Tc + 1,6 × P ở trạng thái ổn định, cộng bất định đo. Với P = 4,065 W cần Tc dưới 118,5 °C trước trừ sai số. Dừng sớm nếu xu thế tăng sẽ vượt mục tiêu hoặc giới hạn linh kiện lân cận. Đánh giá cả kẹt mã và mất điều khiển. Không duyệt 16 tản chỉ qua thông số một chiếc ngoài không khí.

## Đo công suất dưới PWM

**Giá trị chuẩn là trung bình của tích tức thời.** Đo điện áp ngay đầu dàn so với PV−, dòng dương từ dàn qua R005 về bộ sạc. Dùng cùng điểm lấy VBUS phía dàn trước shunt cho các mã. Đo dòng bình bằng kênh riêng. Dùng thiết bị lấy mẫu đồng thời, [bù lệch thời gian hai đầu đo](https://download.tek.com/document/Accurate%20Current%20Measurements%20with%20an%20Oscilloscope%2051W_60171_2_HR_Letter.pdf#page=8) và [giữ cách ly khi đo](../progress/undone/03-xac-nhan-thong-so.md#bước-2--xác-minh-khi-pwm-hoạt-động).

1. **Hiệu chuẩn DC trước.** Sau khi kiểm nguồn, đọc lại ID, ADC_CONFIG và [SHUNT_CAL = 0x1000](4x4-plan.md#shunt-và-hiệu-chuẩn-ina228). Dùng dòng chuẩn giới hạn và đường Kelvin. Tại 0 / 1 / 5 / 10 A, kỳ vọng sụt 0 / 5 / 25 / 50 mV, CURRENT 0 / 16.000 / 80.000 / 160.000. Ở 13 V, 5 A, POWER kỳ vọng 325.000 bước. Kiểm điện áp độc lập bằng nguồn chuẩn trong dải cần đo. Đo cả khi nóng, kiểm offset, hệ số và phần dư. Chỉ nâng dòng khi đồ gá, đường dẫn và tải cho phép. Không dùng bình làm nguồn dòng chuẩn.
2. **Đặc trưng PWM.** Xác định tần số, duty, sườn, khoảng nghỉ và độ trôi bằng dạng sóng thực. Tăng tốc độ lấy mẫu và băng thông đến khi giá trị tích phân hội tụ trong sai số đặt ra. Chọn cửa sổ sau khi [khóa đã ổn định](4x4-kich-gate.md#điều-kiện-chuyển-sang-thử-cả-dàn), từ một cạnh đến cạnh cùng loại sau số nguyên chu kỳ. Thử 20 rồi 40 chu kỳ để kiểm độ lặp. Nếu bộ sạc phát theo cụm, lấy đủ chu kỳ cụm. Khi dẫn liên tục, dùng cùng độ dài ổn định cho các mã.
3. **Đối chiếu INA228.** [TI, mục ADC](https://www.ti.com/lit/ds/symlink/ina228.pdf#page=14) cho biết các kênh chuyển đổi tuần tự. Bắt đầu bằng chế độ kích từng lần chỉ VBUS và VSHUNT, 50 µs/kênh, AVG = 1. Một cặp mất danh định 100 µs chưa kể lệnh và đọc qua I²C. Chờ CNVRF, lưu thời điểm, VBUS, CURRENT, POWER, mã, lỗi và duty. Thử thêm thời gian tích phân, AVG và pha bắt đầu khác nhau. Không coi thanh ghi POWER, tích hai trung bình hay một cài đặt AVG là chuẩn khi chưa đối chiếu. Nếu chỉ đo đoạn dẫn thì báo P_ON riêng.
4. **Quyết định có dùng số đo hay không.** Thử ở nhiều duty, cả gần 100% và khi sạc gián đoạn. Đề xuất mục tiêu sai lệch so với chuẩn ≤ 1% khi công suất đủ lớn và kiểm lặp lại sau đổi pha. Nếu INA228 không đạt, dùng thiết bị đồng bộ cho kết quả PWM, chỉ xếp hạng bằng INA228 ở chế độ đã kiểm. Giữ TCT khi chênh lệch không vượt tổng bất định hai phép đo và độ trôi.
5. **So TCT → mã thử → TCT.** Giữ nhiệt, bóng và điện áp bình tương đương, nội suy TCT theo thời điểm từ hai lần đo. Tính ΔP, gain và năng lượng quét mất `E_mất = ∫(P_TCT(t) − P_quét(t))dt` trên cả khoảng quét, kể cả lúc chuyển. Với ΔP dương, thời gian giữ mã để bù chi phí là `max(0,E_mất)/ΔP`. Nếu mất mẫu lúc chuyển, đánh dấu thiếu dữ liệu năng lượng, không tự thay bằng 0.

[Hàm MATLAB](../../pvreconfig-sim/grid/pv_window_4x4.m) tích phân theo timestamp, nội suy ở biên cửa sổ. Tệp đo cần cột `t_s, pv_V, pv_A` cùng thời điểm, đã bù lệch đầu đo. Chọn t0 và t1 từ các cạnh trên bản ghi. Hàm không tự tìm cạnh hay sửa lấy mẫu thiếu.

```matlab
addpath('grid')
test_window_4x4()
% a = readtable('capture.csv');
% x = pv_window_4x4(a.t_s, a.pv_V, a.pv_A, [t0 t1]);
```

[Ca giả lập đã chạy](../../pvreconfig-sim/grid/test_window_4x4.m) dùng PWM 1 kHz, duty 50%, khi dẫn 13 V × 8 A, khi ngắt 34,2 V × 0 A. Trong 10 ms thu 0,52 J tức **52 W**. Nhân hai trung bình cho 94,4 W. Dịch dòng trễ 50 µs cho 60,48 W. Đây là minh họa sai số theo pha, chưa phải dạng sóng Suoer hay mô hình bộ lọc ADC của TI.

## Dự toán một bo thử

Giá tham khảo ngày 13/12/2026, giả sử 26.000 đ/USD. Số lượng mua 10 ở hai dòng dùng 9 để tận dụng bậc giá và có một linh kiện dự phòng. Tạm tính 16 tản riêng để thấy chi phí, chưa chốt cơ khí.

| Linh kiện | Phép tính | Thành tiền |
|---|---:|---:|
| [CSD18533KCS](https://www.digikey.vn/en/products/detail/texas-instruments/CSD18533KCS/3674877) | 18 × 1,675 USD | 30,15 USD |
| [VOM1271T](https://www.digikey.vn/en/products/detail/vishay-semiconductor-opto-division/VOM1271T/3588700) | 10 × 1,533 USD | 15,33 USD |
| [DMN2056U](https://www.digikey.vn/en/products/detail/diodes-incorporated/DMN2056U-7/8275317) | 10 × 0,238 USD | 2,38 USD |
| [STPS10L60D, Mouser VN](https://www.mouser.vn/vi/ProductDetail/STMicroelectronics/STPS10L60D?qs=GQP%2FxgjKl94xjXOLRmNafQ%3D%3D) | 16 × 1,19 USD | 19,04 USD |
| [Tản V5229W](https://www.digikey.vn/en/products/detail/assmann-wsw-components/V5229W/3511475) | 16 × 0,736 USD | 11,776 USD |
| [INA228AIDGSR](https://www.digikey.vn/en/products/detail/texas-instruments/INA228AIDGSR/13691042), [R005 3 W 0,5% tham khảo](https://www.digikey.com/en/products/detail/milliohm-electronics/HoJLR2512-3W-5mR-0-5/26079899) | 4,68 + 0,15 USD | 4,83 USD |
| [Một cầu chì 997 để tính giá](https://www.digikey.vn/en/products/detail/littelfuse-inc/0997020-WXN/701061), [MCP1702](https://www.digikey.vn/en/products/detail/microchip-technology/MCP1702-3302E-TO/1098463) | 1,04 + 0,65 USD | 1,69 USD |
| [Mornsun và ISO1640](4x4-nguon-do.md#phương-án-tiết-kiệm) | 35.340 + 95.000 đ | 130.340 đ |
| **Tổng linh kiện đã tra** | **85,196 USD + 130.340 đ** | **2.345.436 đ** |

Đây là tổng tham khảo từ nhiều nơi, INA228AIDGSR hiển thị hết hàng khi tra, R005 thuộc Marketplace, chưa xác minh đặc tuyến xung. Nếu gom diode theo [giá DigiKey](https://www.digikey.com/en/products/detail/stmicroelectronics/STPS10L60D/1039596) 1,682 USD/con, chênh khoảng 205.000 đ. So phần chênh với phí tách đơn. Ưu tiên [mẫu một kênh 7,69 USD](4x4-kich-gate.md#giữ-vom-hay-đổi-driver) trước khi mua 18 MOSFET.

**Khoản dự trù chưa có báo giá**, cho lần đặt đầu gồm một bo lắp đủ. Tạm dành 200–300 nghìn cho DevKit và socket, 250–500 nghìn cho 17 cọc, thụ động, LED và cơ khí cách điện, 200–500 nghìn cho bảo vệ, đế và phần ngắt DC, 800–1.500 nghìn cho lô PCB hai lớp. [Bảng giá cũ 08/2022](1787717224494_1779421957402346840_g1923566421996291928_cb378a4484179bf119372e5507ff008d.jpg) ghi 785 nghìn cho 5 bo 20 × 20 cm, chưa xác nhận 2 oz hoặc diện tích mới. Tổng dự trù **3,80–5,15 triệu đồng**, chưa gồm vận chuyển, thuế, công lắp, thiết bị đo, tấm PV, bình, sạc hay thay sạc. Cần báo giá lại theo kích thước bo và giải pháp bảo vệ. Không giảm chi phí bằng cách bỏ tản, cách ly hoặc bảo vệ trước khi có thử nghiệm.

## Tái lập và phần chưa nghiệm thu

Chạy từ [pvreconfig-sim](../../pvreconfig-sim/) bằng MATLAB R2026b. Lệnh quét mặc định ghi lại 4 CSV, có thể truyền đường dẫn thư mục sẵn có vào `run_candidate_4x4` để đối chiếu riêng. Bộ kiểm thử đọc ở `results/`.

```matlab
addpath('grid')
run_candidate_4x4()
test_candidate_4x4()
test_stress_4x4()
test_window_4x4()
[~,p] = stress_inputs_4x4(pwd);
tc = [-10 0 5 10 15 25];
z = pv_stress_4x4(nan(size(tc)),1000*ones(16,numel(tc)),repmat(tc,16,1),p,0,0);
disp([tc; z.V; 1.05*z.V])
```

Đã chạy lại trong thư mục tạm, đối chiếu ba CSV khóa, diode và gain giống từng byte với kết quả cũ, thêm [CSV nhiệt 72 dòng](../../pvreconfig-sim/results/candidate_4x4_heat.csv). Mỗi dòng lưu một ca đạt cực đại theo tiêu chí trong cột criterion, không liệt kê mọi ca đồng hạng. Đã qua cả ba bộ kiểm thử.

| Cần bổ sung | Điều kiện để ghi đạt |
|---|---|
| Tem và thông số đúng mẫu | Xác minh giới hạn PV ở hệ 12 V, dòng nạp và điện áp cho XUPAI, Voc lạnh và sai khác tấm. |
| Mẫu điện áp thấp | Đo nguồn, reset, mức I²C, hiệu chuẩn R005 và thử một kênh hai chiều. Có dạng sóng để rà SOA, Miller và thời gian chờ. |
| Bảo vệ và nhiệt | Có dòng sự cố, đặc tuyến và khả năng cắt của bộ bảo vệ, áp đỉnh đã đo, nhiệt thực cả khi kẹt mã. |
| So sánh công suất | Có chuẩn đồng thời, kết quả ở nhiều duty và số đo dòng riêng ở bình. Không duyệt sạc cả dàn chỉ từ mô phỏng. |

Nhóm đã yêu cầu làm [Phase 2](4x4-phase-2.md) và giữ các mục này mở trong [task 12, P1-A đến P1-G](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp). Chưa thay schematic, layout hay chốt đơn hàng.
