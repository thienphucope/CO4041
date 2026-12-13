function out = run_timeslots(p, tag)
%RUN_TIMESLOTS  Phân hoá 16 trạng thái công tắc theo khung giờ trong ngày (điều kiện thành phố).
%   Quét hết 512 kiểu che 3 x 3 cho từng kịch bản (nắng, nhiệt độ trời), tấm theo mô hình NOCT:
%   T = Tamb + G/800 * (NOCT - 20), NOCT = 45 °C; tấm bị che nhận 30 % nắng (như run_exhaustive).
%   Kịch bản giờ (giả thiết, miền Nam):
%     7-9 h / 15-17 h : 400 W/m², trời 28 °C   (bóng cây, nhà gần)
%     9-11 h / 13-15 h: 750 W/m², trời 32 °C   (bóng nhà rất cao)
%     11-13 h         : 1000 W/m², trời 33 °C  (hầu như không bị che)
%   cộng quét nhiệt độ tấm 35..55 °C ở 1000 W/m² để tìm ngưỡng.
%   Chỉ tiêu (mỗi áp pin): số trạng thái tối thiểu để kiểu che nào cũng đạt trong 0,5 % tốt nhất,
%   tỉ lệ cao nhất của 1 trạng thái, lợi khi đổi cấu hình so với giữ cấu hình cố định tốt nhất.
%   Ghi results/timeslots.mat, results/timeslots.csv.
%   out = run_timeslots(p, tag)   tham số tấm khác (pv_module_params); tag thêm vào tên file
%                                 (vd '_voc85' -> timeslots_voc85.mat/.csv), không đè bản mặc định.
%   Có pool song song (gcp) thì quét kiểu che bằng parfor.
if nargin < 1 || isempty(p), p = pv_module_params(); end
if nargin < 2, tag = ''; end

NOCT = 45;
sc = struct('name', {}, 'Gsun', {}, 'Tamb', {}, 'Tfix', {});
sc(end+1) = struct('name', 'sang-chieu 7-9/15-17', 'Gsun', 400,  'Tamb', 28, 'Tfix', NaN);
sc(end+1) = struct('name', 'giua 9-11/13-15',     'Gsun', 750,  'Tamb', 32, 'Tfix', NaN);
sc(end+1) = struct('name', 'trua 11-13',          'Gsun', 1000, 'Tamb', 33, 'Tfix', NaN);
for Tc = 35:5:55
    sc(end+1) = struct('name', sprintf('T tam %d C, 1000 W/m2', Tc), 'Gsun', 1000, 'Tamb', NaN, 'Tfix', Tc); %#ok<AGROW>
end

Vbat = [12.5 13 13.5 14];
V = (0:0.1:max(23.5, ceil(3.15 * p.Voc)))';   % đủ trùm 3 x Voc để Pmax đúng
[states, labels] = pv_states();
nS = size(states, 1);  nB = 512;
tolW = 0.005;  tolEq = 0.01;
outdir = fullfile(fileparts(mfilename('fullpath')), '..', 'results');
rows = {};
out = struct([]);

for k = 1:numel(sc)
    s = sc(k);
    if isnan(s.Tfix), Tf = @(G) s.Tamb + G / 800 * (NOCT - 20);
    else,             Tf = @(G) s.Tfix * ones(size(G)); end
    P = zeros(nB, nS, numel(Vbat) + 1);
    t0 = tic;
    Gsun = s.Gsun;  nM = numel(Vbat) + 1;
    parfor b = 0:nB-1
        bt = bitget(b, 9:-1:1);
        G = reshape(Gsun * (1 - 0.7 * bt), 3, 3)';
        T = Tf(G);
        Pb = zeros(1, nS, nM);
        for j = 1:nS
            Pv = V .* pv_array_iv(V, G, states(j, :), p, T);
            Pb(1, j, 1:end-1) = interp1(V, Pv, Vbat);
            Pb(1, j, end) = max(Pv);
        end
        P(b+1, :, :) = Pb;
    end
    fprintf('\n[%d/%d] %s: tấm nắng %.0f °C, xong %.0f s\n', k, numel(sc), s.name, Tf(s.Gsun), toc(t0));
    out(k).sc = s;  out(k).P = P;  out(k).Tsun = Tf(s.Gsun);
    mn = [arrayfun(@(v) sprintf('%.1f V', v), Vbat, 'UniformOutput', false), {'Pmax'}];
    for m = 1:numel(mn)
        Pm = P(:, :, m);  best = max(Pm, [], 2);
        eq = min(Pm, [], 2) >= (1 - tolEq) * best;
        ok = Pm >= (1 - tolW) * best;
        [~, am] = max(Pm, [], 2);
        h = accumarray(am(~eq), 1, [nS 1])';
        rem = ~eq;  cover = [];
        while any(rem)
            [~, j] = max(sum(ok(rem, :), 1));  cover(end+1) = j; %#ok<AGROW>
            rem = rem & ~ok(:, j);
        end
        [~, fx] = max(mean(Pm, 1));
        g = 100 * (best ./ Pm(:, fx) - 1);
        share = 100 * max(h) / max(1, sum(h));
        fprintf('  %-7s cần %2d trạng thái | áp đảo nhất %4.1f %% | cố định tốt nhất %-6s | đổi hơn cố định %+5.1f %% (>5 %%: %3d, max %+5.1f %%)\n', ...
            mn{m}, numel(cover), share, labels{fx}, mean(g), sum(g > 5), max(g));
        rows(end+1, :) = {s.name, Tf(s.Gsun), mn{m}, sum(eq), numel(cover), share, labels{fx}, ...
            mean(g), sum(g > 5), max(g), num2str(h)}; %#ok<AGROW>
    end
end

R.out = out;  R.labels = labels;  R.states = states;  R.Vbat = Vbat;  R.NOCT = NOCT;
R.p = p;
save(fullfile(outdir, ['timeslots' tag '.mat']), '-struct', 'R');
fid = fopen(fullfile(outdir, ['timeslots' tag '.csv']), 'w');
fprintf(fid, 'scenario,T_sun_C,metric,n_equal,n_states_needed,max_share_pct,fixed_best,switch_vs_fixed_mean_pct,switch_vs_fixed_n_over5,switch_vs_fixed_max_pct,argmax_hist\n');
for r = 1:size(rows, 1)
    fprintf(fid, '%s,%.1f,%s,%d,%d,%.1f,%s,%.2f,%d,%.1f,%s\n', rows{r, :});
end
fclose(fid);
end
