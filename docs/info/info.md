# Tài liệu dự án PV reconfiguration

**GĐ1 hiện dùng dàn 4 × 4.** Nhóm chốt phạm vi này ngày 13/12/2026. Bắt đầu từ [bàn giao PCB và mô phỏng](../progress/README.md#handoff-pcb-4--4--13122026), [kế hoạch KiCad](../pcb/4x4-plan.md) hoặc [việc tiếp theo của Phase 1](../progress/undone/12-pcb-4x4-ke-hoach-6-phase.md#tiếp-tục-phase-1).

## Phần cứng và số đo

- [Tấm PV](images/pv.webp) · [Bộ sạc Suoer ST-S1230](images/charger.jpg) · [Ắc quy XUPAI](images/pin.jpg)
- [Đặc tuyến tấm đo thực](../../panel-characteristics/README.md) · [Đo thông mạch Suoer](../progress/undone/03-xac-nhan-thong-so.md#kiểm-tra-mass-usb-của-suoer) · [Ca thử dàn 4 × 4](../pcb/4x4-ca-thu.md)

## Lý thuyết và mô phỏng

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
