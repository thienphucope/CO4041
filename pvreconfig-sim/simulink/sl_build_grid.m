function [hp, hn] = sl_build_grid(cfg, pm, mdl, N, mode)
%SL_BUILD_GRID  Đặt dàn N x N tấm và (N-1)^2 khóa ngang vào model `mdl` (đã tạo bằng sl_new_model).
%   [hp, hn] = sl_build_grid(cfg, pm, mdl, N, mode)
%   mode 'static': khóa k đóng khi S(k) >= 0,5 (S là vector 1 x (N-1)^2 trong model workspace)
%   mode 'step'  : khóa k đổi từ Sa(k) sang Sb(k) lúc tsw(k); mỗi tấm thêm tụ Cpv (quá độ)
%   Mỗi cột là N tấm nối tiếp đấu cứng, các cột song song giữa bus + (hàng 1) và bus - (hàng N).
%   Biến dùng trong model: G (N x N, W/m^2), T (N x N, °C, từng tấm), Rsw (Ohm, khóa đóng).
%   hp(r,c), hn(r,c): handle cực +, - của tấm PVrc. Tên khóa, tấm: sl_grid_names(N).
[swn, pvn, lc] = sl_grid_names(N);
dx = 300;  dy = 180;  x0 = 250;  y0 = 80;
withCap = strcmp(mode, 'step');
hp = zeros(N);  hn = zeros(N);
for r = 1:N
    for c = 1:N
        name = pvn{r, c};
        pos = [x0 + (c-1)*dx, y0 + (r-1)*dy, x0 + (c-1)*dx + 80, y0 + (r-1)*dy + 80];
        if r == 1 && c == 1
            sl_make_pv(cfg, pm, [mdl '/' name], pos, withCap);
        else
            add_block([mdl '/' pvn{1, 1}], [mdl '/' name], 'Position', pos);
        end
        sl_set([mdl '/' name '/SC'], 'simulation temperature', sprintf('T(%d,%d)', r, c), 'degC', true);
        g = sprintf('G%d%d', r, c);
        add_block('simulink/Sources/Constant', [mdl '/' g], 'Value', sprintf('G(%d,%d)', r, c), ...
            'Position', [pos(1) - 110, pos(2) + 25, pos(1) - 50, pos(2) + 55]);
        add_line(mdl, [g '/1'], [name '/1'], 'autorouting', 'on');
        h = sl_conn([mdl '/' name]);
        hp(r, c) = h(1);  hn(r, c) = h(2);
    end
end
for c = 1:N                                % N tấm nối tiếp trong mỗi cột (đấu cứng)
    for r = 1:N-1
        sl_line(mdl, hn(r, c), hp(r+1, c));
    end
end
for c = 1:N-1                              % bus + và bus -
    sl_line(mdl, hp(1, c), hp(1, c+1));
    sl_line(mdl, hn(N, c), hn(N, c+1));
end

for k = 1:numel(swn)                       % khóa ngang Slc: nút l của cột c <-> cột c+1
    l = lc(k, 1);  c = lc(k, 2);
    xs = x0 + (c-1)*dx + 160;  ys = y0 + (l-1)*dy + 110;
    sw = sl_add(cfg, 'sw', [mdl '/' swn{k}], [xs, ys, xs + 50, ys + 40]);
    sl_set(sw, 'Closed resistance', 'Rsw', 'Ohm');
    sl_set(sw, 'Open conductance', cfg.G_open, '1/Ohm');
    sl_set(sw, 'Threshold', 0.5, '', true);
    h = sl_conn(sw);
    if withCap
        st = [mdl '/' swn{k} '_step'];
        add_block('simulink/Sources/Step', st, 'Time', sprintf('tsw(%d)', k), ...
            'Before', sprintf('Sa(%d)', k), 'After', sprintf('Sb(%d)', k), 'SampleTime', '0', ...
            'Position', [xs - 90, ys - 60, xs - 60, ys - 30]);
        sps = sl_add(cfg, 'sps', [mdl '/' swn{k} '_PS'], [xs - 30, ys - 57, xs, ys - 33]);
        sl_set(sps, 'signal unit|^\s*Unit', '1');
        try   % không lọc lệnh đóng/cắt (tên lựa chọn khác nhau giữa các bản)
            sl_set(sps, 'Input handling|Filtering', 'signal only|None|No filter', '', true);
        catch
        end
        add_line(mdl, [swn{k} '_step/1'], [swn{k} '_PS/1'], 'autorouting', 'on');
        sl_line(mdl, sl_conn(sps), h(pm.sw_ctrl));
    else
        cmd = sl_add(cfg, 'psconst', [mdl '/' swn{k} '_cmd'], [xs + 5, ys - 50, xs + 45, ys - 25]);
        sl_set(cmd, '^\s*Constant', sprintf('S(%d)', k), '1');
        sl_line(mdl, sl_conn(cmd), h(pm.sw_ctrl));
    end
    sl_line(mdl, h(pm.sw_e(1)), hn(l, c));
    sl_line(mdl, h(pm.sw_e(2)), hn(l, c+1));
end
end
