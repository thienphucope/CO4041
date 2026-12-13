function [Sm, S] = pv_grid_code2sm(code, N)
%PV_GRID_CODE2SM  Mã trạng thái -> ma trận khóa Sm ((N-1) x (N-1)) và vector S (1 x (N-1)^2).
%   Bit cao nhất của mã = S11, rồi S12 ... theo hàng (4x4: S11 S12 S13 S21 ... S33 = bit 8 .. 0).
%   S theo cùng thứ tự với sl_grid_names (biến S của model Simulink); Sm dùng cho pv_grid_iv.
L = N - 1;
S = double(bitget(code, L^2:-1:1));
Sm = reshape(S, L, L)';
end
