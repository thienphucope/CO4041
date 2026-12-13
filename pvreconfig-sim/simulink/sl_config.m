function cfg = sl_config()
%SL_CONFIG  Cấu hình chung cho phần mô phỏng Simulink/Simscape.
%   Cần: MATLAB, Simulink, Simscape, Simscape Electrical.
%   Tùy chọn: Parallel Computing Toolbox (parsim).

cfg.here     = fileparts(fileparts(mfilename('fullpath')));   % thư mục gốc pvreconfig-sim
cfg.modeldir = fullfile(cfg.here, 'models');
cfg.resdir   = fullfile(cfg.here, 'results');
cfg.portmap  = fullfile(cfg.modeldir, 'portmap.mat');

cfg.mdl_module    = 'pv1';        % 1 tấm + nguồn quét (PV-01..04)
cfg.mdl_array     = 'pv3x3';      % dàn 3x3 + 4 khóa ngang + nguồn quét (mức 1)
cfg.mdl_array4    = 'pv4x4';      % dàn 4x4 + 9 khóa ngang S11..S33 như PCB + nguồn quét
cfg.mdl_transient = 'pv3x3_tr';   % dàn 3x3 + tụ tấm + đường dây + pin, khóa đổi theo thời gian (mức 3)
cfg.mdl_transient4 = 'pv4x4_tr';  % như trên cho dàn 4x4
cfg.mdl_des       = 'pv3x3_des';  % ma trận DES 54 công tắc + nguồn quét (mức 4, chỉ 3x3)

% Áp quét: phải vượt Voc của dàn ở nhiệt độ thấp nhất (25 °C), tính từ bộ số tấm đang dùng.
p = pv_module_params();
cfg.Voc25 = fzero(@(v) pv_module_current(v, 1000, 25, p), [0.5*p.Voc, 2*p.Voc]);
cfg.vmax = @(N) ceil(N * cfg.Voc25 * 1.05) + 1;     % V, dàn N tấm nối tiếp mỗi cột
cfg.Vmax_module = ceil(2.2 * cfg.Voc25) / 2;        % V, 1 tấm (nhãn: 8 V)
cfg.Vmax_array  = cfg.vmax(3);                      % V, dàn 3x3 (nhãn: 24 V)
cfg.Vmax_array4 = cfg.vmax(4);                      % V, dàn 4x4
cfg.Vbat  = 13.0;            % V, điểm so chính khi ST-S1230 là PWM (dàn ghim theo áp pin)
cfg.Vbat_range = [12.5 13 13.7 14.3];   % V, dải áp pin axit-chì: thấp, 13 V, float B01, sạc B01
cfg.T     = 25;              % °C, mặc định mọi tấm (dàn: ma trận N x N, đặt riêng từng tấm)
cfg.dV    = 0.05;            % V, lưới đều để tính chỉ tiêu

cfg.Rsw      = 0.02;         % Ohm, khóa ngang đóng: 2 x CSD18533KCS đấu ngược (18–24 mOhm theo ca thử)
cfg.Rsw_check = 1e-4;        % Ohm, khi so với mô hình tham chiếu (coi khóa đóng lý tưởng)
cfg.R_closed = 1e-3;         % Ohm, công tắc đóng của model DES (giữ như lần chạy 30/10)
cfg.G_open   = 1e-8;         % 1/Ohm, công tắc mở

cfg.solver   = {'daessc', 'ode23t'};   % thử lần lượt (daessc có từ R2021a)
cfg.maxstep  = 1e-3;         % s; ramp 0 -> Vmax trong 1 s => >= 1000 điểm trên đường I-V
cfg.reltol   = 1e-4;
cfg.parallel = false;        % true: dùng parsim (mỗi worker là 1 MATLAB, tốn RAM; 6 worker làm treo máy 13/10)

% Thư viện block (thử lần lượt, tên đường dẫn khác nhau giữa các bản)
cfg.lib.solar = {'ee_lib/Sources/Solar Cell', 'elec_lib/Sources/Solar Cell'};
cfg.lib.diode = {'ee_lib/Semiconductors & Converters/Diode', 'elec_lib/Semiconductor Devices/Diode'};
cfg.lib.sw    = {'fl_lib/Electrical/Electrical Elements/Switch'};
cfg.lib.cvs   = {'fl_lib/Electrical/Electrical Sources/Controlled Voltage Source'};
cfg.lib.res   = {'fl_lib/Electrical/Electrical Elements/Resistor'};
cfg.lib.gnd   = {'fl_lib/Electrical/Electrical Elements/Electrical Reference'};
cfg.lib.solvercfg = {'nesl_utility/Solver Configuration'};
cfg.lib.sps   = {'nesl_utility/Simulink-PS Converter'};
cfg.lib.psconst = {'fl_lib/Physical Signals/Sources/PS Constant'};
cfg.lib.connport = {'nesl_utility/Connection Port'};
cfg.lib.cap   = {'fl_lib/Electrical/Electrical Elements/Capacitor'};
cfg.lib.ind   = {'fl_lib/Electrical/Electrical Elements/Inductor'};

% Mức 3 (quá độ đóng cắt) - giả thiết, sửa khi có linh kiện thật
cfg.tr.Rsw   = cfg.Rsw;  % Ohm, như khóa tĩnh
cfg.tr.Cpv   = 5e-6;     % F, điện dung tương đương mỗi tấm (chưa đo; quét 1..10 uF)
cfg.tr.Rline = 0.05;     % Ohm, dây từ dàn tới bộ sạc
cfg.tr.Lline = 1e-6;     % H
cfg.tr.tend  = 0.03;     % s
cfg.tr.maxstep = 1e-5;   % s
end
