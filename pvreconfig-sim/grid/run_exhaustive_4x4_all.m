%RUN_EXHAUSTIVE_4X4_ALL  Quét 4 x 4, <= 4 tấm che x 512 trạng thái, ở 25 °C và tấm nóng (NOCT).
%   Kết quả: results/exhaustive_4x4*.mat, exhaustive_4x4_summary*.csv, log in ra màn hình.
here = fileparts(mfilename('fullpath'));
run(fullfile(here, '..', 'setup_path.m'));
addpath(here);
for thn = {'stc', 'noct'}
    run_exhaustive_4x4(pv_thermal(thn{1}), 300, 4);
end
