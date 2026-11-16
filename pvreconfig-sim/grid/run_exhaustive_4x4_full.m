%RUN_EXHAUSTIVE_4X4_FULL  Quét đủ 2^16 kiểu che 4 x 4 x 512 trạng thái: tấm nóng (NOCT) trước, rồi 25 °C.
%   5 worker: 8 worker làm máy 14 GB (đang mở Chrome, VS Code) lên 97 % bộ nhớ cam kết, dễ đơ.
%   Log in ước lượng thời gian còn lại sau mỗi đợt.
%   Lưu theo đợt vào results/cache/, bị ngắt thì chạy lại script này, các đợt đã xong không tính lại.
%   Nên chạy MATLAB ở mức ưu tiên thấp để máy không đơ, vd từ cmd:
%     start "" /belownormal /min matlab -batch "run('grid/run_exhaustive_4x4_full.m')" -logfile results/exhaustive_4x4_full_log.txt
%   Kết quả: results/exhaustive_4x4_full<suffix>.mat, exhaustive_4x4_summary_full<suffix>.csv.
here = fileparts(mfilename('fullpath'));
run(fullfile(here, '..', 'setup_path.m'));
addpath(here);
for thn = {'noct', 'stc'}
    run_exhaustive_4x4(pv_thermal(thn{1}), 300, 16, 1000, 5);
end
