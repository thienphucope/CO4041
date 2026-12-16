function [R, S] = sl_run_4x4_do(opts)
%SL_RUN_4X4_DO  Chạy lại Simulink 4x4 với bộ số tấm đo (tấm 1, lượt 09/12) và mức che giả định.
%   [R, S] = sl_run_4x4_do()
%   Với mỗi ca che (9 ca chuẩn) x nhiệt độ (25 °C, NOCT):
%     1. mô hình tham chiếu duyệt 512 mã, chọn mã cho P lớn nhất ở 13 V và mã cho Pmax;
%     2. Simulink pv4x4 chạy SP, TCT và hai mã vừa chọn (khóa đóng cfg.Rsw = 20 mOhm; BL, HC đã kiểm ở sl_check_grid);
%        riêng mức che 300 W/m² chạy thêm TCT và các mã chọn với khóa 40 mOhm (cặp STP55NF06L ước 25 °C).
%   Mức che chưa đo nên coi là giả định: 6 ca che theo vùng (mot-tam, hai-tam, hang-1, cot-1, cheo, goc-2x2)
%   chạy ở 50 / 300 / 500 W/m² (r = 5 / 30 / 50 %); 3 ca còn lại (deu, bong-dai, ngau-nhien) giữ nguyên.
%   Ghi results/sl_gain_4x4<tag>.csv (từng lần chạy), sl_gain_4x4<tag>_tonghop.csv (lợi so với TCT) và
%   sl_gain_4x4<tag>_log.txt, với tag = p.tag của bộ số tấm (bộ số đo: _do). Không đụng các file khác.
%   opts.demo = true (mặc định): chạy thêm sl_demo_4x4 + quá độ cho 'cheo' và 'goc-2x2', lưu hình vào results/fig/.
%   opts.cases: tên ca cần chạy (mặc định cả 9); opts.Gsh: mức che (mặc định [300 50 500]).
if nargin < 1, opts = struct(); end
cfg = sl_config();  p = pv_module_params();
if ~isfield(opts, 'demo'), opts.demo = true; end
if ~isfield(opts, 'Gsh'), opts.Gsh = [300 50 500]; end
cases = pv_grid_cases(4, 4);
if isfield(opts, 'cases'), cases = cases(ismember({cases.name}, opts.cases)); end
byzone = {'mot-tam', 'hai-tam', 'hang-1', 'cot-1', 'cheo', 'goc-2x2'};
ths = {pv_thermal('stc'), pv_thermal('noct')};
Vb = cfg.Vbat_range;  i13 = 1 + find(abs(Vb - 13) < 1e-9, 1);
Vg = (0:cfg.dV:cfg.vmax(4))';
TCT = 511;  Rsw_list = [cfg.Rsw, 0.04];
logf = fullfile(cfg.resdir, sprintf('sl_gain_4x4%s_log.txt', p.tag));
diary(logf);  cleanup = onCleanup(@() diary('off')); %#ok<NASGU>
fprintf('sl_run_4x4_do %s, bộ số tấm "%s", diode bypass "%s", khóa %.0f mOhm\n', char(datetime('now')), p.bo, p.bypass, 1e3*cfg.Rsw);

% --- danh sách kịch bản
sc = struct('ca', {}, 'Gsh', {}, 'h', {}, 'G', {});
for h = 1:numel(ths)
    for k = 1:numel(cases)
        c = cases(k);
        if ismember(c.name, byzone)
            for g = opts.Gsh
                G = c.G;  G(c.G == 300) = g;
                sc(end+1) = struct('ca', c.name, 'Gsh', g, 'h', h, 'G', G); %#ok<AGROW>
            end
        else
            sc(end+1) = struct('ca', c.name, 'Gsh', NaN, 'h', h, 'G', c.G); %#ok<AGROW>
        end
    end
end
fprintf('%d kịch bản\n', numel(sc));

