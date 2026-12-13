function [P, codes] = pv_grid_states(G, T, p, Vbat, codes, V)
%PV_GRID_STATES  Công suất mọi trạng thái khóa ngang của dàn N x N (mô hình tham chiếu).
%   [P, codes] = pv_grid_states(G, T, p, Vbat)              mọi mã 0 .. 2^((N-1)^2) - 1
%   [P, codes] = pv_grid_states(G, T, p, Vbat, codes, V)    chỉ các mã cho trước, lưới áp V
%   G, T   : N x N bức xạ [W/m^2] và nhiệt độ tấm [°C] (T vô hướng = mọi tấm)
%   Vbat   : vector áp pin [V] (bộ sạc PWM ghim dàn theo áp pin)
%   P      : numel(codes) x (1 + numel(Vbat)): cột 1 = Pmax (MPPT), các cột sau = P tại Vbat
%   Mã: bit cao nhất = S11, thấp nhất = S(N-1)(N-1), 1 = đóng (4x4: SP 0, TCT 511, BL 341, HC 170).
%   Lưới mặc định 0,25 V như quét 4x4 (đủ để chọn trạng thái; so số liệu thì dùng lưới mịn hơn).
N = size(G, 1);  L = N - 1;
if nargin < 5 || isempty(codes), codes = 0:2^(L^2) - 1; end
if nargin < 6 || isempty(V)
    Voc = fzero(@(v) pv_module_current(v, 1000, min(T(:)), p), [0.5*p.Voc, 2*p.Voc]);
    V = (0:0.25:N * Voc + 1)';
end
P = zeros(numel(codes), 1 + numel(Vbat));
for k = 1:numel(codes)
    I = pv_grid_iv(V, G, pv_grid_code2sm(codes(k), N), p, T);
    m = pv_metrics(V, max(I, 0), Vbat);
    P(k, :) = [m.Pmax, m.Pbat(:)'];
end
end
