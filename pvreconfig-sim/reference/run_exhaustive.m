function R = run_exhaustive(th, Gsh, p, tag)
%RUN_EXHAUSTIVE  Quét hết 2^9 = 512 kiểu che 2 mức của dàn 3 x 3 x 16 trạng thái công tắc.
%   R = run_exhaustive()              25 °C, tấm bị che 300 W/m²
%   R = run_exhaustive(th, Gsh)       kịch bản nhiệt khác, mức che khác
%   R = run_exhaustive(th, Gsh, p, tag)  tham số tấm khác (pv_module_params), tag thêm vào
%                                     tên file kết quả (vd '_voc85') để không đè bản mặc định
%   Có pool song song (gcp) thì quét kiểu che bằng parfor.
%   Mỗi kiểu che: P tại áp pin 12,5 / 13 / 13,5 / 14 / 14,3 V (PWM) và Pmax (MPPT).
%   Kiểu che b = 0..511, bit đọc theo hàng PV11 PV12 PV13 PV21 ... PV33 (1 = bị che).
%   Ghi results/exhaustive_3x3<suffix>.mat và in bảng tóm tắt (exhaustive_summary).
if nargin < 1, th = pv_thermal('stc'); end
if nargin < 2, Gsh = 300; end
if nargin < 3 || isempty(p), p = pv_module_params(); end
if nargin >= 4 && ~isempty(tag)
    th.suffix = [th.suffix tag];  th.desc = sprintf('%s, Voc %.1f V', th.desc, p.Voc);
end

R.Vbat = [12.5 13 13.5 14 14.3];
V = (0:0.1:max(23.5, ceil(3.15 * p.Voc)))';   % đủ trùm 3 x Voc để Pmax đúng
[states, labels] = pv_states();
nS = size(states, 1);  nB = 512;
P = zeros(nB, nS, numel(R.Vbat) + 1);    % trang cuối = Pmax
bits = zeros(nB, 9);

fprintf('\nQuét %d kiểu che x %d trạng thái, %s, che %g W/m²\n', nB, nS, th.desc, Gsh);
t0 = tic;
Vbat = R.Vbat;  Tfun = th.T;  nM = numel(Vbat) + 1;
parfor b = 0:nB-1
    bt = bitget(b, 9:-1:1);
    bits(b+1, :) = bt;
    G = reshape(1000 - (1000 - Gsh) * bt, 3, 3)';
    T = Tfun(G);
    Pb = zeros(1, nS, nM);
    for s = 1:nS
        Pv = V .* pv_array_iv(V, G, states(s, :), p, T);
        Pb(1, s, 1:end-1) = interp1(V, Pv, Vbat);
        Pb(1, s, end) = max(Pv);
    end
    P(b+1, :, :) = Pb;
end
fprintf('Xong trong %.0f s\n', toc(t0));

R.P = P;  R.bits = bits;  R.labels = labels;  R.states = states;
R.th = th;  R.Gsh = Gsh;  R.p = p;
outdir = fullfile(fileparts(mfilename('fullpath')), '..', 'results');
save(fullfile(outdir, ['exhaustive_3x3' th.suffix '.mat']), '-struct', 'R');
exhaustive_summary(R);
end
