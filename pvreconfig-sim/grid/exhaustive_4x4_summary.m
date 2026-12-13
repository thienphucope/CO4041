function S = exhaustive_4x4_summary(R)
%EXHAUSTIVE_4X4_SUMMARY  Tóm tắt run_exhaustive_4x4: cấu hình tốt nhất có đổi theo kiểu che không, lợi bao nhiêu.
%   S = exhaustive_4x4_summary(R)   R từ run_exhaustive_4x4 hoặc load('results/exhaustive_4x4*.mat')
%   Mọi thống kê tính theo kiểu che gốc (đại diện nhân trọng số R.w), không gồm kiểu tầm thường.
%   - "như nhau": mọi trạng thái chênh < 1 % so với tốt nhất
%   - "thắng": trong nhóm cách tốt nhất < 0,5 %, chọn trạng thái ít công tắc đóng nhất (như bản 3 x 3)
%   - "TCT đạt": TCT nằm trong 0,5 % tốt nhất
%   - "cần": số trạng thái tối thiểu (tham lam) để mọi kiểu che gốc có một trạng thái trong 0,5 % tốt nhất
%   - "cố định": trạng thái có P trung bình cao nhất trên kiểu che gốc (bung ảnh lật của đại diện);
%     "đổi>cđ": luôn chọn tốt nhất so với giữ cố định
%   - Danh sách "thắng nhiều nhất" đếm trên kiểu che gốc, in cho mọi chỉ tiêu có "cần" > 1
%   Ghi results/exhaustive_4x4_summary<suffix>.csv.

tolW = 0.005;  tolEq = 0.01;
R.P = max(double(R.P), 0);                % áp cao hơn Voc dàn: P âm, coi như 0
if ~isfield(R, 'name')                    % .mat lưu trước 17/11 không có tên: suy từ kmax, Gsh
    if R.kmax >= 16,     base = 'exhaustive_4x4_full';
    elseif R.kmax == 4,  base = 'exhaustive_4x4';
    else,                base = sprintf('exhaustive_4x4_k%d', R.kmax);
    end
    R.name = [base R.th.suffix];
    if R.Gsh ~= 300, R.name = sprintf('%s_G%g', R.name, R.Gsh); end
end
[nU, nS, nM] = size(R.P);
L = size(R.SmAll, 1);
w = R.w(:);  W = sum(w);
mname = [arrayfun(@(v) sprintf('%g V', v), R.Vbat, 'UniformOutput', false), {'Pmax'}];
named = [0, nS - 1, bin2dec('101010101'), bin2dec('010101010')] + 1;   % SP TCT BL HC
nname = {'SP', 'TCT', 'BL', 'HC'};
nclosed = squeeze(sum(sum(R.SmAll, 1), 2));
lab = @(s) sprintf('%s', dec2bin(s - 1, L * L));

