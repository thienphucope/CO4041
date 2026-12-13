function sl_conf_diode(blk)
%SL_CONF_DIODE  Diode bypass STPS10L60D: mô hình mũ IS, N lấy từ pv_module_params (khớp đường VF
%   max 25 °C của datasheet, khoảng 0,42 V ở 1 A, 0,51 V ở 5 A). Nhiệt độ diode cố định 25 °C,
%   giống mô hình tham chiếu. Nếu chỉ có diode tuyến tính từng đoạn, đặt Vf = 0,5 V để gần đúng.
v = sl_pv_values();
% R2026b+: Diode (ee_lib) có 3 biến thể; mô hình mũ nằm ở biến thể "physical".
try, set_param(blk, 'SourceFile', 'ee.semiconductors.diodes.physical'); catch, end
dp = get_param(blk, 'DialogParameters');
expo = false;
if isfield(dp, 'ModelTypePhysical')
    try
        set_param(blk, 'ModelTypePhysical', 'ee.enum.diode.physicalModelType.exponential');
        expo = true;
    catch
    end
end
if ~expo
    try, expo = ~isempty(sl_set(blk, 'Diode model', 'Exponential', '', true)); catch, end
end
if ~expo
    sl_set(blk, 'Forward voltage', 0.5, 'V');
    sl_set(blk, 'On resistance', 1e-3, 'Ohm', true);
    sl_set(blk, 'Off conductance', 1e-8, '1/Ohm', true);
    warning('sl_conf_diode:pwl', 'Dùng diode tuyến tính từng đoạn; PV-04 và vùng bypass sẽ lệch nhẹ.');
    return;
end
if isfield(dp, 'prmExp')
    set_param(blk, 'prmExp', 'ee.enum.diode.expParam.useIsN');
else
    sl_set(blk, '^\s*Parameteri[sz]ation', 'IS and N|IS, N|useIsN', '', true);
end
sl_set(blk, '^\s*Saturation current', v.Is_bp, 'A');
sl_set(blk, 'Emission coefficient', v.N_bp);
sl_set(blk, 'Ohmic resistance', 1e-4, 'Ohm', true);
sl_set(blk, 'Zero-bias junction capacitance|CJ0', 0, 'F', true);
sl_set(blk, 'simulation temperature', 25, 'degC', true);   % không theo T của tấm
end
