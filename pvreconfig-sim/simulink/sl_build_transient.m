function sl_build_transient(cfg, pm, N)
%SL_BUILD_TRANSIENT  Mức 3: models/pv3x3_tr.slx (N = 3, mặc định) hoặc pv4x4_tr.slx (N = 4) -
%   quá độ khi đóng/cắt khóa ngang. Khác pv3x3 / pv4x4:
%     - mỗi tấm có tụ Cpv (điện dung tương đương của cell) song song;
%     - công tắc Sk đổi từ Sa(k) sang Sb(k) tại thời điểm tsw(k) (Step), điện trở đóng = Rsw
%       (2 x R_DS(on) của cặp MOSFET đấu ngược);
%     - đầu ra nối pin qua dây: bus+ -> Rline -> Lline -> nguồn áp Vbat -> bus-
%       (tương ứng bộ sạc PWM đang đóng: dàn nối thẳng vào pin).
%   Biến (model workspace): G, T (N x N), Sa, Sb, tsw (1 x (N-1)^2), Vbat, Rsw, Cpv, Rline, Lline, tend.
%   Khởi động từ xác lập (Solver Configuration: Start from steady state).
%   Không mô hình mạch kích cổng, đặc tính chuyển mạch của MOSFET: công tắc đổi tức thời,
%   nên xung dòng tính được là trường hợp xấu nhất về độ dốc.
if nargin < 1 || isempty(cfg), cfg = sl_config(); end
if nargin < 2 || isempty(pm), pm = sl_calibrate_ports(); end
if nargin < 3, N = 3; end
mdl = cfg.mdl_transient;  if N == 4, mdl = cfg.mdl_transient4; end
L = N - 1;
vars = struct('G', 1000*ones(N), 'Sa', zeros(1, L^2), 'Sb', ones(1, L^2), 'tsw', 0.01*ones(1, L^2), ...
    'Vbat', cfg.Vbat, 'Rsw', cfg.tr.Rsw, 'Cpv', cfg.tr.Cpv, 'Rline', cfg.tr.Rline, ...
    'Lline', cfg.tr.Lline, 'T', cfg.T*ones(N), 'tend', cfg.tr.tend);
sl_new_model(mdl, cfg, vars);
set_param(mdl, 'StopTime', 'tend', 'MaxStep', num2str(cfg.tr.maxstep));
[hp, hn] = sl_build_grid(cfg, pm, mdl, N, 'step');
dx = 300;  dy = 180;  x0 = 250;  y0 = 80;

% Đầu ra: bus+ -> Rline -> Lline -> CVS(Vbat) -> bus-
x = x0 + N*dx;  y = y0 + dy;
rl = sl_add(cfg, 'res', [mdl '/Rline'], [x, y0, x + 40, y0 + 30]);
sl_set(rl, '^\s*Resistance', 'Rline', 'Ohm');
ll = sl_add(cfg, 'ind', [mdl '/Lline'], [x + 80, y0, x + 120, y0 + 30]);
sl_set(ll, '^\s*Inductance', 'Lline', 'H');
hr = sl_conn(rl);  hl = sl_conn(ll);
sl_line(mdl, hp(1, N), hr(1));
sl_line(mdl, hr(2), hl(1));
add_block('simulink/Sources/Constant', [mdl '/Vbat'], 'Value', 'Vbat', 'Position', [x + 140, y - 60, x + 180, y - 40]);
sps = sl_add(cfg, 'sps', [mdl '/V_to_PS'], [x + 200, y - 62, x + 230, y - 38]);
sl_set(sps, 'signal unit|^\s*Unit', 'V');
add_line(mdl, 'Vbat/1', 'V_to_PS/1', 'autorouting', 'on');
cvs = sl_add(cfg, 'cvs', [mdl '/CVS'], [x + 160, y + 20, x + 210, y + 80]);
hc = sl_conn(cvs);
sl_line(mdl, sl_conn(sps), hc(pm.cvs_ctrl));
sl_line(mdl, hc(pm.cvs_p), hl(2));
sl_line(mdl, hc(pm.cvs_n), hn(N, N));
gnd = sl_add(cfg, 'gnd', [mdl '/GND'], [x + 170, y + 140, x + 200, y + 170]);
scf = sl_add(cfg, 'solvercfg', [mdl '/SolverCfg'], [x + 40, y + 140, x + 100, y + 170]);
try
    sl_set(scf, 'steady state', 'on', '', true);
catch
    warning('sl_build_transient:dc', 'Không bật được "Start from steady state"; bật tay trong Solver Configuration.');
end
sl_line(mdl, sl_conn(gnd), hn(N, N));
sl_line(mdl, sl_conn(scf), hn(N, N));
sl_save_model(cfg, mdl);
end
