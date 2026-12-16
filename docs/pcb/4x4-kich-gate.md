# Kích một khóa hai chiều dùng hai STP55NF06L

**15/12/2026 · [R9](r9/README.md)** thử kích GPIO trực tiếp qua 180 Ω. LED báo có nhánh 1 kΩ. Mỗi gate có 10 Ω và 1 nF sau điện trở về source chung. [Kết quả mô phỏng](r8/gate/README.md) dùng để chọn mẫu thử. Chưa chốt thời gian chờ hoặc loại hẳn phương án đệm.

**14/12/2026** · [Sơ đồ kênh S22](4x4-phase-5.md) dùng VOM1271T để kích hai gate cùng tham chiếu source. Điều cần so là dòng LED do GPIO cấp trực tiếp và dòng LED từ 5 V qua DMN2056U. Đệm giảm tải GPIO. Dòng ngõ ra quang điện còn phụ thuộc LED và điện áp gate nên chưa thể suy ra thời gian chờ từ việc có đệm.

Theo [bảng so MOSFET](4x4-linh-kien-thu.md), điện tích điển hình tới 4,5 V là 2 × 27 = 54 nC cho cặp ST. Nếu giả định dòng nạp không đổi bằng 15 µA hoặc 6 µA thì Q/I lần lượt là 3,6 ms hoặc 9 ms. Đây chỉ là ví dụ về ảnh hưởng của điện tích. Hai dòng đều lấy ở điều kiện ngắn mạch của [VOM1271T](https://www.vishay.com/docs/83469/vom1271.pdf). Dòng thực thay đổi theo VGS. Không lấy hai số này làm thời gian chờ hay giới hạn trên.

Để chọn phương án, so trên cùng cặp ST, cùng tải và cùng điều kiện nhiệt. Ghi IF, VGS từng con so với source chung, VDS và dòng theo thời gian khi đóng, mở, reset và mất nguồn. Đối chiếu vùng làm việc an toàn và [nhiệt cặp ST](4x4-phan-tich-phase-1.md). Kiểm tải cả chín kênh trước khi chốt kích trực tiếp. Ghi kết quả tại [P1-D](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#việc-phase-1-chuyển-tiếp).

---

<details>
<summary>So sánh driver và kênh thử dùng cặp TI ngày 13/12</summary>

**13/12/2026 · Phase 1 · Đề xuất chưa chốt.** Giữ VOM1271T cho mẫu đầu. Thêm một MOSFET nhỏ DMN2056U bên USB để bật LED của VOM bằng 5 V. Phía dàn vẫn dùng một VOM cho hai CSD18533KCS chung source. Chưa có dạng sóng để chọn thời gian chờ hay kết luận an toàn khi chuyển mạch.

Sơ đồ cục bộ `docs/archives/PV_Reconfig_4x4/PV_Reconfig_4x4.kicad_sch` đã có 9 VOM1271 với IRLB3034. UCC12050 và ISO164x thuộc [đề xuất cấp nguồn và truyền dữ liệu cho INA228](4x4-nguon-do.md). Chúng không thay thế VOM vì mỗi khóa có một điểm source thả nổi riêng.

## Một kênh đề xuất

```text
Miền USB
5V_USB ── 270 Ω ── LED trong VOM ─┐
5V_USB ── 2,2 kΩ ─ LED báo ───────┴─ D
GPIO ── 470 Ω ──┬─────────────────── G  DMN2056U
                └─ 2,2 kΩ ── GND_USB  S ── GND_USB

Miền thả nổi của riêng một khóa
VOM OUT+ ──┬─ Rg1 ── G1             D1 ── nút trái
           └─ Rg2 ── G2             D2 ── nút phải
VOM OUT− ─────────── S1 = S2
```

LED đều hướng anode về điện trở phía 5 V. Bit 1 bật transistor đệm và yêu cầu đóng khóa. LED báo chỉ xác nhận lệnh, không chứng minh khóa đã dẫn. Điện trở kéo xuống 2,2 kΩ chỉ ở **gate của DMN2056U**. Không lắp giá trị đó lên gate công suất. Giữ OUT− riêng từng kênh, không nối chung về PV− hay GND_USB.

## Vì sao thử tầng đệm

[Cách cũ 180 Ω](4x4-linh-kien-thu.md#kích-gate-và-kiểm-tra-chuyển-trạng-thái) cho khoảng 9,4–11,7 mA/LED nếu GPIO giữ đúng 3,3 V. Nếu chân chỉ còn 3,0 V và VF = 1,6 V, dòng còn 7,8 mA. Các mức VOC và ISC tối thiểu của [Vishay](https://www.vishay.com/docs/83469/vom1271.pdf#page=2) được thử ở 10 mA, 25 °C. Chưa có số đo khi 9 chân cùng tải và Wi-Fi phát.

Thử [Diodes DMN2056U-7](https://www.diodes.com/datasheet/download/DMN2056U.pdf#page=3) SOT-23. Ở 25 °C, hãng nêu RDS(on) tối đa 45 mΩ khi VGS = 2,5 V. Với 18 mA, sụt áp tính theo mức đó khoảng 0,81 mV. Dành 50 mV cho phép tính LED và kiểm lại khi nóng. Transistor này chỉ đóng dòng LED bên USB.

| Kiểm tra | Tính với điện trở ±1% |
|---|---|
| Mức cao tại gate đệm | Nếu VOH đo được ≥ 2,4 V thì VGS ≥ 2,4 × 2178 / (2178 + 474,7) = 1,97 V. Nhắm VGS ≥ 2,5 V khi chạy để dùng đúng điểm thử 45 mΩ. Kiểm trực tiếp sụt áp ngay cả khi VGS thấp hơn. |
| Tải GPIO | Ở 3,6 V, dòng xác lập ≤ 3,6 / (2,67 × 0,99) = 1,36 mA/chân, 12,26 mA cho chín chân. Lúc bắt đầu nạp gate, 470 Ω giới hạn khoảng 7,74 mA/chân. Kiểm sụt áp khi đổi nhiều bit. |
| Reset | Nếu chân trở kháng cao, 2,2 kΩ kéo gate xuống. Với kéo lên nội điển hình 45 kΩ theo [Espressif](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=65), gate khoảng 0,17 V tại 3,6 V. Kéo xuống không chặn được GPIO chủ động phát cao lúc boot. Đo từ lúc cắm USB, reset và mất nguồn. Tránh chân có xung khởi động, xét khóa cho phép chung nếu vẫn có xung. |
| LED VOM | Giả sử tại nhánh LED có 4,5–5,5 V và VF = 1,2–1,6 V như điểm thử 10 mA. IF từ (4,5 − 1,6 − 0,05) / 272,7 đến (5,5 − 1,2) / 267,3, khoảng **10,45–16,09 mA**. Điển hình ở 5 V và VF 1,4 V khoảng 13,3 mA. Trở tỏa đến 69,2 mW theo giả định, thử loại 0,25 W. |
| LED báo tùy lắp | Giả sử VF ≥ 1,9 V, dòng tối đa (5,5 − 1,9) / 2,178 = 1,65 mA/LED. Không mắc nối tiếp với LED VOM. |

Các biên VF tại 10 mA không bao hết nhiệt độ và dòng thực. Đo IF qua sụt áp điện trở. Nếu bật LED báo mà VOM thiếu dòng, kiểm từng nhánh và sụt áp đường cấp. Nếu có xung sáng khi reset, xử lý trước khi ghép dàn.

### Dòng khi đóng cả chín khóa

| Đường | Mức dự trù, đã làm tròn lên |
|---|---:|
| 3,3 V DevKit | 500 mA cho module gồm Wi-Fi + 50 mA phụ tải bo + 11 mA phía 1 ISO1640 và trở + 13 mA điều khiển = **574 mA** |
| 5 V cho LED | 145 mA cho chín VOM + 15 mA cho chín LED báo = **160 mA** |
| 5 V cho DC-DC | **200 mA** tạm dành cho đầu vào nguồn đo, chưa đo đỉnh |
| USB chung nếu DevKit dùng LDO | **934 mA** so với [899 mA khi kích trực tiếp](4x4-nguon-do.md#mốc-cũ-khi-kích-trực-tiếp-từ-gpio) |

Dự trù qua ổn áp giảm 125 mA. Nếu đầu vào LDO là 5 V, ước tổn hao ở mức dự trù giảm từ 1,19 xuống 0,98 W. Đây vẫn là mức cần kiểm nhiệt. Nếu dòng nhánh LED và DC-DC cùng đi qua diode DevKit, đo cả trước và sau diode. Không suy ra USB đã đạt từ con số 934 mA.

## Giữ VOM hay đổi driver

| Mã | Ở IF = 10 mA, 25 °C | Quyết định thử |
|---|---|---|
| [Vishay VOM1271T](https://www.vishay.com/docs/83469/vom1271.pdf#page=2) | VOC ≥ 7,8 V, ISC ≥ 6 µA, điển hình 15 µA | Thử trước vì đã có trong sơ đồ, có mạch xả. Cần [sửa pad](4x4-plan.md#các-điểm-đã-rà-ở-bản-thử-trước-phase-5) trước khi làm bo. |
| [Toshiba TLP3906](https://toshiba.semicon-storage.com/info/TLP3906_datasheet_en_20191222.pdf?did=15186&prodName=TLP3906#page=2) | VOC ≥ 7 V, ISC ≥ 12 µA, điển hình 30 µA | Thử đối chiếu nếu VOM nạp chậm. Kiểm lại chân, vỏ, nhiệt và điện trở đầu vào. Hãng khuyến nghị IF điển hình 12 mA, tối đa 15 mA. |

Với TLP3906, VF = 1,5–1,8 V ở 10 mA. Để giữ IF ≥ 10 mA ở 4,5 V với sụt áp đệm 50 mV cần R thực ≤ 265 Ω. Để không vượt 15 mA tại 5,5 V và VF 1,5 V cần R thực ≥ 266,7 Ω. Hai điều kiện không giao nhau trong mô hình này. Nếu đổi, thu hẹp dải nguồn theo số đo hoặc dùng mạch ổn dòng. Chưa đủ căn cứ đổi chỉ từ ISC.

**Giá để chọn số lượng thử.** [JLC Việt Nam](https://jlc.com.vn/linh-kien/solid-state-relays-mos-output/vom1271t-vishay-intertech/) niêm yết VOM1271T 86.400 đ ở mức 1–9, tức 777.600 đ cho 9, trong khi 10 con là 729.000 đ. [DigiKey VN](https://www.digikey.vn/en/products/detail/vishay-semiconductor-opto-division/VOM1271T/3588700) có mức 2,08 USD cho một và 15,33 USD cho mười. Mẫu một kênh gồm một VOM, [hai CSD18533KCS](https://www.digikey.vn/en/products/detail/texas-instruments/CSD18533KCS/3674877) và [một DMN2056U](https://www.digikey.vn/en/products/detail/diodes-incorporated/DMN2056U-7/8275317) khoảng 2,08 + 2 × 2,61 + 0,39 = **7,69 USD**. Chưa tính phí giao, thuế, bo và linh kiện phụ. Chưa đặt hàng.

## Thử Rg, Cgs và nhiễu Miller

1. Thử hai Rg riêng, bắt đầu 100 Ω mỗi gate và để trống tụ ngoài. So với 0 Ω trên cùng mẫu, cùng điều kiện. Ở dòng nạp 15 µA, kể cả toàn bộ dòng đi qua một Rg thì sụt chỉ 1,5 mV. Rg chủ yếu cần đánh giá theo dao động, dòng xả và độ lệch giữa hai gate. Đi gate trên F.Cu, source hồi ở B.Cu ngay bên dưới.
2. [TI CSD18533KCS, bảng trang 3](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf#page=3) cho Qg điển hình 14 nC/con đến 4,5 V ở VDS 30 V, ID 75 A. Cặp cần 28 nC tại điểm thử. Thêm Cgs riêng từng con làm tăng điện tích `2 × Cgs × 4,5 V`. Thử lần lượt 1 nF (+9 nC) và 4,7 nF (+42,3 nC) nếu có kích giả. Đo lại thời gian tắt và tổn hao ở mỗi bước. Không suy ra thời gian chờ từ Qg/ISC.
3. Crss điển hình 7 pF tại 30 V cho 140 µA với sườn giả định 20 V/µs. Điện dung thay đổi theo VDS. Đo VGS từng con so với chính source khi lệnh tắt, đồng thời theo dõi dòng khóa. VGS(th) tối thiểu 1,5 V ở 250 µA và 25 °C chỉ là điểm tham chiếu. Không chấp nhận dẫn ngoài lệnh dù xung đo được thấp hơn mức này.
4. **Tải đầu đo rất quan trọng.** Ở VGS 8 V, đầu đo 1 MΩ hút 8 µA, 10 MΩ hút 0,8 µA. Hai đầu đo cùng lúc còn tải nặng hơn. Ghi trở và điện dung vào, chọn đầu đo vi sai cách ly trở kháng cao, kiểm ảnh hưởng của việc gắn đầu đo thứ hai. Không kẹp mass máy hiện sóng nối đất vào source thả nổi. Xem [hướng dẫn đo nổi của Tektronix](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection).

## Điều kiện chuyển sang thử cả dàn

- Thử trước trên nguồn bàn giới hạn dòng ở điện áp và dòng thấp. Kiểm trạng thái tắt khi khởi động, mất lệnh và mất nguồn. Tăng từng bước sau khi xem dạng sóng. Dùng [ba ca S22 và S21](4x4-ca-thu.md#thử-khóa-theo-hai-chiều) làm mốc xác lập hai chiều, thử cả đóng lẫn mở. Không ghép áp hở trước đóng với dòng sau đóng thành một điểm SOA.
- Ghi cùng trục thời gian lệnh, IF, VGS, VDS và ID theo đúng cực tính từng MOSFET. Tính năng lượng chuyển từng con bằng tích phân VDS × ID trên cửa sổ chuyển. Khi đổi chiều dòng, đổi cả quy ước dấu đo tương ứng. Kiểm riêng dẫn qua diode thân và đỉnh áp khi ngắt.
- Dùng [hình 4-10 của TI](https://www.ti.com/lit/ds/symlink/csd18533kcs.pdf#page=6) cho xung đơn. Chọn đường thời gian dài hơn hoặc bằng khoảng chịu tải quan sát được để sàng lọc. Ví dụ với 2 ms, xét đường 10 ms trước. Theo [TI SLUAAO2 mục 5](https://www.ti.com/lit/an/sluaao2/sluaao2.pdf#page=4), ước giảm dòng theo nhiệt độ **vỏ** bằng (175 − Tc) / (175 − 25). Ở 85 °C hệ số còn 0,60. Xét thêm nhiệt tích lũy và xung lặp khi quét, không dùng đường xung đơn để duyệt cả chuỗi.
- Đo thời gian từ lệnh đến khi cả hai gate ổn định và dòng khóa đã xác lập, kiểm VGS khi dẫn ≥ 4,5 V nếu dùng thông số 9 mΩ. Ghi riêng lúc ngắt đến khi dòng khóa tắt, thử nóng, lạnh, cả hai chiều và các trạng thái PWM. Chỉ bắt đầu cửa sổ đo công suất sau khi quá trình chuyển kết thúc. Chưa đặt hằng số firmware.

| Mã thử, chiều, Tc | VIN, IF, Rg, Cgs | VGS dẫn / đỉnh lúc tắt | VDS đỉnh, ID, thời gian chuyển | E bật / tắt, SOA, lỗi |
|---|---|---|---|---|
| Để ghi khi có mẫu | | | | |

</details>
