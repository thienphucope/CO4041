function root = setup_path()
%SETUP_PATH  Thêm các thư mục con của pvreconfig-sim vào path. Mọi script run_* gọi hàm này trước.
%   common/     hàm dùng chung: tham số tấm, nhiệt độ, ca che, trạng thái, chỉ tiêu
%   reference/  mô hình vật lý tham chiếu 3x3, chạy mức 1, ứng suất, độ nhạy
%   grid/       dàn N x N tổng quát (4x4 9 khóa như PCB), quét 4x4, ứng suất, ca thử
%   algo/       thuật toán chọn cấu hình theo thời gian (mức 2), DES
%   simulink/   dựng và chạy model Simulink/Simscape; models/ chứa .slx sinh ra
%   File đệm của Simulink (.slxc, slprj/) ghi vào models/cache thay vì thư mục đang đứng.
root = fileparts(mfilename('fullpath'));
addpath(root, fullfile(root, 'common'), fullfile(root, 'reference'), fullfile(root, 'grid'), ...
    fullfile(root, 'algo'), fullfile(root, 'simulink'), fullfile(root, 'models'));
if ~exist(fullfile(root, 'results'), 'dir'), mkdir(fullfile(root, 'results')); end
if exist('Simulink.fileGenControl', 'class') == 8
    cache = fullfile(root, 'models', 'cache');
    Simulink.fileGenControl('set', 'CacheFolder', cache, 'CodeGenFolder', cache, 'createDir', true);
end
end
