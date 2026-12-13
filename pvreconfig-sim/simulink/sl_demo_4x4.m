function D = sl_demo_4x4(G, opts)
%SL_DEMO_4X4  Demo trực tiếp dàn 4x4 (khoảng 1 phút): chọn cấu hình khóa rồi chạy Simulink.
%   sl_demo_4x4()                    ca che chéo (pv_grid_cases 'cheo'), tấm nóng (NOCT)
%   sl_demo_4x4('goc-2x2')           tên ca trong pv_grid_cases(4, 4)
%   sl_demo_4x4(G)                   G là ma trận 4x4 [W/m^2], hàng 1 = trên cùng (bus +)
%   sl_demo_4x4(G, opts)             opts.thermal 'noct' | 'stc'; opts.Rsw (Ohm, mặc định cfg.Rsw)
%                                    opts.open = true: mở pv4x4.slx với G, T, S của cấu hình chọn
%                                    opts.transient = true: thêm quá độ TCT -> cấu hình chọn
%   Bước 1  mô hình tham chiếu duyệt đủ 512 mã khóa (khoảng 30 s), chọn mã cho P lớn nhất ở 13 V
%           (ST-S1230 là PWM nên dàn chạy ở áp pin); trong 0,5 % thì chọn mã ít khóa đóng hơn.
%   Bước 2  Simulink pv4x4 chạy TCT (cố định, làm mốc) và mã đã chọn; vẽ P-V, dải áp pin 12,5–14,3 V.
%   Không ghi gì vào results/. Trả về D với mã chọn, công suất và đường I-V.
cfg = sl_config();
if nargin < 1 || isempty(G), G = 'cheo'; end
if nargin < 2, opts = struct(); end
if ~isfield(opts, 'thermal'), opts.thermal = 'noct'; end
if ~isfield(opts, 'Rsw'), opts.Rsw = cfg.Rsw; end
if ~isfield(opts, 'open'), opts.open = false; end
if ~isfield(opts, 'transient'), opts.transient = false; end
name = 'tự đặt';
if ischar(G) || isstring(G)
    cs = pv_grid_cases(4, 4);  name = char(G);
    j = find(strcmp({cs.name}, name), 1);
    if isempty(j), error('sl_demo_4x4: không có ca "%s". Có: %s', name, strjoin({cs.name}, ', ')); end
    name = cs(j).desc;  G = cs(j).G;
end
assert(isequal(size(G), [4 4]), 'G phải là ma trận 4x4');
p = pv_module_params();
th = pv_thermal(opts.thermal);  T = th.T(G);
Vb = cfg.Vbat_range;  TCT = 511;
fprintf('\n=== Demo 4x4: %s, %s, bộ số tấm "%s", khóa đóng %.0f mOhm\n', name, th.desc, p.bo, 1e3*opts.Rsw);
disp(array2table(G, 'VariableNames', {'cot1', 'cot2', 'cot3', 'cot4'}, ...
    'RowNames', {'hang1 (PV+)', 'hang2', 'hang3', 'hang4 (PV-)'}));

% --- Bước 1: duyệt 512 mã bằng mô hình tham chiếu
t0 = tic;
fprintf('Bước 1: duyệt 512 mã khóa bằng mô hình tham chiếu ...\n');
P = pv_grid_states(G, T, p, cfg.Vbat);                  % [Pmax, P13]
nOn = arrayfun(@(c) sum(bitget(c, 1:9)), 0:511)';
good = find(P(:, 2) >= 0.995 * max(P(:, 2)));
[~, i] = min(nOn(good) * 1000 - P(good, 2));            % ít khóa đóng nhất, rồi P lớn nhất
best = good(i) - 1;
if P(TCT + 1, 2) >= 0.995 * max(P(:, 2)), best = TCT; end   % TCT đã đủ tốt thì giữ TCT
fprintf('   xong sau %.0f s. Mã chọn: %d = %s (đóng %s)\n', toc(t0), best, dec2bin(best, 9), on_list(best));

