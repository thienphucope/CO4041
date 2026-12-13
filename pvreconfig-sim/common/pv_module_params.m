function p = pv_module_params(ds, bo)
%PV_MODULE_PARAMS  Tham số mô hình một diode cho 1 tấm PV, trích từ 4 điểm Voc, Isc, Vmp, Imp.
%   p = pv_module_params()          bộ số đo tấm thật (mặc định từ 14/12/2026)
%   p = pv_module_params(ds)        ds là struct, ghi đè các trường của bộ mặc định
%   p = pv_module_params(ds, bo)    bo = 'do' (số đo) | 'nhan' (nhãn TEKI, mặc định trước 14/12/2026)
%
%   Bốn số Voc, Isc, Vmp, Imp ứng với nhiệt độ cell d.Tc [°C] và nắng quy ước G = 1000 W/m².
%   Bộ 'do': G = 1000 nghĩa là nắng trưa lúc đo (Isc 2,05 A), không phải 1000 W/m² thật.
%   Diode bypass chọn bằng ds.bypass, độc lập với bộ số tấm:
%     'stps10l60d' (mặc định từ 14/12/2026)  |  'cu' (Schottky điển hình, mọi kết quả trước 14/12/2026)
%
%   Giải 4 điều kiện (ngắn mạch, hở mạch, đi qua MPP, dP/dV = 0 tại MPP)
%   để tìm Iph, I0, Rs, Rsh với hệ số lý tưởng n cho trước.
%   Chỉ dùng fzero (MATLAB lõi).

if nargin < 1 || isempty(ds), ds = struct(); end
if nargin < 2, bo = 'do'; end
d = default_datasheet(bo);
if isfield(ds, 'bypass'), d.bypass = ds.bypass; end
d = bypass_params(d);
f = fieldnames(ds);
for k = 1:numel(f), d.(f{k}) = ds.(f{k}); end

q = 1.602176634e-19;  kB = 1.380649e-23;
Tref = d.Tc + 273.15;
a = d.n * d.Ns * kB * Tref / q;          % điện áp nhiệt quy đổi cả tấm [V]

% Với Rs cho trước: tìm Rsh để mô hình đi qua (Vmp, Imp);
% sau đó tìm Rs để dP/dV = 0 tại Vmp.
% Cận trên của Rs: tại đó dù Rsh rất lớn mô hình vẫn không đi qua được MPP.
Rsh_max = 1e6;
Rs_lim = (d.Voc - d.Vmp) / d.Imp;
Rs_hi = fzero(@(Rs) mpp_point_resid(Rs, Rsh_max, d, a), [1e-9, 0.999*Rs_lim]);
Rs_hi = 0.999 * Rs_hi;
if mpp_point_resid(1e-9, Rsh_max, d, a) <= 0
    error('pv_module_params: n = %.2f quá lớn so với thông số, giảm n.', d.n);
end

resid_mpp = @(Rs) mpp_slope_resid(Rs, d, a, Rsh_max);
r_lo = resid_mpp(1e-9);  r_hi = resid_mpp(Rs_hi);
if sign(r_lo) ~= sign(r_hi)
    Rs = fzero(resid_mpp, [1e-9, Rs_hi]);
else
    % Không có nghiệm chính xác cho dP/dV = 0 -> chọn Rs làm |dP/dV| nhỏ nhất.
    Rs = fminbnd(@(Rs) abs(resid_mpp(Rs)), 1e-9, Rs_hi);
    warning('pv_module_params: dP/dV tại Vmp không về 0 được (n = %.2f), dùng xấp xỉ.', d.n);
end
[~, Rsh, I0, Iph] = mpp_slope_resid(Rs, d, a, Rsh_max);

p = d;
p.Rs = Rs;  p.Rsh = Rsh;  p.I0 = I0;  p.Iph = Iph;  p.a_ref = a;
p.Tref = Tref;  p.q = q;  p.kB = kB;
% Hậu tố tên file kết quả / khoá cache: '' cho bộ cũ (nhãn + diode 'cu'), để không lẫn với cache cũ
p.tag = '';
if ~(strcmp(p.bo, 'nhan') && strcmp(p.bypass, 'cu'))
    p.tag = ['_' p.bo];
    if strcmp(p.bypass, 'cu'), p.tag = [p.tag '_cu']; end
