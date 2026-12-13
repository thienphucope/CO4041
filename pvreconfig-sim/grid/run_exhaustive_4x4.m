function R = run_exhaustive_4x4(th, Gsh, kmax, chunk, nw)
%RUN_EXHAUSTIVE_4X4  Quét kiểu che 2 mức của dàn 4 x 4 (<= kmax tấm bị che) x 512 trạng thái công tắc.
%   R = run_exhaustive_4x4()                     25 °C, che 300 W/m², tối đa 4 tấm bị che
%   R = run_exhaustive_4x4(th, Gsh, 16)          quét đủ 2^16 kiểu che
%   R = run_exhaustive_4x4(th, Gsh, kmax, chunk) số kiểu che đại diện mỗi đợt lưu (mặc định 1000)
%   R = run_exhaustive_4x4(th, Gsh, kmax, chunk, nw)  số worker parpool (mặc định 5; mỗi worker
%       khoảng 0,3-0,4 GB RAM. Máy 13,7 GB đang mở Chrome/VS Code: 12 worker không mở được,
%       8 worker làm bộ nhớ cam kết lên 98-99 %, dễ đơ máy)
%   Chỉ tiêu chính: Pmax (MPPT). Lưu thêm P tại vài áp pin để xét bộ sạc PWM sau.
%
%   Giảm tải:
%   - Gộp kiểu che tương đương do lật trên-dưới / trái-phải (kèm lật ma trận công tắc);
%     mỗi kiểu đại diện mang trọng số = số kiểu che gốc nó thay mặt.
%   - Bỏ kiểu che chắc chắn mọi trạng thái bằng nhau: mọi cột giống hệt nhau (vd che cả hàng),
%     hoặc mọi cột che kín / sạch hết (vd che cả cột). Khi đó các nút cùng hàng cùng áp,
%     công tắc không có dòng.
%   Lưu theo đợt vào results/cache/<tên>/chunk_XXXX.mat: bị ngắt thì gọi lại đúng lệnh, các đợt
%   đã xong được nạp lại, không tính lại.
%   Kiểu che: mã 16 bit đọc theo hàng G11 G12 G13 G14 G21 ... G44 (1 = bị che).
%   Trạng thái s = 0..511: bit đọc theo hàng Sm(1,1) Sm(1,2) Sm(1,3) Sm(2,1) ... Sm(3,3) (như run_grid).
%   Ghi results/exhaustive_4x4<_full|_kN><suffix>.mat và in tóm tắt (exhaustive_4x4_summary).
if nargin < 1, th = pv_thermal('stc'); end
if nargin < 2, Gsh = 300; end
if nargin < 3, kmax = 4; end
if nargin < 4, chunk = 1000; end
if nargin < 5, nw = 5; end

N = 4;  L = N - 1;  nSw = L * L;  nS = 2^nSw;
p = pv_module_params();
V = (0:0.25:N * p.Voc + 2)';
Vbat = [13 26 28.8];                      % P tại áp ghim PWM (hệ 12 V, 24 V), để dùng sau
nM = numel(Vbat) + 1;                     % trang cuối = Pmax

if kmax >= 16,     name = 'exhaustive_4x4_full';
elseif kmax == 4,  name = 'exhaustive_4x4';
else,              name = sprintf('exhaustive_4x4_k%d', kmax);
end
name = [name th.suffix];
name = [name p.tag];                      % bộ số tấm, diode ('' = bộ cũ, trùng kết quả cũ)
if Gsh ~= 300, name = sprintf('%s_G%g', name, Gsh); end
outdir = fullfile(fileparts(mfilename('fullpath')), '..', 'results');
cdir = fullfile(outdir, 'cache', name);
if ~exist(cdir, 'dir'), mkdir(cdir); end

