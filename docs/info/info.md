# Tài liệu dự án PV reconfiguration

[Báo cáo cuối kỳ 65 trang](../../report/final/report.pdf) · [Slide 17 trang](../../report/final/slides.pdf) · [Góp ý báo cáo](gop-y-bao-cao-phucphan.md) · [Tiến độ và việc còn mở](../progress/README.md) · [Bàn giao báo cáo](../../report/final/HANDOFF.md)

**Cập nhật 20/12/2026.** Nhóm đã thiết kế hai PCB. PA1 dùng chín tấm 9 V với đặc tuyến giả định. PA2 dùng 16 tấm TEKI 6 V, mô hình dựa trên số đo một tấm. Dàn 3 × 3 dùng TEKI 6 V là đối chứng. Chưa duyệt đặt bo hoặc ghép dàn.

## Giám sát Suoer và ắc quy

- [Mục 7.3 trong báo cáo](../../report/final/report.pdf#page=55) · [Sơ đồ đo ngoài và cách ly](../progress/undone/13-du-lieu-suoer-va-acquy.md#khối-đo-đề-xuất) · [Ảnh mặt trước](images/suoer-front.jpg) và [mặt sau](images/suoer-rear.jpg) của bo sạc. Chưa xác định chức năng W1.
- [Nhịp đo và bản tin IoT](../progress/undone/13-du-lieu-suoer-va-acquy.md#dữ-liệu-iot) · [Firmware ESP32-S3](../progress/undone/06-firmware-esp32.md) · [Đối chiếu Wh với TCT](../progress/undone/07-thuc-nghiem.md). Đây là kế hoạch GĐ2 cho cả hai phương án.

## Phần cứng và số đo

- [PA1 · Bo 3 × 3](../pcb/pa1/README.md) · [Sơ đồ](../../output/pdf/pa1/schematic-PA1.pdf) · [PCB](../../output/pdf/pa1/layout-PA1.pdf) · [BOM](../pcb/pa1/bom.csv)
- [PA2 · Bo 4 × 4 P10](../pcb/p10/README.md) · [Sơ đồ](../pcb/p10/pdf/schematic-P10.pdf) · [PCB](../pcb/p10/pdf/layout-P10.pdf) · [BOM](../pcb/p10/bom.csv)
- [Bàn giao hai PCB](../pcb/p10/HANDOFF.md) · [Kế hoạch 4 × 4](../pcb/4x4-plan.md#lộ-trình-sáu-phase) · [Cơ sở thiết kế](../pcb/4x4-co-so-thiet-ke.md) · [KiCad R7 lưu đối chiếu](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#kicad-r7)
- [GĐ2 · Tấm PV cho dàn 3 × 3](../pcb/khao-sat-tam-pv-3x3.md) · [Mẫu, giá và link sản phẩm](../pcb/khao-sat-tam-pv-3x3.md#nơi-bán-và-giá-tham-khảo) · [So sánh mã cố định và tái cấu hình](../pcb/khao-sat-tam-pv-3x3.md#so-sánh-với-mã-cố-định-tốt-nhất)
- [Tấm PV](images/pv.webp) · [Bộ sạc Suoer ST-S1230](images/charger.jpg) · [Ắc quy XUPAI](images/pin.jpg)
- [Đặc tuyến tấm đo thực](../../panel-characteristics/README.md) · [Đo thông mạch Suoer](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) · [Ca thử dàn 4 × 4](../pcb/4x4-ca-thu.md)

## Lý thuyết và mô phỏng

- [Điều kiện để tái cấu hình tăng công suất dàn 3 × 3 và 4 × 4](dieu-kien-gain-3x3-4x4.md) · Công thức, tiêu chí chọn tấm, kết quả MATLAB và Simulink, ghi chú cho báo cáo.
- [Kết quả dàn 4 × 4 ngày 19/12/2026](ket-qua-mo-phong-4x4.md) · Quét 65 506 kiểu che bằng MATLAB và đối chiếu chín kịch bản Simulink.

- [Cài MATLAB và các gói cần thiết](guides/cai-dat-matlab.md) · [Chạy mô phỏng trong repo](../../pvreconfig-sim/README.md)
- [Mô hình tấm PV](guides/core-pv-model.md) · [Che bóng một phần, hotspot và diode](guides/core-partial-shading.md)
- [Tái cấu hình dàn PV](guides/core-pv-reconfig.md) · [Thuật ngữ dự án](guides/glossary.md)
- [Ba vấn đề cần kiểm chứng khi tái cấu hình](guides/pv-reconfig-verify-astra.md)
- [Bàn giao Simulink 3 × 3](guides/simulink-handoff-pv3x3.md) dùng bộ 9 ca tham chiếu. [Hướng dẫn dựng mô hình 3 × 3](guides/huong-dan-simulink-pv3x3.md) còn dùng bộ 7 ca cũ.

## Ghi nhận theo từng giai đoạn

- [Ghi chú ban đầu](qa0.md) · [Q&A vòng 1](qa1.md)
- [Họp 23/09](qa2.md#ghi-nhận-trả-lời-trong-buổi-họp-ngày-23092026) và [phạm vi 05/10](qa2.md#cập-nhật-05102026--chốt-phạm-vi) ghi phương án 3 × 3 dùng để đối chiếu. Bộ sạc đảm nhiệm sạc và bảo vệ ắc quy.
- [Phản hồi góp ý 31/10 và kết quả quét cấu hình](qa3.md) · [Cập nhật theo số đo tấm nóng](../progress/undone/11-phan-hoa-cau-hinh.md)
- [Tư liệu BMS và IoT theo phương án cũ](../archives/info-bms/README.md)
