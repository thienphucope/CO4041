function run_voc_meas()
%RUN_VOC_MEAS  Chạy lại quét 3 x 3 với Voc đo trên tấm thật (01/12/2026).
%   Tấm TEKI mua về đo Voc 8,1-8,3 V kể cả lúc nóng (người bán ghi 7,2 V). Chưa đo Vmp, Isc,
%   nhiệt độ mặt tấm lúc đo, nên dùng hai mức bao khoảng (mô hình giảm Voc khoảng 25 mV/°C):
%     '_voc85': Voc 25 °C = 8,5 V -> 8,2 V ở 40 °C   (đo lúc tấm ấm)
%     '_voc89': Voc 25 °C = 8,9 V -> 8,2 V ở 61 °C   (đo lúc tấm nóng như kịch bản NOCT)
%   Vmp giữ tỉ lệ Vmp/Voc = 6/7,2 của người bán; Imp 2,5 A, Isc 2,7 A giữ nguyên (chưa đo),
%   nên W tuyệt đối chưa chắc, so sánh cấu hình dùng %.
%   Mỗi mức: run_exhaustive 25 °C và NOCT (512 kiểu che, 16 trạng thái PCB), run_timeslots.
%   Bước đầu chạy lại bản mặc định 25 °C với tag '_check' và so với exhaustive_3x3.mat cũ.
root = setup_path();
res = fullfile(root, 'results');
if isempty(gcp('nocreate'))
    try, parpool('Processes', 3); catch err, fprintf('Không mở được pool (%s), chạy tuần tự\n', err.message); end
end

% Kiểm tra parfor ra đúng kết quả cũ
Rc = run_exhaustive(pv_thermal('stc'), 300, [], '_check');
old = load(fullfile(res, 'exhaustive_3x3.mat'));
fprintf('\n== Kiểm tra: lệch tối đa so với exhaustive_3x3.mat cũ = %.3g W\n', max(abs(Rc.P(:) - old.P(:))));
delete(fullfile(res, 'exhaustive_3x3_check.mat'));
delete(fullfile(res, 'exhaustive_summary_check.csv'));

r = 6.0 / 7.2;
lv = {'_voc85', 8.5; '_voc89', 8.9};
for i = 1:size(lv, 1)
    tag = lv{i, 1};  vs = lv{i, 2};
    p = pv_module_params(struct('Voc', vs, 'Vmp', r * vs, 'bypass', 'cu'), 'nhan');
    fprintf('\n################ %s: Voc %.1f V, Vmp %.2f V (25 °C) ################\n', tag, p.Voc, p.Vmp);
    run_exhaustive(pv_thermal('stc'), 300, p, tag);
    run_exhaustive(pv_thermal('noct'), 300, p, tag);
    run_timeslots(p, tag);
end
end
