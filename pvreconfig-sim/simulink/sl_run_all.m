%SL_RUN_ALL  Toàn bộ phần Simulink (mức 1, 3, 4):
%   dựng model -> PV-01..04 -> 3x3: quét 16 x 9 + ứng suất khóa -> đối chiếu -> quá độ -> DES
%   -> 4x4: so với tham chiếu trên 9 ca che x 2 kịch bản nhiệt (khoảng 15–20 phút).
%   Lần đầu: dò thứ tự cổng (vài chục giây). Đổi phiên bản MATLAB thì chạy sl_build_model(true).
%   Mức 2 với bảng công suất lấy từ Simulink (lâu):  run_arr05(struct('source', 'simulink'))
%   Demo trực tiếp dàn 4x4 (khoảng 1 phút):          sl_demo_4x4('cheo')
setup_path();
sl_build_model();
sl_module_tests();
sl_run_compare();
sl_compare();
sl_transient_tests();
sl_des_check();
sl_check_grid(3);
sl_check_grid(4);
