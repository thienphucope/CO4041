%RUN_GRID_ALL  So độ phân hoá cấu hình giữa dàn 3 x 3 và 4 x 4, ở 25 °C và tấm nóng (NOCT).
%   Kết quả: results/grid_*.csv, log in ra màn hình.
here = fileparts(mfilename('fullpath'));
run(fullfile(here, '..', 'setup_path.m'));
addpath(here);
for thn = {'stc', 'noct'}
    th = pv_thermal(thn{1});
    run_grid(3, 3, th);
    run_grid(4, 4, th);
end