% Hoán vị trạng thái khi lật dàn (để tính "cần" trên kiểu che gốc, không chỉ đại diện)
enc9 = @(Sm) (2.^(L*L-1:-1:0)) * reshape(Sm', [], 1);
perm = zeros(nS, 4);
for s = 1:nS
    Sm = R.SmAll(:, :, s);
    perm(s, :) = 1 + [enc9(Sm), enc9(flipud(Sm)), enc9(fliplr(Sm)), enc9(rot90(Sm, 2))];
end
w16 = 2.^(15:-1:0);
enc16 = @(B) w16 * reshape(B', [], 1);
dec16 = @(b) reshape(bitget(b, 16:-1:1), 4, 4)';

% D(u,g): ảnh lật g (gốc, trên-dưới, trái-phải, xoay 180°) của đại diện u là một kiểu che gốc mới.
% Ảnh lật g ở trạng thái perm(s,g) cho đúng P(u,s).
D = false(nU, 4);
for u = 1:nU
    B = dec16(R.codes(u));
    cs = [R.codes(u), enc16(flipud(B)), enc16(fliplr(B)), enc16(rot90(B, 2))];
    [~, gi] = unique(cs, 'stable');
    D(u, gi) = true;
end
assert(isequal(sum(D, 2), double(w)), 'Số ảnh lật khác nhau không khớp R.w');

fprintf('\n=== Tóm tắt 4 x 4, %s, che %g W/m², <= %d tấm che: %d kiểu gốc (%d đại diện), bỏ %d kiểu tầm thường ===\n', ...
    R.th.desc, R.Gsh, R.kmax, W, nU, R.nTrivW);
fprintf('%-7s %7s %7s | %5s %5s %5s %5s %5s | %4s | %-10s %7s %6s %6s | %7s %6s %6s\n', ...
    'Chỉ tiêu', 'nh.nhau', 'TCT đạt', nname{:}, 'khác', 'cần', 'cố định', 'đổi>cđ', '>5%', 'max', 'hơnTCT', '>5%', 'max');
S = struct([]);
for m = 1:nM
    P = R.P(:, :, m);
    best = max(P, [], 2);
    ok = P >= (1 - tolW) * best;                    % nU x nS
    eq = min(P, [], 2) >= (1 - tolEq) * best;
    win = zeros(nU, 1);
    for u = 1:nU
        c = find(ok(u, :));
        [~, j] = min(nclosed(c) * 100 + ~ismember(c, named)' * 10);
        win(u) = c(j);
    end
    cnt = zeros(1, 5);
    for j = 1:4, cnt(j) = sum(w(~eq & win == named(j))); end
    cnt(5) = sum(w(~eq)) - sum(cnt(1:4));
    tctOK = sum(w(ok(:, named(2))));

    % "cần": tập phủ trên kiểu che gốc (mỗi đại diện bung ra các ảnh lật khác nhau)
    cover = false(4 * nU, nS);  nr = 0;
    for u = 1:nU
        B = dec16(R.codes(u));
        cs = [R.codes(u), enc16(flipud(B)), enc16(fliplr(B)), enc16(rot90(B, 2))];
        [~, gi] = unique(cs, 'stable');
        good = find(ok(u, :));
        for g = gi(:)'
            nr = nr + 1;
            cover(nr, perm(good, g)) = true;
        end
    end
    cover = cover(1:nr, :);
    need = greedy_cover(cover);

    % "cố định": P TB trên kiểu che gốc (bung ảnh lật; trước 18/11 tính trên đại diện nhân w,
    % sai với trạng thái không đối xứng)
    sumP = zeros(1, nS);
    for g = 1:4
        sumP(perm(:, g)) = sumP(perm(:, g)) + sum(P(D(:, g), :), 1);
    end
    [~, fx] = max(sumP / W);
    gFx = [];                                       % lợi trên từng kiểu che gốc
    for g = 1:4
        s0 = find(perm(:, g) == fx);                % trạng thái của đại diện ứng với fx sau khi lật
        gFx = [gFx; 100 * (best(D(:, g)) ./ P(D(:, g), s0) - 1)]; %#ok<AGROW>
    end
    gTCT = 100 * (best ./ P(:, named(2)) - 1);

    % "thắng" trên từng kiểu che gốc: cùng luật chọn, áp cho ảnh lật
    winAll = zeros(W, 1);  eqAll = false(W, 1);  r = 0;
    for u = 1:nU
        good = find(ok(u, :));
        for g = find(D(u, :))
            c = sort(perm(good, g))';
            [~, j] = min(nclosed(c) * 100 + ~ismember(c, named)' * 10);
            r = r + 1;  winAll(r) = c(j);  eqAll(r) = eq(u);
        end
    end

    fprintf('%-7s %7d %6.0f%% | %5d %5d %5d %5d %5d | %4d | %-10s %+6.2f%% %6d %+5.1f%% | %+6.2f%% %6d %+5.1f%%\n', ...
        mname{m}, sum(w(eq)), 100 * tctOK / W, cnt, numel(need), name_of(fx, named, nname, lab), ...
        mean(gFx), sum(gFx > 5), max(gFx), (w' * gTCT) / W, sum(w(gTCT > 5)), max(gTCT));
    S(m).metric = mname{m};  S(m).n_equal = sum(w(eq));  S(m).tct_ok = tctOK;  S(m).wins = cnt;
    S(m).need = numel(need);  S(m).need_states = need;  S(m).fixed = name_of(fx, named, nname, lab);
    S(m).gFx = gFx;  S(m).gTCT = gTCT;  S(m).win = win;  S(m).ok = ok;
    S(m).winAll = winAll;  S(m).eqAll = eqAll;
end

% Chi tiết cho Pmax
m = nM;  Sm_ = S(m);
best = max(R.P(:, :, m), [], 2);
fprintf('\nPmax theo số tấm bị che:\n%-3s %6s %8s %8s %8s %8s %8s\n', 'k', 'n gốc', 'nh.nhau', 'TCT đạt', 'hơnTCT', '>5%', 'max');
eq = min(R.P(:, :, m), [], 2) >= (1 - tolEq) * best;
for k = 1:R.kmax
    i = (R.k == k);
    if ~any(i), continue; end
    fprintf('%-3d %6d %8d %7.0f%% %+7.2f%% %8d %+7.1f%%\n', k, sum(w(i)), sum(w(i & eq)), ...
        100 * sum(w(i & Sm_.ok(:, named(2)))) / sum(w(i)), (w(i)' * Sm_.gTCT(i)) / sum(w(i)), ...
        sum(w(i & Sm_.gTCT > 5)), max(Sm_.gTCT(i)));
end

for mm = 1:nM                                     % mọi chỉ tiêu cần hơn 1 trạng thái
    if S(mm).need <= 1, continue; end
    e = S(mm).eqAll;
    fprintf('\n%s, trạng thái thắng nhiều nhất (theo kiểu che gốc, không tính "như nhau"):\n', mname{mm});
    ws = accumarray(S(mm).winAll(~e), 1, [nS 1]);
    [ws, ord] = sort(ws, 'descend');
    for j = 1:min(12, nnz(ws))
        fprintf('  %-10s %3d công tắc đóng  %5d kiểu\n', name_of(ord(j), named, nname, lab), nclosed(ord(j)), ws(j));
    end
    fprintf('  (%d trạng thái có lúc thắng; tập "cần" %d trạng thái: %s)\n', nnz(ws), S(mm).need, ...
        strjoin(arrayfun(@(s) name_of(s, named, nname, lab), S(mm).need_states, 'UniformOutput', false), ' '));
end

fprintf('\nPmax, 10 kiểu che hơn TCT nhiều nhất:\n');
[g, ord] = sort(Sm_.gTCT, 'descend');
for j = 1:min(10, nU)
    u = ord(j);
    fprintf('  %s  k=%d  TCT %.1f W, tốt nhất %.1f W (%s)  %+5.1f%%\n', ...
        mat2str(dec16(R.codes(u))), R.k(u), R.P(u, named(2), m), best(u), ...
        name_of(Sm_.win(u), named, nname, lab), g(j));
end

outdir = fullfile(fileparts(mfilename('fullpath')), '..', 'results');
fid = fopen(fullfile(outdir, [strrep(R.name, 'exhaustive_4x4', 'exhaustive_4x4_summary') '.csv']), 'w');
fprintf(fid, 'metric,n_patterns,n_equal,tct_within_0p5,win_SP,win_TCT,win_BL,win_HC,win_other,need,fixed_best,switch_vs_fixed_mean_pct,switch_vs_fixed_n_over5,switch_vs_fixed_max_pct,switch_vs_TCT_mean_pct,switch_vs_TCT_n_over5,switch_vs_TCT_max_pct\n');
for m = 1:nM
    fprintf(fid, '%s,%d,%d,%d,%d,%d,%d,%d,%d,%d,%s,%.3f,%d,%.2f,%.3f,%d,%.2f\n', S(m).metric, W, S(m).n_equal, ...
        S(m).tct_ok, S(m).wins, S(m).need, S(m).fixed, mean(S(m).gFx), sum(S(m).gFx > 5), max(S(m).gFx), ...
        (w' * S(m).gTCT) / W, sum(w(S(m).gTCT > 5)), max(S(m).gTCT));
end
fclose(fid);
end

% ------------------------------------------------------------------------
function sel = greedy_cover(C)
%GREEDY_COVER  Chọn cột của C (logic, hàng = phần tử cần phủ) theo kiểu tham lam đến khi phủ hết.
sel = [];
left = true(size(C, 1), 1);
while any(left)
    [n, j] = max(sum(C(left, :), 1));
    if n == 0, break; end
    sel(end+1) = j; %#ok<AGROW>
    left = left & ~C(:, j);
end
end

function s = name_of(idx, named, nname, lab)
j = find(named == idx, 1);
if isempty(j), s = lab(idx); else, s = nname{j}; end
end
