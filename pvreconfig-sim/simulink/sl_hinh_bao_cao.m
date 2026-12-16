function sl_hinh_bao_cao(outdir)
%SL_HINH_BAO_CAO  Xuất hình Simulink 4x4 cho báo cáo cuối kỳ, chương 04.
%   sl_hinh_bao_cao()        ghi vào report/final/graphics
%   sl_hinh_bao_cao(outdir)  ghi vào thư mục khác
%   Gồm: demo che chéo kèm quá độ TCT -> mã chọn, demo góc 2x2 và ảnh model pv4x4.
%   Chỉ gọi sl_demo_4x4 với bộ số tấm mặc định ('do'), NOCT, khóa cfg.Rsw.
%   Không ghi gì vào results/. Số liệu in ra log để đối chiếu với hình.
if nargin < 1
    outdir = fullfile(fileparts(mfilename('fullpath')), '..', '..', 'report', 'final', 'graphics');
end
if ~exist(outdir, 'dir'), error('sl_hinh_bao_cao: không có thư mục %s', outdir); end
cfg = sl_config();

close all force;
sl_demo_4x4('cheo', struct('transient', true));
save_fig('Demo 4x4', fullfile(outdir, 'sl-demo-cheo.png'));
save_fig('Quá độ 4x4', fullfile(outdir, 'sl-qua-do-cheo.png'));

close all force;
sl_demo_4x4('goc-2x2');
save_fig('Demo 4x4', fullfile(outdir, 'sl-demo-goc2x2.png'));
close all force;

model_png(cfg.mdl_array4, fullfile(cfg.modeldir, [cfg.mdl_array4 '.slx']), ...
    fullfile(outdir, 'sl-model-pv4x4.png'));
fprintf('\nĐã ghi hình vào %s\n', outdir);
end

function save_fig(name, file)
f = findobj('Type', 'figure', 'Name', name);
if isempty(f), warning('sl_hinh_bao_cao: không thấy hình "%s"', name); return; end
exportgraphics(f(1), file, 'Resolution', 200);
fprintf('   ghi %s\n', file);
end

function model_png(mdl, path, file)
load_system(path);
c = onCleanup(@() close_system(mdl, 0));
try
    print(['-s' mdl], '-dpng', '-r200', file);
catch e1
    try
        saveas(get_param(mdl, 'Handle'), file, 'png');
    catch e2
        warning('sl_hinh_bao_cao: không xuất được ảnh model: %s | %s', e1.message, e2.message);
        return;
    end
end
fprintf('   ghi %s\n', file);
end