% --- Liệt kê kiểu che, gộp đối xứng, bỏ kiểu tầm thường
w16 = 2.^(15:-1:0);
enc = @(B) w16 * reshape(B', [], 1);
dec = @(b) reshape(bitget(b, 16:-1:1), N, N)';
codes = zeros(2^16, 1);  wts = zeros(2^16, 1);  nU = 0;  nTriv = 0;  nTrivW = 0;
for b = 0:2^16 - 1
    B = dec(b);
    k = sum(B(:));
    if k == 0 || k > kmax, continue; end
    cands = [b, enc(flipud(B)), enc(fliplr(B)), enc(rot90(B, 2))];
    if b ~= min(cands), continue; end
    w = numel(unique(cands));            % số kiểu gốc trong lớp tương đương
    colSame = all(all(B == B(:, 1)));
    colUni  = all(all(B == B(1, :)));
    if colSame || colUni
        nTriv = nTriv + 1;  nTrivW = nTrivW + w;
        continue;
    end
    nU = nU + 1;  codes(nU) = b;  wts(nU) = w;
end
codes = codes(1:nU);  wts = wts(1:nU);
kk = arrayfun(@(b) sum(bitget(b, 1:16)), codes);
nCh = ceil(nU / chunk);
fprintf('\n4 x 4, %s, che %g W/m², <= %d tấm bị che -> %s\n', th.desc, Gsh, kmax, name);
fprintf('Kiểu che gốc: %d; sau gộp đối xứng: %d đại diện; bỏ %d lớp tầm thường (%d kiểu gốc); %d đợt\n', ...
    sum(wts) + nTrivW, nU, nTriv, nTrivW, nCh);

% --- Ma trận công tắc của từng trạng thái
SmAll = false(L, L, nS);
for s = 0:nS-1
    SmAll(:, :, s+1) = reshape(bitget(s, nSw:-1:1), L, L)';
end

% --- Tự kiểm tra: lật kiểu che + lật công tắc cho cùng Pmax
rng(7);
for t = 1:3
    B = dec(codes(randi(nU)));  s = randi(nS);
    G = 1000 - (1000 - Gsh) * B;  Sm = SmAll(:, :, s);
    P0 = pmax_of(V, pv_grid_iv(V, G, Sm, p, th.T(G)));
    P1 = pmax_of(V, pv_grid_iv(V, flipud(G), flipud(Sm), p, th.T(flipud(G))));
    P2 = pmax_of(V, pv_grid_iv(V, fliplr(G), fliplr(Sm), p, th.T(fliplr(G))));
    if abs(P1 - P0) > 1e-3 * P0 || abs(P2 - P0) > 1e-3 * P0
        error('Đối xứng không giữ: P = %.3f / %.3f / %.3f W', P0, P1, P2);
    end
end
fprintf('Tự kiểm tra đối xứng: đạt\n');

% --- Quét theo đợt
try
    if isempty(gcp('nocreate'))
        c = parcluster('Processes');
        c.NumWorkers = max(c.NumWorkers, nw);
        parpool(c, nw);
    end
catch err
    fprintf('Không mở được parpool (%s), chạy tuần tự\n', err.message);
end
t0 = tic;  nDone = 0;
P = zeros(nU, nS, nM, 'single');
Tf = th.T;
for ch = 1:nCh
    idx = (ch - 1) * chunk + 1 : min(ch * chunk, nU);
    f = fullfile(cdir, sprintf('chunk_%04d.mat', ch));
    if exist(f, 'file')
        C = load(f);
        if isequal(C.codes, codes(idx)) && C.Gsh == Gsh && isequal(C.Vbat, Vbat)
            P(idx, :, :) = C.P;
            fprintf('Đợt %d/%d: nạp lại từ cache\n', ch, nCh);
            continue;
        end
        fprintf('Đợt %d/%d: cache không khớp, tính lại\n', ch, nCh);
    end
    tc = tic;
    cc = codes(idx);
    Pc = zeros(numel(idx), nS, nM, 'single');
    parfor u = 1:numel(idx)
        G = 1000 - (1000 - Gsh) * dec(cc(u)); %#ok<PFBNS>
        T = Tf(G);
        Pu = zeros(nS, nM);
        for s = 1:nS
            I = pv_grid_iv(V, G, SmAll(:, :, s), p, T);
            Pu(s, :) = [interp1(V, V .* I, Vbat), pmax_of(V, I)];
        end
        Pc(u, :, :) = reshape(single(Pu), 1, nS, nM);
    end
    P(idx, :, :) = Pc;
    C = struct('codes', cc, 'P', Pc, 'Gsh', Gsh, 'Vbat', Vbat); %#ok<NASGU>
    save(f, '-struct', 'C');
    nDone = nDone + numel(idx);
    left = nU - idx(end);
    rate = toc(t0) / nDone;
    fprintf('Đợt %d/%d: %d kiểu che trong %.0f s; còn %d kiểu, ước %.1f h  [%s]\n', ch, nCh, ...
        numel(idx), toc(tc), left, left * rate / 3600, char(datetime('now', 'Format', 'dd/MM HH:mm')));
end
fprintf('Xong %d kiểu che x %d trạng thái trong %.0f s\n', nU, nS, toc(t0));

R.P = P;  R.codes = codes;  R.w = wts;  R.k = kk;  R.Vbat = Vbat;
R.th = th;  R.Gsh = Gsh;  R.kmax = kmax;  R.nTriv = nTriv;  R.nTrivW = nTrivW;
R.SmAll = SmAll;  R.name = name;
save(fullfile(outdir, [name '.mat']), '-struct', 'R');
exhaustive_4x4_summary(R);
end

% ------------------------------------------------------------------------
function Pm = pmax_of(V, I)
%PMAX_OF  Pmax trên lưới thô, tinh chỉnh bằng parabol qua 3 điểm quanh đỉnh.
P = V(:) .* I(:);
[Pm, j] = max(P);
if j > 1 && j < numel(P)
    a = P(j-1);  b = P(j);  c = P(j+1);
    d = a - 2*b + c;
    if d < 0, Pm = b - (a - c)^2 / (8 * d); end
end
end
