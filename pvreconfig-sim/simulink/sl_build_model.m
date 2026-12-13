function sl_build_model(recalibrate)
%SL_BUILD_MODEL  Dựng tự động các model trong models/:
%   pv1.slx (1 tấm), pv3x3.slx và pv4x4.slx (dàn + khóa ngang, mức 1),
%   pv3x3_tr.slx và pv4x4_tr.slx (mức 3, quá độ), pv3x3_des.slx (mức 4, DES).
%   sl_build_model()       dùng models/portmap.mat nếu đã có
%   sl_build_model(true)   dò lại thứ tự cổng trước khi dựng
%
%   Mỗi tấm = subsystem PVrc: Solar Cell + diode bypass ngược song song, cổng vào G (W/m^2).
%   Dàn N x N (vd 3x3):
%           + ──┬────────┬────────┬──
%             PV11     PV12     PV13
%               ●──S11───●──S12───●      nút 1
%             PV21     PV22     PV23
%               ●──S21───●──S22───●      nút 2
%             PV31     PV32     PV33
%           − ──┴────────┴────────┴──
%   4x4: 9 khóa S11..S33, mã 9 bit S11 (bit 8) .. S33 (bit 0) như PCB; xem sl_grid_names.
%   Nguồn quét: Ramp (Vmin -> Vmax trong 1 s) -> Controlled Voltage Source nối bus +/-.
%   Đo: Simscape log của CVS (v, i). Biến (model workspace): G, S, T (N x N), Rsw, Vmin, Vmax.

if nargin < 1, recalibrate = false; end
cfg = sl_config();
pm = sl_calibrate_ports(recalibrate);

for attempt = 1:2
    build_module(cfg, pm);
    if pm.polarity_checked, break; end
    if check_polarity(cfg)
        pm.polarity_checked = true;
        save(cfg.portmap, 'pm');
        fprintf('   Chiều nguồn quét so với tấm: đúng\n');
        break;
    end
    if attempt == 2
        error('sl_build_model:polarity', 'Đảo chiều nguồn quét vẫn không ra I-V hợp lý; xem lại pv1.slx bằng tay.');
    end
    fprintf('   Chiều nguồn quét ngược so với tấm -> đảo và dựng lại\n');
    [pm.cvs_p, pm.cvs_n] = deal(pm.cvs_n, pm.cvs_p);
end
build_array(cfg, pm, cfg.mdl_array, 3);
build_array(cfg, pm, cfg.mdl_array4, 4);
sl_build_transient(cfg, pm, 3);
sl_build_transient(cfg, pm, 4);
sl_build_des(cfg, pm);
fprintf('== Đã dựng %s, %s, %s, %s, %s, %s (.slx) trong %s\n', cfg.mdl_module, cfg.mdl_array, ...
    cfg.mdl_array4, cfg.mdl_transient, cfg.mdl_transient4, cfg.mdl_des, cfg.modeldir);
end

% ========================================================================
function build_module(cfg, pm)
mdl = cfg.mdl_module;
vars = struct('G', 1000, 'T', cfg.T, 'Vmin', 0, 'Vmax', cfg.Vmax_module);
sl_new_model(mdl, cfg, vars);
sl_make_pv(cfg, pm, [mdl '/PV'], [300 100 380 180]);
add_block('simulink/Sources/Constant', [mdl '/G'], 'Value', 'G', 'Position', [180 125 230 155]);
add_line(mdl, 'G/1', 'PV/1', 'autorouting', 'on');
h = sl_conn([mdl '/PV']);
sl_add_sweep(cfg, pm, mdl, h(1), h(2), [500 100]);
sl_save_model(cfg, mdl);
end

function build_array(cfg, pm, mdl, N)
L = N - 1;
vars = struct('G', 1000*ones(N), 'S', zeros(1, L^2), 'T', cfg.T*ones(N), 'Rsw', cfg.Rsw, ...
    'Vmin', 0, 'Vmax', cfg.vmax(N));
sl_new_model(mdl, cfg, vars);
[hp, hn] = sl_build_grid(cfg, pm, mdl, N, 'static');
sl_add_sweep(cfg, pm, mdl, hp(1, N), hn(N, N), [250 + N*300, 80 + 180]);
sl_save_model(cfg, mdl);
end

function ok = check_polarity(cfg)
% Quét 1 tấm từ 0 đến 1 V ở 1000 W/m^2. Đúng chiều: dòng gần Isc của bộ số tấm.
% Ngược chiều: diode bypass bị phân cực thuận -> dòng rất lớn hoặc solver lỗi.
mdl = cfg.mdl_module;
Isc = pv_module_current(0, 1000, cfg.T, pv_module_params());
in = Simulink.SimulationInput(mdl);
in = in.setVariable('Vmax', 1, 'Workspace', mdl);
ok = false;
try
    out = sim(in);
    [~, I, msg] = sl_iv(out);
    ok = isempty(msg) && max(abs(I)) < 1.5 * Isc && min(abs(I)) > 0.5 * Isc;
catch
end
end