end
end

% ------------------------------------------------------------------------
function d = default_datasheet(bo)
switch bo
    case 'do'
        % Tấm 1 đo thật, lượt 20261209-1 (09/12/2026): nóng, mặt sau 50–58 °C, vuông góc nắng,
        % V kẹp ở cực tấm. Isc quy về 2,05 A; Vmp, Imp theo đường khớp (đỉnh phẳng 4,7–5,4 V).
        % Xem panel-characteristics/tam-1/2026-12-09/tom-tat.md.
        d.Vmp = 5.2;     d.Imp = 1.45;
        d.Voc = 8.1;     d.Isc = 2.05;
        d.Tc  = 54;      % nhiệt độ cell lúc đo [°C], lấy theo mặt sau
    case 'nhan'
        % Nhãn TEKI 6 V / 15 W (35x35 cm), 25 °C, 1000 W/m²:
        % Pmax 15 W, Vmp 6 V, Imp 2,5 A, Voc 7,2 V, Isc 2,7 A.
        % (Trước 04/11/2026 dùng Isc = 2,75 A giả thiết; chênh 1,8 %, kết quả cũ không chạy lại.)
        d.Vmp = 6.0;     d.Imp = 2.5;
        d.Voc = 7.2;     d.Isc = 2.7;
        d.Tc  = 25;
    otherwise
        error('pv_module_params: không có bộ số "%s" (dùng do | nhan)', bo);
end
d.bo  = bo;
d.Ns  = 12;      % số cell nối tiếp trong tấm
d.n   = 1.3;     % hệ số lý tưởng diode (chọn)
d.ki  = 0.0005;  % hệ số nhiệt của Isc [1/K] (tương đối)
d.Eg  = 1.12;    % độ rộng vùng cấm Si [eV]
d.bypass = 'stps10l60d';
end

function d = bypass_params(d)
% Diode bypass mắc ngược song song mỗi tấm. bp_Tfix = true: vt tính ở 25 °C, không theo tấm.
switch d.bypass
    case 'stps10l60d'
        % STPS10L60D (chọn cho bo 4x4). Mô hình mũ khớp đường VF max 25 °C của datasheet
        % (ST DS1593 Fig. 7) trong dải 0,5–6 A, lệch ≤ 11 mV; dùng đường 25 °C ở mọi nhiệt độ
        % (VF thật giảm khi nóng, nên thiên về an toàn). Dòng rò ngược mô hình khoảng 0,5 mA.
        d.Is_bp = 5.34e-4;  d.n_bp = 2.17;  d.bp_Tfix = true;
    case 'cu'
        % Schottky điển hình dùng cho mọi kết quả trước 14/12/2026 (kể cả số Phase 1 PCB 4x4).
        d.Is_bp = 1e-6;  d.n_bp = 1.5;  d.bp_Tfix = false;
    otherwise
        error('pv_module_params: không có diode bypass "%s" (dùng stps10l60d | cu)', d.bypass);
end
end

function [r, Rsh, I0, Iph] = mpp_slope_resid(Rs, d, a, Rsh_max)
Rsh = fzero(@(lR) mpp_point_resid(Rs, exp(lR), d, a), [log(1), log(Rsh_max)]);
Rsh = exp(Rsh);
[I0, Iph] = i0_iph(Rs, Rsh, d, a);
x = (d.Vmp + d.Imp*Rs) / a;
g = I0/a*exp(x) + 1/Rsh;                 % -dI/dV (chưa chia Rs)
dIdV = -g / (1 + Rs*g);
r = d.Imp + d.Vmp*dIdV;                  % dP/dV tại Vmp
end

function r = mpp_point_resid(Rs, Rsh, d, a)
[I0, Iph] = i0_iph(Rs, Rsh, d, a);
x = (d.Vmp + d.Imp*Rs) / a;
r = Iph - I0*(exp(x) - 1) - (d.Vmp + d.Imp*Rs)/Rsh - d.Imp;
end

function [I0, Iph] = i0_iph(Rs, Rsh, d, a)
I0  = (d.Isc - (d.Voc - d.Isc*Rs)/Rsh) / (exp(d.Voc/a) - exp(d.Isc*Rs/a));
Iph = I0*(exp(d.Voc/a) - 1) + d.Voc/Rsh;
end
