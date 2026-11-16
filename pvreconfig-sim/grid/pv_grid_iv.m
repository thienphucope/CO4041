function [I, Vpanel] = pv_grid_iv(V, G, Sm, p, T)
%PV_GRID_IV  Đường I-V dàn R x C có công tắc nối chéo (tổng quát hoá pv_array_iv).
%   [I, Vpanel] = pv_grid_iv(V, G, Sm, p, T)
%   V      : vector điện áp đầu ra dàn [V], nên tăng dần (dùng nghiệm trước làm điểm đầu)
%   G      : ma trận bức xạ R x C [W/m^2], G(r,c) = hàng r (1 = trên cùng, nối bus +), cột c
%            Mỗi cột là R tấm nối tiếp, C cột song song.
%   Sm     : ma trận (R-1) x (C-1) logic, Sm(l,c) = 1: nối nút l của cột c với cột c+1
%            (nút l nằm giữa hàng l và hàng l+1). zeros = SP, ones = TCT.
%            Với 3 x 3: Sm = [S1 S2; S3 S4] (cùng thứ tự với pv_array_iv).
%   p      : struct từ pv_module_params
%   T      : nhiệt độ cell [°C], vô hướng hoặc R x C (mặc định 25)
%   I      : dòng đầu ra dàn tại từng V [A] (dương = dàn phát)
%   Vpanel : R x C x numel(V) điện áp từng tấm
%
%   Công tắc đóng coi là lý tưởng (gộp nút). Giải KCL tại các nút trung gian bằng Newton.

[R, C] = size(G);
if nargin < 5, T = 25; end
if isscalar(T), T = T * ones(R, C); end
V = V(:);  Sm = logical(Sm);
nP = R * C;

% --- Gộp nút trung gian theo công tắc (union-find)
nN = (R - 1) * C;
id = reshape(1:nN, R - 1, C);             % id(l,c)
parent = 1:nN;
for l = 1:R-1
    for c = 1:C-1
        if Sm(l, c)
            ra = root(parent, id(l, c));  rb = root(parent, id(l, c+1));
            parent(max(ra, rb)) = min(ra, rb);
        end
    end
end
rN = arrayfun(@(i) root(parent, i), 1:nN);
[~, ~, unk] = unique(rN);
nU = max(unk);

% Tấm (r,c): cực + nối nút trên, cực - nối nút dưới. Mã nút: 0 = bus-, -1 = bus+, k>0 = ẩn k
plusN = zeros(R, C);  minusN = zeros(R, C);
for c = 1:C
    for r = 1:R
        if r == 1, plusN(r, c) = -1; else, plusN(r, c) = unk(id(r-1, c)); end
        if r == R, minusN(r, c) = 0;  else, minusN(r, c) = unk(id(r, c));  end
    end
end
plusN = plusN(:);  minusN = minusN(:);  Gv = G(:);  Tv = T(:);

A = zeros(nU, nP);
for k = 1:nP
    if plusN(k)  > 0, A(plusN(k),  k) = A(plusN(k),  k) + 1; end
    if minusN(k) > 0, A(minusN(k), k) = A(minusN(k), k) - 1; end
end
Jv = zeros(nP, nU);                       % d(v tấm)/dx
for k = 1:nP
    if plusN(k)  > 0, Jv(k, plusN(k))  = Jv(k, plusN(k))  + 1; end
    if minusN(k) > 0, Jv(k, minusN(k)) = Jv(k, minusN(k)) - 1; end
end
top = (plusN == -1);

x = zeros(nU, 1);
I = zeros(numel(V), 1);
Vpanel = zeros(R, C, numel(V));
for iv = 1:numel(V)
    Vo = V(iv);
    if iv == 1
        for u = 1:nU
            rows = [find(plusN == u); find(minusN == u)];
            x(u) = Vo * (1 - mean(mod(rows - 1, R) + 1) / R + 1 / (2*R));
        end
    end
    for it = 1:200
        vk = node_v(x, Vo, plusN) - node_v(x, Vo, minusN);
        [Id, dId] = pv_module_current(vk, Gv, Tv, p);
        F = A * Id;
        Jac = A * (dId .* Jv);
        dx = -Jac \ F;
        m = max(abs(dx));
        if m > 0.3, dx = dx * 0.3 / m; end       % giới hạn bước 0,3 V
        x = x + dx;
        if m < 1e-9, break; end
    end
    vk = node_v(x, Vo, plusN) - node_v(x, Vo, minusN);
    Id = pv_module_current(vk, Gv, Tv, p);
    I(iv) = sum(Id(top));
    Vpanel(:, :, iv) = reshape(vk, R, C);
end
end

% ------------------------------------------------------------------------
function v = node_v(x, Vo, n)
v = zeros(size(n));
v(n == -1) = Vo;
v(n > 0) = x(n(n > 0));
end

function r = root(parent, i)
while parent(i) ~= i, i = parent(i); end
r = i;
end