% --- Bước 2: Simulink cho TCT và mã chọn
codes = unique([TCT, best], 'stable');
vars = struct('G', {}, 'S', {}, 'T', {}, 'Rsw', {}, 'Vmax', {});
for c = codes
    [~, S] = pv_grid_code2sm(c, 4);
    vars(end+1) = struct('G', G, 'S', S, 'T', T, 'Rsw', opts.Rsw, 'Vmax', cfg.vmax(4)); %#ok<AGROW>
end
fprintf('Bước 2: chạy Simulink pv4x4 cho %d cấu hình ...\n', numel(codes));
t1 = tic;
Vg = (0:cfg.dV:cfg.vmax(4))';
B = sl_sweep_batch('array4', vars, Vg);
fprintf('   xong sau %.0f s\n', toc(t1));

D = struct('name', name, 'G', G, 'T', T, 'codes', codes, 'V', Vg, 'I', B.I, 'Vbat', Vb);
D.P = nan(numel(codes), 1 + numel(Vb));
fprintf('\n%-6s %-11s %-26s %8s', 'Mã', 'bit', 'khóa đóng', 'Pmax');
hd = arrayfun(@(v) sprintf('P%.1fV', v), Vb, 'UniformOutput', false);
fprintf(' %7s', hd{:});
fprintf('\n');
for j = 1:numel(codes)
    if ~isempty(B.err{j}), fprintf('LỖI mã %d: %s\n', codes(j), strtok(B.err{j}, newline)); continue; end
    ok = ~isnan(B.I(:, j));
    m = pv_metrics(Vg(ok), max(B.I(ok, j), 0), Vb);
    D.P(j, :) = [m.Pmax, m.Pbat(:)'];
    fprintf('%-6d %-11s %-26s %7.2fW', codes(j), dec2bin(codes(j), 9), on_list(codes(j)), m.Pmax);
    fprintf(' %6.2fW', m.Pbat);
    fprintf('\n');
end
if numel(codes) == 2
    g = 100 * (D.P(2, :) ./ D.P(1, :) - 1);
    fprintf('%-45s %+6.1f%%', 'Lợi so với TCT', g(1));
    fprintf(' %+6.1f%%', g(2:end));
    fprintf('\n');
end

plot_demo(D, opts.Rsw);
if opts.open, open_model(cfg, G, T, best, opts.Rsw); end
if opts.transient && best ~= TCT, D.tr = run_transient(cfg, G, T, best); end
end

% ------------------------------------------------------------------------
function s = on_list(code)
sw = sl_grid_names(4);
on = logical(bitget(code, 9:-1:1));
if ~any(on), s = 'không khóa nào (SP)'; elseif all(on), s = 'tất cả (TCT)'; else, s = strjoin(sw(on), ' '); end
end

function plot_demo(D, Rsw)
f = figure('Name', 'Demo 4x4', 'Color', 'w', 'Position', [80 80 1150 460]);
try, theme(f, 'light'); catch, end          % R2025a+: không theo theme tối của máy
subplot(1, 3, 1);
cm = interp1([0 1], [0.62 0.64 0.70; 1 0.86 0.45], linspace(0, 1, 64));   % bóng xám -> nắng vàng
imagesc(D.G, [0 1000]);  colormap(gca, cm);  axis image;
set(gca, 'XTick', 1:4, 'YTick', 1:4);  xlabel('cột');  ylabel('hàng (1 = PV+)');
for r = 1:4
    for c = 1:4
        text(c, r, sprintf('%g W/m²\n%.0f °C', D.G(r, c), D.T(r, c)), 'HorizontalAlignment', 'center', ...
            'Color', 'k', 'FontSize', 8);
    end
end
best = D.codes(end);  on = logical(bitget(best, 9:-1:1));
[~, ~, lc] = sl_grid_names(4);
hold on;
for k = find(on)'                           % khóa đóng: vạch ngang ở nút giữa hàng l và l+1
    plot(lc(k, 2) + [0 1], lc(k, 1) + 0.5 * [1 1], 'Color', [0.1 0.45 0.9], 'LineWidth', 3);
end
title(sprintf('Bóng và khóa đóng (mã %d)', best));

subplot(1, 3, [2 3]);  hold on;  grid on;
yl = max(D.V .* max(D.I, 0), [], 'all') * 1.1;
patch([min(D.Vbat) max(D.Vbat) max(D.Vbat) min(D.Vbat)], [0 0 yl yl], [1 0.93 0.75], ...
    'EdgeColor', 'none', 'DisplayName', 'dải áp pin 12,5–14,3 V');
col = [0.45 0.45 0.45; 0.1 0.45 0.9];
for j = 1:numel(D.codes)
    lab = 'TCT, mã 511 (cố định, làm mốc)';
    if D.codes(j) ~= 511, lab = sprintf('mã %d = %s, đóng %s', D.codes(j), dec2bin(D.codes(j), 9), on_list(D.codes(j))); end
    plot(D.V, D.V .* max(D.I(:, j), 0), 'LineWidth', 2, 'Color', col(min(j, 2), :), 'DisplayName', lab);
end
ylim([0 yl]);  xlabel('Điện áp dàn (V)');  ylabel('Công suất (W)');
title(sprintf('P–V từ Simulink pv4x4 (khóa %.0f mOhm)', 1e3 * Rsw));
legend('Location', 'northwest');
figure(f);
end

function open_model(cfg, G, T, code, Rsw)
mdl = cfg.mdl_array4;
open_system(fullfile(cfg.modeldir, [mdl '.slx']));
[~, S] = pv_grid_code2sm(code, 4);
hws = get_param(mdl, 'ModelWorkspace');
assignin(hws, 'G', G);  assignin(hws, 'T', T);  assignin(hws, 'S', S);  assignin(hws, 'Rsw', Rsw);
fprintf('\nĐã mở %s với G, T và S = mã %d. Sửa G hoặc S trong Model Workspace rồi bấm Run;\n', mdl, code);
fprintf('xem đường I-V trong Simscape Results Explorer (CVS: v, i). Không lưu model khi đóng.\n');
end

function W = run_transient(cfg, G, T, code)
mdl = cfg.mdl_transient4;
load_system(fullfile(cfg.modeldir, [mdl '.slx']));
[~, Sb] = pv_grid_code2sm(code, 4);
in = Simulink.SimulationInput(mdl);
in = in.setVariable('G', G, 'Workspace', mdl);
in = in.setVariable('T', T, 'Workspace', mdl);
in = in.setVariable('Sa', ones(1, 9), 'Workspace', mdl);
in = in.setVariable('Sb', Sb, 'Workspace', mdl);
fprintf('\nQuá độ: TCT -> mã %d lúc 10 ms, pin %.1f V qua dây %.0f mOhm ...\n', code, cfg.Vbat, 1e3*cfg.tr.Rline);
out = sim(in);
lg = out.simlog;
t = lg.CVS.i.series.time;
W.t = t;  W.Iarr = abs(lg.CVS.i.series.values('A'));
sw = sl_grid_names(4);
W.isw = zeros(numel(t), 9);
for k = 1:9, W.isw(:, k) = lg.(sw{k}).i.series.values('A'); end
% Bỏ 2 ms đầu: tụ Cpv nạp lúc khởi động (không phải quá độ do đổi khóa)
f = figure('Name', 'Quá độ 4x4', 'Color', 'w');
try, theme(f, 'light'); catch, end
subplot(2, 1, 1);  plot(1e3*t, W.isw, 'LineWidth', 1.2);  grid on;  ylabel('I khóa (A)');
legend(sw, 'NumColumns', 3, 'Location', 'best');  xlim([2, 1e3*t(end)]);
title(sprintf('TCT -> mã %d lúc 10 ms', code));
subplot(2, 1, 2);  plot(1e3*t, W.Iarr, 'LineWidth', 1.2);  grid on;  xlim([2, 1e3*t(end)]);
ylabel('I dàn vào pin (A)');  xlabel('t (ms)');
fprintf('   I dàn %.2f A -> %.2f A\n', mean(W.Iarr(t > 0.005 & t < 0.0095)), mean(W.Iarr(t > t(end) - 0.002)));
end
