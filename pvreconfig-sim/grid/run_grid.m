function out = run_grid(R, C, th, nRand)
%RUN_GRID  So cấu hình dàn R x C (công tắc nối chéo) ở 13 V (PWM) và Pmax.
%   out = run_grid(4, 4)                         25 °C
%   out = run_grid(4, 4, pv_thermal('noct'))     tấm nóng ngoài trời
%   out = run_grid(4, 4, th, nRand)              thêm nRand ca che ngẫu nhiên (mặc định 40)
%
%   Cấu hình đặt tên (tổng quát hoá từ 3 x 3):
%     SP  = không công tắc nào đóng,  TCT = đóng hết,
%     BL  = bàn cờ Sm(l,c) = 1 khi l+c chẵn (3 x 3: 1001),  HC = phần bù của BL (3 x 3: 0110).
%   Ca che chuẩn: quét đủ 2^((R-1)(C-1)) trạng thái để lấy trạng thái tốt nhất.
%   Ca ngẫu nhiên: mỗi tấm bị che (300 W/m²) với xác suất 1/3, chỉ so 4 cấu hình đặt tên.
%   Ghi results/grid_<R>x<C><suffix>.csv và results/grid_random_<R>x<C><suffix>.csv.
if nargin < 3, th = pv_thermal('stc'); end
if nargin < 4, nRand = 40; end

Vbat = 13.0;
p = pv_module_params();
Vmax = R * p.Voc + 2;
V  = (0:0.1:Vmax)';                      % lưới mịn cho 4 cấu hình đặt tên
Vb = (0:0.25:Vmax)';                     % lưới thô cho quét đủ trạng thái

[L, K] = deal(R - 1, C - 1);
[ll, kk] = ndgrid(1:L, 1:K);
named.name = {'SP', 'TCT', 'BL', 'HC'};
named.Sm = {false(L, K), true(L, K), mod(ll + kk, 2) == 0, mod(ll + kk, 2) == 1};
nB = 2^(L*K);

cases = pv_grid_cases(R, C);
nC = numel(cases);
outdir = fullfile(fileparts(mfilename('fullpath')), '..', 'results');
tag = sprintf('%dx%d%s', R, C, th.suffix);
fprintf('\n=== Dàn %d x %d (%d tấm, %d công tắc, %d trạng thái), %s ===\n', R, C, R*C, L*K, nB, th.desc);

% --- Ca che chuẩn
t0 = tic;
Pn = zeros(nC, 4, 2);                     % (ca, cấu hình, [Pbat Pmax])
Pbest = zeros(nC, 2);  Sbest = zeros(nC, 2);
for k = 1:nC
    G = cases(k).G;  T = th.T(G);
    for j = 1:4
        m = pv_metrics(V, pv_grid_iv(V, G, named.Sm{j}, p, T), Vbat);
        Pn(k, j, :) = [m.Pbat m.Pmax];
    end
    for s = 0:nB-1
        Sm = reshape(bitget(s, L*K:-1:1), K, L)';
        m = pv_metrics(Vb, pv_grid_iv(Vb, G, Sm, p, T), Vbat);
        if m.Pbat > Pbest(k, 1) + 1e-6, Pbest(k, 1) = m.Pbat; Sbest(k, 1) = s; end
        if m.Pmax > Pbest(k, 2) + 1e-6, Pbest(k, 2) = m.Pmax; Sbest(k, 2) = s; end
    end
end
fprintf('Ca chuẩn: %d ca x (4 + %d trạng thái) trong %.0f s\n', nC, nB, toc(t0));

hdr = '%-11s %7s %7s %7s %7s %8s %7s\n';
row = '%-11s %7.1f %7.1f %7.1f %7.1f %8.1f %+6.1f%%\n';
ttl = {'P tại 13 V (W)', 'Pmax (W)'};  lbl = {'13 V', 'Pmax'};
for q = 1:2
    fprintf('\n%s\n', ttl{q});
    fprintf(hdr, 'Ca', 'SP', 'TCT', 'BL', 'HC', 'Tốt nhất', 'so SP');
    for k = 1:nC
        b = max(Pbest(k, q), max(Pn(k, :, q)));
        fprintf(row, cases(k).name, Pn(k, :, q), b, 100 * (b / Pn(k, 1, q) - 1));
    end
end

fid = fopen(fullfile(outdir, ['grid_' tag '.csv']), 'w');
fprintf(fid, 'case,config,state,Pbat_W,Pmax_W\n');
for k = 1:nC
    for j = 1:4
        fprintf(fid, '%s,%s,,%.4f,%.4f\n', cases(k).name, named.name{j}, Pn(k, j, :));
    end
    fprintf(fid, '%s,best_13V,%s,%.4f,\n', cases(k).name, dec2bin(Sbest(k, 1), L*K), Pbest(k, 1));
    fprintf(fid, '%s,best_Pmax,%s,,%.4f\n', cases(k).name, dec2bin(Sbest(k, 2), L*K), Pbest(k, 2));
end
fclose(fid);

% --- Ca ngẫu nhiên
t0 = tic;
s0 = rng;  rng(1000 + 10*R + C);
Pr = zeros(nRand, 4, 2);  Gs = cell(nRand, 1);
for k = 1:nRand
    G = 1000 * ones(R, C);
    G(rand(R, C) < 1/3) = 300;
    Gs{k} = G;  T = th.T(G);
    for j = 1:4
        m = pv_metrics(V, pv_grid_iv(V, G, named.Sm{j}, p, T), Vbat);
        Pr(k, j, :) = [m.Pbat m.Pmax];
    end
end
rng(s0);
fprintf('\nCa ngẫu nhiên: %d ca trong %.0f s\n', nRand, toc(t0));
fid = fopen(fullfile(outdir, ['grid_random_' tag '.csv']), 'w');
fprintf(fid, 'k,G,SP_bat,TCT_bat,BL_bat,HC_bat,SP_max,TCT_max,BL_max,HC_max\n');
for k = 1:nRand
    fprintf(fid, '%d,%s,%s\n', k, sprintf('%d ', Gs{k}'), sprintf('%.4f,', Pr(k, :, 1), Pr(k, :, 2)));
end
fclose(fid);

% Độ phân hoá: cấu hình tốt nhất (trong 4) hơn SP bao nhiêu, và chênh tốt nhất - kém nhất
for q = 1:2
    P = Pr(:, :, q);
    gain = 100 * (max(P, [], 2) ./ P(:, 1) - 1);
    spread = 100 * (1 - min(P, [], 2) ./ max(P, [], 2));
    fprintf('%-6s tốt nhất so SP: TB %+5.1f %%, max %+5.1f %%; chênh tốt-kém: TB %4.1f %%, max %4.1f %%; ca có chênh > 5 %%: %d/%d\n', ...
        lbl{q}, mean(gain), max(gain), mean(spread), max(spread), sum(spread > 5), nRand);
    out.rand(q) = struct('gain_mean', mean(gain), 'gain_max', max(gain), ...
        'spread_mean', mean(spread), 'spread_max', max(spread), 'n_over5', sum(spread > 5));
end
out.Pn = Pn;  out.Pbest = Pbest;  out.Sbest = Sbest;  out.Pr = Pr;  out.cases = cases;
end