named = struct('SP', 0, 'TCT', TCT);
vn0 = {'ca', 'nhiet', 'Gsh_Wm2', 'ma', 'bit', 'nhan', 'Rsw_mOhm', 'Pmax_sl', 'P12p5_sl', 'P13_sl', 'P13p7_sl', 'P14p3_sl', 'Pmax_ref', 'P13_ref'};
rows = {};  t0 = tic;
for s = 1:numel(sc)
    G = sc(s).G;  th = ths{sc(s).h};  T = th.T(G);
    Pall = pv_grid_states(G, T, p, Vb);                       % [Pmax, P(Vb)] x 512 mã
    [m13, i] = max(Pall(:, i13));  b13 = i - 1;
    if Pall(TCT + 1, i13) >= (1 - 1e-4) * m13, b13 = TCT; end
    [~, i] = max(Pall(:, 1));  bmx = i - 1;
    if Pall(TCT + 1, 1) >= (1 - 1e-4) * Pall(bmx + 1, 1), bmx = TCT; end
    tags = {'SP', 'TCT', 'best13', 'bestPmax'};
    cod = [named.SP, named.TCT, b13, bmx];
    items = zeros(0, 3);                                      % [mã, chỉ số nhãn, chỉ số Rsw]
    for q = 1:numel(cod), items(end+1, :) = [cod(q), q, 1]; end %#ok<AGROW>
    if isnan(sc(s).Gsh) || sc(s).Gsh == 300
        for q = [2 3 4], items(end+1, :) = [cod(q), q, 2]; end %#ok<AGROW>
    end
    [~, ia] = unique(items(:, [1 3]), 'rows', 'stable');       % một lần chạy cho mỗi (mã, Rsw)
    run = items(ia, :);
    vars = struct('G', {}, 'S', {}, 'T', {}, 'Rsw', {}, 'Vmax', {});
    for j = 1:size(run, 1)
        [~, S1] = pv_grid_code2sm(run(j, 1), 4);
        vars(end+1) = struct('G', G, 'S', S1, 'T', T, 'Rsw', Rsw_list(run(j, 3)), 'Vmax', cfg.vmax(4)); %#ok<AGROW>
    end
    B = sl_sweep_batch('array4', vars, Vg);
    for j = 1:size(run, 1)
        c = run(j, 1);  rs = Rsw_list(run(j, 3));
        Pmx = NaN;  Pb = nan(1, numel(Vb));
        if isempty(B.err{j})
            ok = ~isnan(B.I(:, j));
            m = pv_metrics(Vg(ok), max(B.I(ok, j), 0), Vb);
            Pmx = m.Pmax;  Pb = m.Pbat(:)';
        else
            fprintf('LỖI %s mã %d: %s\n', sc(s).ca, c, strtok(B.err{j}, newline));
        end
        % nhãn: gộp các tên trùng mã (vd best13 = TCT)
        lab = strjoin(tags(cod == c), '/');
        rows(end+1, :) = {sc(s).ca, th.name, sc(s).Gsh, c, dec2bin(c, 9), lab, 1e3*rs, Pmx, Pb(1), Pb(2), Pb(3), Pb(4), ...
            Pall(c + 1, 1), Pall(c + 1, i13)}; %#ok<AGROW>
    end
    fprintf('[%3d/%d] %-11s %-5s Gsh %-5g best13 %3d bestPmax %3d  (%.1f phút)\n', s, numel(sc), sc(s).ca, th.name, ...
        sc(s).Gsh, b13, bmx, toc(t0) / 60);
    % lưu dần, phòng giấy phép hết hạn hoặc máy treo giữa chừng
    writetable(cell2table(rows, 'VariableNames', vn0), fullfile(cfg.resdir, sprintf('sl_gain_4x4%s_dangchay.csv', p.tag)));
end
vn = {'ca', 'nhiet', 'Gsh_Wm2', 'ma', 'bit', 'nhan', 'Rsw_mOhm', 'Pmax_sl', 'P12p5_sl', 'P13_sl', 'P13p7_sl', 'P14p3_sl', ...
    'Pmax_ref', 'P13_ref'};
R = cell2table(rows, 'VariableNames', vn);
writetable(R, fullfile(cfg.resdir, sprintf('sl_gain_4x4%s.csv', p.tag)));

