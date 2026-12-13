function C = sl_check_grid(N, caseNames, tol_pct)
%SL_CHECK_GRID  Kiểm model Simulink dàn N x N (pv3x3 / pv4x4) so với mô hình tham chiếu pv_grid_iv.
%   C = sl_check_grid(4)                       9 ca che của pv_grid_cases, 25 °C và NOCT
%   C = sl_check_grid(4, {'deu','cheo'})       chỉ vài ca (chạy nhanh)
%   C = sl_check_grid(4, [], tol)              ngưỡng lệch tol % (mặc định 0,5 %)
%   Mỗi ca, mỗi kịch bản nhiệt: tham chiếu duyệt đủ mọi mã để tìm trạng thái tốt nhất (theo Pmax
%   và theo P ở 13 V), rồi chạy Simulink cho SP, TCT, BL, HC và các trạng thái tốt nhất đó.
%   Nhiệt độ đặt riêng từng tấm (NOCT: tấm che nguội hơn), khóa đóng gần lý tưởng (cfg.Rsw_check).
%   Ghi results/sl_check_<N>x<N>.csv. 4x4 đủ 9 ca: khoảng 15–20 phút (phần lớn là duyệt 512 mã).
if nargin < 1, N = 4; end
if nargin < 3, tol_pct = 0.5; end
cfg = sl_config();
p = pv_module_params();
cases = pv_grid_cases(N, N);
if nargin > 1 && ~isempty(caseNames), cases = cases(ismember({cases.name}, caseNames)); end
L = N - 1;  nS = 2^(L^2);
named = [0, nS - 1, named_code(N, 'BL'), named_code(N, 'HC')];
which = 'array';  if N == 4, which = 'array4'; end
Vb = cfg.Vbat_range;  i13 = 1 + find(Vb == cfg.Vbat, 1);
ths = {pv_thermal('stc'), pv_thermal('noct')};

vars = struct('G', {}, 'S', {}, 'T', {}, 'Rsw', {}, 'Vmax', {});
meta = zeros(0, 3);                          % [ca, kịch bản nhiệt, mã]
t0 = tic;
for k = 1:numel(cases)
    for h = 1:numel(ths)
        G = cases(k).G;  T = ths{h}.T(G);
        Pall = pv_grid_states(G, T, p, cfg.Vbat);          % cột 1 Pmax, cột 2 P(13 V)
        [~, bm] = max(Pall(:, 1));  [~, bb] = max(Pall(:, 2));
        sel = unique([named, bm - 1, bb - 1]);
        fprintf('%-11s %-5s tham chiếu %d mã: best Pmax %s, best P13 %s (%.0f s)\n', cases(k).name, ...
            ths{h}.name, nS, dec2bin(bm - 1, L^2), dec2bin(bb - 1, L^2), toc(t0));
        for c = sel
            [~, S] = pv_grid_code2sm(c, N);
            vars(end+1) = struct('G', G, 'S', S, 'T', T, 'Rsw', cfg.Rsw_check, 'Vmax', cfg.vmax(N)); %#ok<AGROW>
            meta(end+1, :) = [k, h, c]; %#ok<AGROW>
        end
    end
end
Vg = (0:cfg.dV:cfg.vmax(N))';
B = sl_sweep_batch(which, vars, Vg);
fprintf('Simulink: %d lần chạy, tổng %.1f phút\n', numel(vars), toc(t0) / 60);

n = numel(vars);  nb = numel(Vb);
Psl = nan(n, 1 + nb);  Pref = Psl;
for j = 1:n
    Iref = pv_grid_iv(Vg, vars(j).G, pv_grid_code2sm(meta(j, 3), N), p, vars(j).T);
    m = pv_metrics(Vg, max(Iref, 0), Vb);  Pref(j, :) = [m.Pmax, m.Pbat(:)'];
    if ~isempty(B.err{j})
        fprintf('LỖI %s: %s\n', cases(meta(j, 1)).name, strtok(B.err{j}, newline));
        continue;
    end
    ok = ~isnan(B.I(:, j));
    m = pv_metrics(Vg(ok), max(B.I(ok, j), 0), Vb);  Psl(j, :) = [m.Pmax, m.Pbat(:)'];
end
% Lệch tương đối; P gần 0 (áp pin cao hơn Voc dàn) thì so theo W, quy về % của Pmax
d = 100 * (Psl - Pref) ./ max(Pref, 0.05 * Pref(:, 1));

C = table({cases(meta(:, 1)).name}', cellfun(@(h) ths{h}.name, num2cell(meta(:, 2)), 'UniformOutput', false), ...
    meta(:, 3), string(dec2bin(meta(:, 3), L^2)), Psl(:, 1), Pref(:, 1), Psl(:, i13), Pref(:, i13), ...
    max(abs(d), [], 2), 'VariableNames', {'ca', 'nhiet', 'ma', 'bit', 'Pmax_sl', 'Pmax_ref', ...
    'P13_sl', 'P13_ref', 'lech_max_pct'});
for q = 1:nb
    C.(sprintf('P%s_sl', vtag(Vb(q)))) = Psl(:, 1 + q);
    C.(sprintf('P%s_ref', vtag(Vb(q)))) = Pref(:, 1 + q);
end
writetable(C, fullfile(cfg.resdir, sprintf('sl_check_%dx%d.csv', N, N)));

fprintf('\n== Simulink %dx%d so với tham chiếu (ngưỡng %.1f %%, Pmax và P tại %s V)\n', N, N, tol_pct, ...
    strjoin(arrayfun(@(v) sprintf('%g', v), Vb, 'UniformOutput', false), ' / '));
allok = true;
for k = unique(meta(:, 1))'
    for h = 1:numel(ths)
        r = meta(:, 1) == k & meta(:, 2) == h;
        e = max(C.lech_max_pct(r));
        ok = e <= tol_pct;  allok = allok && ok;
        fprintf('%-11s %-5s %2d trạng thái, lệch lớn nhất %5.2f %%  %s\n', cases(k).name, ths{h}.name, ...
            nnz(r), e, tern(ok, 'ĐẠT', '<-- LỆCH'));
    end
end
fprintf('%s. Chi tiết: results/sl_check_%dx%d.csv\n', tern(allok, 'TẤT CẢ ĐẠT', 'CÓ CA LỆCH'), N, N);
end

function c = named_code(N, name)
L = N - 1;  w = 2.^(L^2-1:-1:0);
[c0, l0] = meshgrid(1:L, 1:L);
switch name
    case 'BL', on = mod(l0 + c0, 2) == 0;     % 3x3: S11 S22 (1001); 4x4: 101010101 = 341
    case 'HC', on = mod(l0 + c0, 2) == 1;     % 3x3: S12 S21 (0110); 4x4: 010101010 = 170
end
c = w * reshape(on', [], 1);
end

function s = vtag(v)
s = strrep(sprintf('%g', v), '.', 'p');
end

function s = tern(c, a, b)
if c, s = a; else, s = b; end
end
