function S = exhaustive_summary(R)
%EXHAUSTIVE_SUMMARY  Tóm tắt kết quả run_exhaustive: cấu hình nào nổi lên, hơn bao nhiêu.
%   S = exhaustive_summary(R)   R từ run_exhaustive hoặc load('results/exhaustive_3x3*.mat')
%   - "như nhau": mọi trạng thái chênh < 1 % so với trạng thái tốt nhất
%   - "thắng": trạng thái ít công tắc đóng nhất trong nhóm cách tốt nhất < 0,5 %
%   - "cố định tốt nhất": trạng thái có P trung bình (đều trọng số mọi kiểu che) cao nhất
%   - "đổi cấu hình": luôn chọn trạng thái tốt nhất cho từng kiểu che, so với giữ cố định
%   Ghi results/exhaustive_summary<suffix>.csv.

tolW = 0.005;  tolEq = 0.01;
nM = numel(R.Vbat) + 1;
mname = [arrayfun(@(v) sprintf('%.1f V', v), R.Vbat, 'UniformOutput', false), {'Pmax'}];
named = [1, 16, bin2dec('1001') + 1, bin2dec('0110') + 1];     % SP TCT BL HC
nname = {'SP', 'TCT', 'BL', 'HC'};
nclosed = sum(R.states, 2);
k = sum(R.bits, 2);

fprintf('\n%s, che %g W/m², 512 kiểu che (đều trọng số)\n', R.th.desc, R.Gsh);
fprintf('%-7s %7s | %5s %5s %5s %5s %5s | %7s %6s %7s | %-8s %7s %6s %7s\n', 'Áp', 'nh.nhau', ...
    nname{:}, 'khác', 'hơnSP', '>5%', 'max', 'cố định', 'đổi>cđ', '>5%', 'max');
S = struct([]);
for m = 1:nM
    P = R.P(:, :, m);
    best = max(P, [], 2);
    eq = min(P, [], 2) >= (1 - tolEq) * best;
    win = zeros(size(best));
    for b = 1:numel(best)
        c = find(P(b, :) >= (1 - tolW) * best(b));
        [~, j] = min(nclosed(c) * 100 + ~ismember(c, named)' * 10);
        win(b) = c(j);
    end
    cnt = zeros(1, 5);
    for j = 1:4, cnt(j) = sum(~eq & win == named(j)); end
    cnt(5) = sum(~eq) - sum(cnt(1:4));
    gSP = 100 * (best ./ P(:, 1) - 1);
    [~, fx] = max(mean(P, 1));
    gFx = 100 * (best ./ P(:, fx) - 1);
    fprintf('%-7s %7d | %5d %5d %5d %5d %5d | %+6.1f%% %6d %+6.0f%% | %-8s %+6.1f%% %6d %+6.0f%%\n', ...
        mname{m}, sum(eq), cnt, mean(gSP), sum(gSP > 5), max(gSP), ...
        R.labels{fx}, mean(gFx), sum(gFx > 5), max(gFx));
    S(m).metric = mname{m};  S(m).n_equal = sum(eq);  S(m).wins = cnt;
    S(m).gainSP_mean = mean(gSP);  S(m).gainSP_n5 = sum(gSP > 5);  S(m).gainSP_max = max(gSP);
    S(m).fixed = R.labels{fx};  S(m).gainFx_mean = mean(gFx);
    S(m).gainFx_n5 = sum(gFx > 5);  S(m).gainFx_max = max(gFx);
    S(m).win = win;  S(m).gSP = gSP;  S(m).gFx = gFx;
end

% Theo số tấm bị che, ở 13 V
m = find(R.Vbat == 13);
fprintf('\nTheo số tấm bị che, 13 V:\n%-4s %4s %8s %8s %8s %8s\n', 'k', 'n', 'nh.nhau', 'hơnSP', 'đổi>cđ', 'cđ>5%');
P = R.P(:, :, m);  best = max(P, [], 2);
eq = min(P, [], 2) >= (1 - tolEq) * best;
for kk = 0:9
    i = (k == kk);
    fprintf('%-4d %4d %8d %+7.1f%% %+7.1f%% %8d\n', kk, sum(i), sum(eq(i)), ...
        mean(S(m).gSP(i)), mean(S(m).gFx(i)), sum(S(m).gFx(i) > 5));
end

outdir = fullfile(fileparts(mfilename('fullpath')), '..', 'results');
fid = fopen(fullfile(outdir, ['exhaustive_summary' R.th.suffix '.csv']), 'w');
fprintf(fid, 'metric,n_equal,win_SP,win_TCT,win_BL,win_HC,win_other,gainSP_mean_pct,gainSP_n_over5,gainSP_max_pct,fixed_best,switch_vs_fixed_mean_pct,switch_vs_fixed_n_over5,switch_vs_fixed_max_pct\n');
for m = 1:nM
    fprintf(fid, '%s,%d,%d,%d,%d,%d,%d,%.2f,%d,%.1f,%s,%.2f,%d,%.1f\n', S(m).metric, S(m).n_equal, ...
        S(m).wins, S(m).gainSP_mean, S(m).gainSP_n5, S(m).gainSP_max, S(m).fixed, ...
        S(m).gainFx_mean, S(m).gainFx_n5, S(m).gainFx_max);
end
fclose(fid);
end