% --- tổng hợp lợi so với TCT (Simulink), khóa 20 mOhm
srows = {};
for s = 1:numel(sc)
    th = ths{sc(s).h};
    r = R(strcmp(R.ca, sc(s).ca) & strcmp(R.nhiet, th.name) & ((isnan(sc(s).Gsh) & isnan(R.Gsh_Wm2)) | R.Gsh_Wm2 == sc(s).Gsh) & ...
        R.Rsw_mOhm == 1e3 * cfg.Rsw, :);
    rt = r(r.ma == TCT, :);
    rb = r(contains(r.nhan, 'best13'), :);
    rm = r(contains(r.nhan, 'bestPmax'), :);
    g13 = 100 * (rb.P13_sl(1) / rt.P13_sl(1) - 1);
    gmx = 100 * (rm.Pmax_sl(1) / rt.Pmax_sl(1) - 1);
    gb = 100 * (rb.P12p5_sl(1) / rt.P12p5_sl(1) - 1);  gc = 100 * (rb.P13p7_sl(1) / rt.P13p7_sl(1) - 1);
    gd = 100 * (rb.P14p3_sl(1) / rt.P14p3_sl(1) - 1);
    % gain khi dùng mã chọn ở 13 V để đánh giá ở các áp pin khác (mã cố định theo 13 V)
    r40 = R(strcmp(R.ca, sc(s).ca) & strcmp(R.nhiet, th.name) & ((isnan(sc(s).Gsh) & isnan(R.Gsh_Wm2)) | R.Gsh_Wm2 == sc(s).Gsh) & ...
        R.Rsw_mOhm == 40, :);
    g13_40 = NaN;
    if ~isempty(r40)
        t40 = r40(r40.ma == TCT, :);  b40 = r40(r40.ma == rb.ma(1), :);
        if ~isempty(t40) && ~isempty(b40), g13_40 = 100 * (b40.P13_sl(1) / t40.P13_sl(1) - 1); end
    end
    srows(end+1, :) = {sc(s).ca, th.name, sc(s).Gsh, rb.ma(1), rt.P13_sl(1), rb.P13_sl(1), g13, g13_40, gb, gc, gd, ...
        rm.ma(1), rt.Pmax_sl(1), rm.Pmax_sl(1), gmx}; %#ok<AGROW>
end
S = cell2table(srows, 'VariableNames', {'ca', 'nhiet', 'Gsh_Wm2', 'ma_best13', 'P13_TCT', 'P13_best', 'gain13_pct', ...
    'gain13_pct_Rsw40', 'gain12p5_pct', 'gain13p7_pct', 'gain14p3_pct', 'ma_bestPmax', 'Pmax_TCT', 'Pmax_best', 'gainPmax_pct'});
writetable(S, fullfile(cfg.resdir, sprintf('sl_gain_4x4%s_tonghop.csv', p.tag)));

% --- trung bình 9 ca (3 ca bất biến tính ở mọi mức che)
fprintf('\n== Lợi so với TCT cố định, trung bình 9 ca (Simulink, bộ số "%s")\n', p.bo);
fprintf('%-6s %-8s %9s %9s %9s %9s\n', 'nhiet', 'Gsh', 'g13', 'g13_R40', 'g12.5', 'gPmax');
for h = 1:numel(ths)
    for g = opts.Gsh
        sel = strcmp(S.nhiet, ths{h}.name) & (S.Gsh_Wm2 == g | isnan(S.Gsh_Wm2));
        fprintf('%-6s %-8g %8.2f%% %8.2f%% %8.2f%% %8.2f%%\n', ths{h}.name, g, mean(S.gain13_pct(sel)), ...
            mean(S.gain13_pct_Rsw40(sel), 'omitnan'), mean(S.gain12p5_pct(sel)), mean(S.gainPmax_pct(sel)));
    end
end

if opts.demo
    figdir = fullfile(cfg.resdir, 'fig');  if ~exist(figdir, 'dir'), mkdir(figdir); end
    for nm = {'cheo', 'goc-2x2'}
        try
            D = sl_demo_4x4(nm{1}, struct('thermal', 'noct', 'transient', true)); %#ok<NASGU>
            fs = findall(groot, 'Type', 'figure');
            for f = fs'
                tag = 'demo';  if contains(f.Name, 'Quá'), tag = 'quado'; end
                exportgraphics(f, fullfile(figdir, sprintf('sl4x4%s_%s_%s.png', p.tag, tag, strrep(nm{1}, '-', ''))), 'Resolution', 150);
            end
            close all;
        catch e
            fprintf('Demo %s lỗi: %s\n', nm{1}, e.message);
        end
    end
end
fprintf('\nXong sau %.1f phút. Ghi results/sl_gain_4x4%s*.csv\n', toc(t0) / 60, p.tag);
end
