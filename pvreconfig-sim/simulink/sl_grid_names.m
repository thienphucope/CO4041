function [sw, pv, lc] = sl_grid_names(N)
%SL_GRID_NAMES  Tên block của dàn N x N có khóa ngang (dùng chung cho model 3x3 và 4x4).
%   sw : 1 x (N-1)^2 tên khóa theo thứ tự bit của mã trạng thái, Slc = nối nút l (giữa hàng l
%        và l+1) của cột c với cột c+1. 4x4: S11 S12 S13 S21 ... S33 = bit 8 .. 0 (như PCB);
%        3x3: S11 S12 S21 S22 (trước 14/12/2026 tên S1..S4, cùng thứ tự).
%   pv : N x N tên tấm, PVrc = hàng r (1 = trên cùng, nối bus +), cột c.
%   lc : (N-1)^2 x 2, [l c] của từng khóa.
L = N - 1;
[c, l] = meshgrid(1:L, 1:L);
lc = [reshape(l', [], 1), reshape(c', [], 1)];
sw = arrayfun(@(k) sprintf('S%d%d', lc(k, 1), lc(k, 2)), 1:L^2, 'UniformOutput', false);
pv = cell(N);
for r = 1:N
    for cc = 1:N
        pv{r, cc} = sprintf('PV%d%d', r, cc);
    end
end
end
